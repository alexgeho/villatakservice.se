🟢 2026-12-12 (kritik) — attefallshus utan «regler 2026» (regelartikeln indexeras och äger frågan), järnvägsmedgivande, «Nyckelfärdigt» i st. f. ROT-kort på nybyggen, takrenovering = reparation (omläggning 2 meningar + länk), betongpannor 30–50 år, målare utan fasadmålning-områdeslista, inga «Illustration»-bildtexter, en prisfråga på takbesiktning, nya bilder (checklista, tegeltak-1/2/3, takomlaggning-2), footer 320 px, «Uppdaterad 12 december 2026» + dateModified på ändrade artiklar.

## 🟢 2026-12-20 — Index-våg 1 (GSC URL Inspection 20.12: 127 av 698 ej indexerade)
- Orsaker: 117 «Crawled – not indexed» (ortsidor, 109 st. senast crawlade 27–30.10 = FÖRE omskrivningen 18–19.11/26.11), 8 «unknown» (hubbarna fasadmalning/fonsterrenovering/golvslipning/tapetsering + 4 ortsidor), 1 Discovered (tegel-betong-plattak), 1 noindex (attefallshus-regler – noindex borttagen 12.12, Google såg 14.11).
- Tekniskt OK live: 200, ingen noindex/X-Robots, egen canonical, i sitemap, ≥ 20 kontextlänkar från indexerade sidor. Problemet = crawlbudget/kvalitet på sajtnivå (698 sidor, 20 tjänster × 33 orter).
- ✅ Footer «Tjänster» +4 hubbar (Fasadmålning, Tapetsering, Golvslipning, Fönsterrenovering) på alla 705 sidor (generate.py FOOTER + 6 handskrivna sidor).
- ✅ tegel-betong-plattak: sektion «Tegelpannor eller betongpannor – vad är skillnaden?» + bild -3 (fanns, oanvänd) + FAQ; 662 → 935 ord. KP: betongpannor eller tegelpannor 70, tegel eller betongpannor 50 (Google Ads через DataForSEO, SE, 20.12.2026). Kritiker: godkänd. Commit 7ad710e4.
- Förslag till ägaren (INTE gjort): 301/noindex för 37 ortsidor med 0 sökningar (DataForSEO SE 20.12.2026) bland ej indexerade; vad-kostar-takrenovering (727 ord, vad kostar takrenovering 0, takrenovering kostnad 40, pris 30) → 301 till takrenovering.html.

# SEO-worklog — villatakservice.se

> Läs `docs/seo-agent-brief.md` för hela briefen. **Svara ägaren kort och rakt på sak.**
> Statuslegend: ☐ ej påbörjad · 🔄 pågår · ✅ klar. Vid omstart: fortsätt från första ☐/🔄.
> Sidor byggs via `tools/generate.py` (kör `python3 tools/generate.py`).

## 🟢 2026-12-12 — SEO-batch: 4 sidor förstärkta + 2 nya (takomläggning, tegeltak)
- takbesiktning: title/description «besikta tak», «besiktning av tak»; nya sektioner pris/underlag, säker åtkomst, fynd per epok; +2 FAQ (1359 → 1848 ord). Inlänkar «besikta taket/tak», «besiktning av taket» från nar-ska-taket-bytas, takbyte-eller-takrenovering, vad-kostar-takrenovering.
- attefallshus: regler kontrollerade mot Boverkets lista över PBL-ändringar 1.12.2025 (hämtad 12.12.2026; prop. 2025/26:180 från 1.1.2027 ändrar inte måtten). Nytt: «Attefallshus regler 2026 – så gäller de i Stockholm» (detaljplan, värdefulla områden, 4,5 m skriftligt medgivande, 30 m järnväg, strandskydd), attefallstillbyggnad, steg för steg, +3 FAQ (994 → 1534 ord). Inlänkar från tillbyggnad, nybyggnad-villa, fritidshus.
- falsat-plattak: omskriven guide «Bandtäckning – falsat plåttak av bandplåt» (konstruktion, enkel/dubbelfals utan exakta lutningssiffror, material, prisfaktorer utan priser, bygglov), +3 FAQ, bild -2 i texten (436 → 1253 ord).
- malare: «fasadmålare» i title/description/lead + sektion «Fasadmålare i Stockholm – det här ska du fråga om» + 2 FAQ (1807 → ~2100 ord). «fasadmålning stockholm» lämnas åt fasadmalning.html (egen hubb sedan 19.11, H1 «Fasadmålning i Stockholm»); malare länkar dit med ankaret «fasadmålning i Stockholm».
- NY takomlaggning.html (~1320 ord) och tegeltak.html (~1200 ord): page() i generate.py, bilder -1..-3 via gen_images_landing.py (TOPIC + egna prompter för takomläggning), KEYS/INGAR/NOTE i landing_v1/rollout_ds. Kannibalisering: takrenovering (title/description/H1) och vad-kostar-takrenovering (title/description) utan «takomläggning»; länkar med ankaret «takomläggning» → takomlaggning.html (takrenovering, vad-kostar-takrenovering, Täby, tegel-betong-plattak, takmaterial-livslangd, takbesiktning, bygglov-takbyte).
- Sitemap: lastmod 2026-12-12 bara för ändrade sidor + 2 nya (697 URL:er). validate.py grön, similarity max 23,8 %.

## 🟢 2026-12-10 — Title med orten först (ägarens «ok»; SearchPilot 2025: +8,5 % organisk trafik)
- 505 titlar «<Tjänst> i/på <Ort> – …» → «<Ort> – <tjänst>: …» (t.ex. «Bromma – takbyte: lertegel, småstugor och solceller»): 481 ortsidor automatiskt + 24 hubbar/startsida handskrivna (HUB i `tools/title_ort_forst.py`). Bara `<title>` + og:title; H1, URL, brödtext oförändrade. ≤ 60 tecken.
- Inte ändrat: titlar utan «i/på» («Golvslipning Bromma – …», «Fasadmålning Älvsjö – …», 168 st, bl.a. GSC-titlarna i seo_overrides.py), guider och servicesidor.
- 10.12 steg 2: även 118 ortsidor utan «i/på» (fasadmålning, fönsterrenovering, golvslipning, tapetsering): «Golvslipning Bromma – …» → «Bromma – golvslipning: …». Orten måste stämma med filnamnet. Blir titeln 61 tecken: «gratis offert» → «gratis besök», annars sista «, ROT» bort (6 st). De 35 GSC-titlarna i seo_overrides.py är orörda.
- `title_ort_forst.py` körs sist i generate.py (efter seo_score_fix.py), idempotent, `--check`. seo_score_fix.py tar sökordet ur H1 när titeln har orten först.

## 🟢 2026-12-04 — SEO-plan segment Stroyka: «totalentreprenad bromma» + indexanalys
- GSC 90 d, «totalentreprenad»-frågor per sida: byggforetag-bromma 126 visn./pos 14,5, totalrenovering-bromma 111/16,2, kontakt 65/18,7 (kontoret i Bromma), http://-startsidan 55/7,0 (gammal, 301 fungerar). byggforetag-bromma äger frågan sedan 13.11 (title); nu även H1 «Byggföretag Bromma – totalentreprenad för villa» via H1-tabellen i seo_score_fix.py. totalrenovering-bromma har egen fråga (totalrenovering) och länkar redan dit med ankaret «totalentreprenad i Bromma» – ingen 301 behövs.
- Index (GSC 03.12): 573 i index, 137 utanför: 112 «Crawled – not indexed», 10 «Discovered», 7 noindex (avsiktligt), 5 redirect, 1 canonical (kontakt.html?tjanst=), 2 «404» (takreparation-stockholm/bygg-renovering – live 301 OK).
- Kontroll av de 117 ej indexerade ortsidorna: max-likhet mot syskonsidor (5-ords-shingles, ortnamn maskerat) 0,07–0,24 (en 0,41), 111 av 117 har ≥ 4 meningar med egna ortsfakta (kommun/Stadsmuseet/områdesfakta) och externa källor. Enligt kriteriet «utan egna ortsfakta» finns alltså inga tunna sidor att slå ihop – ingen noindex/301 gjord. Lista + förslag (noindex av icke-tak-tjänster utanför index) i analysen till ägaren.

