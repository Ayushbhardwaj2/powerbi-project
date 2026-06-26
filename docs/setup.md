# Setup Guide

## 1. Azure App Registration

1. Go to [Azure Portal](https://portal.azure.com) → Azure Active Directory → App registrations → New registration
2. Note the **Application (client) ID** and **Directory (tenant) ID**
3. Go to Certificates & secrets → New client secret → note the value

## 2. Power BI Service Permissions

1. Open [Power BI Admin Portal](https://app.powerbi.com/admin-portal)
2. Tenant settings → Developer settings → Enable **"Allow service principals to use Power BI APIs"**
3. In your target workspace → Access → add your app as **Member** or **Admin**

## 3. GitHub Secrets

Add these in your GitHub repo under Settings → Secrets → Actions:

| Secret | Value |
|---|---|
| `POWERBI_CLIENT_ID` | App Registration Client ID |
| `POWERBI_CLIENT_SECRET` | App Registration Secret |
| `POWERBI_TENANT_ID` | Azure Tenant ID |
| `POWERBI_WORKSPACE_ID_DEV` | Dev workspace GUID |
| `POWERBI_WORKSPACE_ID_PROD` | Prod workspace GUID |
| `POWERBI_DATASET_ID` | Dataset GUID (after first deploy) |

## 4. Local Development

```bash
git clone https://github.com/YOUR_USERNAME/powerbi-project.git
cd powerbi-project
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your credentials

# Generate sample data
python scripts/generate_sample_data.py

# List your workspaces and reports
cd scripts && python list_reports.py

# Trigger a dataset refresh
python refresh.py
```
