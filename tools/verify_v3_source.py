"""Verify the exact V3 source snapshot; optional local-only smoke checks."""
import argparse
import ast
import hashlib
from pathlib import Path
import sys
import tempfile
from email.message import Message

ROOT = Path(__file__).resolve().parents[1] / "source" / "v3-broadcaster"

def verify():
    count = 0
    python_count = 0
    for line in (ROOT / "SOURCE-SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
        expected, relative = line.split("  ", 1)
        target = ROOT / relative
        data = target.read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            raise SystemExit(f"SHA-256 mismatch: {relative}")
        count += 1
        if target.suffix == ".py":
            ast.parse(data, filename=relative)
            python_count += 1
    if count != 26 or python_count != 16:
        raise SystemExit(f"Unexpected snapshot file count: {count}/{python_count}")
    print(f"Verified {count} source/notice/asset hashes; parsed {python_count} Python files.")

def smoke():
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(ROOT / "system"))
    sys.path.insert(0, str(ROOT / "system" / "receiver"))
    from cryptography import x509
    from cryptography.x509.oid import ExtensionOID
    from port_settings import private_port, public_endpoint
    from internet_security import InternetIdentity

    for port in ("49152", "64444", "65535"):
        assert private_port(port) == int(port)
    for port in ("0", "8834", "49151", "65536", "abc", "64444.0"):
        try:
            private_port(port)
        except ValueError:
            pass
        else:
            raise AssertionError(port)
    # Parser-only exercises; these addresses are never contacted.
    assert public_endpoint("1.1.1.1", 64444) == "1.1.1.1:64444"
    assert public_endpoint("https://1.1.1.1:49888/", 64444) == "1.1.1.1:49888"

    with tempfile.TemporaryDirectory() as tmp:
        a = InternetIdentity("127.0.0.1:49888", tmp)
        b = InternetIdentity("127.0.0.1:64444", tmp)
        c = InternetIdentity("127.0.0.2:64444", tmp)
        assert a.public_certificate_der == b.public_certificate_der != c.public_certificate_der
        cert = x509.load_der_x509_certificate(a.public_certificate_der)
        assert str(cert.extensions.get_extension_for_oid(ExtensionOID.SUBJECT_ALTERNATIVE_NAME).value[0].value) == "127.0.0.1"
        assert not cert.extensions.get_extension_for_oid(ExtensionOID.BASIC_CONSTRAINTS).value.ca
        headers = Message()
        assert a.authorize_view(headers, navigation=False)[0] == 403
        status, cookie, token = a.authorize_view(headers, navigation=True)
        assert status == 200 and token and cookie.startswith("STViewer_49888=")
        authorized = Message()
        authorized["Cookie"] = cookie.split(";", 1)[0]
        assert a.authorize_view(authorized)[0] == 200
        assert a.authorize_view(Message(), navigation=True)[0] == 409
        native = Message()
        native["X-ScreenTransporter-Client"] = "a" * 32
        assert a.authorize_view(native)[0] == 409
        a.last -= 21
        assert a.authorize_view(native)[0] == 200
    print("Passed local port/address, certificate and one-viewer lease checks.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--smoke", action="store_true", help="Run local checks with cryptography installed.")
    args = parser.parse_args()
    verify()
    if args.smoke:
        smoke()
