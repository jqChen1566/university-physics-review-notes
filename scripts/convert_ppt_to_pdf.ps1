param(
    [string]$SourceRoot = "D:\Users\yudong\Downloads\大物课件-整理",
    [string]$OutRoot = "D:\project2\01-008_physics-review-full\work\courseware_pdf"
)
$ErrorActionPreference = "Stop"
New-Item -ItemType Directory -Force -Path $OutRoot | Out-Null
$manifest = @()
$pp = New-Object -ComObject PowerPoint.Application
$groups = Get-ChildItem -Directory -Path $SourceRoot | Sort-Object Name
foreach ($g in $groups) {
    $outDir = Join-Path $OutRoot $g.Name
    New-Item -ItemType Directory -Force -Path $outDir | Out-Null
    $files = Get-ChildItem -File -Path $g.FullName -Recurse | Where-Object {
        ($_.Extension -in '.ppt', '.pptx', '.pps') -and ($_.Name -notlike '~$*')
    } | Sort-Object FullName
    foreach ($f in $files) {
        $rel = [System.IO.Path]::GetRelativePath($g.FullName, $f.FullName)
        $stem = [System.IO.Path]::GetFileNameWithoutExtension($f.FullName)
        $sub = [System.IO.Path]::GetDirectoryName($rel)
        $targetDir = Join-Path $outDir $sub
        New-Item -ItemType Directory -Force -Path $targetDir | Out-Null
        $pdf = Join-Path $targetDir ($stem + '.pdf')
        if (Test-Path $pdf) {
            $pages = "exists"
        } else {
            try {
                $pres = $pp.Presentations.Open($f.FullName, $true, $false, $false)
                $count = $pres.Slides.Count
                $pres.SaveAs($pdf, 32)
                $pres.Close()
                $pages = $count
            } catch {
                $pages = "ERROR: " + $_.Exception.Message
            }
        }
        $manifest += [pscustomobject]@{
            group = $g.Name
            rel = $rel
            slides = $pages
            pdf = $pdf
        }
        Write-Output ("{0}/{1} -> {2}" -f $g.Name, $rel, $pages)
    }
}
$pp.Quit()
$manifest | Export-Csv -NoTypeInformation -Encoding UTF8 (Join-Path $OutRoot "manifest.csv")
