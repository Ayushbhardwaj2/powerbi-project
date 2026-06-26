# Power BI REST API Reference

Base URL: `https://api.powerbi.com/v1.0/myorg`

## Datasets

| Method | Endpoint | Description |
|---|---|---|
| GET  | `/groups/{groupId}/datasets` | List datasets |
| POST | `/groups/{groupId}/datasets/{datasetId}/refreshes` | Trigger refresh |
| GET  | `/groups/{groupId}/datasets/{datasetId}/refreshes` | Refresh history |

## Reports

| Method | Endpoint | Description |
|---|---|---|
| GET  | `/groups/{groupId}/reports` | List reports |
| GET  | `/groups/{groupId}/reports/{reportId}/Export` | Export as PBIX |
| POST | `/groups/{groupId}/imports` | Upload PBIX or PBIT |

## Workspaces

| Method | Endpoint | Description |
|---|---|---|
| GET | `/groups` | List workspaces |
| GET | `/groups/{groupId}` | Get workspace details |

## Authentication

All requests need:
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

Token endpoint:
```
POST https://login.microsoftonline.com/{tenantId}/oauth2/v2.0/token
```
