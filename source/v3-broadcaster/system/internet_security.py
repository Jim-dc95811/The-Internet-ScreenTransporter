"""Local persistent TLS identity and one active receiver, without pairing."""
import datetime as dt
import ipaddress
import os
import re
import secrets
import ssl
import threading
import time
from pathlib import Path

from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID, ExtendedKeyUsageOID


def identity_directory():
    return Path(os.environ.get("LOCALAPPDATA", str(Path.home()))) / "ScreenTransporterInternetDirect" / "broadcaster"


def create_identity(ip, file):
    """Create only the local identity; never ship or share a private key."""
    key = ec.generate_private_key(ec.SECP256R1())
    now = dt.datetime.now(dt.timezone.utc)
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, str(ip))])
    cert = (x509.CertificateBuilder().subject_name(name).issuer_name(name)
            .public_key(key.public_key()).serial_number(x509.random_serial_number())
            .not_valid_before(now-dt.timedelta(days=1)).not_valid_after(now+dt.timedelta(days=5*365))
            .add_extension(x509.BasicConstraints(ca=False, path_length=None),critical=True)
            .add_extension(x509.SubjectAlternativeName([x509.IPAddress(ip)]),critical=False)
            .add_extension(x509.KeyUsage(True,False,False,False,False,False,False,False,False),critical=True)
            .add_extension(x509.ExtendedKeyUsage([ExtendedKeyUsageOID.SERVER_AUTH]),critical=False)
            .add_extension(x509.SubjectKeyIdentifier.from_public_key(key.public_key()),critical=False)
            .sign(key,hashes.SHA256()))
    # Combined PEM; local user directory only, not in the distributable.
    pem = cert.public_bytes(serialization.Encoding.PEM) + key.private_bytes(
        serialization.Encoding.PEM,serialization.PrivateFormat.PKCS8,serialization.NoEncryption())
    try:
        fd=os.open(file,os.O_WRONLY|os.O_CREAT|os.O_EXCL,0o600)
        with os.fdopen(fd,"wb") as f:f.write(pem);f.flush();os.fsync(f.fileno())
    except FileExistsError:
        pass


class InternetIdentity:
    def __init__(self, endpoint, directory=None):
        self.endpoint = endpoint
        self.lock = threading.Lock()
        self.client = None
        self.last = 0
        self.cookie_name = "STViewer_" + endpoint.rsplit(":", 1)[-1]
        ip = ipaddress.IPv4Address(endpoint.split(":")[0])
        directory=Path(directory) if directory is not None else identity_directory()
        directory.mkdir(parents=True,exist_ok=True,mode=0o700)
        self.file=directory/(str(ip)+".pem")
        if not self.file.exists():
            create_identity(ip,self.file)
        self.context=ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        self.context.minimum_version=ssl.TLSVersion.TLSv1_2
        self.context.set_alpn_protocols(["http/1.1"])
        self.context.load_cert_chain(self.file)
        # Snapshot the public certificate of this active TLS identity.
        # DER encoding contains only the X.509 certificate, never its private key.
        public_cert = x509.load_pem_x509_certificate(self.file.read_bytes())
        self.public_certificate_der = public_cert.public_bytes(serialization.Encoding.DER)

    def authorize_view(self, headers, navigation=False):
        """One receiver lease shared by direct browsers and the native receiver.

        A normal document navigation establishes a server-issued session cookie.
        Native receivers retain their existing identifier for compatibility.
        Neither mechanism authenticates a viewer; TLS authenticates the host.
        """
        ids = headers.get_all("X-ScreenTransporter-Client") or []
        cookie_values = []
        for line in headers.get_all("Cookie") or []:
            for part in line.split(";"):
                name, sep, value = part.strip().partition("=")
                if sep and name == self.cookie_name:
                    cookie_values.append(value)
        browser_token = cookie_values[0] if len(cookie_values) == 1 and re.fullmatch(r"[0-9a-f]{32}", cookie_values[0]) else None
        if ids:
            if len(ids) != 1 or not re.fullmatch(r"[0-9a-f]{32}", ids[0]):
                return 403, None, None
            candidate = ("native", ids[0])
        else:
            candidate = ("browser", browser_token) if browser_token else None
        with self.lock:
            now = time.monotonic()
            active = self.client is not None and now - self.last < 20
            if candidate is not None and candidate == self.client:
                self.last = now
                return 200, None, self.client[1]
            if active:
                return 409, None, None
            if ids:
                self.client, self.last = candidate, now
                return 200, None, candidate[1]
            # Only a document navigation can acquire an unoccupied browser slot.
            # Resource requests must belong to that slot; they cannot acquire it.
            if not navigation:
                return 403, None, None
            modes = headers.get_all("Sec-Fetch-Mode") or []
            if modes and modes != ["navigate"]:
                return 403, None, None
            token = secrets.token_hex(16)
            self.client, self.last = ("browser", token), now
            cookie = f"{self.cookie_name}={token}; Path=/; Secure; HttpOnly; SameSite=Lax"
            return 200, cookie, token
