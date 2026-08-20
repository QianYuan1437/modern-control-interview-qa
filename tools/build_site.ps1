$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
Set-Location $Root

python tools/build_bank.py

Get-ChildItem docs/volumes/*.md | ForEach-Object {
  python tools/render_html.py $_.FullName --template academic --out ($_.FullName -replace '\.md$', '.html') --eyebrow "Modern Control Theory - Volume" --home-href ../index.html --home-label "Home"
}
Get-ChildItem docs/stages/*.md | ForEach-Object {
  python tools/render_html.py $_.FullName --template academic --out ($_.FullName -replace '\.md$', '.html') --eyebrow "Modern Control Theory - Ordered Study" --home-href ../index.html --home-label "Home"
}
python tools/render_html.py docs/learning/00_prerequisites.md --template academic --out docs/learning/00_prerequisites.html --eyebrow "Modern Control Theory - Prerequisites" --home-href ../index.html --home-label "Home"
python tools/render_html.py docs/roadmap.md --template academic --out docs/roadmap.html --eyebrow "Modern Control Theory - Roadmap" --home-href index.html --home-label "Home"
python tools/render_html.py docs/sources.md --template academic --out docs/sources.html --eyebrow "Modern Control Theory - Sources" --home-href index.html --home-label "Home"

Write-Host "Built docs site successfully."
