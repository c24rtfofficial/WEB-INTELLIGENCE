def lookup_whois(host: str) -> dict:
    try:
        import whois
        data = whois.whois(host)
        fields = ["registrar", "creation_date", "expiration_date",
                  "updated_date", "name_servers", "org", "country", "status"]
        result = {}
        for field in fields:
            value = getattr(data, field, None)
            if value:
                if isinstance(value, (list, tuple, set)):
                    value = [str(v) for v in value]
                else:
                    value = str(value)
                result[field] = value
        return result or {"note": "WHOIS returned no public details."}
    except Exception as exc:
        return {"note": f"WHOIS unavailable: {exc}"}
