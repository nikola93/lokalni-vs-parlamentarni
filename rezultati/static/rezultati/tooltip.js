(function () {
  const tip = document.querySelector('.tooltip');
  const RAZMAK = 14;

  function stavka(klasa, vrednost, opis) {
    const red = document.createElement('div');
    red.className = 'tooltip-stavka';
    const kljuc = document.createElement('span');
    kljuc.className = klasa ? 'tooltip-kljuc tooltip-kljuc--' + klasa : 'tooltip-kljuc';
    const tekst = document.createElement('div');
    const jako = document.createElement('strong');
    jako.textContent = vrednost;
    const sitno = document.createElement('span');
    sitno.textContent = ' ' + opis;
    tekst.append(jako, sitno);
    red.append(kljuc, tekst);
    return red;
  }

  function popuni(el) {
    const d = el.dataset;
    const lokalni = d.lokalni.toLowerCase() + '.';
    const naslov = document.createElement('div');
    naslov.className = 'tooltip-naslov';
    naslov.textContent = d.naziv;
    tip.replaceChildren(
      naslov,
      stavka('sns', d.snsParl, 'SNS · ' + lokalni + ' ' + d.snsLok + ' (' + d.snsDelta + ')'),
      stavka('stu', d.stuParl, 'Studentska lista · ' + lokalni + ' ' + d.stuLok + ' (' + d.stuDelta + ')'),
      stavka(null, d.izlParl, 'izlaznost · ' + lokalni + ' ' + d.izlLok),
    );
    tip.hidden = false;
  }

  function postavi(x, y) {
    const w = tip.offsetWidth;
    const h = tip.offsetHeight;
    let left = x + RAZMAK;
    let top = y + RAZMAK;
    if (left + w > window.innerWidth - 8) left = Math.max(8, x - w - RAZMAK);
    if (top + h > window.innerHeight - 8) top = Math.max(8, y - h - RAZMAK);
    tip.style.left = left + 'px';
    tip.style.top = top + 'px';
  }

  function sakrij() {
    tip.hidden = true;
  }

  document.querySelectorAll('.red[data-naziv]').forEach(function (el) {
    el.addEventListener('pointerenter', function () { popuni(el); });
    el.addEventListener('pointermove', function (e) { postavi(e.clientX, e.clientY); });
    el.addEventListener('pointerleave', sakrij);
    el.addEventListener('focus', function () {
      popuni(el);
      const r = el.getBoundingClientRect();
      postavi(r.left + r.width / 2, r.bottom - RAZMAK);
    });
    el.addEventListener('blur', sakrij);
  });
})();
