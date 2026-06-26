# 📊 Power BI Project

A professional Power BI project with automated deployment, version control, and CI/CD pipeline.

## 📁 Project Structure

```
powerbi-project/
├── datasets/           # Power BI dataset definitions (PBIDS, JSON schemas)
├── reports/            # Report templates and PBIT files
├── dashboards/         # Dashboard JSON exports
├── scripts/            # PowerShell & Python automation scripts
│   ├── deploy.ps1      # Deploy to Power BI Service
│   ├── export.ps1      # Export reports from Power BI Service
│   └── refresh.py      # Trigger dataset refresh via REST API
├── docs/               # Documentation
└── .github/workflows/  # CI/CD pipelines
```

## 🚀 Quick Start

### Prerequisites
- Power BI Desktop
- PowerShell 7+
- Python 3.8+
- Azure Service Principal (for deployment)

### Setup

1. Clone the repo:
```bash
git clone https://github.com/YOUR_USERNAME/powerbi-project.git
cd powerbi-project
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
```bash
cp .env.example .env
# Fill in your credentials in .env
```

4. Deploy to Power BI Service:
```powershell
./scripts/deploy.ps1
```

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `POWERBI_CLIENT_ID` | Azure App Registration Client ID |
| `POWERBI_CLIENT_SECRET` | Azure App Registration Secret |
| `POWERBI_TENANT_ID` | Azure Tenant ID |
| `POWERBI_WORKSPACE_ID` | Target Workspace (Group) ID |

## 📦 CI/CD Pipeline

GitHub Actions automatically:
- ✅ Validates PBIX/PBIT files on PR
- 🚀 Deploys to **Dev** workspace on `develop` branch push
- 🚀 Deploys to **Production** workspace on `main` branch push
- 🔄 Triggers dataset refresh after deployment

## 📖 Documentation
- [Setup Guide](docs/setup.md)
- [Deployment Guide](docs/deployment.md)
- [API Reference](docs/api-reference.md)
