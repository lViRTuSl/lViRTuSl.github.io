// İndirme düğmelerini her açılışta en son sürüme çevirir.
// GitHub'a ulaşılamazsa sayfadaki hazır bağlantılar çalışmaya devam eder.
{
  const mb = b => (b / 1048576).toFixed(b < 10485760 ? 1 : 0).replace('.', ',') + ' MB';
  const yaz = (li, url, surum, boyut) => {
    if (!/^https:\/\/(github\.com|raw\.githubusercontent\.com)\/lViRTuSl\//i.test(url)) return;
    li.querySelector('a').href = url;
    // DeskCamREC: ilk hazır EXE yayınlanınca kaynak kod ZIP'inin yerini alır.
    if (/\.exe$/i.test(url) && li.querySelector('a').textContent.startsWith('ZIP')) {
      li.querySelector('a').textContent = 'EXE indir';
      li.querySelector('h3').textContent = 'Windows';
      li.querySelector('span').textContent = 'EXE';
    }
    li.querySelector('.surum').textContent = 'Sürüm ' + surum.replace(/^v/, '') + (boyut ? ', ' + mb(boyut) : '');
  };
  const al = u => fetch(u).then(r => { if (!r.ok) throw r.status; return r.json(); });
  const liste = document.querySelector('.indir ul[data-kaynak]');
  if (liste) {
    const { kaynak, tur } = liste.dataset, satirlar = [...liste.querySelectorAll('li[data-dosya]')];
    if (tur === 'surum') al(`https://api.github.com/repos/${kaynak}/releases/latest`).then(s => {
      for (const li of satirlar) {
        const d = s.assets.find(a => new RegExp(li.dataset.dosya, 'i').test(a.name));
        if (d) yaz(li, d.browser_download_url, s.tag_name, d.size);
      }
    }).catch(() => {});
    if (tur === 'gunebakan') al(`https://raw.githubusercontent.com/${kaynak}/main/latest.json`).then(s => {
      for (const li of satirlar) { const d = s[li.dataset.dosya]; if (d) yaz(li, d.url, s.version, d.size); }
    }).catch(() => {});
    if (tur === 'aklimda') al(`https://raw.githubusercontent.com/${kaynak}/main/release/update.json`).then(s => {
      for (const li of satirlar) li.querySelector('.surum').textContent = 'Sürüm ' + s.versionName;
    }).catch(() => {});
  }
}
