# Marketing Agent

Marketingový tým pro Claude Code: **53 marketingových skillů** a **7 specialistů** (subagentů). Hlavní Claude session dělá **team leada (CMO)**: menší úkoly zvládne sám, větší rozdělí mezi specialisty a jejich výsledky spojí do jednoho plánu.

Skilly pocházejí z open-source knihovny [marketingskills](MARKETINGSKILLS.md) (Corey Haines, licence MIT, verze 2.14.59).

## Jak to spustit

Tým se nainstaluje sám, jakmile Claude Code otevře tohle repo. Nic dalšího instalovat nemusíš.

- **V prohlížeči / appce (claude.ai/code):** založ novou session a jako repozitář vyber `ggbosky/marketing-agent`.
- **Lokálně v terminálu:**

  ```bash
  git clone https://github.com/ggbosky/marketing-agent.git
  ```

  ```bash
  cd marketing-agent && claude
  ```

Ověření: napiš `/agents`. Mělo by se ukázat 7 agentů týmu. Když napíšeš `/` a začneš psát třeba `cro`, nabídnou se ti skilly.

## Krok 1: Představ týmu svůj produkt (jednou)

Každý skill si nejdřív přečte soubor `.agents/product-marketing.md` (produkt, cílovka, konkurence, tón značky...). Vytvoříš ho tak, že napíšeš:

```
/product-marketing
```

Claude se tě vyptá na produkt, nebo si ho sám nastuduje z tvého webu (stačí mu dát URL). Soubor pak commitni, ať ho tým má v každé další session. Pokud děláš pro víc klientů, dej každému klientovi vlastní soubor do `.agents/brands/<klient>/product-marketing.md` a v zadání napiš, o kterého klienta jde.

## Krok 2: Zadávej práci

**A) Normálně česky.** Claude sám pozná, který skill použít:

```
Proč mi nekonvertuje tahle landing page? https://example.cz/cenik
Napiš 5 e-mailů na onboarding nových uživatelů.
Udělej SEO audit mého webu a seřaď problémy podle dopadu.
Kolik bych si měl účtovat za tarif Pro?
```

**B) Konkrétní skill přes lomítko**, když chceš mít jistotu:

```
/copywriting Přepiš hlavní stránku, cílovka jsou účetní firmy
/cold-email Sekvence 4 e-mailů pro CFO středních firem
/marketing-council Máme zdražit o 30 %, nebo přidat levnější tarif?
```

**C) Celý tým přes `/tym`.** Team lead vybere 2–4 specialisty, ti pracují paralelně a ty dostaneš jeden prioritizovaný plán, uložený do `deliverables/`:

```
/tym Připrav launch nové funkce "automatické faktury" na březen
/tym Kompletní audit webu https://example.cz: SEO, konverze, copy
/tym Marketingový plán na prvních 90 dní pro náš SaaS
```

**D) Konkrétního specialistu**, když chceš jen jeho:

```
Ať seo-specialist projde konkurenci a navrhne obsahový plán na Q1.
Použij performance-marketer a zkontroluj mi nastavení měření konverzí v GA4.
```

## Tým

| Specialista | Co dělá | Skilly |
|---|---|---|
| `marketing-strategist` | strategie, marketingový plán, výzkum zákazníků, konkurence, „rada expertů“ | product-marketing, marketing-plan, marketing-ideas, marketing-psychology, customer-research, competitor-profiling, reverse-engineer-marketing, marketing-council, marketing-loops |
| `seo-specialist` | SEO, viditelnost v AI vyhledávačích, obsahová strategie, struktura webu | seo-audit, ai-seo, site-architecture, programmatic-seo, schema, content-strategy, link-building, competitors, directory-submissions, aso |
| `cro-specialist` | konverze stránek a formulářů, registrace, onboarding, paywally, A/B testy | cro, signup, onboarding, popups, paywalls, ab-testing |
| `content-creator` | copy, e-mailové sekvence, sociální sítě, SMS, video, obrázky | copywriting, copy-editing, emails, social, sms, video, image |
| `performance-marketer` | placené reklamy, reklamní kreativa, analytika, měření konverzí, atribuce | ads, ad-creative, analytics, conversion-tracking, attribution, ab-testing |
| `growth-marketer` | doporučení a affiliate, churn, komunita, lead magnety, partnerství, influenceři, nabídka, eventy | referrals, free-tools, churn-prevention, community-marketing, lead-magnets, co-marketing, influencer-marketing, offers, events |
| `gtm-sales-specialist` | launch, ceny, RevOps, podklady pro obchod, prospecting, cold e-maily, PR | launch, pricing, revops, sales-enablement, prospecting, cold-email, public-relations |

Popis každého skillu najdeš v [MARKETINGSKILLS.md](MARKETINGSKILLS.md#available-skills) nebo v `skills/<název>/SKILL.md`.

## Napojení nástrojů (volitelné)

Bez napojení tým pracuje s tím, co mu dáš: URL, exporty, screenshoty, texty. Když chceš, aby četl rovnou z tvých účtů (GA4, Google Ads, Meta, HubSpot, Mailchimp...), postupuj podle [tools/SETUP.md](tools/SETUP.md). Přehled nástrojů je v [tools/REGISTRY.md](tools/REGISTRY.md). Klíče patří do `.env`, který se do gitu nedostane.

## Struktura repa

```
CLAUDE.md               instrukce pro team leada (hlavní session)
.claude/agents/         7 specialistů týmu
.claude/commands/tym.md příkaz /tym
.claude/skills          odkaz na skills/ (odsud Claude Code skilly načítá)
skills/                 53 skillů (SKILL.md + references/)
tools/                  návody k napojení marketingových nástrojů
.agents/                tvůj product-marketing.md (vytvoří /product-marketing)
deliverables/           hotové výstupy týmu
MARKETINGSKILLS.md      původní README knihovny
docs/upstream-github/   CI workflowy původní knihovny (vypnuté)
```

## Aktualizace skillů

Knihovna se vyvíjí. Novou verzi stáhneš a přepíšeš jen složku se skilly:

```bash
git clone --depth 1 https://github.com/coreyhaines31/marketingskills.git /tmp/marketingskills
```

```bash
rsync -a --delete /tmp/marketingskills/skills/ skills/ && cp /tmp/marketingskills/VERSIONS.md .
```

Nebo prostě napiš Claudovi: „aktualizuj marketingové skilly z upstreamu“.

## Poznámky

- `.claude/skills` je symbolický odkaz na `skills/`. Na Linuxu, macOS a v claude.ai/code funguje. Na Windows zapni v gitu `core.symlinks=true` (a vývojářský režim), jinak odkaz nahraď kopií složky `skills/`.
- CI workflowy původní knihovny (release, sync, validace) jsou přesunuté do `docs/upstream-github/`, aby ti v repu nic samo nespouštěly ani nevydávaly.
- Výstupy skillů jsou návrhy: čísla a tvrzení si před publikací ověř.
