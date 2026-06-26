"""
Power BI REST API - List workspaces, reports, and datasets
Usage: python scripts/list_reports.py
"""
import os, requests
from rich.console import Console
from rich.table import Table
from auth import get_headers
from dotenv import load_dotenv

load_dotenv()
console = Console()
BASE_URL = "https://api.powerbi.com/v1.0/myorg"


def list_workspaces():
    r = requests.get(f"{BASE_URL}/groups", headers=get_headers())
    r.raise_for_status()
    return r.json().get("value", [])

def list_reports(workspace_id):
    r = requests.get(f"{BASE_URL}/groups/{workspace_id}/reports", headers=get_headers())
    r.raise_for_status()
    return r.json().get("value", [])

def list_datasets(workspace_id):
    r = requests.get(f"{BASE_URL}/groups/{workspace_id}/datasets", headers=get_headers())
    r.raise_for_status()
    return r.json().get("value", [])


if __name__ == "__main__":
    console.print("[bold cyan]Power BI Workspaces[/bold cyan]\n")
    for ws in list_workspaces():
        ws_id = ws["id"]
        console.print(f"[bold yellow]Workspace: {ws['name']} ({ws_id})[/bold yellow]")
        reports = list_reports(ws_id)
        if reports:
            t = Table(title="Reports")
            t.add_column("Name"); t.add_column("ID"); t.add_column("Dataset ID")
            for r in reports:
                t.add_row(r.get("name"), r.get("id"), r.get("datasetId", "N/A"))
            console.print(t)
        datasets = list_datasets(ws_id)
        if datasets:
            t = Table(title="Datasets")
            t.add_column("Name"); t.add_column("ID"); t.add_column("Configured By")
            for d in datasets:
                t.add_row(d.get("name"), d.get("id"), d.get("configuredBy", "N/A"))
            console.print(t)
        console.print()
