import json
from datetime import datetime
from pathlib import Path

def save_report(host: str, report: dict) -> str:
    folder = Path("reports")
    folder.mkdir(exist_ok=True)
    safe_host = "".join(c if c.isalnum() or c in ".-_" else "_" for c in host)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    path = folder / f"{safe_host}_{stamp}.json"
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return str(path)
