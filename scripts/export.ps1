<#
.SYNOPSIS  Export Power BI reports from service to local files
.EXAMPLE   ./scripts/export.ps1 -WorkspaceId "your-workspace-id"
#>
param([string]$WorkspaceId)

Get-Content ".env" | ForEach-Object {
    if ($_ -match "^\s*([^#][^=]*)=(.*)$") {
        [System.Environment]::SetEnvironmentVariable($matches[1].Trim(), $matches[2].Trim())
    }
}
if (-not $WorkspaceId) { $WorkspaceId = $env:POWERBI_WORKSPACE_ID_PROD }

$tokenBody = @{
    grant_type    = "client_credentials"
    client_id     = $env:POWERBI_CLIENT_ID
    client_secret = $env:POWERBI_CLIENT_SECRET
    scope         = "https://analysis.windows.net/powerbi/api/.default"
}
$token   = (Invoke-RestMethod -Uri "https://login.microsoftonline.com/$($env:POWERBI_TENANT_ID)/oauth2/v2.0/token" -Method POST -Body $tokenBody).access_token
$headers = @{ Authorization = "Bearer $token" }

$reports = (Invoke-RestMethod -Uri "https://api.powerbi.com/v1.0/myorg/groups/$WorkspaceId/reports" -Headers $headers).value
Write-Host "Found $($reports.Count) report(s)" -ForegroundColor Cyan

foreach ($report in $reports) {
    $outPath = "reports/$($report.name).pbix"
    Write-Host "Exporting: $($report.name) -> $outPath"
    Invoke-RestMethod -Uri "https://api.powerbi.com/v1.0/myorg/groups/$WorkspaceId/reports/$($report.id)/Export" -Headers $headers -OutFile $outPath
    Write-Host "  Saved" -ForegroundColor Green
}
