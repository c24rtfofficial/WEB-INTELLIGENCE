import socket
import ssl
from datetime import datetime, timezone

def check_ssl(host: str, port: int = 443) -> dict:
    context = ssl.create_default_context()
    try:
        with socket.create_connection((host, port), timeout=8) as sock:
            with context.wrap_socket(sock, server_hostname=host) as secure:
                cert = secure.getpeercert()
                subject = dict(x[0] for x in cert.get("subject", []))
                issuer = dict(x[0] for x in cert.get("issuer", []))
                not_after = cert.get("notAfter")
                expiry = datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z").replace(tzinfo=timezone.utc) if not_after else None
                days = (expiry - datetime.now(timezone.utc)).days if expiry else None
                return {
                    "valid_tls_connection": True,
                    "subject": subject,
                    "issuer": issuer,
                    "expires": expiry.isoformat() if expiry else None,
                    "days_remaining": days,
                    "tls_version": secure.version(),
                }
    except Exception as exc:
        return {"valid_tls_connection": False, "error": str(exc)}
