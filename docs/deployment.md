# Deployment Guide

## Branching Strategy

| Branch | Deploys To | Trigger |
|---|---|---|
| `develop` | Dev workspace | Push to develop |
| `main` | Production workspace | Push to main |
| `feature/*` | — | PR validation only |

## Manual Deploy (PowerShell)

```powershell
# Deploy to dev
./scripts/deploy.ps1 -Environment dev

# Deploy to prod
./scripts/deploy.ps1 -Environment prod
```

## Workflow

1. Create feature branch from `develop`
2. Make changes (schemas, DAX, report configs)
3. Open PR → triggers validation
4. Merge to `develop` → auto-deploys to Dev workspace
5. Merge `develop` → `main` → auto-deploys to Production + triggers dataset refresh

## Adding New Reports

1. Place your `.pbit` file in `reports/`
2. Update `reports/report_pages.json`
3. Commit and push — deploy script picks up all `.pbit` files automatically
