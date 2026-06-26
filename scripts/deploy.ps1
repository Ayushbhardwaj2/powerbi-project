<#
.SYNOPSIS  Deploy Power BI reports to Power BI Service
.PARAMETER Environment  Target: 'dev' or 'prod'
.EXAMPLE   ./scripts/deploy.ps1 -Environment dev
#>
param([ValidateSet("dev","prod")][string]$Environment = "dev")

# Load .env
Get-Content ".env" | ForEach-Object {
    if ($_ -match "^\s*([^#][^=]*)=(.*)$") {
        [System.Environment]::SetEnvironmentVariable($matches[1].Trim(), $matches[2].Trim())
    }
}

$WorkspaceId = if ($Environment -eq "prod") { $env:POWERBI_WORKSPACE_ID_PROD } else { $env:POWERBI_WORKSPACE_ID_DEV }
Write-Host "Deploying to [$Environment] workspace: $WorkspaceId" -ForegroundColor Cyan

# Get access token
$tokenBody = @{
    grant_type    = "client_credentials"
    client_id     = $env:POWERBI_CLIENT_ID
    client_secret = $env:POWERBI_CLIENT_SECRET
    scope         = "https://analysis.windows.net/powerbi/api/.default"
}
$token   = (Invoke-RestMethod -Uri "https://login.microsoftonline.com/$($env:POWERBI_TENANT_ID)/oauth2/v2.0/token" -Method POST -Body $tokenBody).access_token
$headers = @{ Authorization = "Bearer $token" }
Write-Host "Authentication successful" -ForegroundColor Green

# Upload each .pbit file
$files = Get-ChildItem -Path "reports/" -Filter "*.pbit" -ErrorAction SilentlyContinue
if ($files.Count -eq 0) { Write-Host "No .pbit files found in reports/" -ForegroundColor Yellow; exit 0 }

foreach ($file in $files) {
    Write-Host "Uploading: $($file.Name)" -ForegroundColor Cyan
    $uploadUrl  = "https://api.powerbi.com/v1.0/myorg/groups/$WorkspaceId/imports?datasetDisplayName=$($file.BaseName)&nameConflict=CreateOrOverwrite"
    $fileBytes  = [System.IO.File]::ReadAllBytes($file.FullName)
    $boundary   = [System.Guid]::NewGuid().ToString()
    $bodyStart  = [System.Text.Encoding]::UTF8.GetBytes("--$boundary`r`nContent-Disposition: form-data; name=`"file`"; filename=`"$($file.Name)`"`r`nContent-Type: application/octet-stream`r`n`r`n")
    $bodyEnd    = [System.Text.Encoding]::UTF8.GetBytes("`r`n--$boundary--")
    $fullBody   = $bodyStart + $fileBytes + $bodyEnd
    $upHeaders  = $headers + @{ "Content-Type" = "multipart/form-data; boundary=$boundary" }
    try {
        $r = Invoke-RestMethod -Uri $uploadUrl -Method POST -Headers $upHeaders -Body $fullBody
        Write-Host "  Uploaded! Import ID: $($r.id)" -ForegroundColor Green
    } catch {
        Write-Host "  Failed: $_" -ForegroundColor Red
    }
}
Write-Host "Deployment complete!" -ForegroundColor Green
