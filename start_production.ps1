Param(
    [int]$Port = 5000
)

if (-not $env:PORT) {
    $env:PORT = $Port
}

Write-Host "Starting production server on port $env:PORT using waitress..."
waitress-serve --host=0.0.0.0 --port=$env:PORT app:app
