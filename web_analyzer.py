import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from .common import validate_public_host

UA = "Mozilla/5.0 (compatible; RED-TIGER-FORCE-WEB-INTEL/1.0)"

def analyze_web(url: str) -> dict:
    # Redirects are handled manually so each destination can be checked.
    current = url
    chain = []
    response = None
    session = requests.Session()
    session.headers.update({"User-Agent": UA})
    for _ in range(6):
        parsed = urlparse(current)
        if parsed.scheme not in ("http", "https") or not parsed.hostname:
            raise ValueError("Unsafe redirect destination blocked.")
        validate_public_host(parsed.hostname)
        response = session.get(current, timeout=15, allow_redirects=False,
                               stream=False, verify=True)
        chain.append({"url": current, "status": response.status_code})
        if response.is_redirect or response.is_permanent_redirect:
            location = response.headers.get("Location")
            if not location:
                break
            current = urljoin(current, location)
            response.close()
            continue
        break
    else:
        raise ValueError("Redirect limit reached.")
    if response is None:
        raise ValueError("No HTTP response.")
    content_type = response.headers.get("Content-Type", "")
    body = response.text[:1_500_000] if "text/html" in content_type.lower() else ""
    soup = BeautifulSoup(body, "html.parser") if body else None
    title = soup.title.get_text(" ", strip=True) if soup and soup.title else None
    description = None
    if soup:
        tag = soup.find("meta", attrs={"name": re.compile("^description$", re.I)})
        if tag:
            description = tag.get("content")
    headers = dict(response.headers)
    technologies = []
    server = headers.get("Server")
    powered = headers.get("X-Powered-By")
    if server: technologies.append(f"Server header: {server}")
    if powered: technologies.append(f"X-Powered-By: {powered}")
    if soup:
        for tag in soup.find_all("meta"):
            if (tag.get("name") or "").lower() == "generator" and tag.get("content"):
                technologies.append(f"Generator: {tag['content']}")
        html = str(soup).lower()
        signatures = {
            "WordPress": ["wp-content", "wp-includes"],
            "Shopify": ["cdn.shopify.com", "shopify"],
            "Wix": ["wixstatic.com"],
            "React (possible)": ["react.production", "__react"],
            "Next.js (possible)": ["_next/static"],
            "Google Analytics (possible)": ["googletagmanager.com", "google-analytics.com"],
        }
        for name, markers in signatures.items():
            if any(marker in html for marker in markers):
                technologies.append(name)
    security_headers = [
        "Strict-Transport-Security", "Content-Security-Policy",
        "X-Content-Type-Options", "X-Frame-Options",
        "Referrer-Policy", "Permissions-Policy"
    ]
    sec = {h: headers.get(h, "Not present") for h in security_headers}
    result = {
        "final_url": response.url,
        "status_code": response.status_code,
        "reason": response.reason,
        "content_type": content_type,
        "title": title,
        "description": description,
        "technologies": sorted(set(technologies)),
        "security_headers": sec,
        "redirect_chain": chain,
        "https": response.url.lower().startswith("https://"),
    }
    response.close()
    session.close()
    return result
