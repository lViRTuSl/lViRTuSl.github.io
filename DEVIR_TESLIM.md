# lvirtusl.github.io (ürün tanıtım sitesi): devir teslim belgesi

Son güncelleme: 2027-01-01 · Yapay zekâ talimatları: `AGENTS.md` · Her iş, §9 **İş günlüğü** bölümüne aynı iş içinde yazılır.

> `main`'deki her dosya, bu belge dahil, sitede herkese açıktır ve her gönderim siteyi yeniden yayınlar. Yayın betiği deponun içini silip üretilen dosyalarla doldurur; bu üç belgenin kopyası bu yüzden yayın kaynağında (`v2/`) da durur. **Belgeyi değiştirince iki kopyayı da güncelle**, yoksa sonraki yayın eskisini geri getirir.

## 1. Amaç ve kapsam

ViRTuS uygulamalarını tanıtan ve indirten Türkçe, ücretsiz, durağan site: <https://lvirtusl.github.io/>. Ana sayfa bir ürün vitrinidir; her ürünün bir tanıtım, bir kılavuz sayfası vardır.

Sitedeki on ürün: TV Oyunları, GüneBakan, AKLIMDA, VidiGuard, MaCRoBLue, YeniKapı, SözMüZiK KliP AI, ViDDoWN, DeskCamREC, GitHub Sync. **Sahibinin sitede istemediği projeler vardır; listede olmayan bir projeyi ekleme, önce sor.**

## 2. Şu anki durum

- Yayında: `main` / kök dizin (GitHub Pages). Son içerik güncellemesi 2027-01-01.
- O güncellemede bakılan sürümler: TV Oyunları 2.1.0, MaCRoBLue 1.4.0, ViDDoWN 1.5.1, SözMüZiK 0.11.0, YeniKapı 0.6.0, DeskCamREC 1.0.0, GüneBakan 0.9.3, AKLIMDA 4.5.0, VidiGuard 0.7.2, GitHub Sync 2.0.1.
- **Kendiliğinden yenilenen:** yalnız indirme düğmeleri ve yanlarındaki sürüm numarası (`surum.js`). GitHub Sync bunun dışındadır, bkz. §4. Tanıtım, görüntü, kılavuz ve yeni ürün sayfası kendiliğinden eklenmez; §5'teki güncelleme gerekir.

## 3. Depo haritası

