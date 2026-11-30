import requests
from .common import resolve_public_ips

def lookup_ip(host: str) -> dict:
    ips = resolve_public_ips(host)
    geo = []
    for ip in ips[:5]:
        try:
            response = requests.get(
                f"https://ipwho.is/{ip}",
                timeout=12,
                headers={"User-Agent": "RED-TIGER-FORCE-WEB-INTEL/1.0"}
            )
            data = response.json()
            if data.get("success"):
                conn = data.get("connection") or {}
                geo.append({
                    "ip": ip,
                    "country": data.get("country"),
                    "region": data.get("region"),
                    "city": data.get("city"),
                    "latitude": data.get("latitude"),
                    "longitude": data.get("longitude"),
                    "isp": conn.get("isp"),
                    "org": conn.get("org"),
                    "asn": conn.get("asn"),
                })
            else:
                geo.append({"ip": ip, "error": data.get("message", "Geolocation unavailable")})
        except requests.RequestException as exc:
            geo.append({"ip": ip, "error": str(exc)})
    return {"ips": ips, "geolocation": geo}
