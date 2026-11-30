# 🐅 RED TIGER FORCE – WEB INTELLIGENCE

Advanced Python terminal toolkit for learning public website reconnaissance and OSINT.

## Features
- Public IPv4/IPv6 resolution
- IP geolocation (country, region, city, ISP, ASN) using ipwho.is
- DNS A, AAAA, MX, NS, TXT, CNAME and SOA records
- Public WHOIS registration details (when available)
- HTTP status, page title, meta description and redirect chain
- Basic technology indicators from public headers/HTML
- Security-header presence checks
- TLS certificate issuer, expiry and negotiated TLS version
- JSON report export

## Install on Android Termux

```bash
pkg update && pkg upgrade -y
pkg install python git -y
git clone https://github.com/c24rtfofficial/WEB-INTELLIGENCE.git
cd WEB-INTELLIGENCE
pip install -r requirements.txt
python main.py
```

## Manual ZIP installation
Extract the ZIP, open Termux in the extracted project directory, then run:

```bash
pip install -r requirements.txt
python main.py
```

## Project structure
```text
WEB-INTELLIGENCE/
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── modules/
│   ├── __init__.py
│   ├── common.py
│   ├── dns_lookup.py
│   ├── ip_lookup.py
│   ├── whois_lookup.py
│   ├── web_analyzer.py
│   ├── ssl_checker.py
│   └── report.py
└── reports/
    └── .gitkeep
```

## Safety and limitations
Use only on domains you own or have explicit permission to assess. This tool performs public-information lookups and ordinary HTTP GET requests. It does not brute-force, exploit vulnerabilities, bypass authentication, or scan ports. Private, loopback and reserved IP destinations are blocked, including redirect destinations.

Geolocation and WHOIS data can be incomplete or inaccurate. Country/ISP generally describes the IP/hosting network, not necessarily the website owner's physical location. Technology fingerprints are heuristic indicators, not proof.

## License
MIT
