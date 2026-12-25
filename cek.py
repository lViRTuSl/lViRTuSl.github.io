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
def macro():
    ac('MaCRoBLue','com.virtus.macroblue');sh('input keyevent 4');time.sleep(2)
    for i,x in enumerate([150,520,722,924],1):sh(f'input tap {x} 2190');time.sleep(3);shot(f'macroblue-{i}')
def yeni():
    ac('YeniKapi','com.virtus.yenikapi');shot('yenikapi-0')
    for t in ['Tamam','Anladım','Başla','Kapat']:
        if any(t==x for x,_ in ui()):tap(t)
    shot('yenikapi-1');sh('input tap 540 650');time.sleep(3)
    for t in ['Tamam','OK']:
        if any(t==x for x,_ in ui()):tap(t)
    time.sleep(6);shot('yenikapi-2')
    for i,t in enumerate(['Duvar','Kullanım','Ayarlar'],3):tap(t,last=True,wait=3);shot(f'yenikapi-{i}')
def soz():
    ac('SozMuzikKlipAI','com.virtus.sozklip');shot('sozmuzik-0');swipe();shot('sozmuzik-1');swipe();shot('sozmuzik-2');sh('input swipe 540 700 540 1900 200');sh('input swipe 540 700 540 1900 200');tap('Ayarlar',wait=3);shot('sozmuzik-3')
def vid():
    ac('viddown','com.viddown.app');time.sleep(12);tap('Tamam',wait=3);shot('viddown-0')
    if tap('YouTube, X'):
        sh('input text https://archive.org/details/BigBuckBunny_124');time.sleep(1);sh('input keyevent 4');time.sleep(1)
        tap('Ekle','Listeye Ekle','İndir',wait=15);shot('viddown-3');tap('Tümünü','İndirmeye Başla','Başlat',wait=9);shot('viddown-4')
def akl():
    ac('AKLIMDA','com.virtus.remens');shot('aklimda-0');tap('Kadın');
    for i in range(12):
        x=[t for t,_ in ui()]
        if 'Bugün' in x and 'Takvim' in x:break
        if 'Başlangıç' in ' '.join(x) and i>1 and any('Son reglin' in t for t in x):
            shot('aklimda-son');tap('Başlangıç',wait=2);tap('Tamam','OK','Seç')
        if not (tap('İleri') if 'İleri' in x else tap('Başla') if 'Başla' in x else tap('Tamam','Kapat','Anladım')):break
        izin()
    time.sleep(3);izin();shot('aklimda-1')
    for i,t in enumerate(['Takvim','İlaçlar','Namaz','Analiz','Ben','Bugün'],2):tap(t,last=True,wait=3);shot(f'aklimda-{i}')
def yaz(m):sh(f'input text {m}');time.sleep(1.5)
def anahtar(n=0):
    a('shell','uiautomator dump /sdcard/u.xml')
    try:b=[[int(v) for v in re.findall(r'\d+',x.get('bounds'))] for x in X.fromstring(a('exec-out','cat /sdcard/u.xml')).iter('node') if x.get('checkable')=='true'][n];sh(f'input tap {(b[0]+b[2])//2} {(b[1]+b[3])//2}');time.sleep(3)
    except Exception as e:print('anahtar',e)
def ilac(ad,kez):
    tap('İlaçlar',last=True,wait=3)
    if not tap('İlaç ekle',wait=3):return
    tap('Kapat','Şimdi değil') if any('izin' in t.lower() for t,_ in ui()) else None
    if not tap('ör. Parol'):
        swipe();tap('ör. Parol')
    yaz(ad);sh('input keyevent 111');time.sleep(1);shot('akl-ara-'+ad)
    tap('adıyla ekle',wait=3);shot('akl-ekle-'+ad)
    tap(str(kez));swipe();shot('akl-ekle2-'+ad)
    tap('Kaydet','Ekle','Evet, ekle',last=True,wait=3);shot('akl-ekle3-'+ad)
def akl2():
    p='com.virtus.remens'
    a('install','-r','-g','apk/AKLIMDA.apk',t=180)
    for o in ['SCHEDULE_EXACT_ALARM','USE_FULL_SCREEN_INTENT','SYSTEM_ALERT_WINDOW']:sh(f'appops set {p} {o} allow')
    sh(f'dumpsys deviceidle whitelist +{p}');a('emu','geo','fix','28.9784','41.0082')
    sh('settings put secure location_mode 3')
    sh(f'monkey -p {p} -c android.intent.category.LAUNCHER 1');time.sleep(9);izin();tap('Kadın')
    for i in range(12):
        x=[t for t,_ in ui()]
        if 'Bugün' in x and 'Takvim' in x:break
        if not (tap('İleri') if 'İleri' in x else tap('Başla') if 'Başla' in x else tap('Tamam','Kapat','Anladım')):break
        izin()
    time.sleep(3);izin()
    tap('Namaz',last=True,wait=3);anahtar();izin();time.sleep(6);tap('Konum',wait=2)
    if tap('şehir / ilçe'):
        yaz('Istanbul');sh('input keyevent 111');time.sleep(1);tap('Ayarla',wait=8)
    shot('akl-namaz0');tap('Bugün',last=True);tap('Namaz',last=True,wait=4);shot('akl-namaz');swipe();shot('akl-namaz2')
    tap('Ben',last=True,wait=3);tap('Menopoz',wait=3);tap('Bugün',last=True,wait=3);shot('akl-menopoz');swipe();shot('akl-menopoz2')
    tap('Ben',last=True,wait=3);tap('Gebelik',wait=3);shot('akl-ben')
    if tap('Son adet tarihi'):
        for _ in range(3):tap('önceki ay','previous month',wait=1.5)
        tap('15',wait=1);shot('akl-tarih');tap('Tamam','OK','Seç')
    tap('Bugün',last=True,wait=3);shot('akl-gebelik');swipe();shot('akl-gebelik2');swipe();shot('akl-gebelik3')
    guvenli(lambda:ilac('Parol',2));guvenli(lambda:ilac('Magnezyum',1))
    for _ in range(3):
        if any(t=='İlaçlar' for t,_ in ui()):break
        sh('input keyevent 4');time.sleep(2)
    tap('İlaçlar',last=True,wait=3);shot('akl-ilaclar')
    tap('Ben',last=True,wait=3);tap('Sağlık kayıtları',wait=3);shot('akl-saglik');swipe();shot('akl-saglik2')
    sh(f'pm clear {p}');sh(f'pm grant {p} android.permission.POST_NOTIFICATIONS')
    sh(f'monkey -p {p} -c android.intent.category.LAUNCHER 1');time.sleep(9);izin();tap('Erkek')
    for i in range(12):
        x=[t for t,_ in ui()]
        if 'Bugün' in x and 'Takvim' in x:break
        if not (tap('İleri') if 'İleri' in x else tap('Başla') if 'Başla' in x else tap('Tamam','Kapat','Anladım')):break
        izin()
    time.sleep(3);izin();shot('akl-erkek');swipe();shot('akl-erkek2');swipe();shot('akl-erkek3')
for f in (akl2,):guvenli(f)
