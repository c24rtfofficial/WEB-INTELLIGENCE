import dns.resolver

RECORDS = ["A", "AAAA", "MX", "NS", "TXT", "CNAME", "SOA"]

def lookup_dns(host: str) -> dict:
    result = {}
    resolver = dns.resolver.Resolver()
    resolver.timeout = 4
    resolver.lifetime = 6
    for record in RECORDS:
        try:
            answers = resolver.resolve(host, record)
            values = []
            for answer in answers:
                text = answer.to_text()
                if record == "TXT":
                    text = text.strip('"')
                values.append(text)
            result[record] = values
        except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN):
            result[record] = []
        except Exception as exc:
            result[record] = [f"Lookup unavailable: {exc.__class__.__name__}"]
    return result
