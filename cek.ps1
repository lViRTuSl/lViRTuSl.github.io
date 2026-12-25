mkdir o -Force | Out-Null
Add-Type -AssemblyName System.Drawing
Add-Type @"
using System;using System.Text;using System.Collections.Generic;using System.Runtime.InteropServices;
public class W{public struct R{public int L,T,Rt,B;}
delegate bool P(IntPtr h,IntPtr l);
[DllImport("user32.dll")]static extern bool EnumWindows(P p,IntPtr l);
[DllImport("user32.dll")]static extern bool IsWindowVisible(IntPtr h);
[DllImport("user32.dll",CharSet=CharSet.Unicode)]static extern int GetWindowText(IntPtr h,StringBuilder s,int n);
[DllImport("dwmapi.dll")]public static extern int DwmGetWindowAttribute(IntPtr h,int a,out R r,int s);
[DllImport("user32.dll")]public static extern bool SetForegroundWindow(IntPtr h);
[DllImport("user32.dll")]public static extern bool PrintWindow(IntPtr h,IntPtr d,int f);
public static List<KeyValuePair<IntPtr,string>> All(){var o=new List<KeyValuePair<IntPtr,string>>();EnumWindows((h,l)=>{if(IsWindowVisible(h)){var s=new StringBuilder(300);GetWindowText(h,s,300);if(s.Length>0)o.Add(new KeyValuePair<IntPtr,string>(h,s.ToString()));}return true;},IntPtr.Zero);return o;}}
"@
function Cek($desen,$ad){
  $w=[W]::All()|Where-Object{$_.Value -match $desen}|Select-Object -First 1
  if(!$w){"yok $desen";([W]::All()|ForEach-Object Value) -join ' | ';return}
  [W]::SetForegroundWindow($w.Key)|Out-Null;Start-Sleep 1
  $r=New-Object W+R;[W]::DwmGetWindowAttribute($w.Key,9,[ref]$r,16)|Out-Null
  $b=New-Object Drawing.Bitmap ($r.Rt-$r.L),($r.B-$r.T);$g=[Drawing.Graphics]::FromImage($b)
  $g.CopyFromScreen($r.L,$r.T,0,0,$b.Size);$b.Save("$pwd/o/$ad.png");"cekildi $ad $($w.Value)"
}
'{"kayit_modu":"ekran","segment_dakika":5,"genislik":null,"yukseklik":null,"crf":18,"mikrofon_ac":true,"mikrofon_cihaz_var":true,"sistem_sesi_ac":true,"sistem_cihaz_var":true,"cikti_klasoru":"C:\\Temp","kisayol_baslat":"ctrl+r","kisayol_durdur":"ctrl+t"}'|Set-Content giris.json
Get-Process ServerManager,WindowsTerminal -ErrorAction SilentlyContinue|Stop-Process -Force
Start-Process w/DeskCamREC.exe -ArgumentList '--ayarlar-penceresi',"$pwd/giris.json","$pwd/cikis.json";Start-Sleep 25;Cek 'DeskCamREC' 'deskcamrec-ayarlar';Get-Process DeskCamREC -EA 0|Stop-Process -Force
Start-Process w/DeskCamREC.exe -ArgumentList '--kilavuz';Start-Sleep 15;Cek 'DeskCamREC' 'deskcamrec-kilavuz';Get-Process DeskCamREC -EA 0|Stop-Process -Force
Start-Process w/ViDDoWN.exe;Start-Sleep 25;Cek 'ViDDoWN|FFmpeg' 'viddown-win';([W]::All()|ForEach-Object Value) -join ' | ';Get-Process ViDDoWN -EA 0|Stop-Process -Force
$y=Get-ChildItem w/yk -Recurse -Filter YeniKap*.exe|Select-Object -First 1;$y.FullName
Start-Process $y.FullName;Start-Sleep 20;Cek 'YeniKap' 'yenikapi-win';([W]::All()|ForEach-Object Value) -join ' | ';Get-Process YeniKap* -EA 0|Stop-Process -Force