---
## 🟢 2026-11-26 — SEO-poäng ≥ 80 på alla sidor (Rank Math-stil, ~/nordkod/scripts/seo-score.mjs)
Före: 695 sidor, snitt 80,6, 122 under 80. Efter (lokalt, samma skript): snitt 90,1, 0 under 80, lägsta 80.
- ✅ Nytt sista steg `tools/seo_score_fix.py` (körs efter seo_overrides.py i generate.py, idempotent, `--check`, `-v` listar sidor som saknar FAQ-rubrik/hero/description i formen «Tjänst i Ort:»):
  dekorativa bilder (ikoner, logga) får aria-hidden; sökordet sist i hero-bildens alt; «Vanliga frågor» → «<Sökord> – vanliga frågor»; description «Tjänst i Ort:» → «Tjänst Ort:» när titel/H1 har den formen (också i OVERRIDES i seo_overrides.py); saknas extern länk länkas första «ROT-avdrag» till Skatteverket, annars «inget lov»/«bygglov» till Boverket (fasadändring); H1-tabell för takrenovering, takbesiktning, takläggare-sollentuna, byggföretag-hägersten (H1 inte i generatorn – landing_v1 läser tjänst/ort ur H1).
- ✅ landing_v2: hero-bilden behåller galleriets alt (var tom på 688 sidor). ikoner_ds: aria-hidden på ikonerna. takbyte.html (pilot): logga aria-hidden + hero-alt.
- ✅ `tools/bild_alt.py`: beskrivande alt från bildprompterna för 79 sidor där alt = H1 («Takläggare i Bromma») – används i landing_v1.add_gallery.
- ✅ Fokussökord där titeln börjar med en fråga: FOCUS i seo_score_fix.py = ~/nordkod/scripts/seo-focus-keywords.json (mala-plattak, tegel-betong-plattak, takmaterial-livslangd, vad-kostar-takrenovering, vad-kostar-takbyte, rot-avdrag-takarbete).
- ✅ Titlar utan «&» i sökordsfrasen: hängrännor och stuprör, villarenovering i Stockholm, takläggare i Danderyd / Säter, startsidan «Takläggare i Bromma och Stockholm» (title, H1, description, H2 i stället för «Intro och om tjänsten»).
- ✅ om-oss: H1 «Om oss – Geal Entreprenad AB», ny sektion «Mer om oss och hur vi arbetar» (kontor, orter, tjänster, ROT-länk). kontakt: description + sektion «Kontakt inför takbyte…» med länkar. artiklar/faq/istappar/skorsten/kalkylator: description med sökordet.
- ⚠️ Kvar (inte ändrat): «max 50 000 kr» ROT-taket står i texter/FAQ på många sidor (briefen: inga belopp ≥ 50 000 kr) – ägarbeslut behövs.

## 🟡 2026-11-13 — Offertformulär på startsidan och under kalkylatorn (branch leads-2026-11-13, ej pushad)
Underlag: ~/sites-hub/audits/2026-11-13/leads-villatakservice.md, åtgärd 1 (ägaren «ок»).
- ✅ index.html: ny sektion `#offert` (offer-grid: «Begär offert» + formulärkort «Få offert») mellan «Varför välja oss» och «Så går det till». Fält som kontakt.html: Namn, E-post (obligatorisk), Telefon (frivillig), Tjänst, Meddelande; integritetsrad under knappen. Sex offert-länkar på startsidan (header, hero, tre textlänkar, CTA-bandet) går till `#offert` i stället för kontakt.html.
- ✅ Formulär under kalkylatorns resultat (index-hero + kalkylator-takbyte.html, `.calc-lead`) i stället för knappen till kontakt.html. Uträkningen skickas i dolt fält `kalkyl` → raden «Kalkylator:» i mejlet och i leads-loggen (sendmail.php). Inget förifyllt i synliga fält.
- ✅ kontakt.html: Telefon inte längre `required` (sendmail.php krävde redan bara telefon ELLER e-post).
- ✅ kalkylator-takbyte.html ändras i `_kalkyl_tool` i tools/generate.py. generate.py kördes lokalt, men bara index/kontakt/kalkylator behölls (nya `?v=` för style.css/main.js); övriga 695 sidor återställda – de får ny `?v=` vid nästa hela generering.
- ✅ sitemap lastmod 2026-11-13 för de tre sidorna. validate.py grön (699 sidor).
- Mätt i headless Chromium 390/768/1440 (inget skickat till sendmail.php): startsidans kort efter uträkning 362×1168 / 728×901 / 500×901, kortpadding 20, fält 48, textarea 96, knapp 46; `#offert` sektionsluft 44/64/64 = grannsektionen, formulärkort 362×726 / 728×527 / 520×527; kalkylatorsidans resultatkort 362×947 / 728×753 / 511×795, padding 24. Ingen horisontell scroll på 390 och 1440.
- ⚠️ Fanns redan före ändringen (inte åtgärdat): 768 px ger horisontell scroll 859/861 px av headerns «Offert»-knapp på alla tre sidorna; assets/images/tak-renovering.webp har fel width/height → sidan hoppar ca 270 px när bilden laddas (ankaret `#offert` hamnar då lägre vid första klicket på mobil); hel körning av generate.py skriver tillbaka gamla titeln på bygg.html (d54ee25c) och ändrar lastmod i sitemap.

---
## 🟡 2026-11-13 — SEO-runda (branch seo-2026-11-13, ej pushad)
GSC 15.10–11.11: 9 klick / 25 072 visn / pos 44,9. Bara 3 346 visn ligger på pos 4–20 (0 klick där); 87 % ligger under pos 20.
**Fynd:** SEO-ändringarna 07.11 (golvslipning Lidingö/Danderyd/Huddinge) skrevs över av DS-utrullningen 09.11 – live hade de gamla titlarna.
- ✅ `tools/seo_overrides.py` (körs SIST i generate.py, idempotent, `--check`): title/description/hero-lead för 35 sidor med frågor på pos 4–20. Titel = tjänst + ort + konkret + «gratis offert»/ROT; lead = EN mening (DS). Bara fakta som redan står på sajten.
- ✅ takbyte-sollentuna (266 visn pos 8–15): pris «från 1 400 kr/m² före ROT» i title/description/lead. taklaggare-sollentuna: title utan takbyte/takrenovering.
- ✅ Fel systersida rankade: fönsterbyte sigtuna/österåker/botkyrka, fasadrenovering kungsholmen, slipa golv bromma → rätt sida fick frågan i titeln.
- ✅ 33 takrenovering-<ort> länkar nu till takbyte-<ort> (saknades helt), en mening i kostnadsstycket.
- ✅ sitemap lastmod 2026-11-13 för 66 ändrade sidor. validate.py grön.
- ⚠️ generate.py är INTE körd i den här rundan. Nya SEO-texter läggs i OVERRIDES i seo_overrides.py, aldrig direkt i HTML.
- 🔜 27.11 och 11.12: GSC – CTR och position för de 35 sidorna (lista i ~/sites-hub/audits/2026-11-13/villatakservice.md).

---
## 🟢 2026-10-31 — Kalkylator i hero + kataloger (Tings strategi)
- ✅ Takbyte-kalkylatorn i startsidans hero (ersätter fotot), samma priser/JS som kalkylator-takbyte; "Få exakt offert" → kontakt med förifylld kalkyl. LIVE.
- ✅ Katalogtexter + NAP-status: docs/kataloger.md (hitta/eniro/allabolag finns utan tel/webb; reco saknas). Öppettider 08–17 överallt (GBP ändrad, granskas).
- ✅ takbytepris.nu = satellit; länkar bara takbytepris → villatak.
- ☐ Ägaren (BankID): hitta, eniro, allabolag, reco.se. ☐ Länkplan 2–3/mån (pelare 4). Detaljer: ~/sites-hub/worklog.md HANDOFF 2026-10-31.

