// Görüntüye dokununca büyütür; telefonda seçili ürünü şeritte görünür tutar.
{
  const secili = document.querySelector('.katalog [aria-current]');
  const serit = document.querySelector('.katalog ul');
  if (secili && serit.scrollWidth > serit.clientWidth) serit.scrollLeft = secili.offsetLeft - 60;
  const kutu = document.createElement('dialog');
  const resim = new Image(), yazi = document.createElement('p');
  kutu.append(resim, yazi);
  document.body.append(kutu);
  kutu.addEventListener('click', () => kutu.close());
  for (const d of document.querySelectorAll('.cerceve button, .gorsel button, .galeri button')) d.addEventListener('click', () => {
    const i = d.querySelector('img');
    resim.src = i.src; resim.alt = yazi.textContent = i.alt;
    kutu.showModal();
  });
}
// Ana sayfa: cihaza göre süz
for (const b of document.querySelectorAll('[data-suz]')) b.addEventListener('click', () => {
  for (const d of document.querySelectorAll('[data-suz]')) d.setAttribute('aria-pressed', d === b);
  for (const u of document.querySelectorAll('[data-cihaz]')) u.hidden = b.dataset.suz && !u.dataset.cihaz.split(' ').includes(b.dataset.suz);
});
