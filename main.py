#!/usr/bin/env python3
import json
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from rich import box

from modules.common import normalize_target
from modules.ip_lookup import lookup_ip
from modules.dns_lookup import lookup_dns
from modules.whois_lookup import lookup_whois
from modules.web_analyzer import analyze_web
from modules.ssl_checker import check_ssl
from modules.report import save_report

console = Console()

def show_dict(title, data):
    table = Table(title=title, box=box.ROUNDED, show_lines=True)
    table.add_column("Field", style="bold red", no_wrap=True)
    table.add_column("Result", overflow="fold")
    for key, value in data.items():
        if isinstance(value, (dict, list)):
            value = json.dumps(value, indent=2, ensure_ascii=False)
        table.add_row(str(key), str(value) if value not in (None, "") else "Not available")
    console.print(table)

def banner():
    console.print(Panel.fit(
        "[bold red]RED TIGER FORCE[/bold red]\n"
        "[bold white]WEB INTEL[/bold white] [dim]Advanced Public Website Reconnaissance[/dim]\n"
        "[dim]Educational use • Public information only • v1.0[/dim]",
        border_style="red"
    ))

def main():
    banner()
    console.print("[yellow]Use only on domains you own or are authorized to assess.[/yellow]")
    while True:
        target = Prompt.ask("\n[bold red]Enter website URL[/bold red] (or q to quit)")
        if target.lower() in {"q", "quit", "exit"}:
            console.print("[red]Goodbye.[/red]")
            break
        try:
            url, host = normalize_target(target)
            console.print(f"\n[bold]Target:[/bold] [cyan]{host}[/cyan]")
            console.print("[yellow]Collecting public information...[/yellow]")
            report = {"target": url, "domain": host}
            try:
                report["ip"] = lookup_ip(host)
                show_dict("IP & GEOLOCATION", report["ip"])
            except Exception as exc:
                report["ip_error"] = str(exc)
                console.print(f"[red]IP lookup error: {exc}[/red]")
            try:
                report["dns"] = lookup_dns(host)
                show_dict("DNS RECORDS", report["dns"])
            except Exception as exc:
                report["dns_error"] = str(exc)
            try:
                report["whois"] = lookup_whois(host)
                show_dict("WHOIS", report["whois"])
            except Exception as exc:
                report["whois_error"] = str(exc)
            try:
                report["website"] = analyze_web(url)
                show_dict("WEBSITE ANALYSIS", report["website"])
            except Exception as exc:
                report["website_error"] = str(exc)
                console.print(f"[red]Website analysis error: {exc}[/red]")
            if url.lower().startswith("https://"):
                report["ssl"] = check_ssl(host)
                show_dict("SSL / TLS", report["ssl"])
            path = save_report(host, report)
            console.print(Panel(f"[green]Report saved:[/green] {path}", border_style="green"))
        except Exception as exc:
            console.print(f"[bold red]Invalid target:[/bold red] {exc}")

if __name__ == "__main__":
    main()
