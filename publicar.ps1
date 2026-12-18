# listar_publicar.ps1
$output = "publicar.txt"
Get-ChildItem -Path ..\PUBLICAR\publicar -Filter *.py -Recurse | ForEach-Object {
    "`n===== $($_.FullName) ====="
    Get-Content $_.FullName
} | Out-File -FilePath $output -Encoding utf8
Write-Host "Código guardado en $output"