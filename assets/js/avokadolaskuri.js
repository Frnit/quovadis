/* Reittivertailu Brunsbüttelistä Hakkilaan. Ei lähetä eikä tallenna tietoja. */
(() => {
  'use strict';
  const SATAMAT = [
    { nimi: 'Vuosaari', meri: 667.151407, tie: 12.5214, nopeus: 40 },
    { nimi: 'Rauma', meri: 673.372304, tie: 265.4962, nopeus: 68 },
    { nimi: 'Mäntyluoto', meri: 691.334607, tie: 270.9765, nopeus: 68 },
  ];
  // [tunnus, nimi, perusarvo, pienin sallittu]
  const SATAMAKENTAT = [
    ['lisa', 'Lisämaksu, €', 0, 0],
    ['odotus', 'Maksullinen odotus, vrk', 0, 0],
    ['rahti', 'Merirahti ja satamakulut, €', 0, 0],
  ];
  const OLETUKSET = [
    ['kuorma', 'Nettokuorma, kg', 20000, 1],
    ['taksa', 'Tierahti, €/km', 2, 0],
    ['minimi', 'Tierahdin vähimmäishinta, €', 150, 0],
    ['vrkhinta', 'Odotuspäivän hinta, €', 160, 0],
    ['solmut', 'Merinopeus, solmua', 14, 1],
    ['kanava', 'Kielin kanava, h', 10, 0],
    ['satama', 'Satama-aika, h', 4, 0],
  ];
  const TILANTEET = {
    perus: {},
    lisamaksu: { 'lisa-0': 500 },
    paluu: { 'lisa-0': 500, paluu: true },
    odotus: { 'odotus-1': 3 },
    eilahtoa: { 'myynnissa-0': false },
  };

  const lomake = document.getElementById('laskurilomake');
  const tulos = document.getElementById('laskuritulos');
  const paluu = document.getElementById('paluu');
  const napit = [...lomake.querySelectorAll('[data-tilanne]')];
  const luku = (v, d = 0) => v.toLocaleString('fi-FI', { minimumFractionDigits: d, maximumFractionDigits: d });

  function tee(tagi, luokka, teksti) {
    const el = document.createElement(tagi);
    if (luokka) el.className = luokka;
    if (teksti) el.textContent = teksti;
    return el;
  }
  function kentta(id, nimi, arvo, pienin) {
    const label = tee('label', '', nimi);
    const input = tee('input');
    Object.assign(input, { id, type: 'number', step: 'any', min: pienin, required: true, defaultValue: arvo });
    label.append(input);
    return label;
  }
  function ruksi(id, nimi) {
    const label = tee('label', 'valinta');
    const input = tee('input');
    Object.assign(input, { id, type: 'checkbox', defaultChecked: true });
    label.append(input, nimi);
    return label;
  }

  const naytot = SATAMAT.map((s, i) => {
    const ryhma = tee('fieldset');
    const hinta = tee('span', 'luku');
    const tarkenne = tee('span', 'tarkenne');
    ryhma.append(tee('legend', '', s.nimi), hinta, tarkenne, ruksi('myynnissa-' + i, 'Lähtö on myynnissä'),
      ...SATAMAKENTAT.map(([id, nimi, arvo, pienin]) => kentta(id + '-' + i, nimi, arvo, pienin)));
    document.getElementById('satamat').append(ryhma);
    return { hinta, tarkenne };
  });
  document.getElementById('oletukset').append(...OLETUKSET.map((o) => kentta(...o)));

  const arvo = (id) => document.getElementById(id).valueAsNumber;

  function laske() {
    if (!lomake.checkValidity()) {
      tulos.textContent = 'Tarkista syötteet. Jokaisessa kentässä on oltava sallittu luku.';
      naytot.forEach((n) => { n.hinta.textContent = '–'; n.tarkenne.textContent = ''; });
      return;
    }
    const reitit = SATAMAT.map((s, i) => {
      const km = s.tie * (paluu.checked ? 2 : 1);
      const eurot = Math.max(arvo('minimi'), km * arvo('taksa')) + arvo('lisa-' + i) +
        arvo('odotus-' + i) * arvo('vrkhinta') + arvo('rahti-' + i);
      const tunnit = arvo('kanava') + s.meri / arvo('solmut') + arvo('satama') +
        24 * arvo('odotus-' + i) + s.tie / s.nopeus;
      return { nimi: s.nimi, eurot, tunnit, myynnissa: document.getElementById('myynnissa-' + i).checked };
    });
    reitit.forEach((r, i) => {
      naytot[i].hinta.textContent = r.myynnissa ? luku(r.eurot) + ' €' : 'Ei hintaa';
      naytot[i].tarkenne.textContent = r.myynnissa
        ? luku(100 * r.eurot / arvo('kuorma'), 2) + ' snt/kg · noin ' + luku(r.tunnit) + ' h'
        : 'Lähtöä ei voi ostaa.';
    });
    const tarjolla = reitit.filter((r) => r.myynnissa).sort((a, b) => a.eurot - b.eurot);
    if (!tarjolla.length) {
      tulos.textContent = 'Yhtään lähtöä ei ole myynnissä. Kartta on ennallaan, mutta kontti jää Hampuriin.';
      return;
    }
    const [halvin, ...muut] = tarjolla;
    const poissa = reitit.filter((r) => !r.myynnissa).map((r) => r.nimi);
    let teksti = muut.length
      ? 'Syötetyillä kuluilla edullisin on ' + halvin.nimi + '. ' +
        muut.map((r) => r.nimi + ' maksaa ' + luku(r.eurot - halvin.eurot) + ' € enemmän').join(', ') + '.'
      : 'Ainoa myynnissä oleva vaihtoehto on ' + halvin.nimi + '.';
    if (poissa.length) teksti += ' Vertailusta puuttuu ' + poissa.join(' ja ') + ', koska lähtöä ei ole myynnissä.';
    tulos.textContent = teksti;
  }

  function valitse(nimi) {
    lomake.reset();
    for (const [id, v] of Object.entries(TILANTEET[nimi])) {
      const el = document.getElementById(id);
      if (typeof v === 'boolean') el.checked = v; else el.value = v;
    }
    merkitse(nimi);
    laske();
  }
  const merkitse = (nimi) => napit.forEach((n) => n.setAttribute('aria-pressed', String(n.dataset.tilanne === nimi)));

  napit.forEach((n) => n.addEventListener('click', () => valitse(n.dataset.tilanne)));
  lomake.addEventListener('input', () => { merkitse(''); laske(); });
  lomake.addEventListener('submit', (e) => e.preventDefault());
  lomake.hidden = false;
  valitse('perus');
})();
