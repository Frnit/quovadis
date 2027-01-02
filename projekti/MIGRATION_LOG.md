# Quo Vadis: GitHub Pages -migraatio 30.11.2026

> **Historiaa.** Nykytila ja avoimet asiat ovat tiedostossa [README.md](README.md). Alla olevia kirjauksia ei päivitetä nykytilana.

> **Tilapäivitys 1.12.2026: 1.6 on julkaistu.** Toteutunut julkaisu on kirjattu tämän tiedoston lopussa; sitä edeltävät 1.5:n ja 1.6-ehdokkaan tila- ja tehtävämerkinnät säilyvät päivättyinä historiatietoina. Ylläpidettävä nykytila: [QV:n aloitussivu](https://docs.google.com/document/d/1lNC1Gtmw-57peARMmC0V3yw4FD4iDLqqRTCkomH8YOE/edit). Julkaisun tarkka tietue: [PUBLICATION_STATE.md](PUBLICATION_STATE.md).


**PASS — julkaistu ja varmennettu.**

Julkaisu: https://frnit.github.io/quovadis/
Repository: https://github.com/Frnit/quovadis (Public)
Pages: main branch, root; HTTPS käytössä; build valmis.
Lähtöversio: 1.5-publication-approved-november-2026, hyväksytty 21.11.2026.
Commit: `53437fed0f5166e7dd467cee941e3466babc3066`
Git-tag: `1.5-publication-approved-november-2026`

## Lähtötilan varmistus

Bigletin live-symlinkki osoitti marraskuun hyväksyttyyn julkaisuun. Palvelimen julkaisuhakemistossa olivat vain syyskuun ja marraskuun julkaisut. Driven PUBLICATION_STATE.md:n viimeisin julkaisuhyväksyntä koski marraskuun pakettia. Synteesien jatkotyöaineistoa ei siirretty.

Alkuperäinen TAR-paketti: SHA-256 `89f02f1dc9c8b116b730dec786f00e4d3f0ba6134010f366b65c593e76c98af7`. Kaikki paketin 13 tiedostoa täsmäsivät SSH:lla ladattuun live-julkaisuun. Palvelimen 12 tarkistussummariviä läpäisivät tarkistuksen.

Kohderepositoriossa oli yksi alkuperäinen commit ja README.md. Molemmat säilytettiin. Olemassa oleva GitHubin vahvistama commit käytti osoitetta `35194458+Frnit@users.noreply.github.com`; samaa noreply-osoitetta käytettiin uuden commitin tekijälle ja committerille nimellä Ed Lahoe. Sähköpostiasetusten API palautti 403:n, joten erillistä asetustason vahvistusta ei saatu; osoite varmennettiin olemassa olevasta GitHubin allekirjoittamasta commitista. Julkinen repository yhdistyy omistajan Frnit-tiliin.

## Muutokset ja julkisuustarkastus

- README_DEPLOY.md jätettiin pois: se sisälsi sisäisiä palvelinpolkuja ja vanhan palvelinjulkaisun työohjeen.
- Jokaisesta viidestä PNG:stä poistettiin yksi tEXt/mxfile-lohko, joka sisälsi muokattavan draw.io-lähteen. IHDR, kaikki IDAT-lohkot ja kaikki muut lohkot säilytettiin tavutasolla. Kuvien pikselidata ja 3840 × 2160 resoluutio säilyivät; PNG-tiedostojen SHA-256 muuttui.
- manifest.json:n tiedostoluettelo päivitettiin. Versionumero, tekijä, oikeudet ja muut julkaisumetatiedot säilytettiin.
- checksums.sha256 muodostettiin julkaistavalle tiedostojoukolle uudelleen. Se ei sisällä omaa summaansa; koko 14 tiedoston luettelo on jäljempänä.
- Lisättiin tyhjä .nojekyll. Repositorion alkuperäinen README.md säilytettiin.

Artikkelin HTML, HTML-lähderekisteri, molemmat CSS:t ja sources/README.md ovat tavutasolla samat kuin alkuperäisessä paketissa. HTML-kommentit tarkastettiin: ne sisältävät julkisia terminologiarajauksia, eivät henkilötietoja tai sisäisiä polkuja. Julkaistavat tekstit ja manifestit tarkastettiin tunnusten, avainten, yksityisten sähköpostien ja sisäisten polkujen varalta; PNG-metatiedot käytiin läpi. Muokattavia kuvalähteitä tai työaineistoa ei julkaistu. Uutta lisenssiä ei lisätty. Koko julkaisua ei väitetä tavutasolla alkuperäiseksi.

Git-diffin whitespace-tarkistus ilmoitti alkuperäisen HTML:n head-rivin välilyönnistä sekä Windowsin CRLF-rivinvaihdoista generoiduissa metatiedostoissa. Nämä eivät muuta sisältöä tai estä käyttöä; hyväksyttyä HTML:ää ei normalisoitu.

## Hyväksymistestit

- HTTPS-juuriosoite: HTTP 200, tavutasolla sama index.html kuin stagingissa.
- Kaikki 14 julkaistua tiedostoa: HTTP 200 ja oikea SHA-256, haettu verkosta välimuistin ohittavilla pyynnöillä.
- 145 paikallista linkkiä, resurssipolkua ja ankkuria tarkastettiin kahdesta HTML-tiedostosta. Kaikki kohteet löytyivät.
- Lähderekisteri avautuu ja sisältää 26 lähderiviä. Ulkoisten lähdesivustojen saatavuutta tai väitteiden sisältöä ei arvioitu migraatiossa uudelleen.
- Chrome: 390, 560, 768 ja 1440 px; sivu ei vuoda vaakasuunnassa. FIG-05 sisältää otsikkorivin ja yhdeksän tietoriviä; taulukko vierittyy omassa säiliössään kapeilla näytöillä.
- Kaikki viisi PNG-kuvaa latautuvat, naturalWidth 3840 ja naturalHeight 2160.
- JavaScriptin suoritus poistettiin käytöstä ennen sivun lataamista. Sisältö ja natiivit details-elementit toimivat; sivusto ei sisällä JavaScript-riippuvuutta.
- Marraskuun h4-korjaus: vasen ja oikea marginaali 10,4 px leveyksillä 390/560 ja 16 px leveyksillä 768/1440.
- A4-tulostus: 24 sivua, noin 595 × 842 pt; kaikki sivut tarkastettiin kuvakoosteista ja FIG-05 myös suurennettuna. Taulukko jatkuu sivulta 16 sivulle 17, otsikkorivi toistuu. Kaikki viisi kuvaa ja avatut analyysiosiot näkyvät. Hyväksytyn CSS:n väljä sivutus säilyy.
- Selainkonsoli: ei JavaScript-virheitä. Yksi selaimen automaattinen pyyntö `/favicon.ico` palautti 404:n; tämä ei ole julkaisun viitattu resurssi eikä estä käyttöä. Faviconia ei lisätty migraation yhteydessä.
- GitHub Pagesin build: built, julkaistu commit vastaa yllä olevaa SHA:ta.
- Bigletin live-linkki tarkastettiin lopuksi uudelleen: ennallaan. Palvelin-, dy.fi- tai live-asetuksia ei muutettu.

## Palautus

Tämä tag on ensimmäinen hyväksytty Pages-julkaisu. Myöhemmän virheellisen julkaisun voi palauttaa luomalla main-haaraan uuden commitin, jonka julkinen tiedostopuu palautetaan tästä tagista. Älä käytä force-pushia tai muuta tagia. Varmista ennen palautuspushia tiedostoluettelo, summat ja julkisuus sekä pushin jälkeen Pages-build, HTTPS ja kaikkien tiedostojen SHA-256. Bigletin vanha julkaisu säilyy käytössä; GitHub-palautus ei edellytä sen muuttamista. Ensimmäisen julkaisun poistaminen Pagesista olisi erillinen käyttäjän päätös.

## Seuraava julkaisu

1. Valmistele tutkimus ja tuotanto Bigletissä ja Drivessa. Hanki käyttäjän nimenomainen hyväksyntä julkiselle tiedostojoukolle.
2. Luo erillinen staging-hakemisto. Varmista hyväksytyn paketin SHA-256, tiedostoluettelo ja versio.
3. Tarkasta kaikki tiedostot, HTML-kommentit, manifestit ja kuvien metatiedot; poista muokattavat lähteet ja sisäiset tiedot julkisesta kopiosta. Dokumentoi poikkeamat ja uudet summat.
4. Tarkista nykyinen repository, diff ja commitin noreply-metatiedot. Säilytä kaikki oikeudet pidätetään -linja.
5. Testaa linkit, kuvat, FIG-05, neljä näyttöleveyttä, JavaScriptitön käyttö ja A4. Commitoi hyväksytty tiedostojoukko ja luo yksilöllinen versiotag.
6. Push main-haaraan käynnistää Pages-julkaisun. Varmista build ja ulkoiset HTTPS-summat; päivitä HOTO ja palautusohje. Älä automatisoi luonnosten julkaisua.

## Alkuperäisten ja julkaistujen tiedostojen SHA-256

| Tiedosto | Alkuperäinen SHA-256 | Julkaistu SHA-256 |
|---|---|---|
| .nojekyll | — | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| README.md | — | 156c9b017f0da8d3aca0c99de63d0f00a935d081a3d2ec31d752ba5624f0a82a |
| README_DEPLOY.md | af92e300da58a618139c7ae452092191b690b5942dc52c4e52a3cd1c6d83be5e | Pois jätetty |
| assets/css/main.css | 7dfc8356a1c881f50123f4ea667a3aa01858c7378b8edd7063f9379981756f8a | 7dfc8356a1c881f50123f4ea667a3aa01858c7378b8edd7063f9379981756f8a |
| assets/css/print.css | 114e61aae69d25df9f4a222f8bd8fd258fad2235de3b637c897d3df65b34edc2 | 114e61aae69d25df9f4a222f8bd8fd258fad2235de3b637c897d3df65b34edc2 |
| assets/figures/fig-01-ase.png | 992ec11ebed705a75d549bf31d5a54c58f11cba23d63b04191e4559f2f6e60d6 | ec12d08c945e4ea3f5ffc3b15bb415470c7801bf3d2e53884bf5b68cd534fbbc |
| assets/figures/fig-02-riippuvuuden-kaantyminen.png | de23626b46a07fcf601baba4e3a09f7c209e160e6d4a207c47775f827823e032 | e58669f4e86ccc368b4b5f85d910d266f6ca1bf22c41ad67d50f0b3bd1f8c4aa |
| assets/figures/fig-03-sensorista-vaikutukseen.png | a611a3cc7afecefe8990159e97d962bf5eaea3ffeb6d40f08553b1488626a4a3 | c5f750006d311ef501f4b998bc938f124b116460e75a1f383068de6f873f8b34 |
| assets/figures/fig-04-pace-resilienssi.png | a1a9df4339894da46b9c32af8e5296df890d14a5632b8a2df7a6f547137b4f09 | 5fe919a03c926013abf6a7551e197a426e8b90bbfeb9676241881454a1ceae29 |
| assets/figures/fig-06-mahdollistajien-rajoitettu-saatavuus.png | 36ad90ac927e7d32085964b4d07565b55d6ef5a37622c0b717fb8ab6e43bbcb3 | 42eaae423a2e6636ca7ba7b467b3d7aa35f6d3c07d288cc3f8d68914acc46bb1 |
| checksums.sha256 | 136ea272d5c44bb1a50c4c26215bfee770ea129c4f635fece8dbd2fc4ebf2ce0 | 8621f5f1e4d706c9849316b34895ba72e8a4b2d682fc8b9d26787d7ea321d183 |
| index.html | baaf8dc7fbac2f58bb8674337adb5b6a877a7ad55b886e6e10fa60117973f660 | baaf8dc7fbac2f58bb8674337adb5b6a877a7ad55b886e6e10fa60117973f660 |
| manifest.json | 314a74f5cf03a914f6140d6511952a1a953623ad0dc38b8c4f5279c3cf549c2c | 34d10dbb5a4fd7d39398a84d77c80b1daba7b165f4b56696e21d5f48c8a96b60 |
| sources/README.md | 79d22192da1299807612d25d42d78a71a1fb766231bb0540013e2734cb658ef8 | 79d22192da1299807612d25d42d78a71a1fb766231bb0540013e2734cb658ef8 |
| sources/source-register.html | e7798e80654df75ab66f0fd20d55dedfa85498e85d34c54e1642632b0a540ac7 | e7798e80654df75ab66f0fd20d55dedfa85498e85d34c54e1642632b0a540ac7 |



## Favicon-korjaus 30.11.2026 — historiallinen Pages-versio

**PASS — korjaus julkaistu ja varmennettu.** Tämä tietue täydentää yllä säilytettyä alkuperäistä migraatioraporttia. Aiemman tietueen favicon-404 on korjattu; alkuperäiset commit- ja summatiedot kuvaavat migraation ensimmäistä versiota.

Commit: `e30ce0d790450e546bd8fc625123ecf97762e663`
Git-tag: `1.5-publication-approved-november-2026-pages-favicon`
Julkaisu: https://frnit.github.io/quovadis/

Lisättiin paikallinen `assets/favicon.svg`, jossa on QV-tunnus. Pääsivun ja lähderekisterin head-osaan lisättiin suhteellinen SVG-icon-viittaus; molemmat osoittavat samaan resurssiin /quovadis/-polun alla. Artikkelin ja lähderekisterin varsinainen sisältö säilyi tavutasolla: icon-linkin poistaminen palauttaa edellisen HTML:n täsmälleen. HTML-tiedostojen summat muuttuivat head-lisäyksen vuoksi. CSS ja viisi julkaisukuvaa säilyivät koskemattomina.

Manifestiin lisättiin faviconin tiedostopolku; julkaisumetatiedot säilytettiin. Manifestin ja checksums.sha256:n rivinvaihdot normalisoitiin CRLF:stä LF:ksi. Kaikki julkaistavat summat laskettiin uudelleen. Julkaisussa on nyt 15 tiedostoa.

Varmistus: GitHub Pages -build valmistui yllä olevalle commitille. Kaikki 15 tiedostoa palauttivat HTTPS 200:n ja vastasivat stagingin SHA-256-summia. Faviconin MIME-tyyppi on image/svg+xml. Chrome avasi pääsivun ja lähderekisterin; molempien icon-viittaus ratkesi osoitteeseen https://frnit.github.io/quovadis/assets/favicon.svg . Selaimen lokiin ei tullut virheitä eikä favicon-404:ää. Paikalliset 147 resurssi-, linkki- ja ankkuriviittausta läpäisivät tarkistuksen. Selainajo toisti 390/560/768/1440 px, viiden kuvan, FIG-05:n, h4-marginaalien ja JavaScriptittömän käytön tarkistukset. A4-PDF muodostui myös uudelleen; CSS ei muuttunut.

Palautus favicon-korjausta edeltävään Pages-versioon: palauta tagin `1.5-publication-approved-november-2026` tiedostopuu uudella main-commitilla ja varmista build sekä HTTPS-summat. Älä siirrä tageja tai force-pushaa. Tämä palauttaisi myös vanhan favicon-404:n. Jatkossa tämän favicon-korjauksen tag toimii uusimpana varmennettuna palautuspisteenä. Bigletin julkaisuun tai asetuksiin ei tehty muutoksia.

### Nykyisten julkaistujen tiedostojen SHA-256

| Tiedosto | Tavua | HTTP | SHA-256 |
|---|---:|---:|---|
| .nojekyll | 0 | 200 | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 |
| README.md | 10 | 200 | 156c9b017f0da8d3aca0c99de63d0f00a935d081a3d2ec31d752ba5624f0a82a |
| assets/css/main.css | 17245 | 200 | 7dfc8356a1c881f50123f4ea667a3aa01858c7378b8edd7063f9379981756f8a |
| assets/css/print.css | 5219 | 200 | 114e61aae69d25df9f4a222f8bd8fd258fad2235de3b637c897d3df65b34edc2 |
| assets/favicon.svg | 235 | 200 | 349bf69de858307e2107d4ab2438a5a22a8dc3dc519ee782dd3515750033e5ba |
| assets/figures/fig-01-ase.png | 600725 | 200 | ec12d08c945e4ea3f5ffc3b15bb415470c7801bf3d2e53884bf5b68cd534fbbc |
| assets/figures/fig-02-riippuvuuden-kaantyminen.png | 540044 | 200 | e58669f4e86ccc368b4b5f85d910d266f6ca1bf22c41ad67d50f0b3bd1f8c4aa |
| assets/figures/fig-03-sensorista-vaikutukseen.png | 643510 | 200 | c5f750006d311ef501f4b998bc938f124b116460e75a1f383068de6f873f8b34 |
| assets/figures/fig-04-pace-resilienssi.png | 562125 | 200 | 5fe919a03c926013abf6a7551e197a426e8b90bbfeb9676241881454a1ceae29 |
| assets/figures/fig-06-mahdollistajien-rajoitettu-saatavuus.png | 519067 | 200 | 42eaae423a2e6636ca7ba7b467b3d7aa35f6d3c07d288cc3f8d68914acc46bb1 |
| checksums.sha256 | 1313 | 200 | d8f9a81193d092db0371d0f199cb664694663db5a9954f51c2cfccdb3b73e129 |
| index.html | 76719 | 200 | b550cea5ef2305268b0491f2ae30098d2de2e79d4f3903ec911f8a080765b6ab |
| manifest.json | 1059 | 200 | 4f63a5ae01002fd273b42001f98c8d584fec8b9dff57908884a011dc3f811e99 |
| sources/README.md | 638 | 200 | 79d22192da1299807612d25d42d78a71a1fb766231bb0540013e2734cb658ef8 |
| sources/source-register.html | 14710 | 200 | a1db3b2790adf761a8232100ea0d0ca3a7b0cb2a0493c43ae3f4d24329507ce4 |

---

## Jatkojulkaisu 1.6 — toteutunut 1.12.2026

Julkaisu **1.6-publication-approved-december-2026**, versio **1.6-publication-approved**, julkaistu **1.12.2026 (Europe/Helsinki)**. Tavoitepäivä **1.12.2026** kirjataan erikseen toteutumasta. Commit [`6f2c10223852d509a60a2b323362c01fca5162a4`](https://github.com/Frnit/quovadis/commit/6f2c10223852d509a60a2b323362c01fca5162a4); [versiotag](https://github.com/Frnit/quovadis/tree/1.6-publication-approved-december-2026).

GitHub Pages on ollut pääosoite 30.11.2026 lähtien. 1.6:n Pages-build valmistui 1.12.2026 klo 01.41.00 ja Bigletin rinnakkaiskopio otettiin käyttöön klo 01.41.43 Suomen aikaa. Pagesin build on `built`; main ja build vastaavat julkaisucommitia myös tämän kirjauksen tarkistuksessa.

Julkaisu sisältää synteesit, *middle strike* -kohdan, menetelmähuomautuksen, FIG-07:n, ikkunan yleistyksen, toiminnanvapaus-korvaukset, responsiiviset taulukot ja 44 lähdettä. Favicon-korjaus säilyy mukana. Lopullisessa manifestissa on 16 yksilöllistä tiedostoa ja checksums.sha256:ssa 15 riviä. Kaikki 16 tiedostoa vastasivat commitin SHA-256-summia kaikissa kolmessa reitissä: GitHub Pages, Biglet julkinen ja Biglet lähiverkko.

HTML-validointi, sisältö-, päiväys-, versio-, linkki- ja kuvakokeet, seitsemän näyttöleveyttä, JavaScriptitön käyttö ja A4-tulostus läpäisivät. GitHubin Cache-Control max-age=600 on oletus. Bigletin /quovadis sai no-cache-otsakkeen Last-Modified-tuen säilyessä; molempien Biglet-reittien kaikkien 16 tiedoston ehdollinen If-Modified-Since-pyyntö palautti 304.

Bigletin live-linkki: `[palvelinkansio]/quovadis` → `.releases/quovadis/1.6-publication-approved-december-2026`, vaihdettu atomisesti suhteellisella symlinkillä. Vanhat julkaisukansiot säilyvät. Palvelinskriptin varmuuskopio: `[palvelinskriptin varmuuskopio]`. Käyttäjä käynnisti [palvelinpalvelu]-palvelun uudelleen; otsakkeet varmistettiin sen jälkeen.

Palautusta ei tarvittu. Tarvittaessa `git revert --no-edit 6f2c10223852d509a60a2b323362c01fca5162a4` ja push mainiin; odota revert-build ja varmista 1.5-favicon-version summat. Bigletin symlinkki palautetaan atomisesti marraskuun kansioon vanhan paketin summat ensin varmistaen. Otsakemuutos palautetaan vain, jos se aiheuttaa virheen. Ei force-pushia. Tarkat koot, summat, arkiston tiiviste, rajaukset ja palautustiedot: [PUBLICATION_STATE.md](PUBLICATION_STATE.md), “Julkaisu 1.6 — 1.12.2026”. Aiemmat migraatio- ja favicon-vaiheet säilyvät yllä historiallisina tietueina.

Kirjannut Codex 1.12.2026 käyttäjän toimeksiannosta. Pohjana toteutuneen julkaisun raportti ja tallennetut testitulokset; GitHubin main ja Pages-build tarkistettu uudelleen tämän päivityksen yhteydessä. Tämä tilapäivitys ei muuta julkaisun tiedostoja tai sisällöllisiä päätöksiä.
