import ipaddress
import socket
from urllib.parse import urlparse

def normalize_target(value: str) -> tuple[str, str]:
    value = value.strip()
    if not value:
        raise ValueError("Target cannot be empty.")
    if "://" not in value:
        value = "https://" + value
    parsed = urlparse(value)
    if parsed.scheme not in ("http", "https"):
        raise ValueError("Only http:// and https:// URLs are supported.")
    if not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Enter a valid public website URL.")
    host = parsed.hostname.rstrip(".").encode("idna").decode("ascii").lower()
    if host == "localhost" or "." not in host:
        raise ValueError("Enter a fully qualified public domain name.")
    try:
        ip = ipaddress.ip_address(host)
        if not ip.is_global:
            raise ValueError("Private, loopback and reserved IP targets are blocked.")
    except ValueError as exc:
        if "blocked" in str(exc):
            raise
        # Non-IP hostnames are validated through DNS below.
    return value, host

def resolve_public_ips(host: str) -> list[str]:
    try:
        infos = socket.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    except socket.gaierror as exc:
        raise ValueError(f"DNS resolution failed: {exc}") from exc
    ips = sorted({item[4][0].split("%")[0] for item in infos})
    if not ips:
        raise ValueError("No IP addresses found.")
    for item in ips:
        ip = ipaddress.ip_address(item)
        if not ip.is_global:
            raise ValueError("Target resolves to a private or non-public IP; request blocked.")
    return ips

def validate_public_host(host: str) -> None:
    resolve_public_ips(host)
