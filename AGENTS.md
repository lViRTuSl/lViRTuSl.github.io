# Ürün tanıtım sitesi (lvirtusl.github.io): yapay zekâ talimatları

Bu depoda çalışan her yapay zekâ (Claude ya da başkası) ve geliştirici için. İşe başlamadan önce **[DEVIR_TESLIM.md](DEVIR_TESLIM.md)** dosyasını oku: amaç, mimari, kararlar, yayın yolu, açık işler ve geçmiş orada.

## Bu depoya özel kurallar

- **`main` canlı sitedir:** oradaki her dosya herkese açılır, her gönderim yayındır. Yalnız sahibi "siteyi güncelle" deyince gönder.
- `DEVIR_TESLIM.md`, `AGENTS.md` ve `CLAUDE.md` de sitede herkese açıktır. Değiştirince yayın kaynağındaki (`v2/`) kopyalarını da güncelle; yayın betiği depoyu oradan doldurur.
- Ürün listesi sahibinindir: listede olmayan projeyi ekleme, adını yazma, önce sor.
- ViDDoWN, SözMüZiK, TV Oyunları ve GitHub Sync sayfalarına depo bağlantısı koyma.
- Kişi adı, e-posta ya da kişisel veri görünen metin ve görüntü koyma; göndermeden önce HTML'de ara.
- HTML üretilmiş dosyadır: değişikliği üretim kaynağında yap, kaynak yoksa sahibine sor.
- Site ücretsiz ve durağan kalır: sunucu, izleme ya da reklam betiği ekleme.

## Genel çalışma kuralları (proje sahibinin kalıcı istekleri)

- Türkçe konuş ve yaz: yanıtlar, arayüz metinleri, belgeler, commit mesajları. Yanıtlar kısa ve öz olsun.
- İstenmeyen hiçbir şeyi yapma. Kapsam dışı değişiklik ya da "önlem olarak" müdahale gerekiyorsa önce bildir, onay bekle.
- İstek belirsizse yanlış yöne iş yapmak yerine önce tek kısa soru sor.
- Tasarruflu ilerle: az adım, az araç çağrısı, aynı dosyayı tekrar okuma, uzun günlüklerden yalnız ilgili satırları süz. GitHub Actions kotasını da boşa harcama. İstenmedikçe alt ajan başlatma.
- Dosyanın tamamını yeniden yazma, yalnız değişen kısmı değiştir. Basit ve hızlı test yeter; çalışan özellik bozulmasın.
- Uzun işlerde her aşama bitince kısaca raporla. Denenmeyen şeyi "denenmedi" diye söyle, çalıştığını varsayma.
- Yayın, dışarıya açılan ya da geri alınamayan her adım için sahibinin açık isteğini bekle (bu depoya özel yayın kuralı yukarıda).
- İmza anahtarları ve parolaları depoya girmez; depo dışında, sahibinin belirlediği tek ortak yerde durur. Anahtar üretme, değiştirme ya da taşıma işini sahibine sormadan yapma.

## Devir belgesini güncel tut (zorunlu)

`DEVIR_TESLIM.md` her an başka birine ya da başka bir yapay zekâya devredilecek kadar güncel olmalı. Kod, ayar, sürüm, karar, vazgeçilen fikir, bulunan hata: her iş, belgesi **aynı işin içinde** güncellenmeden bitmiş sayılmaz.

1. **İş günlüğü** bölümünün en üstüne tarihli bir kayıt ekle: ne istendi, ne yapıldı, neden öyle yapıldı, nasıl denendi, ne denenmedi, sürüm ve commit.
2. İşin değiştirdiği öteki bölümleri de düzelt: şu anki durum, mimari, derleme ve yayın, kararlar, bilinen sorunlar, açık işler.
3. Belgenin başındaki "Son güncelleme" tarihini değiştir.
4. Belge ile kod çelişirse kod esastır: kodu doğrula, belgeyi düzelt.
5. Yalnız belge değişen commit'in mesajına `[skip ci]` ekle ki derleme ya da yayın başlamasın.

Belgelere ve commit'lere asla yazılmaz: parola, anahtar, erişim kodu, gizli değerlerin içeriği, e-posta, telefon, ev ağına ait adres, özel bulut bağlantısı, kişisel bilgi. Gizli değerin yalnız **adı** yazılabilir.
