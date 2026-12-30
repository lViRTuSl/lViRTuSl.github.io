# GitHub Sync'i Windows'ta açar, penceresinin sayfasını çeker
New-Item -ItemType Directory -Force o | Out-Null
$o=(Resolve-Path o).Path; $env:GS_PORT='8765'
$p=Start-Process gs/GitHubSync.exe -PassThru; Start-Sleep 8
"calisiyor: $(-not $p.HasExited)" | Tee-Object "$o/durum.txt"
Get-Process | ? { $_.MainWindowTitle } | % { "$($_.ProcessName): $($_.MainWindowTitle)" } | Tee-Object -Append "$o/durum.txt"
Add-Type -AssemblyName System.Windows.Forms,System.Drawing
$b=[System.Windows.Forms.Screen]::PrimaryScreen.Bounds; $m=New-Object Drawing.Bitmap $b.Width,$b.Height
[Drawing.Graphics]::FromImage($m).CopyFromScreen(0,0,0,0,$m.Size); $m.Save("$o/masaustu.png")
$h=(Invoke-WebRequest http://127.0.0.1:8765/ -UseBasicParsing).Content
Invoke-WebRequest http://127.0.0.1:8765/ikon.png -OutFile "$o/ikon.png"
$olay=(curl.exe -sN --max-time 3 http://127.0.0.1:8765/olay | Select-String '^data: ' | Select-Object -First 1).Line.Substring(6)
$a=$olay|ConvertFrom-Json
"klasor dogru: $($a.ayar.klasor -eq (Join-Path $env:USERPROFILE 'Downloads\PROJELER'))  gitYok: $($a.gitYok) hazir: $($a.ayar.hazir)" | Tee-Object -Append "$o/durum.txt"
$k=([DateTimeOffset](Get-Date)).ToUnixTimeSeconds()
$ornek=(Get-Content gs/ornek.json -Raw -Encoding utf8).Replace('"son":0,"sonraki":0',"`"son`":$k,`"sonraki`":$($k+10800)")
$ilk=$olay.Replace($a.ayar.klasor.Replace('\','\\'),'C:\\Users\\ad\\Downloads\\PROJELER')
$edge="${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe"
function Cek($ad,$v,$ek){
 $s=$h.Replace("const o=new EventSource('/olay');","const o={};D=$v;ciz();$ek").Replace('src="/ikon.png"','src="ikon.png"')
 [IO.File]::WriteAllText("$o/$ad.html",$s)
 Start-Process $edge "--headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1.4 --window-size=940,660 --user-data-dir=$env:TEMP\e-$ad --virtual-time-budget=3000 --screenshot=$o\$ad.png file:///$($o.Replace('\','/'))/$ad.html" -Wait
}
Cek 'ilk' $ilk ''
Cek 'liste' $ornek ''
Cek 'ayar' $ornek "setTimeout(()=>`$('ayarAc').click(),100);"
Remove-Item "$o/*.html"
Stop-Process -Id $p.Id -Force
