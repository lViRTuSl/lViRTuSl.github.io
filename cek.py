import subprocess as S,re,time,os,xml.etree.ElementTree as X
os.makedirs('o',exist_ok=True)
def a(*c,t=60):
    try:return S.run(['adb',*c],capture_output=True,timeout=t).stdout
    except S.TimeoutExpired:return b''
sh=lambda c:a('shell',c).decode(errors='replace')
def ui():
    a('shell','uiautomator dump /sdcard/u.xml');r=a('exec-out','cat /sdcard/u.xml')
    try:return [(n.get('text') or n.get('content-desc') or '',[int(v) for v in re.findall(r'\d+',n.get('bounds'))]) for n in X.fromstring(r).iter('node')]
    except Exception:return []
def shot(n):
    open(f'o/{n}.png','wb').write(a('exec-out','screencap -p'));open(f'o/{n}.txt','w').write('\n'.join(t for t,_ in ui() if t));print('cekildi',n,flush=True)
def tap(*names,wait=2,last=False):
    u=ui()
    for n in names:
        m=[b for t,b in u if t==n] or [b for t,b in u if n.lower() in t.lower()]
        if m:
            b=m[-1 if last else 0];sh(f'input tap {(b[0]+b[2])//2} {(b[1]+b[3])//2}');time.sleep(wait);return True
    print('yok',names,flush=True);return False
def swipe():sh('input swipe 540 1800 540 700 400');time.sleep(1.5)
def izin():
    for _ in range(4):
        if not any(tap(x,wait=1.5) for x in ['While using the app','Uygulamayı kullanırken','Allow','İzin ver'] if any(x==t for t,_ in ui())):break
def ac(apk,p):
    print(p,a('install','-r','-g',f'apk/{apk}.apk',t=180)[-60:],flush=True);sh(f'appops set {p} SCHEDULE_EXACT_ALARM allow')
    sh(f'monkey -p {p} -c android.intent.category.LAUNCHER 1');time.sleep(9);izin()
a('root');time.sleep(3);a('wait-for-device')
sh('setprop persist.sys.locale tr-TR; setprop persist.sys.timezone Europe/Istanbul; stop; start');time.sleep(25)
for _ in range(40):
    if '1' in sh('getprop sys.boot_completed'):break
    time.sleep(3)
time.sleep(15)
sh('settings put global sysui_demo_allowed 1; settings put system screen_off_timeout 1800000; settings put global window_animation_scale 0; settings put global transition_animation_scale 0; input keyevent 82; wm dismiss-keyguard')
for c in ['enter','clock -e hhmm 2030','battery -e level 100 -e plugged false','network -e wifi show -e level 4 -e mobile hide','notifications -e visible false']:sh('am broadcast -a com.android.systemui.demo -e command '+c)
def guvenli(f):
    try:f()
    except Exception as e:print('HATA',f.__name__,e,flush=True)
def sus(p):print(sh(f'logcat -d -s AndroidRuntime:E')[-1500:],flush=True)
def kay(y1=1800,y2=700):sh(f'input swipe 540 {y1} 540 {y2} 500');time.sleep(1.5)
def macro():
    p='com.virtus.macroblue';ac('MaCRoBLue',p);shot('mb-0');sh('input keyevent 4');time.sleep(2)
    for i,x in enumerate([150,520,722,924],1):sh(f'input tap {x} 2190');time.sleep(3);shot(f'mb-{i}')
    sh('input tap 150 2190');time.sleep(2)
    tap('Cihaz ekle','Ekle',wait=3);izin();shot('mb-ekle');tap('Android TV',wait=4);shot('mb-tv');tap('Geri',wait=2);tap('Bilgisayar',wait=3);izin();shot('mb-pc');sus(p)
def akl():
    p='com.virtus.remens'
    for o in ['SCHEDULE_EXACT_ALARM','USE_FULL_SCREEN_INTENT','SYSTEM_ALERT_WINDOW']:sh(f'appops set {p} {o} allow')
    sh(f'dumpsys deviceidle whitelist +{p}');ac('AKLIMDA',p);shot('akl-0');tap('Erkek')
    for i in range(12):
        x=[t for t,_ in ui()]
        if 'Bugün' in x and 'Ayarlar' in x:break
        if not (tap('İleri') if 'İleri' in x else tap('Başla') if 'Başla' in x else tap('Tamam','Kapat','Anladım')):break
        izin()
    time.sleep(3);izin();shot('akl-bugun');tap('Ayarlar',last=True,wait=3);shot('akl-ayar')
    for t in ['Namaz','Sağlık','Bildirim']:
        tap(t,wait=3);shot('akl-ayar-'+t)
        if t=='Namaz':
            anahtar();izin();time.sleep(4);shot('akl-namaz-1');kay();shot('akl-namaz-2');kay();shot('akl-namaz-3');kay(700,1900);kay(700,1900);kay(700,1900)
    sus(p)
def anahtar(n=0):
    a('shell','uiautomator dump /sdcard/u.xml')
    try:b=[[int(v) for v in re.findall(r'\d+',x.get('bounds'))] for x in X.fromstring(a('exec-out','cat /sdcard/u.xml')).iter('node') if x.get('checkable')=='true'][n];sh(f'input tap {(b[0]+b[2])//2} {(b[1]+b[3])//2}');time.sleep(3)
    except Exception as e:print('anahtar',e)
def vidi():
    p='com.virtus.vidiguard.deneme';print(a('install','-r','-g','apk/VidiGuard.apk',t=240)[-200:],sh('getprop ro.product.cpu.abilist'),flush=True)
    sh(f'dumpsys deviceidle whitelist +{p}');sh(f'monkey -p {p} -c android.intent.category.LAUNCHER 1');time.sleep(12);shot('vg-0');sus(p)
    for t in ['Başla','Atla','Kapat','Tamam','Anladım','Devam']:
        if any(t==x for x,_ in ui()):tap(t,wait=3);break
    shot('vg-1');tap('Ayarlar',wait=3);shot('vg-ayar');kay();shot('vg-ayar2');sh('input keyevent 4');time.sleep(2)
    tap('Kamera olsun',wait=4);izin();shot('vg-once');kay();tap('Çekime başla',wait=14);izin();time.sleep(4);shot('vg-cek');kay();shot('vg-cek2');tap('Telefon ekle',wait=4);shot('vg-esle');sus(p)
    sh(f'am force-stop {p}');sh(f'pm clear {p}')
    for g in ['CAMERA','RECORD_AUDIO','POST_NOTIFICATIONS']:sh(f'pm grant {p} android.permission.{g}')
    sh(f'monkey -p {p} -c android.intent.category.LAUNCHER 1');time.sleep(9)
    for t in ['Başla','Atla','Kapat','Tamam','Anladım','Devam']:
        if any(t==x for x,_ in ui()):tap(t,wait=3);break
    tap('İzleme ve yönetim',wait=4);shot('vg-izle');sus(p)
for f in (macro,akl,vidi):guvenli(f)
