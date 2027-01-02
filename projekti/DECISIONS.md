# Settled decisions

## Päätökset 2.1.2027: projektitiedostot ja QV 1.12

- **2.1.2027 · Ed: nimi julkisessa repossa.** Kirjoittajasta käytetään nimeä Ed. Tekijätiedoissa ja tekijänoikeusriveillä on koko nimi Ed Lahoe. Sama koskee PR-kuvauksia ja commit-viestejä.
- **2.1.2027 · Ed: projektitiedostot siirretään GitHubiin.** Päätökset, projektin tila ja termit ylläpidetään hakemistossa `projekti/` ja päivitetään samassa PR:ssä kuin teksti. Tämä korvaa aiemman työnjaon, jossa ChatGPT päivitti tiedostot Drivessä ja Ed välitti muutokset. Päätös koskee vain QV:tä, ei muita Biglet-projekteja.
- **2.1.2027 · Ed: QV 1.12 julkaistaan.** Avokadoesimerkki saa oman sivun. [PR #14](https://github.com/Frnit/quovadis/pull/14).
- **2.1.2027 · Ed: kaikki kartat tehdään QGIS:llä.** Peruste on sama kuin draw.io-kuvissa: hallusinaatiovirheiden minimointi.

### Täydennys: versioiden 1.9.1–1.11.1 päätökset

- **18.12.2026 · Ed:** versio 1.9.1 julkaistaan. Riippuvuusjohtopäätös on ehdollinen: omistus, käyttöoikeus ja priorisointivalta ovat eri asioita. Ulkomaisten ratkaisujen korvattavuutta ei ole osoitettu.
- **1.1.2027 · Ed:** neljä lainausta taustoitetaan (1.10.1), ja kulutusmukaelma lisätään artikkeliin (1.11.1). Sanonta on suomenkielinen mukaelma, ei sitaatti.

## Julkaisupäätökset 1.–2.1.2027

- **2.1.2027 · Ed** – Yhdistetään [PR #13](https://github.com/Frnit/quovadis/pull/13) ja tarkistetaan julkinen sivusto. Toteutettu commitissa [1ac116f](https://github.com/Frnit/quovadis/commit/1ac116fb8ecab187dcc0cb38dca6b44edf315f0b) ja varmennettu GitHub Pagesista. Versio säilyi numerossa 1.11.2. Tagi [1.11.2](https://github.com/Frnit/quovadis/tree/1.11.2) jäi alkuperäiseen committiin [1b097a3](https://github.com/Frnit/quovadis/commit/1b097a3937f3d3cee58d17297ed47d0cedbced5b).
- **Väitemerkintöjen tarkistus** – PR:n #11 merkintätapa säilyy. Kun tekstissä on väitemerkkejä, ensimmäisen on vastattava elementin luokkaa ja oltava tekstin alussa. Myöhempi merkki aloittaa uuden virkkeen. Taulukon otsikkotekstissä (`caption`) voidaan merkitä eri osat erikseen. Lukuapu valvoo rakennetta, kirjoittaja ratkaisee väitteiden lajin ja rajat.
- **2.1.2027 · Ed** – [PR #10](https://github.com/Frnit/quovadis/pull/10) suljettiin 2.1.2027 yhdistämättä, koska [PR #11](https://github.com/Frnit/quovadis/pull/11) oli jo yhtenäistänyt väitemerkinnät. [Git-tagi 1.11.2](https://github.com/Frnit/quovadis/tree/1.11.2) luotiin [commitille 1b097a3](https://github.com/Frnit/quovadis/commit/1b097a3937f3d3cee58d17297ed47d0cedbced5b). Tagin kohde ja PR:n sulkeminen tarkistettiin GitHubista.
- **2.1.2027 · Ed** – Julkaistaan [PR #12](https://github.com/Frnit/quovadis/pull/12) versiona **1.11.2**. Muutos koskee Suomen satelliittitietoja, vertailutaulukkoa, johtopäätöstä ja seurantalokia. Päätös toteutui [päähaaran commitissa 1b097a3](https://github.com/Frnit/quovadis/commit/1b097a3937f3d3cee58d17297ed47d0cedbced5b).
- **1.1.2027 · Ed** – Julkaistaan PR:t #8, #9 ja #11 ilman versionumeron nostoa. [PR #8](https://github.com/Frnit/quovadis/pull/8) korjasi syventävän stressitestin väitemerkintöjä, [PR #9](https://github.com/Frnit/quovadis/pull/9) yhtenäisti SAR-termin ja [PR #11](https://github.com/Frnit/quovadis/pull/11) siirsi kehystetyt H/A/P/Y/J-merkinnät väitteiden alkuun.
- **Merkinnän paikka** – Kirjoita H, A, P, Y tai J väitteen alkuun. Merkintä ulottuu seuraavaan merkintään tai kappaleen loppuun. Jos merkitsemätön teksti jatkuu väitteen jälkeen, erota se omaksi kappaleekseen.

## Aiemmat kirjaukset

> **QV 1.9 julkaistu 17.12.2026.** [Tutkimuskysymys](https://frnit.github.io/quovadis/#johdanto-kysymys) · [Kokoava johtopäätös](https://frnit.github.io/quovadis/#synthesis-conclusion) · [Menetelmäliite](https://frnit.github.io/quovadis/#lahteet-heading). Versioiden 1.8 ja 1.9 tiedot ovat tiedoston lopussa. Aiemmat päivätyt kirjaukset ovat julkaisuhistoriaa.

These records preserve decisions recovered from the baseline and later approved update. Dates are source-record dates unless stated otherwise. Current remote deployment was not checked.

## Decision: Approved publication baseline

Date:
2026-09-06

Decision:
Use 1.5-publication-approved for approved article structure and wording.

Reason:
The baseline audit records all 17 argument elements and no substantive restoration requirement.

Implications:
Do not reopen earlier editorial/structural work as unfinished.

Reopen only if:
New evidence affecting a specified proposition or explicit author direction.

Evidence/source:
baseline_summary.md; qv_context_freeze.md

## Decision: September evidence update retains 1.5

**Historical / later scope superseded:** This September decision remains the record of that release. For subsequent releases, “Version policy: 1.6” (2026-11-30) limits retained-version suffix releases to corrections without new content. The original decision text below is preserved.

Date:
2026-09-07

Decision:
Retain technical version 1.5; incorporate the approved narrow update and three added sources. Release suffix identifies the deployment.

Reason:
User approved targeted September evidence changes without a 1.6 release.

Implications:
The 23-source baseline audit predates the 26-source updated publication record.

Reopen only if:
An explicit later publication/version decision.

Evidence/source:
Biglet chat deployment result; local publication/source register

## Decision: Reciprocity and relationship distinctions

Date:
2026-09-06

Decision:
Treat reciprocal support as old but important. Separate formal command, supported/supporting relationship, support priority, allocation and authority.

Reason:
The argument concerns timely, valuable and repeated allocation, not a new discovery of reciprocal support.

Implications:
A priority change does not grant authority or change ROE.

Reopen only if:
New authoritative evidence or author instruction changing the precise proposition.

Evidence/source:
qv_context_freeze.md

## Decision: Ukraine transfer boundary

Date:
2026-09-06

Decision:
Use Ukraine as observation/constraint/question, not proof of the Northern European solution.

Reason:
Cases differ; candidate mechanisms require regional tests.

Implications:
Keep observation, proposed mechanism and regional validation separate.

Reopen only if:
New case-specific evidence.

Evidence/source:
qv_argument_baseline.md; qv_context_freeze.md

## Decision: Author framework and conditional scarcity

Date:
2026-09-06

Decision:
ASE and effectus coniunctus remain author constructs. Regeneration is within Endurance; both scarcity propagation and relief remain conditional.

Reason:
Baseline explicitly distinguishes author analysis from NATO doctrine.

Implications:
No invented operational score, multiplier or guaranteed integration benefit.

Reopen only if:
A validated model or explicit author revision.

Evidence/source:
qv_context_freeze.md

## Decision: Targeting figure and source roles

Date:
2026-09-06

Decision:
Keep FIG-03 as the author's eleven-function illustration, with F2T2E2A as comparator. [15] supports targeting processes; [20] supports ISR distinctions.

Reason:
The diagram decomposes failure mechanisms without claiming NATO process authority.

Implications:
No unsupported slowest-stage ranking or enlargement of JISR's source role.

Reopen only if:
Empirical evidence or controlling doctrine requiring a precise change.

Evidence/source:
qv_argument_baseline.md; qv_source_baseline.md

## Decision: PACE scope

Date:
2026-09-06

Decision:
Use PACE within communications/CIS/digital resilience; any extension to the entire effect chain is an author analogy.

Reason:
A backup connection cannot supply engagement authority, target confidence, weapons, ammunition or deconfliction.

Implications:
No 'authority PACE' doctrinal category.

Reopen only if:
Verified controlling doctrine or explicit author change.

Evidence/source:
qv_context_freeze.md

## Decision: Stress-test boundaries

Date:
2026-09-06

Decision:
Preserve selected-enabler-access stress rather than a political US-minus prediction. D+ bins are analytical windows.

Reason:
Source mechanisms do not establish exact timelines or political behaviour.

Implications:
Keep optional stress test separate from the central thesis.

Reopen only if:
Validated temporal evidence or a new explicit scenario definition.

Evidence/source:
qv_context_freeze.md

## Decision: Source authority and public bibliography

Date:
2026-09-06

Decision:
Separate NATO doctrine, national doctrine, policy, official concepts, professional analysis and independent research. Internal syntheses stay outside the public bibliography.

Reason:
Authority level and supported proposition differ.

Implications:
Earlier public numbering after [10] must not be confused with canonical IDs.

Reopen only if:
Source architecture explicitly revised by the author.

Evidence/source:
qv_source_baseline.md

## Decision: Publication identity and rights

Date:
2026-09-06

Decision:
Use Ed Lahoe, no affiliation, year 2026, Julkaistu katselmointiversio and all-rights-reserved text. No inferred rank/employer/endorsement.

Reason:
Explicit user publication variables.

Implications:
No invented Creative Commons license or definitive/final status.

Reopen only if:
Explicit new user metadata.

Evidence/source:
Biglet chat publication approval request

## Decision: Current public figure set

**Historical / source superseded:** the PPTX/master-slide production source below was superseded by [Figure production: draw.io](#decision-figure-production-drawio), dated 2026-11-21 and confirmed 2026-11-22. The original decision text is retained as history. FIG-05 remains an HTML table.

Date:
2026-09-06

Decision:
Keep FIG-01/02/03/04/06 as PNGs from master slides 1/2/3/5/7. FIG-05 is the article's HTML table.

Reason:
Current publication manifest and figure audit.

Implications:
Master-only slides do not imply missing publication figures.

Reopen only if:
Explicit new figure/publication design decision.

Evidence/source:
qv_figure_baseline.md

## Decision: Keep removed acronym/glossary choices resolved

Date:
2026-09-06 (baseline freeze record; original selection dates not recovered)

Decision:
Retain ISR where supported; do not restore unneeded ISTAR glossary rows. Keep F2T2E2A, including Exploit, rather than treating F2T2EA as interchangeable.

Reason:
The source architecture records the narrower supported use and current chosen form. Do not invent additional original rationale.

Implications:
Do not launch source searches merely to refill removed terms. The missing first-use expansion is a reader-aid issue, not an unresolved acronym selection.

Reopen only if:
An actual new substantive term requirement or verified controlling doctrine changes the need.

Evidence/source:
qv_context_freeze.md and qv_terminology_baseline.md.

## Decision: Bound DEAD and professional-publication authority

Date:
2026-09-06 (baseline freeze)

Decision:
Keep DEAD as professional/analytical usage with the article's caveat; do not present it as a separately defined current AJP-3.3 NATO task term or use AFDP as controlling NATO authority. JAPCC/RUSI/CSIS are not NATO-approved doctrine/policy.

Reason:
Source authority and exact supported role differ.

Implications:
Keep national doctrine, professional analysis and NATO doctrine distinct even when they discuss the same concept.

Reopen only if:
A verified applicable doctrinal definition or explicit author change.

Evidence/source:
qv_context_freeze.md and qv_source_baseline.md.

## Decision: Historical example and slogan provenance

Date:
2026-09-06 (baseline freeze)

Decision:
The optional AFDP historical example remains deferred until its exact locator is verified; its absence is not a missing central argument. The supplied audit did not establish acceptance/rejection history for “NATO's own C2 as A2/AD” or the intelligence/fires/manoeuvre/logistics slogans.

Reason:
Available evidence does not establish a safe locator or editorial history.

Implications:
Preserve the gap. Do not invent an intentional rejection decision or restore unverified quotations for apparent completeness.

Reopen only if:
Exact source/provenance evidence is recovered.

Evidence/source:
baseline_summary.md; qv_context_freeze.md; lost_or_superseded_ideas.md as described by the audit.

## Original-asset recovery — 7 October 2026
Approved September publication/figure originals, Northern Europe research and v0.2 review records, and selected seam-paper records are preserved in [ASSET_REGISTER](ASSET_REGISTER.md). This does not change the approved baseline decisions. Northern Europe v0.2 remains REVISE AND RESUBMIT. The separate historical 12-slide briefing remains unrecovered.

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

## Decision: Figure production: draw.io

Date:
2026-11-21

Decision:
Produce publication figures FIG-01, FIG-02, FIG-03, FIG-04 and FIG-06 with draw.io. The user confirmed this decision on 2026-11-22. FIG-05 remains the article's HTML table.

Reason:
Explicit user decision on figure production, confirmed on 2026-11-22. The five replacement figures were published on 2026-11-21 in `1.5-publication-approved-november-2026`.

Implications:
The maintained editable .drawio sources and generation scripts `qvlib.py`, `fig03.py` and `figs_rest.py` are in [kuvat_drawio](https://drive.google.com/drive/folders/1BBUWGsNQCQEhHdn9WsF10uxqRu3_0z6V). This supersedes the PPTX/master-slide production source in “Current public figure set”. Preserve the earlier decision text, `Quo_Vadis_kuvat.pptx`, `Quo_Vadis_muokattavat_kuvat.pptx` and their asset-register records as history. Use [PUBLICATION_STATE.md](PUBLICATION_STATE.md) for the dated publication record; this documentation update performs no new deployment.

Reopen only if:
Explicit new user decision on figure production or publication design.

Evidence/source:
User decision 2026-11-21, confirmed 2026-11-22; [QV — jatkotehtävät ja kirjoitusaiheet](https://docs.google.com/document/d/1lNC1Gtmw-57peARMmC0V3yw4FD4iDLqqRTCkomH8YOE/edit), section “Kuvien uusiminen draw.io:lla”; [kuvat_drawio](https://drive.google.com/drive/folders/1BBUWGsNQCQEhHdn9WsF10uxqRu3_0z6V); [PUBLICATION_STATE.md](PUBLICATION_STATE.md), “Korjausjulkaisu 21.11.2026”. Recorded by Codex on 2026-11-22.


---

## Documentation update — 1 December 2026

Kirjannut Codex 1.12.2026 käyttäjän tämän tehtävänannon perusteella. Päätöspäivä 30.11.2026, ellei toisin mainita. Sisältölähteet: [QV 1.6-rc2](https://docs.google.com/document/d/1n1jPeJ3qsZnKP9g0-GSCSmeHZCcZfBqW0-8eedXLbtI/edit) ja [integraatiopaketti](https://docs.google.com/document/d/1crXDSrgm4oPZAKRG10f444LeRd854bABPjzdNHa-t20/edit); tehtävänannon kohta 7 on dokumentaatiokirjausten master. Tämä on dokumentaatiopäivitys, ei integraatio, hyväksymistestaus tai julkaisu.


## Decision: Version naming approved 22 November 2026 — historical / superseded

Date:
2026-11-22

Decision:
versio 1.5 säilyy, nimi 1.5-publication-approved-KUUKAUSI-2026

Reason:
User decision 2026-11-22, preserved verbatim as history.

Implications:
Superseded by “Version policy: 1.6” dated 2026-11-30. This is not the naming rule for the new-content release.

Reopen only if:
Explicit later author decision.

Evidence/source:
User decision 2026-11-22; QV — seuraavan julkaisun valmistelu, section 1; current user instruction.


## Decision: Version policy: 1.6

Date:
2026-11-30

Decision:
Seuraava julkaisu on versio 1.6, nimi 1.6-publication-approved-december-2026. Versio nostetaan, koska julkaisuun tulee uutta sisältöä: synteesit 1 ja 2, synteesin 2 Middle Strike -kohta 4.8 ja menetelmähuomautus sekä termi- ja taulukkomuutokset. Syyskuun käytäntö (versio säilyy ja julkaisu yksilöidään nimen päätteellä) koskee jatkossa vain korjausjulkaisuja, joissa ei ole uutta sisältöä.

Reason:
Explicit user version decision; substantive additions.

Implications:
Supersedes the 2026-11-22 retained-1.5 naming rule. Target publication date 2026-12-01; record the actual publication date separately. Do not update PUBLICATION_STATE.md or publish before the final publication approval.

Reopen only if:
Explicit later author decision.

Evidence/source:
Ed 2026-11-30; current user instruction, sections 5–7; QV 1.6-rc2.


## Decision: Primary publication address: GitHub Pages

Date:
2026-11-30

Decision:
The primary address is https://frnit.github.io/quovadis/ (repository Frnit/quovadis). The own server at [oman palvelimen osoite] is to be updated with the same approved package as a parallel copy.

Reason:
User publication-channel decision 2026-11-30.

Implications:
A future parallel-copy update is planned, not performed by this documentation update. Keep GitHub and server release packages consistent when the approved release is deployed.

Reopen only if:
Explicit later author decision.

Evidence/source:
Ed 2026-11-30; current user instruction, section 5.


## Decision: Release 1.6 scope

Date:
2026-11-30

Decision:
Release 1.6 adds syntheses 1 and 2 as separate sections; synthesis 2 section 4.8, middle strike as a response to an old military-art problem; the methods note “Ukrainan sota caseaineistona”; and the bridge “Ajattelun kehitys versiossa 1.6”. The aim is a coherent whole developing military-scientific thinking, not a doctrine summary or war chronicle. No third synthesis is formed. Vivaldi remains a theory-generating single case. Intended, expected and realised war remains a distinct further-research branch.

Reason:
Explicit author scope and analytical purpose.

Implications:
Use fixed source numbers [27]–[44] from 1.6-rc2, even where they are not in first-appearance order. G review 2026-11-30: CONDITIONAL PASS; the author gives final acceptance, and web publication follows only afterwards. The rc2 status later records acceptance of the substantive direction and the synthesis 2 section 3 A label on 2026-12-01, with final publication permission still pending technical acceptance and FIG-07 visual review.

Reopen only if:
Explicit later author decision.

Evidence/source:
Ed 2026-11-30; G review 2026-11-30 as reported in the user instruction; QV 1.6-rc2 status and parts A/B; current instruction sections 6–7.


## Decision: Window as a domain-independent analytical construct

Date:
2026-11-30

Decision:
The window is a domain-independent analytical construct. Opening a window and using an alternative weapon are not necessarily mutually exclusive; their relation depends on the activity examined and the benefit sought.

Reason:
Synthesis 2, sections 4.8 and 5.1.

Implications:
This is a deliberate development of the original air-window mechanism, shown visibly in 1.6, not a terminological refinement.

Reopen only if:
Explicit later author decision.

Evidence/source:
Synthesis 2, sections 4.8 and 5.1; Ed 2026-11-30.


## Decision: Ukraine as case material (methods note)

Date:
2026-11-30

Decision:
Ukraine observations transfer only after three checks: the boundary condition is named, its absence in the own environment is assessed, and the adversary's ability to produce it is assessed. A single case (e.g. Operation Vivaldi) may generate theory; representativeness, evidential value and theory-generating value are assessed separately.

Reason:
Concretises “Ukraine transfer boundary” (2026-09-06), which remains in force.

Implications:
Keep the prior transfer boundary. Do not turn case-generated hypotheses into demonstrated general laws.

Reopen only if:
Explicit later author decision.

Evidence/source:
QV 1.6-rc2, part B4; current user instruction, section 7.


## Decision: 1.6 source numbering

Date:
2026-11-30

Decision:
Public sources [27]–[44] are fixed as in QV 1.6-rc2 B5: [27]–[31] synthesis 1, [32]–[44] synthesis 2 mostly by first appearance, [42]–[43] FIG-07 sources. Not renumbered. Internal manuscripts and Drive links stay out of the public bibliography.

Reason:
G 2026-11-30; fixed numbering agreed for rc2.

Implications:
SOURCES.md registers QV-SRC-031–QV-SRC-048 for [27]–[44]. Public numbering and canonical keys are different identifiers. This documentation update does not change the live public bibliography.

Reopen only if:
Explicit later author decision.

Evidence/source:
G 2026-11-30 as provided in the current user instruction; QV 1.6-rc2 B5 and integration package part 1.


## Decision: 1.6 figures

Date:
2026-11-30

Decision:
FIG-07 “Kantama vai tarkoitus” (draw.io, formerly FIG-MS-01) is to be published in synthesis 2 section 4.8. FIG-MS-02 (intended/expected/realised war) stays as research-branch material, not in 1.6.

Reason:
Ed 2026-11-30.

Implications:
FIG-07 publication PNG must be exported from the draw.io source and visually checked before final publication approval. The existing preview is not a draw.io publication export. Preserve prior source versions as history.

Reopen only if:
Explicit later author decision.

Evidence/source:
Ed 2026-11-30; current user instruction, section 7; kuvat_drawio inventory checked 2026-12-01.

---

## Toteutus: hyväksytty julkaisu 1.6 — 1.12.2026

Julkaisu **1.6-publication-approved-december-2026**, versio **1.6-publication-approved**, julkaistu **1.12.2026 (Europe/Helsinki)**. Tavoitepäivä **1.12.2026** kirjataan erikseen toteutumasta. Commit [`6f2c10223852d509a60a2b323362c01fca5162a4`](https://github.com/Frnit/quovadis/commit/6f2c10223852d509a60a2b323362c01fca5162a4); [versiotag](https://github.com/Frnit/quovadis/tree/1.6-publication-approved-december-2026).

Käyttäjän “Vaihe 2 hyväksytty” -valtuutus toteutettiin. Sisällölliset 30.11.2026 päätökset toteutuivat: synteesit, *middle strike*, menetelmähuomautus, FIG-07, ikkunan yleistys, toiminnanvapaus, kiinteät lähdenumerot [27]–[44] ja taulukot. 1.6 on uusi sisältöversio, ei 1.5-korjaus. FIG-MS-02 ja laajempi tutkimushaara säilyvät julkaisun ulkopuolella.

Pääosoite vaihtui GitHub Pagesiin 30.11.2026. Nyt myös Bigletin rinnakkaiskopio vastaa saman 1.6-commitin tiedostoja. PNG-vienti, hyväksymistestit, lopullinen julkaisuhyväksyntä ja käyttöönotto on tehty; aiempien päätösten ennakkoehdot ovat näiltä osin täyttyneet. Julkaisu ei muuta muita käsitteellisiä rajauksia tai aiempia päätöksiä. Todentamis- ja palautustiedot: [PUBLICATION_STATE.md](PUBLICATION_STATE.md).

Kirjannut Codex 1.12.2026 käyttäjän toimeksiannosta. Pohjana toteutuneen julkaisun raportti ja tallennetut testitulokset; GitHubin main ja Pages-build tarkistettu uudelleen tämän päivityksen yhteydessä. Tämä tilapäivitys ei muuta julkaisun tiedostoja tai sisällöllisiä päätöksiä.

## 16.12.2026 | QV 1.7 | [Nato minus US avaruudessa etenee](https://frnit.github.io/quovadis/#us-minus-space-heading)

Julkaisu GitHub Pagesissa käyttäjän ilmoituksen mukaan. GitHubista tarkistettu [julkaisucommit dfa5030](https://github.com/Frnit/quovadis/commit/dfa5030d44d8d24a0ec6a669d640a1881093d9c5) ja sen index.html. Git-tagi `1.7-publication-approved-december-2026` puuttui tarkistuksessa. Bigletin rinnakkaiskopio odottaa päivitystä.

Käyttäjän välittämä julkaisuratkaisu rajaa otsikon kansalliseen omistukseen ja päätösvaltaan. Puolan MikroSAR on keskeinen esimerkki. Falcon 9 -laukaisut ja Lockheed Martinin osuus Suomen kokeessa havainnollistavat riippuvuuksien siirtymistä. Osallistuminen kokeeseen ei yksin osoita pysyvää toimittajariippuvuutta.

## 17.12.2026 | QV 1.8 | [Tutkimusasetelma ja menetelmä](https://frnit.github.io/quovadis/#development-1-8)

[Johdannossa](https://frnit.github.io/quovadis/#johdanto) kuvataan jo käytetty menetelmä, tapausten tehtävät, seurattavat esimerkit ja aineiston rajat. [Tekoälyn käyttö](https://frnit.github.io/quovadis/#johdanto-tekoaly) kattaa valmistelun eri vaiheet aineiston hausta tekniseen toteutukseen. Kirjoittaja vastaa tutkimuskysymyksistä, tulkinnoista, lopullisista valinnoista ja julkaisupäätöksistä.

## 17.12.2026 | QV 1.9 | [Tutkimuskysymys ja kokoava johtopäätös](https://frnit.github.io/quovadis/#development-1-9)

Käyttäjän vahvistamat neljä ehdotusta näkyvät julkaisussa seuraavasti.

1. [Tutkimuskysymys](https://frnit.github.io/quovadis/#johdanto-kysymys) ja [taulukko](https://frnit.github.io/quovadis/#QV-INTRO-TABLE-01) yhdistävät neljä pääluokkaa, alakysymykset, käsittelypaikat ja tulokset.
2. [Alkuperäinen johtopäätös](https://frnit.github.io/quovadis/#conclusion) säilyy. Synteesien jälkeinen [kokoava johtopäätös](https://frnit.github.io/quovadis/#synthesis-conclusion) tarkentaa ehdollista vastausta. Etukäteisvalinnan lisäksi ratkaisee kyky toistaa päätös vastustajan aiheuttaessa niukkuutta. Alueellinen kysymys jää avoimeksi (Y).
3. Osissa 1–5 näkyvät H (lähteestä johdettu havainto), A (kirjoittajan arvio), P (päätelmä), Y (hypoteesi) ja J (johtopäätös). Synteeseissä ja tarkennuksissa merkinnät ovat tekstissä. Pelkkään tekstiin poimittaessa CSS:llä tuotettu merkki voi kadota. Tarkista tarvittaessa HTML-luokka tai selaimessa näkyvä kappale.
4. [Menetelmäliite](https://frnit.github.io/quovadis/#lahteet-heading) kokoaa lähteiden tulkintasäännöt, Ukrainan tapauksen rajaukset ja [päivätyn seurantalokin](https://frnit.github.io/quovadis/#method-live). Kun seurattavan tiedon tila muuttuu, kirjaa muutos sekä lokiin että kehitysosioon.

Kokoavassa johtopäätöksessä toiminnanvapaus ja niukkuus ovat johtopäätöksiä (J). Ikkunan ja aseen suhde sekä riippuvuuksien siirtyminen ovat kirjoittajan arvioita (A). Säilytä tämä ero myös tiivistelmissä.
