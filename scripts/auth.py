"""
Power BI REST API - Authentication Helper
Uses MSAL to get Bearer token via Service Principal
"""
import os
import msal
from dotenv import load_dotenv

load_dotenv()

AUTHORITY = f"https://login.microsoftonline.com/{os.getenv('POWERBI_TENANT_ID')}"
SCOPE = ["https://analysis.windows.net/powerbi/api/.default"]


def get_access_token() -> str:
    """Acquire OAuth2 token using client credentials flow."""
    app = msal.ConfidentialClientApplication(
        client_id=os.getenv("POWERBI_CLIENT_ID"),
        client_credential=os.getenv("POWERBI_CLIENT_SECRET"),
        authority=AUTHORITY,
    )
    result = app.acquire_token_for_client(scopes=SCOPE)
    if "access_token" not in result:
        raise Exception(f"Auth failed: {result.get('error_description')}")
    return result["access_token"]


def get_headers() -> dict:
    return {
        "Authorization": f"Bearer {get_access_token()}",
        "Content-Type": "application/json",
    }