## 🟡 2026-10-21 — SEO-runda (branch seo-2026-10-21, ej pushad)
- GSC 28 d: 3 klick / 6 811 visn / pos 50,2. Index ~65/85; ej indexerade: 13 okända (stadsdelar + 3 Dalarna + tegel-betong-plattak), 7 Discovered.
- ✅ Kort "Takbyte pris" → takbytepris.nu på vad-kostar-takbyte + kalkylator (sökordet ägs av takbytepris).
- 🔜 Request Indexing: se ~/sites-hub/audits/2026-10-21/villatakservice.md. Ägaren: synka kalkylator-RATES med takbytepris, GBP, reco.se.

## 🟡 2026-10-15 (kväll) — LEADS: nästa steg (HANDOFF i ~/sites-hub/worklog.md)
- Konkurrentens länknätverk kartlagt: ~/sites-hub/audits/2026-10-15/konkurent-lanknatverk.md (EMD-sajter på N.nu + bloggdonatorer, byrå AIM Partner).
- NÄSTA: 3 EMD-domäner "takläggare + ort" (ägaren köper) → enkelsidor med formulär; Google Ads enligt ads-plan.md när ägaren gett konto + kort; kalkylatorn i hero + trust-block.

## 🟢 SESSION 2026-10-15 — "topp som gjuta": diagnos + 10 fixar (`d0e001b`, LIVE)
GSC 90 d (16.7–13.10): 1 klick / 7 229 visn / pos ~50; trend: 1 704 → 1 945 → 3 114 visn per halvmånad. Index (URL Inspection, sitemap 89): 62 indexerade, 10 Discovered, 17 okända (mest 17 nya stadsdelssidor + 6 Dalarna-orter + omraden). "takläggare stockholm" (KP 500/mån) och "takfirma stockholm" (500) = 0 visn. Pris-sökord (takbyte pris/kostnad) pos 64–75; besikta tak 56, besikta tak stockholm 27, takbesiktning 78. Off-topic (totalentreprenad/tillbyggnad/badrum m.m.) 13 % av visn, pos 45–66 utom startsidan (entreprenad bromma 4, totalentreprenad bromma 7).
### KLART
- ✅ takbesiktning: title/H1 "besikta tak", nya sektioner husköp vs överlåtelsebesiktning (ärligt: vi är inte oberoende besiktningsmän), storm/försäkring, "vad händer efter", Dalarna-länk, +3 FAQ.
- ✅ vad-kostar-takbyte: arbetskostnad (vad räknas som arbete, Skatteverket) + ROT-räknare (30 %, max 50 000/person, 1–2 ägare) + 50 %-perioden 12.5–31.12.2025 + källa. Inga egna priser (ägarbeslut).
- ✅ rot-avdrag-takarbete: title "takbyte och takomläggning 2026 – räkna själv", ROT-räknare, vilka takarbeten, villkor, +2 FAQ.
- ✅ vad-kostar-takrenovering: 251 → ~700 ord (nivåer, prisfaktorer, omläggning vs byte, offertjämförelse, FAQ 4).
- ✅ Sollentuna + Täby (521/351 visn, pos 56–65): egna title/desc + tjänstesektion + 1 FAQ (som 14.10-rundan). Max likhet 21,8 %.
- ✅ takmaterial-livslangd: CTR-title "Hur länge håller ett tak?" + H2 per material + FAQ 4 (befintliga riktvärden). tegel-betong-plattak: "Plåttak eller betongpannor?" + jämförelse (lutning, vikt, ljud, snö), underhåll, +2 FAQ.
- ✅ Startsidan: alla 27 Stockholmsorter i "Vanliga områden" (17 nya var bara länkade från omraden/grannar); description med "takfirma".
- ✅ noindex,follow + ur sitemap: friggebod, fritidshus, vad-kostar-bygga-hus, attefallshus-regler (aldrig indexerade, nybygge-tema). Sitemap 89 → 85.
### 🔜 NÄSTA
1. Efter deploy: Request Indexing takbesiktning, vad-kostar-takbyte, rot-avdrag-takarbete, vad-kostar-takrenovering, taklaggare-sollentuna, -taby, takmaterial-livslangd, tegel-betong-plattak, omraden, / .
2. ☐ kalkylator-takbyte: RATES kr/m² saknar källa (strider mot "inga egna priser") – ägaren bekräftar egna spann eller byt till ROT-räknare.
3. 11.11: GSC – besikta tak*, takbyte kostnad/pris, rot avdrag*, Sollentuna/Täby, index för stadsdelar.

## 🟢 SESSION 2026-10-08 (2) — Hela Stockholm: 17 nya ortsidor + PBL 1 dec 2025 (`b9a64de`, live)
### KLART
- ✅ 17 nya `taklaggare-<ort>.html`: Hässelby, Vällingby, Kista, Ekerö, Hägersten, Älvsjö, Enskede, Farsta, Skärholmen, Huddinge, Tyresö, Haninge, Värmdö, Upplands Väsby, Vallentuna, Österåker, Botkyrka. Innehåll i `tools/omraden_stockholm.py` (bebyggelse/epoker, taktyper/problem, planering + bygglov hos Stockholms stad resp. kommun, 6 FAQ, egen "why"-text, grannlänkar). 640–770 ord. Inga priser, inget lokalt kontor.
- ✅ Likhet: nytt `tools/similarity.py` (Jaccard 5-ords-shingles, `<main>`, ortnamn maskat) → 27 orter, **max 22,1 %**, snitt 14,5 %. Kör `python3 tools/similarity.py` efter ändringar (exit 1 om > 25 %).
- ✅ omraden.html: grupperad "Stadsdelar i Stockholm" / "Kommuner runt Stockholm"; title/description "hela Stockholm". RoofingContractor areaServed = alla 27. Befintliga orter länkar till nya grannar (NEIGHBORS_ADD). Sitemap 92 sidor.
- ✅ Bilder: 19 fotorealistiska Recraft-bilder (17 nya + Järfälla, Lidingö) via `tools/gen_images.py` (hoppar över befintliga webp), cwebp q78 + XMP AI-märkning. 6 bilder fick göras om (människor i bild).
- ✅ PBL 1 dec 2025 (källa Boverket): attefallshus → komplementbostadshus, friggebod → komplementbyggnad (30 m²/4,0 m inom DP, 50 m²/4,5 m utanför, pott 45/65 m², ingen anmälan för huset – anmälan för VA/ventilation), tillbyggnad 30 m² under nock, fasadändring (byte takmaterial/kulör) på villa/radhus lovfri utom särskilt värdefulla miljöer. Uppdaterat: attefallshus, attefallshus-regler, friggebod, tillbyggnad, bygglov-takbyte, takbyte/plattak/faq-FAQ, fritidshus, vad-kostar-bygga-hus, Solna-FAQ.
### 🔜 NÄSTA
1. **Request Indexing (GSC, max ~10/dag):** taklaggare-hasselby, -vallingby, -ekero, -enskede, -alvsjo, -farsta, -hagersten, -varmdo, omraden, bygglov-takbyte → nästa dag: -kista, -skarholmen, -huddinge, -tyreso, -haninge, -upplands-vasby, -vallentuna, -osteraker, -botkyrka, attefallshus-regler.
2. Övriga 10 Stockholmsorter: formuleringar "byte av material kan kräva bygglov" är ok i kulturmiljöer (Bromma, Duvbo, Djursholm) men kan ses över mot PBL 2025 vid nästa genomgång.
3. 02.11: GSC – följ takläggare <ny ort> (KP ~50/mån: ekerö, hässelby, enskede, vällingby, älvsjö, farsta, hägersten; värmdö takrenovering/takläggning).

