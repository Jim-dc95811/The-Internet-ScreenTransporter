"""Private-use service port selection, independent of media and TLS."""
import re
from receiver.server import parse_wan_endpoint

MIN_PORT, MAX_PORT = 49152, 65535
DEFAULT_PORT = 64444

def private_port(value):
    s = str(value).strip()
    if not re.fullmatch(r"[0-9]{5}", s) or not MIN_PORT <= int(s) <= MAX_PORT:
        raise ValueError("Choose a private-use TCP port from 49152 to 65535.")
    return int(s)

def public_endpoint(value, listener_port):
    listener_port = private_port(listener_port)
    value = value.strip().removeprefix("https://").removesuffix("/")
    if ":" not in value:
        value = f"{value}:{listener_port}"
    endpoint = parse_wan_endpoint(value)
    private_port(endpoint.rsplit(":", 1)[1])
    return endpoint
