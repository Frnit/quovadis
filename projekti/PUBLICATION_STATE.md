# Publication state

## QV 1.12 · 2.1.2027

- **Julkaisu:** [PR #14](https://github.com/Frnit/quovadis/pull/14), yhdistämiscommit [580180c](https://github.com/Frnit/quovadis/commit/580180c), release `1.12-publication-approved-january-2027`. Tagi puuttuu.
- **Sisältö:** uusi sivu [Riittääkö Töölössä avokadoja?](https://frnit.github.io/quovadis/avokadot/), kaksi karttarajausta, laskuri ja oma lähdenumerointi [1]–[17].
- **Linkit pääartikkelissa:** alun linkkirivi, sisällysluettelo, sivupalkki, johdannon case-lista, Massa ja kestävyys sekä Ajattelun kehitys. Argumentti ei muuttunut.
- **Ensisijainen teksti** on julkaistu sivu. Drive-luonnos v0.1 on historiaa.
- **Tarkistuksissa huomioitavaa:** aja `lukuapu.py` myös tiedostolle `avokadot/index.html`. Skriptit on sallittu vain tällä sivulla.

### Versiot, joista ei ollut aiempaa kirjausta

Nämä täydennettiin 2.1.2027 commit-historiasta ja julkaisujen päivitysmuistioista.

| Versio | Päivä | Commit | Sisältö |
| --- | --- | --- | --- |
| 1.9.1 | 18.12.2026 | [a35a8f3](https://github.com/Frnit/quovadis/commit/a35a8f3) | Avaruustarkennuksen korjaukset katselmoinnin QV-AUDIT-SPACE-01 perusteella, lähteet [58]–[61] |
| 1.10 | 18.12.2026 | [122069d](https://github.com/Frnit/quovadis/commit/122069d) | Synteesin 1 kohta 3.1 erikoisjoukoista, FIG-08, lähteet [62]–[67] |
| 1.10.1 | 1.1.2027 | [7604235](https://github.com/Frnit/quovadis/commit/7604235) | Lainausluettelon taustoitus |
| 1.11.1 | 1.1.2027 | [f732798](https://github.com/Frnit/quovadis/commit/f732798) | Foxin ja Gadyn arvio kulutuksesta, lähteet [72]–[73] |

Alla olevat kirjaukset kuvaavat versiota 1.11.2 ja sitä vanhempia julkaisuja. Tarkistuslista on edelleen voimassa.

**Jokaisen QV-kirjoitustehtävän alussa** ota käyttöön molemmat taidot `qv-sitaatit` ja `qv-vaitteet` ennen ensimmäistä luonnosta tai tekstimuutosta. Tee tämä myös silloin, kun toimeksiannossa ei mainita lainauksia tai väitemerkintöjä.

Jos taitoja ei ole työympäristössä, noudata alla olevia sitaatti- ja väiteohjeita jo kirjoittaessasi. Verkkoversion tarkistukset tehdään erikseen julkaisun yhteydessä.

> **QV 1.11.2 · Viimeisin korjaus julkaistu ja tarkistettu 2.1.2027.** [Artikkeli](https://frnit.github.io/quovadis/) · [Kehitysosio](https://frnit.github.io/quovadis/#development-1-11-2) · [Lähderekisteri](https://frnit.github.io/quovadis/sources/source-register.html) · [PR #13](https://github.com/Frnit/quovadis/pull/13) · [Julkaistu commit 1ac116f](https://github.com/Frnit/quovadis/commit/1ac116fb8ecab187dcc0cb38dca6b44edf315f0b)

GitHub Pagesin versio on `1.11.2-publication-approved`. Korjaus [PR #13](https://github.com/Frnit/quovadis/pull/13) yhdistettiin 2.1.2027 klo 3.08 Suomen aikaa. Päähaara `main` ja sivusto vastasivat tarkistushetkellä committia [1ac116f](https://github.com/Frnit/quovadis/commit/1ac116fb8ecab187dcc0cb38dca6b44edf315f0b). Git-tagi [1.11.2](https://github.com/Frnit/quovadis/tree/1.11.2) osoittaa edelleen alkuperäiseen julkaisuun [1b097a3](https://github.com/Frnit/quovadis/commit/1b097a3937f3d3cee58d17297ed47d0cedbced5b) (PR #12). Se ei sisällä PR:n #13 korjauksia.

### Väitemerkinnät ja julkaisutarkistus 2.1.2027

- Korjattiin neljä luokan ja ensimmäisen kirjaimen ristiriitaa. Erotettiin lähteiden havainnot kirjoittajan arvioista, hypoteeseista ja päätelmistä. Kahdeksan aiemmin merkitsemätöntä kohtaa sai oman luokan. Avaruustaulukon lukuohje on merkitsemätön. Stressitestin kolme pullonkaulaa on kukin merkitty yhdellä Y-laatikolla.
- Etusivun ja kaikkien 17 tarkistussummaluetteloon kuuluvan tiedoston sisältö vastasi yhdistettyä versiota. Sekä `lukuapu.py` että `luettelo.py` hyväksyivät GitHub Pagesista luetun HTML:n. Kaikki yhdeksän yksikkötestiä menivät läpi yhdistettyä versiota vastaavassa työkopiossa.
- Julkaistulla sivulla oli 251 väitelaatikkoa 188 elementissä (H 75, A 95, P 48, Y 20, J 13). Kaikki avasivat oikean selitteen. Luokan ja aloitusmerkin ristiriitoja, puuttuvia sisäisiä kohteita tai päällekkäisiä tunnisteita ei löytynyt.
- Kaikki 244 lähdeviitepainiketta ja 47 termipainiketta avasivat esikatselun. Lähderekisterissä oli 76 riviä. Kaksi lainauslinkkiä, lyhyt lukureitti, neljä ajatuskoetta ja seitsemän kuvaa tarkistettiin. Ulkoisten lähteiden saatavuutta ei testattu tässä julkaisutarkistuksessa.
- Chrome testattiin leveyksillä 320, 390, 768, 861, 1024, 1366 ja 1440 px. Kaikkia viittä väitelajia kokeiltiin hiirellä, näppäimistöllä ja kosketusemuloinnilla. Tulostustyylissä näkyivät kaikki 251 merkintää. Lukumäärät ovat tämän julkaisun vertailutietoja.

### Edeltävät julkaisut 1.–2.1.2027

- **2.1.2027** – [PR #12](https://github.com/Frnit/quovadis/pull/12) päivitti [avaruustarkennuksen](https://frnit.github.io/quovadis/#us-minus-space-heading) Suomi-kohdan, vertailutaulukon, johtopäätöksen ja seurantalokin. Lähteet [74]–[76] täydentävät tietoja laukaisuista, omistuksesta ja operoinnista. Artikkelin pääargumentti säilyi ennallaan.
- **1.1.2027** – [PR #8](https://github.com/Frnit/quovadis/pull/8) korjasi syventävän stressitestin väitemerkintöjä, [PR #9](https://github.com/Frnit/quovadis/pull/9) yhtenäisti SAR-termin ja [PR #11](https://github.com/Frnit/quovadis/pull/11) siirsi kehystetyt H/A/P/Y/J-merkinnät väitteiden alkuun. Nämä muutokset julkaistiin nostamatta versionumeroa 1.11.1.
- **PR:n #12 tarkistus** – GitHub Pagesista luettujen tiedostojen `index.html`, `manifest.json` ja `sources/source-register.html` SHA-256-tarkistussummat vastasivat PR:n #12 julkaisua.

[PR #10](https://github.com/Frnit/quovadis/pull/10) suljettiin 2.1.2027 yhdistämättä, koska [PR #11](https://github.com/Frnit/quovadis/pull/11) oli jo yhtenäistänyt väitemerkinnät.

### Lainausluettelon ja lukuavun tarkistus jokaisessa julkaisussa

- [ ] Tarkista uudet ja muuttuneet sitaatit sekä referaatit taidon `qv-sitaatit` mukaan. Kysy, mitä lukija menettää, jos asian kertoo omin sanoin. Tarkista sanamuoto, asiayhteys, puhuja ja viite alkuperäislähteestä. Lisää luetteloon valitulle sitaatille suomenkielinen tausta (`data-quote-topic`) sekä tekijä ja lähdetieto (`data-quote-source`).
- [ ] Aja repon juuresta `python scripts/luettelo.py index.html`. Jos tulos on 1, päivitä työkopio komennolla `python scripts/luettelo.py index.html --write` ja tarkista uudelleen. Tulos 0 vahvistaa luettelon vastaavan merkintöjä. Tuloksella 2 selvitä virheen syy. Jos työkalua ei ole saatavilla, tarkista ja päivitä luettelo käsin ja kirjaa tämä julkaisuraporttiin.
- [ ] Tarkista H-, A-, P-, Y- ja J-merkinnät väite kerrallaan taidon `qv-vaitteet` mukaan. Kirjain tulee aina väitteen alkuun. Kun kappaleessa on yksi väitetyyppi, HTML-luokka riittää. Kun tyyppejä on useita, merkitse myös ensimmäinen väite ja kaikki vaihdot päähaaran lukuavun hyväksymällä tavalla, esimerkiksi `(H) Lähde kertoo… (P) Tästä seuraa…`. Käytä kappaleen ensimmäistä väitettä vastaavaa luokkaa. Jätä merkitsemätön jatko omaan kappaleeseensa. Älä käytä PR:n #10 `data-mark`-rakennetta.
- [ ] Tarkista väitemerkinnät, lukuavain sekä lähde- ja termiselitteet komennolla `python scripts/lukuapu.py index.html`. Korjaa mahdollinen luokkaristiriita käsin. Jos selitteet vaativat päivitystä, aja `python scripts/lukuapu.py index.html --write`. Aja lopuksi molemmat tarkistukset ilman kirjoitusvalitsinta. Kokeile muuttuneita viitteitä ja väitemerkintöjä hiirellä, näppäimistöllä ja kosketuksella myös julkaistulta sivulta.
- [ ] Aja `python -m unittest discover -s scripts`. Varmista, että ensimmäinen tekstimerkki vastaa luokkaa ja myöhempi merkki aloittaa virkkeen. Poikkeuksena on taulukon otsikkoteksti (`caption`). Tarkista myös, että lähteen tieto ja kirjoittajan päättely erottuvat lukijalle.
- [ ] Tarkista lukujärjestys, lähdenumerot ja linkit leipätekstiin myös puhelimen näytöllä. Säilytä vanhat ankkurit myös referaateissa. Päivitä julkaisun tarkistussummat lopuksi ja varmista luettelo julkaistulta sivulta.

## Aiemmat tilannekirjaukset

> **QV 1.11 julkaistu ja tarkistettu 1.1.2027.** [Artikkeli](https://frnit.github.io/quovadis/) · [Lähderekisteri](https://frnit.github.io/quovadis/sources/source-register.html) · [Päähaaran julkaisuversio fe1e9f1](https://github.com/Frnit/quovadis/commit/fe1e9f1bffe842afd74acab387002fb582ea10dc)

GitHub Pagesissa oli tuolloin versio `1.11-publication-approved`. [Lukijanäkymä, PR #3](https://github.com/Frnit/quovadis/pull/3) yhdistettiin päähaaraan ensin (`4dc368b`). [Versio 1.11, PR #4](https://github.com/Frnit/quovadis/pull/4) sisältää myös nämä muutokset (`f877f1c`). [PR #5](https://github.com/Frnit/quovadis/pull/5) täydensi lukijanäkymän kuvausta. [Zaporižžjan menetelmähuomautuksen](https://frnit.github.io/quovadis/#method-case-zaporizzja) lähteet ovat [68]–[71] (QV-SRC-072–075).

### Väitemerkinnät ja julkaisutarkistus 1.1.2027

[PR #6](https://github.com/Frnit/quovadis/pull/6) yhdistettiin päähaaraan klo 22.17 Suomen aikaa. Versionumero säilyi ennallaan. Avaruustarkennuksessa ja Zaporižžjan tapauksessa korjattiin yhteensä neljä luokkaa vastaamaan tekstin Y- ja J-merkintöjä. Kolmen kappaleryhmän merkinnät siirrettiin kunkin kappaleen alkuun. Myös tekstinsisäiset merkinnät saivat selitteet.

- GitHub Pages palautti kaikki 18 julkaisuluettelon tiedostoa ja etusivun HTTP-tilakoodilla 200. Tarkistussummat vastasivat päähaaraa. Sekä `luettelo.py` että `lukuapu.py` hyväksyivät julkaistun HTML-tiedoston.
- Chrome testattiin leveyksillä 320, 390, 768, 861, 1024, 1366 ja 1440 px. Artikkelin 479 sisäiselle linkille löytyi kohde. Kuvia ei puuttunut eikä sivu levinnyt näytön yli.
- Kaikki 52 laatikkoa ja 130 tekstinsisäistä merkintää avasivat oikean selitteen. Kaikkia viittä väitetyyppiä kokeiltiin hiirellä ja näppäimistöllä sekä Chromen kosketusemuloinnilla (320 px). Tulosteessa kirjaimet säilyvät. Myös 46 termipainiketta toimivat.
- Lukureitti, neljä ajatuskoetta, sanasto, julkaisutiedot, molemmat lainauslinkit ja tulostustyylit tarkistettiin 320, 390 ja 1366 pikselin leveyksillä. Kaikki 236 viitepainiketta avasivat esikatselun. Lähderekisterissä on 71 lähdettä. Tarkistus ei kattanut lähteiden ulkoisia sivustoja.

### Toimitusehdotukset toteutettu versiossa 1.11

- [x] [Hordiienkon toinen lausuma, kohta 4.8](https://frnit.github.io/quovadis/#lainaus-3). Suomenkielinen referaatti tuo esiin [haastattelussa](https://armyinform.com.ua/en/2026/10/02/inside-ukraines-middle-strike-strategy-innovation-drones-and-the-fight-deep-behind-russian-lines/) kuvatun yhteyden operatiiviseen liikkeeseen. Ankkuri, havaintomerkintä (H) ja viite [39] säilyivät. Luettelorivi poistui.
- [x] [Bronk ja Watling](https://frnit.github.io/quovadis/#lainaus-4). Taustaotsikko on nyt ”Maavoimien toiminta kesken SEAD/DEAD-kampanjan”. Sitaatti, ankkuri ja lähdetieto [7], s. 16 säilyivät.

[Lainausluettelon](https://frnit.github.io/quovadis/#luettelot) nostot ovat nyt [1](https://frnit.github.io/quovadis/#lainaus-1) ja [4](https://frnit.github.io/quovadis/#lainaus-4). Kohdat 2 ja 3 ovat referaatteja.


**Vertailukohta 1.10.1.** Taustoitettu luettelo otettiin käyttöön [versiossa 1.10.1](https://github.com/Frnit/quovadis/pull/2) [PR:n #1 työkalulla](https://github.com/Frnit/quovadis/pull/1). Luettelon linkit vievät kohtiin [1](https://frnit.github.io/quovadis/#lainaus-1), [3](https://frnit.github.io/quovadis/#lainaus-3) ja [4](https://frnit.github.io/quovadis/#lainaus-4). [Kohta 2](https://frnit.github.io/quovadis/#lainaus-2) on Farrellin arvion referaatti. Sen ankkuri säilyy ilman luetteloriviä. Valitse nostot aina tekstin perusteella.

> **QV 1.9 julkaistu 17.12.2026.** [Tutkimuskysymys](https://frnit.github.io/quovadis/#johdanto-kysymys) · [Kokoava johtopäätös](https://frnit.github.io/quovadis/#synthesis-conclusion) · [Menetelmäliite](https://frnit.github.io/quovadis/#lahteet-heading). Tagit 1.8 ja 1.9 odottavat GitHub-vientiä. Versioiden 1.8 ja 1.9 tiedot ovat tiedoston lopussa. Aiemmat päivätyt kirjaukset ovat julkaisuhistoriaa.

**USER DECISION:** Public author Ed Lahoe; no affiliation; © 2026 Ed Lahoe. Kaikki oikeudet pidätetään. Public status Julkaistu katselmointiversio. Views and conclusions are the author's unless explicitly stated otherwise.
**LATEST RECOVERED HISTORICAL DEPLOYMENT RECORD:** 15 September 2026 restore of the same approved September package, version retained as 1.5-publication-approved; release folder 1.5-publication-approved-september-2026. The earlier 7 September update remains its evidence/content history. Earlier 1.5 release retained for rollback.
Historical public URL: [oman palvelimen osoite] . Historical redirect: [lyhytosoite] . These are observed source-record URLs, not checked for current availability.
The later approved update added Swedish–Finnish rocket-artillery cooperation, technical coordinate-transfer possibility with appropriate limits, and maintenance/training effects on existing mass. Industrial cooperation was not presented as realised production or demonstrated joint SEAD/DEAD execution.
Sources [24]–[26] were added. The coordinate-transfer claim was attributed to Iltalehti's press-event report, because the supplied Yle article did not contain it.
Historical deployment reports successful checksums, responsive widths, JavaScript-disabled operation, five figures and A4 print checks. This migration has not reproduced those web checks.
The approved September TAR, source register, original checksum manifest, publication figures and editable masters are now preserved in [ASSET_REGISTER](ASSET_REGISTER.md). The separate briefing PPTX remains a gap. Local inner-package checksums passed; no current live-deployment validation is claimed.

## Historical 15 September restore
The recovered chat reports a missing old release path and a hidden/folded landing card. It restored the same approved 13-file September TAR, verified checksums and reported HTTP 200 routes. Historical release: `[palvelinkansio]/.releases/quovadis/1.5-publication-approved-september-2026`; live `[palvelinkansio]/quovadis` used a relative symlink. These are historical record claims, not an October inspection. No deployment was performed during migration.

---

## Handoff metadata

Generated:
2026-10-07

Source workspace:
[työtilan nimi jätetty pois julkisesta versiosta]

Migration destination:
Biglet/ChatGPT/AI-HANDOFF/

Confidence:
Mixed

Primary source material used:
- Existing QV baseline and deployment records retained from Pass 2.
- Original approved September TAR, two figure decks, v0.1 research package, v0.2 acceptance files and seam-paper records; ASSET_REGISTER.md.
- Korjaa Effectus-tekstin näkyvyys chat, historical 15 September 2026 restore; read 7 October 2026.

Known gaps:
- No current live server, operational capability, doctrine currency or native figure-rendering verification.
- Historical 12-slide briefing remains unrecovered. Six seam stress-test records, nine doctrine/glossary PDFs and an additional RUSI PDF are preserved in SUPPORTING_SOURCES_2026-10-07.zip; this does not establish a complete bibliography or recover unavailable AJP-3.6 material.

User review required:
Yes

---

## Korjausjulkaisu 21.11.2026

Julkaistu 21.11.2026 klo 14.45 (Europe/Helsinki): `1.5-publication-approved-november-2026`. Tekninen versio säilyy 1.5 (manifestin version `1.5-publication-approved`). Käyttäjän 21.11.2026 antama valtuutus kattoi korjauksen ja palvelinjulkaisun.

Live: [oman palvelimen osoite]

Uusi julkaisukansio: `[palvelinkansio]/.releases/quovadis/1.5-publication-approved-november-2026`.
Edellinen julkaisu säilyy muuttumattomana: `[palvelinkansio]/.releases/quovadis/1.5-publication-approved-september-2026`.
Live-linkki: `[palvelinkansio]/quovadis`, vaihdettu atomisesti suhteellisella symlinkillä.

Sisältömuutokset: main.css:n loppuun lisätty käyttäjän täsmällinen h4-marginaalikorjaus ja viisi PNG-kuvaa korvattu samoilla julkaisutiedostonimillä. Lisäksi vain manifest.json ja checksums.sha256 päivitetty. HTML, artikkeliteksti, lähteet, muut CSS-säännöt ja README_DEPLOY.md säilyivät tavutasolla samoina. Terminologiaa ja FIG-05-taulukon responsiivisuutta ei muutettu.

Lähtö-CSS tarkistettu HTTP:llä ja SSH:lla: 16 989 tavua, SHA-256 `a8883e8613b0f6c66bf79ebbff195ab19d7134b7dc03cd8829c809110449299e`.
Uusi main.css: 17 245 tavua, SHA-256 `7dfc8356a1c881f50123f4ea667a3aa01858c7378b8edd7063f9379981756f8a`. Alkuperäiset 16 989 tavua säilyvät koskemattomina; loppuun lisätty 256 tavun UTF-8-korjaus.

Kaikki kuvat ovat 3840 × 2160, PNG ja täysin läpinäkymättömiä. Koot ja summat täsmäävät kaikkiin käyttäjän viitearvoihin.

| Tiedosto | Tavua | SHA-256 |
|---|---:|---|
| fig-01-ase.png | 616 583 | `992ec11ebed705a75d549bf31d5a54c58f11cba23d63b04191e4559f2f6e60d6` |
| fig-02-riippuvuuden-kaantyminen.png | 560 037 | `de23626b46a07fcf601baba4e3a09f7c209e160e6d4a207c47775f827823e032` |
| fig-03-sensorista-vaikutukseen.png | 668 102 | `a611a3cc7afecefe8990159e97d962bf5eaea3ffeb6d40f08553b1488626a4a3` |
| fig-04-pace-resilienssi.png | 576 680 | `a1a9df4339894da46b9c32af8e5296df890d14a5632b8a2df7a6f547137b4f09` |
| fig-06-mahdollistajien-rajoitettu-saatavuus.png | 535 435 | `36ad90ac927e7d32085964b4d07565b55d6ef5a37622c0b717fb8ab6e43bbcb3` |

Tarkistukset:
- Lähtöjulkaisun ja uuden julkaisun tarkistussummat läpäisty. TAR-siirron SHA-256 varmistettu palvelimella.
- Tiedostoluettelo ennallaan: 13 tiedostoa. Tavutasolla muuttui vain kuusi sisältötiedostoa sekä manifesti ja tarkistussummat. Uudessa paketissa ei ole symlinkkejä.
- Julkisen live-URL:n main.css ja kaikki viisi kuvaa: HTTP 200, oikea koko ja SHA-256. Haut tehty yksilöllisellä query-parametrilla sekä Cache-Control/Pragma-otsakkeilla. CSS:n loppu vastaa täsmälleen pyydettyä korjausta.
- Headless-Chrome, avattu details.deep-analysis-disclosure: h4:n vasen ja oikea marginaali 16px leveydellä 1440px sekä 10.4px leveyksillä 560px ja 390px. Mitattu paikallispaketista ja live-palvelimen lähiverkko-osoitteesta [lähiverkko-osoite] . Selaimen välimuisti poistettu käytöstä.
- Julkisen IP-osoitteen suora Chrome-tarkistus jäi tekemättä: navigointi estyi virheellä net::ERR_BLOCKED_BY_CLIENT. Julkisen HTTP-osoitteen tiedostot varmennettiin erikseen. Ensimmäinen julkaisu palautettiin automaattisesti syyskuun versioon tämän tarkistusvirheen vuoksi; sama muuttumaton marraskuun paketti otettiin uudelleen käyttöön ja kaikki korvatulla selainreitillä tehdyt tarkistukset läpäisivät.
- Lopuksi palvelimen kaikki 12 checksums.sha256-riviä tarkistettu uudelleen ja vanhan julkaisukansion olemassaolo vahvistettu.
- Laajaa HTML-, lähde-, tulostus- tai FIG-05-responsiivisuustestausta ei tehty tässä rajatussa korjauksessa.

Julkaisupaketti: `1.5-publication-approved-november-2026.tar.gz`, SHA-256 `89f02f1dc9c8b116b730dec786f00e4d3f0ba6134010f366b65c593e76c98af7`.

Palautus palvelimella: varmista syyskuun kansion checksums.sha256, luo uusi väliaikainen symlinkki kohteeseen `.releases/quovadis/1.5-publication-approved-september-2026` samassa hakemistossa kuin live-linkki ja korvaa `[palvelinkansio]/quovadis` atomisesti os.replace- tai mv -T -operaatiolla. Säilytä molemmat julkaisukansiot. Varmista palautuksen jälkeen vanhan CSS:n koko ja SHA-256 sekä muut summat välimuistin ohittavalla HTTP-haulla. Valmis palautusskripti on paikallisen toimituksen tiedostossa `palautus.py`.


---

## Ensimmäinen GitHub Pages -migraatio 30.11.2026 — historia

Nykyinen hyväksytyn julkisen QV-version julkaisukanava: https://frnit.github.io/quovadis/ ; repository https://github.com/Frnit/quovadis (Public), main/root. Lähtöversio `1.5-publication-approved-november-2026`. Commit `53437fed0f5166e7dd467cee941e3466babc3066`; tag `1.5-publication-approved-november-2026`. Tulos PASS — julkaistu ja varmennettu.

Artikkelin HTML, lähderekisteri ja CSS säilyivät tavutasolla. Viiden PNG:n upotetut muokattavat draw.io-lähteet poistettiin pikselidataa muuttamatta; sisäisiä polkuja sisältävä README_DEPLOY.md jätettiin pois; manifesti ja summat päivitettiin ja .nojekyll lisättiin. Kaikki 14 verkkotiedostoa varmennettiin HTTPS 200- ja SHA-256-tarkistuksin. Näyttöleveydet 390/560/768/1440, FIG-05, kuvat, h4-marginaalit, JavaScriptitön käyttö ja 24-sivuinen A4-tulostus tarkastettiin. Konsolissa vain automaattisen favicon-pyynnön 404.

Biglet ja Drive säilyvät tutkimus- ja tuotantoympäristöinä; vanha Biglet-julkaisu, live-symlinkki ja dy.fi säilyivät koskemattomina. Luonnoksia tai uusia synteesejä ei julkaistu. Seuraava julkaisu vaatii käyttäjän julkaisuhyväksynnän, uuden version/tagin, julkisuustarkastuksen ja summa- sekä selaintestit. Palautus myöhemmästä versiosta: uusi main-commit, joka palauttaa tämän tagin julkisen tiedostopuun; ei force-pushia. Tarkat tiedostot, summat, muutokset ja menettely: MIGRATION_LOG.md samassa QV-kansiossa.


---

## Historiallinen julkaisu favicon-korjauksen jälkeen — 30.11.2026

Tämä tietue korvaa yllä olevan ensimmäisen Pages-migraation tietueen nykytilan osalta; aiemmat julkaisutiedot säilyvät historiana.

- Julkaisu: https://frnit.github.io/quovadis/
- Repository: https://github.com/Frnit/quovadis (Public); GitHub Pages, main-haaran juuri, HTTPS.
- Hyväksytty sisältöpohja: `1.5-publication-approved-november-2026` (21.11.2026); favicon on käyttäjän 30.11.2026 pyytämä tekninen korjaus.
- Julkaistu commit: `e30ce0d790450e546bd8fc625123ecf97762e663`.
- Nykyinen Git-tag ja palautuspiste: `1.5-publication-approved-november-2026-pages-favicon`.
- Tulos: **PASS — julkaistu ja varmennettu.** GitHubin main-haara ja valmistunut Pages-build tarkistettiin tämän tilapäivityksen yhteydessä; molemmat osoittavat yllä olevaan commitiin.

Pääsivu ja lähderekisteri viittaavat paikalliseen `assets/favicon.svg`-tiedostoon. Julkaisussa on nyt 15 tiedostoa. Favicon palauttaa HTTPS 200:n ja MIME-tyypin image/svg+xml; edellinen automaattisen favicon-pyynnön 404 on korjattu. Korjauksen jälkeen kaikki 15 verkkotiedostoa varmennettiin HTTP 200- ja SHA-256-tarkistuksin, eikä Chromen lokiin tullut virheitä. Samassa ajossa toistettiin näyttöleveydet 390/560/768/1440, viiden kuvan, FIG-05:n, h4-marginaalien ja JavaScriptittömän käytön tarkistukset. Paikalliset 147 linkki-, resurssi- ja ankkuriviittausta täsmäsivät.

Artikkelin ja lähderekisterin tekstisisältö, molemmat CSS:t ja viisi julkaisukuvaa säilyivät favicon-korjauksessa muuttumattomina. HTML-tiedostojen tavut ja summat muuttuivat head-osan icon-linkkien vuoksi; manifestiin lisättiin favicon, ja manifestin sekä tarkistussummatiedoston rivinvaihdot normalisoitiin LF:ksi. Uudet summat, tekniset muutokset ja testitulokset on kirjattu [MIGRATION_LOG.md:hen](MIGRATION_LOG.md), kohtaan “Favicon-korjaus 30.11.2026 — nykyinen Pages-versio”.

Palautus myöhemmästä versiosta: palauta tämän favicon-korjauksen tagin julkinen tiedostopuu uudella main-commitilla; varmista Pages-build, HTTPS ja summat. Tageja ei siirretä eikä force-pushia käytetä. Bigletin vanha julkaisu ja palvelinasetukset säilyvät ennallaan. Uudet tekstiversiot vaativat käyttäjän erillisen julkaisuhyväksynnän.

---

## Julkaisu 1.6 — 1.12.2026

**PASS — julkaistu ja varmennettu.** Kirjauksen pohja: Codexin toteuttama ja testaama julkaisu; käyttäjän “Vaihe 2 hyväksytty” -valtuutus 1.12.2026. Codex tallensi merkinnän 1.12.2026 käyttäjän toimeksiannosta samaan Drive-tiedostoon aiemman historian säilyttäen.

**Tavoitepäivä:** 1.12.2026. **Toteutunut julkaisupäivä:** 1.12.2026, Europe/Helsinki. Tavoite ja toteutuma ovat samat, mutta ne on kirjattu erikseen. GitHub Pagesin build valmistui 01.12.2026 klo 01.41.00 ja Bigletin live-linkki vaihdettiin 01.12.2026 klo 01.41.43 Suomen aikaa. HTTP:n GMT-ajat ovat 30.11.2026 vastaavina UTC-aikoina.

**Pääosoite vaihtui GitHub Pagesiin 30.11.2026:** https://frnit.github.io/quovadis/ . Repository on https://github.com/Frnit/quovadis (Public), julkaisu main-haaran juuresta. Oma palvelin [oman palvelimen osoite] toimii samalla paketilla rinnakkaiskopiona; lähiverkkoreitti [lähiverkko-osoite] .

**Julkaisun nimi:** `1.6-publication-approved-december-2026`. **Versio:** `1.6-publication-approved`. Versio nostettiin 1.5:stä 1.6:een, koska julkaisu sisältää uutta sisältöä, eikä ole pelkkä korjausjulkaisu.

**Commit:** [`6f2c10223852d509a60a2b323362c01fca5162a4`](https://github.com/Frnit/quovadis/commit/6f2c10223852d509a60a2b323362c01fca5162a4). **Git-tag:** [`1.6-publication-approved-december-2026`](https://github.com/Frnit/quovadis/tree/1.6-publication-approved-december-2026). Commit-viesti: “QV 1.6-publication-approved-december-2026: synteesit, middle strike, menetelmähuomautus, FIG-07, toiminnanvapaus, taulukot”. Työhaara yhdistettiin mainiin fast-forwardina; historiaa ei kirjoitettu uudelleen.

### Sisältö

Julkaisu lisää siltaosion “Ajattelun kehitys versiossa 1.6”, synteesit 1 ja 2 omina osioinaan, synteesin 2 middle strike -kohdan 4.8 ja ikkunakäsitteen yleistyksen kohdassa 5.1, menetelmähuomautuksen “Ukrainan sota caseaineistona”, lähteet [27]–[44] sekä FIG-07:n “Kantama vai tarkoitus”. Lähderekisterissä on nyt 44 lähdettä. FIG-MS-02 säilyy tutkimusaineistona eikä kuulu julkaisuun.

Vanhojen artikkeliosioiden termi yhtenäistettiin muotoon toiminnanvapaus (20 korvausta), ja niiden taulukoihin lisättiin data-label-attribuutit. Responsiiviset taulukot mahtuvat palstaan ja näkyvät puhelimessa kortteina. Päivityspäivä ja versiomerkinnät päivitettiin. Olemassa olevat viisi PNG:tä, favicon, print.css ja README-tiedostot säilyivät GitHubin 1.5-favicon-versioon nähden tavutasolla. Vaiheessa 1 hyväksytyt kaksi ARIA-roolia, kuvatekstin rajattu tulostussääntö ja FIG-07:n häviötön kahden reunapikselin rajaus säilyvät. Uusia CSS-luokkia ei lisätty.

Vaiheen 1 manifestin FIG-07-toistomerkinnät korjattiin ennen julkaisucommitia; manifestissa on 16 yksilöllistä tiedostoa. Vain manifesti ja checksums.sha256 muuttuivat hyväksyttyyn vaiheen 1 pakettiin nähden. Lopullisen tar.gz-paketin SHA-256 on `8eb4c9aea59affcf44d5d4695c39b0574208684c9a980e636936800cd057187a`.

### Julkaisu ja varmistukset

Sama commitin tiedostojoukko julkaistiin GitHub Pagesiin ja Bigletin kansioon `[palvelinkansio]/.releases/quovadis/1.6-publication-approved-december-2026`. Live-linkki vaihdettiin atomisesti suhteellisella symlinkillä. Syyskuun ja marraskuun aiemmat julkaisukansiot säilyvät.

Kaikki 16 tiedostoa varmennettiin erikseen GitHub Pagesista, Bigletin julkisesta osoitteesta ja lähiverkosta: HTTP 200 ja julkaisucommitia vastaava SHA-256. Checksums.sha256:n 15 riviä täsmäävät; summatiedoston oma summa on `613b87817a5f1adc06e7f0ba8d4e7a5cba9fe0dcf2338334d05a432b831ab8f2`. Versiolukittu [tarkistussummatiedosto](https://github.com/Frnit/quovadis/blob/6f2c10223852d509a60a2b323362c01fca5162a4/checksums.sha256) ja [manifesti](https://github.com/Frnit/quovadis/blob/6f2c10223852d509a60a2b323362c01fca5162a4/manifest.json) säilyvät Gitissä.

Julkaistujen HTML-tiedostojen validointi läpäisi ilman virheitä. Rc2:n 137 tekstilohkoa/taulukkoa, vanhan tekstin rajattu diff, sisäiset linkit ja ankkurit, lähteet, otsikkohierarkia, 0 vanhaa termimuotoa, 22 toiminnanvapau-vartaloa, kuusi versionumerokenttää, kolme index-päiväystä, kuusi PNG:tä ja FIG-05-taulukko tarkistettiin. Leveydet 390, 560, 768, 1024, 1280, 1440 ja 1920 px läpäisivät: ei sivun eikä taulukkokääreiden vaakavieritystä, mobiilikortit toimivat ja h4-marginaalit täsmäävät. JavaScriptitön käyttö sekä konsoli ja CSP läpäisivät. A4-tulosteet: Chrome 39 sivua, Firefox 38; kuvat, taulukot ja uudet osiot tulostuvat ehjinä. Julkinen IP testattiin Firefoxilla, koska Chromium-selaimet estivät sen paikallisesti; GitHub ja lähiverkko testattiin Chromella.

GitHub Pages lähettää normaalisti `Cache-Control: max-age=600`; sitä ei muutettu. Bigletin /quovadis-polulle lisättiin `Cache-Control: no-cache`, ja Last-Modified säilyi. HTML-, CSS- ja kuvavastaukset sekä kaikkien 16 tiedoston If-Modified-Since → 304 tarkistettiin molemmista Biglet-reiteistä. Last-Modified vastaa tämän julkaisun koonti-/live-vaihtohetkeä.

Palvelinskriptin `[palvelinskripti]` varmuuskopio ennen otsakemuutosta: `[palvelinskriptin varmuuskopio]`. Otsakemuutos testattiin erikseen, ja käyttäjä käynnisti `[palvelinpalvelu]`-palvelun ylläpitäjän oikeuksilla uudelleen.

### Muuttuneet ja lisätyt tiedostot

| Tiedosto | Muutos | Tavua | SHA-256 |
|---|---|---:|---|
| index.html | Muutettu | 140509 | `1281b17d6b3b243fd771712de05bb232672a49e74a6077156f76cf4d5cef597e` |
| sources/source-register.html | Muutettu | 26483 | `e290b86ae607dd4bb67232854d2e16eaf643203e79d9ff265a0d33a3a4d0ea26` |
| assets/css/main.css | Muutettu | 18710 | `e1eef26c8f8a2a1d73a1cef79357ad58d6a55ee3144ccd851d8deb5010ae7290` |
| manifest.json | Muutettu | 1262 | `1534e65737138b6a019ab6332af3b300c42170be33b3c689a361f96ac108485e` |
| checksums.sha256 | Muutettu | 1427 | `613b87817a5f1adc06e7f0ba8d4e7a5cba9fe0dcf2338334d05a432b831ab8f2` |
| assets/figures/fig-07-kantama-vai-tarkoitus.png | Lisätty | 1319834 | `6725eafd27cd6fa08a50fd01ad3682746dd6581bb9175866f85f01bd870d5cbf` |


### Palautus ja avoimet lähdesaatavuudet

Palautusta ei tarvittu. GitHub-palautus tehdään uudella revert-commitilla: `git revert --no-edit 6f2c10223852d509a60a2b323362c01fca5162a4` ja `git push origin main`; odota revert-commitin Pages-build `built` ja varmista 1.5-favicon-version julkiset summat. Bigletissä live-linkki palautetaan atomisesti kohteeseen `.releases/quovadis/1.5-publication-approved-november-2026` vanhan paketin summat ensin varmistaen. Otsakemuutos palautetaan varmuuskopiosta vain, jos se aiheuttaa virheen. Ei force-pushia eikä aiempien julkaisukansioiden poistamista.

Vaiheen 1 tiedossa olleet ulkoiset lähdesaatavuudet säilyvät: [32] palautti 404:n ja [37] esti automaattisen haun 403:lla. Linkit säilytettiin käyttäjän hyväksymän rc2:n mukaisina. Julkaisun omien resurssien ja sisäisten viitteiden tarkistukset läpäisivät.

## 16.12.2026 | QV 1.7 | [Nato minus US avaruudessa etenee](https://frnit.github.io/quovadis/#us-minus-space-heading)

Julkaisu GitHub Pagesissa käyttäjän ilmoituksen mukaan. GitHubista tarkistettu [julkaisucommit dfa5030](https://github.com/Frnit/quovadis/commit/dfa5030d44d8d24a0ec6a669d640a1881093d9c5) ja sen index.html. Git-tagi `1.7-publication-approved-december-2026` puuttui tarkistuksessa. Bigletin rinnakkaiskopio odottaa päivitystä.

Julkaisun sisältöön kuuluvat stressitestin lisäys, vertailutaulukko ja lähteet [45]–[57]. Commitin mukaan myös manifesti ja tarkistussummat päivitettiin.

### Viimeistely Bigletissä (avoin)

Tarkista Frnit/quovadis-kloonissa origin ja nouda main. Luo vain puuttuva tagi komennolla `git push origin dfa5030d44d8d24a0ec6a669d640a1881093d9c5:refs/tags/1.7-publication-approved-december-2026`. Tarkista kohde komennolla `git ls-remote origin refs/tags/1.7-publication-approved-december-2026`. Älä siirrä olemassa olevaa tagia.

Vie saman commitin julkaisutiedostot uuteen kansioon `[palvelinkansio]/.releases/quovadis/1.7-publication-approved-december-2026`. Tarkista manifesti, `sha256sum -c checksums.sha256`, versio ja ankkuri us-minus-space-heading. Varmista nykyinen live-linkki ja säilytä sen kohde. Vaihda quovadis-linkki atomisesti suhteelliseen kohteeseen. Vertaa julkisen ja paikallisen kopion tiedostoja julkaisuun. Virhetilanteessa palauta edellinen varmennettu linkkikohde atomisesti. Kirjaa toteuma vasta tarkistusten jälkeen.

## 17.12.2026 | QV 1.8 ja 1.9 | Julkaisut ja tagien tila

[GitHub Pagesin](https://frnit.github.io/quovadis/) tarkistettu versio on **1.9**. Molemmissa manifesteissa tila on `published-review` ja muokkauspäivä 17.12.2026. Versiot seuraavat toisiaan suoraan järjestyksessä 1.7, 1.8 ja 1.9.

| Versio | Julkaisun Git-tunniste | Manifestin mukainen tagi |
| --- | --- | --- |
| [1.8](https://frnit.github.io/quovadis/#development-1-8) | [03ab18f354c322a82eb4b44bb595ab2ae3bfb627](https://github.com/Frnit/quovadis/commit/03ab18f354c322a82eb4b44bb595ab2ae3bfb627) | `1.8-publication-approved-december-2026` |
| [1.9](https://frnit.github.io/quovadis/#development-1-9) | [4756542e3a02aeb360d8756f22584e39f01269c4](https://github.com/Frnit/quovadis/commit/4756542e3a02aeb360d8756f22584e39f01269c4) | `1.9-publication-approved-december-2026` |

### Julkaisuista varmennettu

- **1.8** lisäsi [johdannon](https://frnit.github.io/quovadis/#johdanto), tutkimusasetelman, menetelmän, tapausvalinnat, tekoälyn käytön ja rajaukset.
- **1.9** lisäsi [tutkimuskysymyksen](https://frnit.github.io/quovadis/#johdanto-kysymys) ja [nelirivisen taulukon](https://frnit.github.io/quovadis/#QV-INTRO-TABLE-01), [kokoavan johtopäätöksen](https://frnit.github.io/quovadis/#synthesis-conclusion), näkyvät H/A/P/Y/J-merkinnät sekä [menetelmäliitteen](https://frnit.github.io/quovadis/#lahteet-heading) seitsemän rivin [seurantalokilla](https://frnit.github.io/quovadis/#method-live). Nämä tarkistettiin myös julkaistulta sivulta.
- Kummankin version 16 tiedostoa vastaavat manifestia. Kaikki 15 tiedostokohtaista SHA-256-tarkistusta läpäistiin kummassakin versiossa. Kaikille sisäisille ankkurilinkeille löytyi kohde eikä tunnisteissa ollut kaksoiskappaleita. Lähteitä on 57. Erillisen rekisterin versiomerkintä ja päiväys ovat edelleen 1.7 ja 16.12.2026.

| Versio | Tiedoston `checksums.sha256` oma SHA-256 |
| --- | --- |
| 1.8 | `a6b866d4bce1340793a4cffecb6d76523872dfab05a43009839c6ff014cab5ba` |
| 1.9 | `50bb29bf7e40726d5782af988a396261d57989790122136264e1a213f5cc2db0` |

### Tagit 17.12.2026 tarkistushetkellä

Molemmat annotoidut tagit on luotu ja kohdistus tarkistettu paikallisessa työkopiossa. **GitHub-vienti on avoin.** Git-yhteydestä puuttui kirjoitukseen tarvittava kirjautuminen. GitHubin tagiluettelossa kumpaakaan tagia ei näkynyt tarkistuksessa. Käytä yllä olevia SHA-tunnisteita, kunnes vienti on varmennettu.

Vie ainoastaan puuttuvat 1.8- ja 1.9-tagit Frnit/quovadis-repositorioon. Tarkista kummankin tagin kohde komennolla `git ls-remote origin 'refs/tags/1.[89]-publication-approved-december-2026*'`. Annotoidun tagin `^{}`-rivin tulee vastata taulukkoa. Jos aiempi tagi osoittaa eri versioon, keskeytä siirtämättä sitä.

Tämä kirjaus ei muuta päähaaraa, julkaisutiedostoja, tagia 1.7 tai Bigletin rinnakkaiskopiota. Edellisen 1.7-kirjauksen asennusohje koskee vain kyseistä versiota.