## 🟢 SESSION 2026-10-08 — GSC-genomgång + snabba vinster (`cec37ef`, live)
GSC 28 d (8.9–5.10): 0 klick / 5,18K visn (föreg. 28 d: 82) / CTR 0 % / pos 50 (49,5). Index 54 / ej 27 (18 Discovered, 4 redirect, 2 noindex, 2 404 validering startad, 1 alternate).
Near-miss: takläggare bromma 117 visn pos 9,8 · totalentreprenad bromma 55/11,0 · takläggning bromma 36/13,8 · entreprenad bromma 29/4,1 · solceller på tak 50/17,5 · takrenovering i spånga 23/15 · takrenovering sundbyberg 22/16,2 · takläggare säter 27/20,6. Bromma-frågor rankar via startsidan (Google visar fortfarande http://villatakservice.se/, 461 visn pos 9,5 – 301 → https är korrekt, konsolideras); taklaggare-bromma.html bara pos 44 → håll startsidan som Bromma-sida.
Discovered (18): omraden, takbyte-eller-takrenovering, tegel-betong-plattak, bygglov-takbyte, mala-plattak, attefallshus-regler, friggebod, fritidshus, vad-kostar-bygga-hus + 9 Dalarna-orter (avesta, borlange, falun, hedemora, leksand, ludvika, mora, rattvik, smedjebacken).
### KLART
- ✅ Startsida: title/description Bromma först + totalentreprenad, «Gratis besök och kostnadsförslag».
- ✅ Kontextlänkar till Discovered: takmalning → mala-plattak; tillbyggnad → attefallshus-regler; nybyggnad-villa → vad-kostar-bygga-hus + fritidshus.
- ✅ sitemap lastmod = senaste git-commit per fil (inte byggdatum för alla).
### 🔜 NÄSTA
1. **09.10:** Request Indexing (inspektionen hängde 08.10): https://villatakservice.se/, omraden, takbyte-eller-takrenovering, mala-plattak, bygglov-takbyte, tegel-betong-plattak, attefallshus-regler, vad-kostar-bygga-hus, taklaggare-falun, taklaggare-borlange.
2. 02.11: GSC-jämförelse (se 2026-10-05).

## 🟢 SESSION 2026-10-05 — Topp-10-plan (deep research) + genomförande steg 1–3
Plan + prompt: `docs/top10-plan.md`. GSC/SERP-bas: `~/sites-hub/audits/2026-10-05/gsc-3m.md` (0 klick, 4,3K visn, pos 49).
### KLART
- ✅ takmalning 390 → ~1270 ord (färgsystem, falsat/profilplåt, betong/tegel, säsong, HowTo, FAQ 8).
- ✅ takrenovering 405 → ~1000 (takomläggning, reparationer, HowTo, FAQ 7); taktvatt 320 → ~850 (metod per taktyp, HowTo, FAQ 6).
- ✅ Trust-rad under H1 på alla hero-sidor: Gratis besök och kostnadsförslag · ROT-avdrag direkt på fakturan · Ring.
- ✅ 10 Stockholmsorter: +2 unika sektioner (taktyper/problem, planering/bygglov) +3 FAQ + länkar till takmålning/taktvätt/plåttak. 700–870 ord, max likhet mellan orter 23 %.
### 🔜 NÄSTA
1. **02.11 (påminnelse finns):** GSC 28 d (Queries + Pages med position) mot `~/sites-hub/audits/2026-10-05/gsc-3m.md` – takmålning, takrenovering <ort>, takläggare <ort>, takbyte. Det som rört sig → förstärk; det som står still → SERP-analys.
2. Bilder för Järfälla + Lidingö: lägg till i JOBS i `tools/gen_images.py` → `zsh -ic "python3 tools/gen_images.py"` → `cwebp -q 78 -resize 1600 0` + `webpmux -set xmp tools/ai.xmp` → `ORT_IMG` i generate.py.
3. /projekt-hub med case före/efter – först när ägaren skickar riktiga foton.
4. Beslut kalkylator-takbyte (kr/m²) – står kvar.
### ⚠️ [OWNER]
- F-skatt/ansvarsförsäkring/garanti (för trust-raden) · GBP-länk för sameAs · 3–5 projekt med foto före/efter (/projekt) · omdömen.

## 🟢 SESSION 2026-09-29 — GSC-fixar (Bromma, takbesiktning, takbyte-pris)
### KLART
- ✅ `1c42808` Startsidan: Bromma i title/description (GSC: startsidan rankar ~pos 10 på "takläggare bromma", 0 klick); og:description var intern anteckning.
- ✅ `3c6833e` takbesiktning.html 320 → ~1300 ord (när, process, per material, checklista, lokalt, FAQ).
- ✅ `0f9415c` vad-kostar-takbyte.html utan priser (ägarbeslut: "Gratis besök och kostnadsförslag"), ~1200 ord, ROT-regler 2026 + räkneexempel på arbetskostnad.
### 🔜 NÄSTA STEG
1. ~13.10: jämför GSC (takläggare bromma, takbesiktning, takbyte pris) mot `~/sites-hub/audits/2026-09-29/gsc-snapshot.md`.
2. Beslut: kalkylator-takbyte visar kr/m² ([OWNER]) fast priser inte ska publiceras – ta bort eller behåll?
### ⚠️ Väntar på ägaren
- GBP + riktiga omdömen (största hävstången lokalt).

## 🟢 2026-09-26 (kväll) — GA4 live
- ✅ GA4-konto «Geal Entreprenad AB» → property villatakservice.se, `G-66ELQJF51F` i assets/js/main.js (laddas efter cookie-samtycke). Kolla Realtime efter «Acceptera alla». ☐ META_PIXEL_ID (ägaren).

## 🟢 2026-09-26 — SEO-audit-fixar (`c023c9f`, live)
Audit → `~/sites-hub/audits/2026-09-26/villatakservice-audit.md`. Klart och verifierat live (71 URL = 200):
- ✅ Ortsidor länkar geografiska grannar (`NEIGHBORS` i generate.py) – svaga orter 1–2 → 3–8 inlänkar; Service-schema per ort med egen areaServed.
- ✅ 286 «Läs mer» → beskrivande ankare; `href="/"` i stället för index.html; titlar > 60 tappar suffixet (56 → 1).
- ✅ Kannibalisering: startsida «Takläggare i Stockholm – takbyte & takrenovering för villa», takbyte «Takbyte på villa i Stockholm» (Sundbyberg-fokus = taklaggare-sundbyberg).
- ✅ sendmail.php: lead loggas i `domains/villatakservice.se/leads/leads-ÅÅÅÅ-MM.jsonl` (utanför webroot) före mail(); rate-limit 5/h per IP; tidsfälla 3 s (ts från main.js); fel → tillbaka till rätt formulär; Dalarna-fältet «ort» med i mejlet.
- ✅ .htaccess: http/www → https i ett hopp, egen 404, README.md nekad; CSS/JS med `?v=hash`; Breadcrumb-schema på tjanster/om-oss.
- ☐ Kvar: GA4_ID/META_PIXEL_ID (ägaren); tunna money-sidor (takbesiktning 323 ord, vad-kostar-takbyte 374) → 1000–1500 ord; riktiga foton; GBP/omdömen; Dalarna-partner/adress.

---
## ▶️ RESUME — börja här nästa gång (uppdaterad 2026-09-06)

**Läge:** Sajten är LIVE i prod. **61 sidor.** Autodeploy (push till main → FTP till hostingen, se `docs/DEPLOY.md`). Sitemap **Success** i GSC (Google indexerar själv).

**Klart hittills:**
- Teknik/SEO: NAP (Geal Entreprenad AB, Byggmästarvägen 18 Bromma, org 559303-7566, info@villatakservice.se), RoofingContractor/Service/FAQ/Article/Breadcrumb-schema, canonical, sitemap.xml, robots.txt.
- Money-kärna: 6 taktjänster + villa-pillar + områdes-hub + 10 ort-sidor.
- **Bygg & Renovering (7 sidor):** bygg (hub), byggfirma/total entreprenad, villarenovering, tillbyggnad, attefallshus, friggebod, nybyggnad-villa, fritidshus.
- Artiklar: 24 st (kluster + near-miss: mala-plattak, falsat-plattak, attefallshus-regler, vad-kostar-bygga-hus).
- UX/perf/a11y: self-hostat Inter, lokala webp, favicon, 404, tack, skip-link/focus, 0 externa resurser.
- **Kontaktformulär funkar** (egen `sendmail.php` → info@villatakservice.se, testat OK).
- Data: `docs/keywords/*.csv` + `analys.md`. Ads: `docs/ads-plan.md`.
- Cron "SEO-puls" (routine `trig_01EF7TMEUzn3jvNkZ2PjX6Fg`): 1 & 15 varje månad, rapport i routines-UI.

**NÄSTA STEG (prio):**
1. **Ägaren (viktigast):** GBP + Google-omdömen + backlinks (hitta.se/allabolag); starta Google Ads enligt `docs/ads-plan.md` + koppla konvertering (mål `/tack.html`) FÖRE skalning; Request indexing topp-3 (bygg/byggfirma/attefallshus) när kvoten nollställts.
2. **~15 sep (nästa byggomgång):** läs GSC-queries pos 8–20 (near-miss) → gör 3–5 riktade sidor/förstärkningar (Fas 3, datadrivet).
3. **Content-tempo:** 2–4 kvalitetsartiklar/vecka ur klusterplanen (inte massgenerering).
4. **Case före/efter:** när ägaren skickar foton → bygg referens-sektion (E-E-A-T).
5. **Ev. fler near-miss** (kolla volym i `docs/keywords`): uterum/inglasat, garage/carport, badrums-/köksrenovering, ta bort takmossa m.fl.

**Så fortsätter du:** läs `docs/seo-agent-brief.md` + denna fil → plocka första öppna punkten ovan. Sidor: redigera `tools/generate.py`, kör `python3 tools/generate.py`, validera, commit+push (auto-deploy). Skriv "продолжаем" för att dra igång.
---

## Audit — nuläge (2026-09-06)
- **Stack:** ren statisk HTML, ingen byggprocess. 6 sidor i repo-roten + `assets/`.
- **Kritiskt:** all schema/og pekar på fel domän `www.gealtak.se` (ska vara villatakservice.se). Namn växlar "Geal Entreprenad AB" / "Geal Entreprenad AB" → ska vara **Geal Entreprenad AB**.
- **Saknas:** canonical, og:url, geo-meta, sitemap.xml, robots.txt, RoofingContractor/Breadcrumb-schema, location-sidor, per-tjänst money pages, riktiga artikelsidor (bloggen = 1 statisk `artikel.html`).
- ** Warning:** obekräftade påståenden redan på sajten ("10+ års erfarenhet", "5 års garanti", "offert inom 24h", artikeldatum). → frågelista.

## 1. Teknisk grund + NAP/schema  ✅
- ✅ Generator `tools/generate.py` (delad header/footer/head/schema) — kör `python3 tools/generate.py`
- ✅ NAP-fix: namn Geal Entreprenad AB, domän villatakservice.se, canonical, og:url, geo-meta, twitter (alla 45 sidor)
- ✅ RoofingContractor + BreadcrumbList-schema (index+kontakt+alla nya); FAQPage/Service/Article per typ
- ✅ robots.txt + sitemap.xml (46 URL:er)
- ✅ Nav: "Områden" tillagd på alla sidor; footer fick Områden-kolumn; tjänstekort länkar till money pages

## 2. Money-kärna  ✅
- ✅ Tjänstesidor (6): takbyte, takrenovering, takbesiktning, plattak, takmalning, taktvatt (H1, intent-intro, "vad ingår", process, ROT-box, FAQ+schema, CTA)
- ✅ Villa-pillar: villatak.html (villatak, villatak stockholm, takbyte villa)
- ✅ Områdes-hub: omraden.html
- ✅ Location-matris (10): Sundbyberg, Solna, Bromma, Spånga, Sollentuna, Järfälla, Täby, Danderyd, Lidingö, Nacka — unik lokaltext/ort
- ✅ Intern länkning tjänst↔ort↔artikel↔pillar med sökords-ankare (0 orphans)

## 3. Cluster-artiklar (topical authority)  ✅
Bottom-funnel: ✅ vad-kostar-takbyte ✅ vad-kostar-takrenovering ✅ takbyte-eller-takrenovering ✅ rot-avdrag-takarbete ✅ sa-valjer-du-taklaggare ✅ bygglov-takbyte ✅ nar-ska-taket-bytas
Problem: ✅ taklackage ✅ fuktskada-mogel-vind ✅ mossa-pa-taket ✅ istappar-isbildning
Komponenter: ✅ hangrannor-stupror ✅ takfonster ✅ taksakerhet-snorasskydd ✅ skorstensrenovering
Material/energi: ✅ tegel-betong-plattak ✅ takmaterial-livslangd ✅ vindsisolering ✅ solceller-tak `[scope?]` ✅ energieffektivt-tak
Säsong: ✅ takarbete-vintern ✅ var-checklista-tak
- ✅ Byggt om artiklar.html-hubben (riktiga länkar) + tog bort dubblett-sidan artikel.html

## 4. Verifiering  ✅
- ✅ 45 HTML-sidor: 0 trasiga länkar, 0 dubbletttitlar, exakt en H1/sida, 0 orphans
- ✅ 102 JSON-LD-block valida; sitemap.xml valid XML; alla sidor i sitemap
- ✅ Alla använda CSS-klasser finns i style.css

## 5. Nästa (kommande sessioner)  ☐
- ☐ Fler komponent-/materialsidor vid behov (undertak/underlagspapp, vindskivor/fotplåt, bandtäckning, papptak, sedumtak, snöskottning)
- ☐ E-E-A-T: bygg ut Om oss (erfarenhet/cert), case före/efter med ort+foto `[ПОДТВЕРДИТЬ]`
- ☐ Data-driven: dra GSC Queries var 2–4 v, ta near-miss (pos 8–20) → nya sidor
- ☐ När fakta bekräftats: fyll i priser, ROT-siffror 2026, garanti, sameAs/GBP

## ROADMAP (SEO-strategi — kvalitet före kvantitet)
> Princip: **inte** massproducera sidor. Google "scaled content abuse" (mars 2024) straffar det, särskilt på ung domän. Ett intent = en stark sida. Mål: ~5–15 nya kvalitetssidor/vecka, inbyggda i länkning. Expandera på DATA (GSC near-miss), inte blint.

**✅ Fas 0 (klart):** money-kärna (tjänst×ort), villa-pillar, 22 artiklar, teknik/schema/sitemap, live-deploy, kontaktformulär.

**▶️ Fas 1 (KLAR 2026-09-06) — Bygg & Renovering (utökad scope från Keyword Planner):**
- ✅ bygg.html (hub) + byggfirma/total entreprenad, villarenovering, tillbyggnad, attefallshus, nybyggnad-villa (5 money-sidor, Service+FAQ-schema, korrekt ROT-info)
- ✅ Förstärkt tak: artiklar `mala-plattak.html`, `falsat-plattak.html`
- ✅ "Bygg" i nav + footer; intern länkning från tjanster/index/villatak; landing-sidor klara för Google Ads
- Totalt 57 sidor, validering grön (0 trasiga, 0 orphans, 131 JSON-LD ok).
- Data (Planner, Sverige/mån): attefallshus 50k · byggfirma 5k (Low konk!) · nyckelfärdigt hus/hustillverkare/bygga fritidshus 5k · hantverkare 5k · måla/falsat plåttak 5k.

**▶️ Fas 2 (v 3–8) — trust + tempo:** GBP + omdömen + case (viktigast lokalt); 2–4 kvalitetsartiklar/vecka ur klusterplanen; 2–3 naturliga backlinks/mån (hitta.se, allabolag).

**▶️ Fas 3 (mån 2+) — datadriven expansion:** varannan vecka (cron-agent "SEO-puls") dra GSC-queries pos 8–20 → punktvis nya/förstärkta sidor. Ingen massgenerering.

**Mätning:** GSC-position på plattform-sökord + near-miss; visningar/klick; map-pack.

## Register: tema → sökord → URL → status → inkommande
| Kluster | Målsökord | URL | Status |
|---|---|---|---|
| Pillar villa | villatak, tak på villa | villatak.html | ✅ |
| Money | takbyte, takbyte pris | takbyte.html | ✅ |
| Money | takrenovering, takomläggning | takrenovering.html | ✅ |
| Money | takbesiktning, besikta tak | takbesiktning.html | ✅ |
| Money | plåttak | plattak.html | ✅ |
| Money | takmålning | takmalning.html | ✅ |
| Money | taktvätt, ta bort mossa | taktvatt.html | ✅ |
| Ort×tjänst | takläggare [ort] | taklaggare-*.html (10) | ✅ |
| Beslut | vad kostar takbyte | vad-kostar-takbyte.html | ✅ |
| Beslut | rot-avdrag tak | rot-avdrag-takarbete.html | ✅ |
| Beslut | välja takläggare | sa-valjer-du-taklaggare.html | ✅ |
| Beslut | bygglov takbyte | bygglov-takbyte.html | ✅ |
| Problem | takläckage | taklackage.html | ✅ |
| Problem | fukt/mögel vind | fuktskada-mogel-vind.html | ✅ |
| Problem | mossa på taket | mossa-pa-taket.html | ✅ |
| Problem | istappar/isbildning | istappar-isbildning.html | ✅ |
| Komponent | hängrännor/stuprör | hangrannor-stupror.html | ✅ |
| Komponent | takfönster | takfonster.html | ✅ |
| Komponent | taksäkerhet/snörasskydd | taksakerhet-snorasskydd.html | ✅ |
| Komponent | skorstensrenovering | skorstensrenovering.html | ✅ |
| Material | tegel vs betong vs plåt | tegel-betong-plattak.html | ✅ |
| Material | takmaterial livslängd | takmaterial-livslangd.html | ✅ |
| Energi | vindsisolering | vindsisolering.html | ✅ |
| Energi | energieffektivt tak | energieffektivt-tak.html | ✅ |
| Energi | solceller tak `[scope]` | solceller-tak.html | ✅ |
| Säsong | takarbete vintern | takarbete-vintern.html | ✅ |
| Säsong | vår-checklista tak | var-checklista-tak.html | ✅ |

## Ägarsvar (2026-09-06) — inarbetade ✅
1. ✅ Namn = Geal Entreprenad AB.
2. ✅ Domän villatakservice.se, icke-www (canonical).
3. ✅ E-post → info@villatakservice.se (bytt överallt).
4. ✅ Pris: "gratis platsbesök och kostnadsförslag" — inga fasta priser publiceras.
5. ✅ ROT 2026 verifierat (Skatteverket via BraByggare): 30 % av arbetskostnaden, max 50 000 kr/person/år, ROT+RUT gemensamt tak 75 000 kr/person/år. Inarbetat i rot-box + rot-artikel.
6. ✅ "10+ års erfarenhet / 5 års garanti / offert inom 24h" bekräftade — kvar.
7. ✅ Cert: F-skatt + ansvarsförsäkring + ID06 — tillagt i Om oss + villatak-pillar.
8. 🔄 Case före/efter: ägaren skickar foton → bygg referens-sektion/-sida när de kommer.
9. ✅ NYTT: registrerad adress **Byggmästarvägen 18, 168 32 Bromma** (ej Lavettvägen/Sundbyberg). Bytt i NAP/schema/footer/kontakt/karta. Bas i copy flyttad till Bromma (Mariehäll); Sundbyberg kvar som topp-prioriterat närområde.
10. ✅ Org.nr 559303-7566, moms SE559303756601 — i schema (identifier/vatID) + footer + Om oss.
11. ✅ Solceller: vi monterar — scope-reservation borttagen.
12. ✅ Skorsten: vi gör allt (inkl. murning) — reservation borttagen.
13. ✅ Vindsisolering: vi utför — reservation borttagen.
14. ✅ Total entreprenad (hela villan) — nämnt i Om oss + villatak.

### Kvar hos ägaren
- 🔄 Skicka case-foton (före/efter + ort).
- ☐ sameAs: sociala konton finns ej ännu. **OBS: jag kan inte skapa konton åt er** (kräver er identitet/inloggning). Skapa GBP + ev. Facebook/Instagram → skicka URL:er så wire:ar jag `sameAs`.
- ☐ GBP skapas, omdömen samlas, sitemap skickas till GSC, kataloger (hitta.se/eniro/allabolag).

## Ägaruppgifter (utanför repot — imitera ej)
- Google Business Profile: skapa/fyll, kategori RoofingContractor, foton, områden.
- Samla Google-omdömen.
- Backlinks: hitta.se, eniro, allabolag, branschkataloger.
- Skicka sitemap.xml till GSC efter deploy.

## 6. E-E-A-T (från extern audit-checklista)  🔄
Tillämpat på villatakservice.se:
- ✅ Integritetspolicy (GDPR) `integritetspolicy.html` + länk i footer på alla sidor + länk från formulärets samtyckesruta.
- ✅ Separat FAQ-sida `faq.html` med FAQPage-schema (footer-länk).
- ✅ Kontakt förstärkt: org.nr, "Så hittar du hit" + parkering; karta/adress = Bromma.
- ✅ Om oss förstärkt: F-skatt, ansvarsförsäkring, ID06, org.nr, total entreprenad.
- ✅ Redan uppfyllt: multi-sidor (ej landningssida), unika title/desc/H1, interna "Läs mer" (ej externa), giltig HTML-struktur, aktuellt år i footer (auto), sitemap/robots/canonical/schema.
- ☐ Ägare: samla omdömen (Google/Trustpilot), case före/efter, backlinks, säkerställ stabilt SSL på hosting.
- ☐ Ev. senare: sidan "Villkor" + "Referenser/Omdömen" (bygg när case/omdömen finns).

## 7. UX/UI + prestanda/integritet (självständigt)  ✅
- ✅ A11y: `:focus-visible`, skip-to-content, `prefers-reduced-motion`, `scroll-margin-top` (sticky header).
- ✅ Bugg: 17 trasiga in-page-ankare (Snabblänkar) → sektioner fick riktiga id:n.
- ✅ Favicon (`assets/favicon.svg`, tak-ikon) + `theme-color` på alla sidor.
- ✅ 404-sida (`404.html`, noindex, ej i sitemap) med populära länkar.
- ✅ **Självhostat typsnitt**: Inter (variabel, latin-subset) i `assets/fonts/` + `@font-face`. Google Fonts borttaget överallt → inga externa font-requests (GDPR/prestanda).
- ✅ **Lokala bilder**: pexels-hotlinks på startsidan nedladdade, komprimerade till webp i `assets/images/` → 0 externa bild-requests.
- ✅ Resultat: 48 sidor, 0 externa resurser (font/bild), 0 trasiga länkar/ankare, 106 JSON-LD ok.
- ☐ Kvar (ägare/funktion): kontaktformulärets `action="#"` behöver riktig hanterare (Formspree/Getform/hosting); ev. äkta dark-tema via `prefers-color-scheme`.

## ⏰ Öppna ägaruppgifter — PÅMINN OM DESSA (läses av cron-agenten "SEO-puls")
- [ ] **Google Business Profile** – skapa/fyll (kategori Roofing contractor, adress Bromma, foton, områden). Största lokala hävstången.
- [ ] **Google-omdömen** – be nöjda kunder om 3–5 recensioner.
- [ ] **Backlinks** – hitta.se, eniro, allabolag, branschkataloger (2–3/mån).
- [ ] **Google Ads** – starta enligt `docs/ads-plan.md` (prio Tak + Byggfirma). Koppla konvertering (mål = /tack.html) FÖRE skalning.
- [ ] **Request indexing** (imorgon, kvot nollställd) – bygg.html, byggfirma.html, attefallshus.html. Ev. re-submit sitemap för snabbare omläsning.
- [ ] **Case före/efter** – skicka foton + ort → bygg referens-sektion.
- [ ] Nästa contentomgång: efter GSC-data (near-miss pos 8–20) ~15 sep.

## Logg
- 2026-11-19 (granskning, samma gren, ej deployad): **Rättelser efter granskning av utrullningen** (allt i tools/tj_mall_deltjanster.py och seo_overrides.py, sidorna omgenererade). Tidsstycke för kalkfärg på fasadmalning-alvsjo/-danderyd/-sodermalm/-vallingby; tapetseringens prisfråga «har du rätt till rotavdrag dras det direkt på fakturan»; ROT-rester borttagna (tapetsering Bromma, Enskede, Spånga, Vasastan, Sundbyberg; fönster Haninge; fasad Upplands Väsby), «enligt Skatteverket» där ROT-texten inte nämnde verket. Källor: SRC_KEEP (Sigtuna-planen, översiktsplanens riksintressen på tapetsering-vasastan, Länsstyrelsernas blad om målning utomhus på trä på fasadmalning-danderyd med omskrivet FAQ-svar, Tyresö kommun – Måla om huset med «enligt Tyresö kommun» i svaret), SRC_DROP (fasadändringskällor på fasad Bromma, Farsta, Upplands Väsby, Vallentuna och fönster Täby); källkontrollen tar nu med FAQ-svar och ord som «planen», «bladet», «översiktsplanen», «kommunen skriver» – övriga träffar granskade för hand, inga fler luckor. FAQ: orten bara i frågor om pris, ROT och upplåtelseform (inte villa/radhus/lägenhet); Duvbos två lovfrågor sammanslagna; föreningarnas prisfråga på fasad Östermalm/Södermalm/Kungsholmen/Vasastan; «lika energisnålt som ett nytt» ersatt (Hässelby, Spånga, Enskede). Ingressens andra mening (hamnar överst i första sektionen) omskriven på 31 sidor så att den står för sig själv (LEAD_FIX). «priset för … på <Ort>», «finns beskrivna». Nya description på 8 sidor till (fonsterrenovering-danderyd i seo_overrides). Kontroll: tj_check inkl. byggtorg 0 fel, parvis max 24,7 % fönster / 22,0 % fasad / 22,4 % tapet, byggtorg max 7,2 %, ord 793–899 / 800–900 / 777–900, htmlcheck 0 fel, seo_overrides --check OK.
- 2026-11-19 (natt, gren grids-2026-11-19, **ej deployad – väntar på ägarens «ok» på piloten golvslipning**): **Pilotmallen utrullad på fönsterrenovering-, fasadmålning- och tapetsering-<ort> (3 × 33 sidor).** Ny modul tools/tj_mall_deltjanster.py (körs i tjanster_v1.py efter piloten; tj_v*-modulernas innehåll orört): 700–900 ord redaktionell text (mätt som i piloten: fönster 793–899, fasad 807–900, tapet 773–899), title «<Tjänst> <Ort> – <vinkel>[, gratis offert | , ROT]» (≤ 60, GSC-titlarna i seo_overrides.py behålls), H1 «<Tjänst> <Ort> – gratis besök och kostnadsförslag» (seo_overrides.h1_overrides), sidans egna sektioner i ordning så många som ryms, steg, ny sektion «Hur lång tid tar …» och prisstycke «Vi publicerar inga prislistor …» med länk i texten till hubben – båda ur hubbens granskade text, i tre formuleringar (annars > 25 % likhet), «Tidplanen står i kostnadsförslaget». ROT: sidans egna regler för boendeformen + hubbens summering (30 %, 50 000/75 000 kr, material och resor ger inget avdrag); fasad på föreningshus (inget avdrag) oförändrad. FAQ: prisfråga med orten + upp till tre egna; egna pris- och tidsfrågor utgår; orten bara i frågor om pris, ROT och boendeform. Källor: varje källa knuten till de block i originalsidan som använder den (organisation + EVIDENCE, ca 100 mönster för bl.a. SBF-artiklar), står kvar bara om blocket står kvar; 8 källor som inte användes ens före struken. Nya description på 41 sidor där den gamla nämnde strukna sektioner. TJ_HUB/brödsmula → fasadmalning.html, tapetsering.html, fonsterrenovering.html; malare.html och fonsterbyte.html behåller sina ortslistor via TJ_HUB_EXTRA (oförändrade). seo_overrides: description för fonsterrenovering-botkyrka/-solna kortade till ≤ 158. Kontroll: tj_check (inkl. byggtorg) 0 fel, parvis max 24,5 % (fönster), 22,7 % (fasad), 22,3 % (tapet); 1 H1, unika titlar ≤ 60, description 130–158, länkar/ankare OK, ingen kyrillisk text; ingen horisontell scroll 390/1440 px (headless Chrome, 2 sidor per tjänst). Diff: 99 ortsidor + sok.html (sökindexets description) + tools; sitemap oförändrad (lastmod 2026-11-18 redan satt).
- 2026-11-18 (granskning, samma gren): **Rättelser efter granskning.** ds-taklia.css: `@media (max-width:480px)` – formulärrubriken i hero får radbrytas (kortet stack ut ca 20 px på 390/360 px på sidor med långa tjänstenamn); eftersom CSS ändrades är HELA sajten omgenererad med nya ?v=-hashar (style.css, main.js, ds-taklia.css; takbyte.html för hand) och sitemap-lastmod är 2026-11-18 på alla sidor. Pilot golvslipning: källistan visar bara källor som den synliga texten använder (EVIDENCE i tj_pilot_golvslipning.py) + LACK 22 på alla 33 sidor; orten bara i frågor om pris, ROT och boendeform; frågan om tid struken ur FAQ (står i egen sektion); hänvisningar till strukna sektioner (Bromma, Huddinge) pekar på hubben; Lidingö: kökssektionen först; Sollentuna-title utan «massivt trä och lamell». Hubbar: inga nya löften (tidplan «dag för dag», reservrulle, kontroll hos kommunen, prov av kitt), «inga prislistor» i stället för «inga fasta priser», non-woven-påståendet ersatt, ortslistorna i ren ortsordning. Bilder: golvslipning-1/-2, fasadmalning-1/-2, tapetsering-2/-3 omgjorda; golvslipning-3 fick ny alt-text. tj_check.py: pilotsidor mäts mot 700–900 ord redaktionell text.
- 2026-11-18: **SEO-plan 18.11 (avsnitt 4/4a), gren seo-2026-11-18, ej deployad – granskas först.** (1) Fyra nya hubbar för deltjänster: golvslipning.html, fasadmalning.html, tapetsering.html, fonsterrenovering.html (tools/tj_v33_hubbar.py, ca 1 500–1 600 ord redaktionell text var, 3 flux-bilder var, lista med alla 33 ortsidor, sitemap, kort i tjanster.html och bygg.html, länk i texten från golvlaggning.html, malare.html och fonsterbyte.html). KP (OneDrive/KeyWords/2026-10-21): bara «tapetsering stockholm» (50) finns som exakt fråga; för övriga finns huvudordet (golvslipning 500, fasadmålning 500, renovera fönster 500) men inte «<tjänst> stockholm». (2) Pilot golvslipning: alla 33 golvslipning-<ort>.html efter en mall (tools/tj_pilot_golvslipning.py): 760–895 ord, title «Golvslipning <Ort> – …», H1 «Golvslipning <Ort> – gratis besök och kostnadsförslag» (seo_overrides.py h1_overrides), sektion om tid, pris med länk till golvslipning.html, FAQ med orten i varje fråga; brödsmula och kort pekar på golvslipning.html. Fasadmålning/tapetsering/fönsterrenovering-<ort> är orörda (brödsmula kvar på malare.html/fonsterbyte.html) tills ägaren sagt «ok» – byt då TJ_HUB i tjanster_v1.py. (3) totalrenovering-bromma.html → länk «totalentreprenad i Bromma» till byggforetag-bromma.html. (4) Länkar till takbytepris.nu borttagna från papptak.html, vad-kostar-takbyte.html, kalkylator-takbyte.html. Övrigt: generate.py bygg.html-title synkad med handändringen 11.11 (d54ee25c) – annars skrev generatorn tillbaka «total entreprenad»; gen_images_flux.py fick User-Agent (API:t svarade 403). OBS: generatorn ger ny ?v=-hash för style.css/main.js på alla sidor (assets ändrades 13.11 utan omgenerering) – bara de ändrade sidorna är incheckade här, övriga återställda. Känt fel, ej åtgärdat: på 390 px klipps hero ca 20 px på alla fonsterrenovering-sidor (formulärrubriken «Få offert på fönsterrenovering» är bredare än kortet).
- 2026-10-25: **Tjänster v1 (ägarbeslut: sajten täcker alla Geals byggtjänster).** 7 tjänstehubbar (badrumsrenovering, koksrenovering, malare, golvlaggning inkl. golvslipning, snickare, fasadrenovering, fonsterbyte) + 18 ortsidor (malare ×8, badrumsrenovering ×3, snickare ×5, byggforetag-taby/-lidingo med byggfirma.html som hubb). Innehåll i tools/tj_*.py, register tools/tjanster_v1.py, kontroll tools/tj_check.py (= similarity.py --tjanster: parvis inom tjänst ≤25 %, mot ortens taksidor ≤25 %, mot byggtorg.se ≤15 %). Footer (alla sidor), tjanster.html (sektion Bygg & renovering), bygg.html, byggfirma.html (byggföretag-ortsidor), sitemap. 50 flux-bilder. Gren tjanster-v1, ej deployad. Kvar: attefallshus.html/attefallshus-regler.html/friggebod.html kan ha regler från före 1.12.2025; takreno_orter.py Vallentuna stämmer (K76 Kårsta utgått enligt planeringsstrategin).
- 2026-10-21: **Ny sida /papptak.html** (KP: papptak pris 500, lägga papptak 500, byta papptak/takläggning papptak m.fl. 50). Service+HowTo+FAQPage+Breadcrumb, inga priser – länk till takbytepris.nu (papp-kalkyl). Inlänkar: plattak, takbyte, takmaterial-livslangd, vad-kostar-takbyte, tjanster.html (ruta). **vad-kostar-takbyte.html utökad** med sektion "Takbyte pris per kvm" (takyta vs boyta, lutningsfaktor, 100/150/200 kvm) + FAQ; title/H1 med "per kvm". "Takbyte pris" ägs fortsatt av takbytepris.nu. Gren seo-new-2026-10-21, ej deployad.
- 2026-10-15: topp-runda (se session överst): takbesiktning, kostnad/ROT-räknare, Sollentuna/Täby, material-CTR, startsidans ortslänkar, 4 off-topic-sidor noindex.
- 2026-10-14: **GSC near-miss-runda** (28 d t.o.m. 11.10: 1 klick / 5 448 visn. / pos 48). Ortsidor: egna title/desc + ny sektion "Takbyte och takrenovering i …" + FAQ för Danderyd (377 visn., takrenovering/takbyte danderyd pos 18–20, djursholm 26), Sundbyberg (pos 25, plåtarbeten 28), Spånga (takrenovering i spånga 15, takomläggning 27), Solna (takrenovering solna 25); Säter-title med Stora Skedvi. Kannibalisering: taklaggare-bromma.html → stadsdelar (Mariehäll/Nockeby/Ängby/Ålsten) så att startsidan bär "takläggare bromma" (pos 10,9); mala-plattak.html → beslutsintent "måla om eller byta" (takmalning.html tar alla målnings-sökord). Dalarna: kontextlänkar Borlänge/Falun/Säter från dalarna.html + omraden.html (ortsidorna utom Säter har 0 visn.; hubben tar "takläggare falun"). Teknik: alla desc ≤155 (37 sidor var över), startsidans JSON-LD utan å/ä/ö → fullständig RoofingContractor (@id, geo, öppettider, 27 orter) + FAQPage = synlig text, geo.placename Bromma, @id i Service.provider, 301 artikel.html → faq.html (gammal sida "Geal Tak AB" låg kvar på servern, 200 utan canonical). **Ägare efter deploy:** GSC URL-inspektion → begär indexering av https://villatakservice.se/ (GSC visar http://-varianten med 430 visn.), taklaggare-falun/-borlange, Danderyd/Sundbyberg/Spånga/Solna. Uppföljning i GSC: 2026-11-11.
- 2026-10-08: **Ny sida /hyra-taklaggare.html** (bemanning bygg, B2B: takläggare/plåtslagare/byggarbetare). Title "Hyra takläggare – bemanning bygg i Stockholm", H1 "Hyra takläggare i Stockholm", Service+FAQPage+Breadcrumb, sitemap, rutor i tjanster.html + bygg.html. Inga priser/kollektivavtal/antal/svarstider; trust = F-skatt, ansvarsförsäkring och ID06 (som byggfirma.html). Kritikergranskad 1280/390, validering grön.
- 2026-09-07: **GSC-fix "Duplicate without user-selected canonical"** → `.htaccess` med 301 (http→https, www→icke-www, /index.html→/) + säkerhetsheaders (HSTS, nosniff, X-Frame, Referrer/Permissions-Policy) + cache-headers. Verifierat LIVE: alla redirects 301 rätt, headers aktiva. Full teknisk audit körd: 0 dubbletttitlar/desc, alla canonicals rätt host, 59/59 sitemap-URL:er = 200, 404 ger 404, 143 JSON-LD valida, sitemap lastmod färsk. **Ägaren:** klicka "VALIDATE FIX" i GSC på duplicate-felet. Kvar (valfritt): titlar >60 tecken (kosmetiskt), OSM-kart-iframe på kontakt = enda externa requesten.
- 2026-09-06: Fas 1b — +friggebod, +fritidshus (bygg), +attefallshus-regler, +vad-kostar-bygga-hus (near-miss). Ads-kampanjplan i docs/ads-plan.md. 61 sidor, validering grön (0 trasiga/orphans, 143 JSON-LD).
- 2026-09-06: LIVE i prod via FTP-autodeploy (GitHub Actions). Sitemap submittad + "Success" i GSC (47 URL). Kontaktformulär byggt utan tredjepart (`sendmail.php` → info@villatakservice.se, honeypot + validering + tack.html). Testat: valid→tack, ogiltig→fel, honeypot→tyst.
- 2026-09-06: UX/UI + a11y + prestanda: focus/skip-link/reduced-motion/scroll-margin, favicon, 404, självhostat Inter, lokala webp-bilder. 0 externa resurser kvar.
- 2026-09-06: E-E-A-T-audit (bygghub.nu) genomläst; tillämpliga punkter inarbetade — integritetspolicy, FAQ-sida, förstärkt kontakt/om-oss. 47 sidor totalt, validering grön (0 trasiga, 0 orphans, 105 JSON-LD ok).
- 2026-09-06: Audit klar. Brief + worklog uppdaterade med autonomt läge + topical-authority-addendum.
- 2026-09-06: Byggt generator + 40 nya sidor (6 tjänster, villa-pillar, områdes-hub, 10 orter, 22 artiklar), patchat 6 ursprungssidor (NAP/domän/nav/footer/schema), skapat sitemap.xml + robots.txt, byggt om artiklar-hubben, tagit bort dubblett artikel.html. Verifiering grön (0 trasiga länkar, 0 orphans, 102 valida JSON-LD). Totalt 45 sidor.