| Yol | İçerik |
| --- | --- |
| `index.html` | Ana sayfa: cihaz süzgeci, ürün kartları, kurulum adımları, sık sorulanlar |
| `<ürün>.html`, `<ürün>-kilavuz.html` | Tanıtım ve kılavuz sayfaları (üretilmiş HTML) |
| `stil.css`, `vitrin.js` | Görünüm; görüntü büyütme ve süzgeç |
| `surum.js` | İndirme düğmelerini sayfa açılınca son sürüme çevirir (GitHub Releases, GüneBakan'da `latest.json`, AKLIMDA'da `update.json`, VidiGuard'da `surum.json`); ulaşamazsa HTML'deki hazır bağlantı kalır |
| `img/`, `icon/`, `kart/` | Ekran görüntüleri (webp), simgeler, paylaşım kartları |
| `indir/GitHubSync.exe` | GitHub Sync'in indirilen dosyası; öteki ürünlerin dosyaları burada değildir |
| `.nojekyll` | Jekyll'i kapatır, silme |

Dallar: `main` (yayın ve belgeler), `belgeler` (belgelerin ilk konduğu dal, artık kullanılmıyor), `ekran` (ekran görüntüsü çeken GitHub iş akışı), `ekran-cikti*` (o akışın çıktıları).

## 4. Sayfalar nasıl üretilir

HTML elle yazılmaz; sayfalar Python betikleriyle üretilir: `icerik.py` (metinler, kılavuzlar), `uret2.py` (sayfa üretici), `resim.py` (görüntü listesi), `kart.py` (paylaşım kartları), `yayin.sh` (üret, bağlantıları denetle, gönder).

**Bu betikler depoda yoktur**; sahibinin proje çalışma alanında durur. Devralan kişi önce onları sahibinden istemelidir. **GitHub Sync'in yeni sürümü** kendiliğinden görünmez, çünkü kaynak deposu gizlidir. Yeni EXE `v2/indir/GitHubSync.exe` üstüne konur, `uret2.py` içindeki sürüm ve boyut yazısı değiştirilir, site yayınlanır. Önce EXE'nin içinde kişi adı, kullanıcı yolu ve hesap aranır.

Betikler olmadan HTML doğrudan düzenlenebilir, ama sonraki üretim bu düzeltmeleri siler; bu durumda hangi yolun esas olduğunu sahibine sor.

`yayin.sh` deponun içini silip üretilen dosyalarla doldurur. Önce `main`'de başka birinin elle yaptığı commit var mı bak ve onu kaynağa işle.

## 5. Güncelleme ve yayın

1. Yalnız sahibi **"siteyi güncelle"** deyince yapılır; zamanlanmış güncelleme ya da uyarı yoktur.
2. On uygulamanın son güncellemeden beri çıkan sürümlerine, sürüm notlarına ve kılavuzlarına bakılır (§2'deki liste başlangıçtır).
3. Tanıtım, görüntü, kılavuz ve hazır sürüm bilgileri birlikte güncellenir; ayrı taslak hazırlanmadan `main`'e gönderilir. Az deneme yeter: kırık bağlantı denetimi, masaüstü ve telefon genişliğinde bakış.
4. Bu belgede §2 tarih ve sürümleri, §9 günlüğü yenilenir.

`main`'e gönderim Pages yayınını kendiliğinden başlatır; commit mesajındaki `[skip ci]`'nin bunu durdurduğu doğrulanmadı.

## 6. Sahibinin kararları

- ViDDoWN, SözMüZiK, TV Oyunları ve GitHub Sync sayfalarında depo bağlantısı yoktur, yalnız indirme vardır. GitHub Sync'in kaynağı gizli kalır, EXE'si herkese açıktır (2026-12-30).
- Çok Bilmiş'in soru kaynağı notu sitede küçük yazıyla durur; kaldırma.
- İndirme bağlantıları her zaman son sürümü göstersin.
- Site ilgi çekici, kolay ve bilgilendirici olsun; metinler uygulama kılavuzlarından beslensin, yavan kalmasın.
- VidiGuard sitede erken sürüm notuyla durur; kaynak deposuna bağlantı konmaz, yalnız APK iner (2027-01-01).
- Özel alan adı şimdilik yok.
- Üzerinde kişi adı görünen ekran görüntüleri siteye konmaz. Uygulama görüntüsündeki değerler örnek/simülatör verisi olmalı.

## 7. Bilinen eksikler

- TVuno, MultiPoly ve Çok Bilmiş'in telefonda tek başına oynanırkenki görüntüleri yok (TVuno ve MultiPoly'nin telefon görüntüleri çok oyunculu denemeden).
- GüneBakan'ın Akıllı ev ekranının görüntüsü yok; panel görüntüsü 0.9.3'ten önce çekildi (şarj anı, görünüşü 0.9.3'te aynı).
- AKLIMDA'nın döngü, ilaç ve menopoz görüntüleri 4.5.0'dan önce çekildi; alt menüde hâlâ "Ben" yazar (artık "Ayarlar").
- VidiGuard'ın izleyen telefondaki canlı izleme, kayıt ve yönetim ekranlarının görüntüsü yok: eşleşmiş iki telefon ister. Listedeki kameralar örnek verilerle çizildi, çekim ekranı sanal telefonun sanal odasıdır.
- VidiGuard'ın gerçek telefonda doğrulanmamış özellikleri sitede böyle anlatılır; doğrulandıkça metin (`icerik.py`, `uret2.py` içindeki `onot`) yenilenmeli.
- SözMüZiK sahne görüntüleri sanal cihaz denemesinden; içindeki resimler örnektir, yapay zekâ çıktısı değildir.
- İndirme ve kurulum adımları gerçek cihazda sayfadan izlenerek denenmedi.
- GitHub API sınırına takılan ziyaretçi son sürüm yerine hazır bağlantıyı görür.

## 8. Açık işler

1. Üretim betiklerinin depoya alınıp alınmayacağı (sahibinin kararı).

## 9. İş günlüğü

- **2027-01-01** · Sahibi "Siteyi güncelle yeni versiyonları ve yeni uygulamaları da ekle" dedi, listedeki VidiGuard için "Hepsini ekle" diye onayladı. **Yeni ürün:** VidiGuard 0.7.2 (tanıtım, kılavuz, kart, `surum.json` ile son sürümü gösteren indirme; her yerde erken sürüm notu). **TV Oyunları 2.1.0:** Batak, Pis Yedili, masadan kalkma ve robot; oyun tablosu, yeni seçim ekranı. **SözMüZiK 0.11.0:** sahneyi tam ekranda inceleme, galeriden değiştirme, onay ve klasör. **GüneBakan 0.9.3:** tek tüketim rakamı, kesintide kalan süre. **MaCRoBLue 1.4.0:** Android TV için Wi-Fi ve 6 haneli kod, Bluetooth'ta eşleşmeyi karşı cihazın başlatması; eski eşleşme anlatımı silindi, öteki akıllı TV'ler için kesin uyum iddiası yumuşatıldı. **AKLIMDA 4.5.0:** ezan saatinde sabah alarmı, sekmeli ayarlar; kılavuzdaki eski "Ben" yolları düzeltildi. ViDDoWN, YeniKapı, DeskCamREC ve GitHub Sync'te yeni sürüm yoktu. Görüntüler `ekran` dalındaki iş akışıyla sanal telefonda ve tarayıcıda çekildi (çıktı `ekran-cikti-d`, `ekran-cikti-e`). Ana sayfa kartları geniş ekranda üçlü dizilir. Bütün indirme bağlantıları tarayıcıda ya da sunucudan sınandı, hepsi dosyayı verdi. Denenmedi: inen dosyayı gerçek cihaza kurma, kılavuz adımlarını gerçek cihazda izleme. Commit `235d3d4` ve `8c6ae8f`.
- **2026-12-30** · Sahibinin isteğiyle GitHub Sync eklendi: tanıtım, kılavuz, ana sayfa kartı, paylaşım kartı, `indir/GitHubSync.exe` (2.0.1). Görüntüler `ekran` dalındaki iş akışıyla sanal Windows'ta çekildi, listedeki projeler örnektir. Kılavuza imzasız program uyarısı ve "GitHub esastır" davranışı yazıldı. Denenmedi: siteden indirip gerçek bilgisayarda kurma.
- **2026-12-30** · Sahibi sitedeki eksiklerin son sürümlere göre tamamlanmasını istedi. TV Oyunları 2.0.0: tek kod, davet, onay, avatar; "Online oyna" yerine "Oyuna katıl", tek başına ve uzaktan oyun kılavuzu, yeni görüntüler. SözMüZiK 0.9.0-0.10.0: dört adımlı akış, şarkıyı dinleme, görsel denetimi, kendini güncelleme; "anahtar gerekmez" bilgisi yanlıştı (anahtarsız görsel servisi artık istek kabul etmiyor), ücretsiz anahtar anlatımıyla değiştirildi. GüneBakan 0.8.36-0.9.2: Akıllı ev, Google Home, dolum süresi. AKLIMDA 4.4.0: doz bildirimi. Hazır sürüm ve boyutlar yenilendi. Görüntü adresleri de stil dosyası gibi içerik özetiyle (`?v=`) bağlandı; tarayıcı eski görüntüyü tutuyordu. Öteki dört üründe yeni sürüm yoktu, dokunulmadı. AKLIMDA'nın yeni yayın yolu `release/update.json` ve `release/AKLIMDA.apk` adreslerini değiştirmedi. Denenmedi: indirip kurma, kılavuz adımlarını gerçek cihazda izleme.
- **2026-12-30** · Devir belgesi ve yapay zekâ talimatları eklendi; önce `belgeler` dalına, sonra sahibinin isteğiyle `main`'e. Sayfalar değişmedi.
- **2026-12-27** · Ana sayfa ve ürün sayfaları yenilendi: cihaz süzgeci, kurulum adımları, SSS, scrubTV, online oyun.
- **2026-12-26** · Okey, TabuTV, tek başına oyun; MaCRoBLue yenilikleri; sürümler.
- **2026-12-25** · Site kuruldu, ürün vitrinine çevrildi, kılavuzlar ve görüntüler eklendi.

## 10. Commit geçmişi (2026-12-30'a kadar `main`'in tamamı)

- 2026-12-27 `81c0aee` Telefon çerçevelerini düzelt
- 2026-12-27 `076100c` Kart düzeni ve online notu
- 2026-12-27 `6cc734d` Ana sayfayı ve ürün sayfalarını yenile; scrubTV ve online oyun
- 2026-12-27 `9698880` TV Oyunları: Online oyna bağlantısı
- 2026-12-26 `85d2970` Ters bölümlerde görüntüleri büyüt
- 2026-12-26 `0a1fe82` TV Oyunları: Okey, TabuTV ve tek başına oyun; MaCRoBLue eşleşme yenilikleri; sürümler
- 2026-12-25 `e7564cd` Namaz ve erkek kurulumu görüntüleri
- 2026-12-25 `544d174` AKLIMDA bölümlerine görüntü ekle
- 2026-12-25 `edc7ec6` Modül düzenini düzelt
- 2026-12-25 `949c4e6` Stil dosyasını sürümle bağla
- 2026-12-25 `0507ec6` Ürün tanıtımlarını genişlet, kullanma kılavuzlarını ekle
- 2026-12-25 `32f4448` Siteyi ürün vitrinine çevir
- 2026-12-25 `61f0e96` DeskCamREC: kaynak kod yerine hazır EXE
- 2026-12-25 `9b09e08` DeskCamREC bağlantısı da son sürümü izlesin
- 2026-12-25 `8bbfcf8` Ana sayfa ve sekiz proje sayfası
- 2026-12-25 `f8a926a` Bekleme sayfası
