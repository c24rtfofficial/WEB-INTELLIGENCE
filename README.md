# 🐅 RED TIGER FORCE – WEB INTEL

Advanced Python terminal toolkit for learning public website reconnaissance and OSINT.

## Features
- Public IPv4/IPv6 resolution
- IP geolocation (country, region, city, ISP, ASN) via ipwho.is
- DNS A, AAAA, MX, NS, TXT, CNAME and SOA records
- WHOIS registration information (where publicly available)
- HTTP status, page title, meta description and redirect chain
- Basic technology indicators from public response headers/HTML
- Security-header presence checks
- TLS certificate issuer, expiry and negotiated TLS version
- JSON report export

## Termux installation

```bash
pkg update && pkg upgrade -y
pkg install python git -y
git clone https://github.com/YOUR-USERNAME/RED-TIGER-FORCE.git
cd RED-TIGER-FORCE
pip install -r requirements.txt
python main.py
```

If you downloaded the ZIP instead, extract it and `cd` into the extracted folder before installing requirements.

## Run
```bash
python main.py
```

Enter a domain such as `example.com` or a full URL such as `https://example.com`.

## Requirements
- Python 3.10+
- Internet connection
- `requests`, `dnspython`, `python-whois`, `rich`, `beautifulsoup4`

## Safety
Use only for domains you own or have explicit permission to assess. This tool performs passive/public-information lookups and ordinary HTTP GET requests. It does not brute-force, exploit vulnerabilities, bypass authentication, or scan ports. Private, loopback and reserved IP destinations are blocked, including after redirects.

Geolocation and WHOIS data can be incomplete or inaccurate. Country/ISP generally describes the IP/hosting network, not necessarily the website owner's physical location. Technology fingerprints are heuristic indicators, not proof.

## GitHub upload
Create a repository named `RED-TIGER-FORCE`, then upload all project files while preserving the folder structure. Replace `YOUR-USERNAME` in the clone URL with your GitHub username.

## License
MIT
