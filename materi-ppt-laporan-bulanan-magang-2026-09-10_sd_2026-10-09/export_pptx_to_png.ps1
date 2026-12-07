$pptxPath = 'D:\MyProgram\maganghub-report-scraper\materi-ppt-laporan-bulanan-magang-2026-09-10_sd_2026-10-09\Laporan_Bulanan_Magang_Syahril Akbar_Periode_2_2026-09-10_sd_2026-10-09.pptx'
$outDir = 'D:\MyProgram\maganghub-report-scraper\materi-ppt-laporan-bulanan-magang-2026-09-10_sd_2026-10-09\pptx_preview'
if (!(Test-Path $outDir)) { New-Item -ItemType Directory -Path $outDir | Out-Null }

$ppt = New-Object -ComObject PowerPoint.Application
$pres = $ppt.Presentations.Open($pptxPath, [Microsoft.Office.Core.MsoTriState]::msoTrue, [Microsoft.Office.Core.MsoTriState]::msoFalse, [Microsoft.Office.Core.MsoTriState]::msoFalse)

$slideCount = $pres.Slides.Count
Write-Output "Total slides to export: $slideCount"
for ($i = 1; $i -le $slideCount; $i++) {
    $outPng = Join-Path $outDir "slide_$i.png"
    $pres.Slides.Item($i).Export($outPng, 'PNG', 1920, 1080)
    Write-Output "Exported slide $i to $outPng"
}
$pres.Close()
$ppt.Quit()
[System.Runtime.Interopservices.Marshal]::ReleaseComObject($ppt) | Out-Null
