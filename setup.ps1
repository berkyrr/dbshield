$srv = "localhost"
sqlcmd -S $srv -E -C -b -Q "IF DB_ID('ShopLab') IS NOT NULL BEGIN ALTER DATABASE ShopLab SET SINGLE_USER WITH ROLLBACK IMMEDIATE; DROP DATABASE ShopLab; END"
foreach ($f in Get-ChildItem db\*.sql | Sort-Object Name) {
    Write-Host "Calistiriliyor: $($f.Name)"
    sqlcmd -S $srv -E -C -b -i $f.FullName
}
python scripts\seed.py
