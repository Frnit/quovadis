# Quo Vadis: projektin tila

**Tämä on QV:n ainoa ylläpidettävä nykytilasivu.** Lue se ennen työtä. Päivitetty 2.1.2027.

Hakemistossa ovat projektin päätökset, termit, lähdehuomiot ja julkaisuhistoria. Ne siirrettiin tänne Google Drivesta 2.1.2027 (Eetun päätös), jotta kaikki tekoälypalvelut lukevat saman version eikä tekstiä tarvitse kopioida.

## Nykyinen julkaisu

- **QV 1.12**, julkaistu 2.1.2027: [artikkeli](https://frnit.github.io/quovadis/), [tapausesimerkki avokadoista](https://frnit.github.io/quovadis/avokadot/), [lähderekisteri](https://frnit.github.io/quovadis/sources/source-register.html)
- [PR #14](https://github.com/Frnit/quovadis/pull/14), yhdistämiscommit [580180c](https://github.com/Frnit/quovadis/commit/580180c)
- Seuraava vapaa lähdenumero pääartikkelissa on **[77]** ja rekisteritunnus **QV-SRC-098**. Avokadosivulla on oma numerointi [1]–[17].

## Avoimet asiat

- [ ] **1.4.2027:** tarkista viranomaislähteestä, siirtyikö Suomen satelliittijärjestelmän operointivastuu Iceyeltä Puolustusvoimille. Jos vahvistusta ei ole, pidä siirto suunnitelmana.
- [ ] **Vuosaaren tiereitti** Hakkilan lähikartassa: tarkista QGIS-projektissa. Lähikarttaa ei ole julkaistu.
- [ ] **Laki 408/2007:** tarkista ajantasainen sanamuoto Finlexistä. Teksti nojaa 1.4.2023 voimaan tulleeseen muutokseen (EV 322/2022 vp).
- [ ] **Maerskin tuontihinnasto** luettiin lokakuussa 2026 tallennetusta versiosta. Tarkista, onko hinnasto muuttunut.
- [ ] **Git-tagit:** repossa on 2.1.2027 vain tagit 1.11.2, 1.6 ja kaksi 1.5-tagia. Versioiden 1.7–1.11.1 ja 1.12 tagit puuttuvat.
- [ ] **Oman palvelimen rinnakkaiskopio:** päivitystä ei ole kirjattu version 1.6 jälkeen.

Tutkimuskysymykset ovat tiedostoissa [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) ja [RESEARCH_BRANCHES.md](RESEARCH_BRANCHES.md). Kirjoitusaiheet ja luonnokset ovat Drivessä: [QV — jatkotehtävät ja kirjoitusaiheet](https://docs.google.com/document/d/1lNC1Gtmw-57peARMmC0V3yw4FD4iDLqqRTCkomH8YOE/edit) (vaatii käyttöoikeuden).

## Tiedostot

| Tiedosto | Sisältö | Milloin päivitetään |
| --- | --- | --- |
| README.md | Nykytila ja avoimet asiat | Joka julkaisussa ja kun avoin asia muuttuu |
| [PUBLICATION_STATE.md](PUBLICATION_STATE.md) | Julkaisuhistoria ja julkaisun tarkistuslista | Joka julkaisussa |
| [DECISIONS.md](DECISIONS.md) | Päätökset perusteluineen | Kun Eetu päättää asiasta |
| [TERMINOLOGY.md](TERMINOLOGY.md) | Termit ja niiden käyttöohjeet | Kun termi lisätään tai muuttuu |
| [SOURCES.md](SOURCES.md) | Lähteiden käyttörajat ja avoimet lähdekysymykset | Kun lähteen käytöstä on huomautettavaa |
| [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md), [RESEARCH_BRANCHES.md](RESEARCH_BRANCHES.md) | Tutkimuskysymykset ja jatkotutkimus | Kun kysymys avataan tai ratkeaa |
| [PROMPTS_AND_WORKFLOWS.md](PROMPTS_AND_WORKFLOWS.md) | Toistuvat työtavat | Tarvittaessa |
| [PROJECT_STATE.md](PROJECT_STATE.md), [VISUALS.md](VISUALS.md), [ASSET_REGISTER.md](ASSET_REGISTER.md), [MIGRATION_LOG.md](MIGRATION_LOG.md) | Historia | Ei ylläpidetä nykytilana |

Lähteiden täydellinen luettelo on [`sources/source-register.html`](../sources/source-register.html). Sitä ei kopioida tänne.

## Päivitystapa

1. Se, joka muuttaa artikkelia, päivittää nämä tiedostot **samassa PR:ssä**. Erillisiä kopioitavia päivitystekstejä ei enää tehdä.
2. Uusi kirjaus tulee tiedoston alkuun päivämäärällä. Vanhoja kirjauksia ei kirjoiteta uudelleen.
3. PR:n yhdistäminen mainiin julkaisee muutoksen heti. Siihen tarvitaan Eetun lupa.
4. Drivessä olevat vanhat kopiot ovat arkistoa 2.1.2027 alkaen. Luonnokset, aineistot ja muokattavat kuvalähteet pysyvät Drivessä.

**Repo on julkinen.** Älä kirjoita tänne palvelinpolkuja, IP-osoitteita, tunnuksia, henkilötietoja tai muuta aineistoa, joka ei kuulu julkisuuteen. Siirrossa tällaiset kohdat korvattiin hakasulkeilla, esimerkiksi `[palvelinkansio]`. Alkuperäiset muodot ovat Driven arkistossa.
