"""
Power BI REST API - Dataset Refresh Trigger
Usage: python scripts/refresh.py
"""
import os, sys, requests
from rich.console import Console
from auth import get_headers
from dotenv import load_dotenv

load_dotenv()
console = Console()
BASE_URL = "https://api.powerbi.com/v1.0/myorg"


def trigger_refresh(workspace_id: str, dataset_id: str) -> bool:
    url = f"{BASE_URL}/groups/{workspace_id}/datasets/{dataset_id}/refreshes"
    response = requests.post(url, headers=get_headers())
    if response.status_code == 202:
        console.print("[green]Dataset refresh triggered successfully![/green]")
        return True
    else:
        console.print(f"[red]Refresh failed: {response.status_code} - {response.text}[/red]")
        return False


def get_refresh_history(workspace_id: str, dataset_id: str) -> list:
    url = f"{BASE_URL}/groups/{workspace_id}/datasets/{dataset_id}/refreshes?$top=5"
    response = requests.get(url, headers=get_headers())
    response.raise_for_status()
    return response.json().get("value", [])


if __name__ == "__main__":
    ws_id = os.getenv("POWERBI_WORKSPACE_ID_PROD")
    ds_id = os.getenv("POWERBI_DATASET_ID")
    if not ws_id or not ds_id:
        console.print("[red]Missing POWERBI_WORKSPACE_ID_PROD or POWERBI_DATASET_ID in .env[/red]")
        sys.exit(1)
    console.print(f"[cyan]Triggering refresh for dataset: {ds_id}[/cyan]")
    trigger_refresh(ws_id, ds_id)
    console.print("\n[cyan]Recent refresh history:[/cyan]")
    for r in get_refresh_history(ws_id, ds_id):
        color = "green" if r.get("status") == "Completed" else "yellow"
        console.print(f"  [{color}]{r.get('status')}[/{color}] - {r.get('startTime', 'N/A')}")
