# Yempik Research Methodology

Open methodology for **Yempik Research** industrial studies based on Italian statutory financial statements (*bilanci d'esercizio depositati al Registro Imprese*).

This document explains how companies are selected, which exact statutory lines are extracted from OIC and IAS/IFRS filings, how ratios and rounding rules are defined, and how operational AI disclosures are audited. Anyone can recompute the headcount and AI figures and check the internal arithmetic consistency of the economic aggregates by running [`scripts/verify_pilota.py`](./scripts/verify_pilota.py) against the open CSV/JSON dataset.

---

## 1. Selection Criteria (Vertical #1: Custom-Order Manufacturing)

Companies in the `2026-manifattura-su-commessa` cohort must satisfy four observable criteria verified against public company websites and Italian Business Register filings:

1. **Operating model:** Engineer-to-order (ETO) or custom-configured machinery, transfer lines, robotic cells, or industrial plants engineered against customer specifications.
2. **Geography (pilot tranche):** Registered headquarters and manufacturing plants in **Turin (TO)**, **Brescia (BS)**, or **Bergamo (BG)** (extending to Piedmont, Lombardy, Veneto, and Emilia-Romagna in the 30-company `v2.0` release).
3. **Scale window:** EUR 20M to EUR 150M annual FY 2025 revenue and 50 to 1,000 average employees (all 10 pilot companies clear EUR 20M revenue, from Vigel at EUR 20.13M and Fidia Parent at EUR 21.04M up to Gnutti Transfer at EUR 65.22M).
4. **Primary filing availability:** Full FY 2025 statutory package (*Stato Patrimoniale*, *Conto Economico*, *Nota Integrativa*, and *Relazione sulla Gestione*) filed for fiscal year ended 31 December 2025.

---

## 2. Primary Data Sources & Accounting Perimeter

- **Sources:** Nine full FY 2025 statutory financial statements (official XBRL + PDF packages) acquired on 10 December 2026 from the Italian Business Register (**Registro Imprese / InfoCamere**, EUR 2.50 per filing, total primary source cost EUR 22.50), plus the publicly published FY 2025 Annual Financial Report of **Fidia S.p.A.** (Parent separate financial statements, Investor Relations).
- **Accounting standards:** Eight companies report under Italian national GAAP (**OIC**, Italian Civil Code arts. 2424 and 2425); two companies (**Fidia S.p.A. Parent** and **Tiesse Robot S.p.A.**) report under **IAS/IFRS**.
- **Privacy and licensing boundary:** Purchased InfoCamere PDF/XBRL documents are not redistributed in this repository to respect InfoCamere terms. Individual company revenue, inventory, EBITDA, and net loss figures are excluded from the diplomatic public CSV and reported only in aggregate or district totals.

---

## 3. Statutory Line Mapping, Formulas & Rounding

All published percentages and days are computed from unrounded euro figures extracted from the statutory filings and rounded using **Decimal `ROUND_HALF_UP`** (1 decimal for percentages, integer for aggregate days, exact median `161.5` for the 10-company inventory-days distribution).

| Metric | Statutory Source (OIC / Italian Civil Code) | Formula / Rule | IFRS Alignment & Limitations |
| --- | --- | --- | --- |
| **Average headcount** (`dipendenti_medi_art2427`) | *Nota Integrativa*, table required by **art. 2427, c. 1, n. 15 c.c.** | Official annual average headcount by legal category (`1,192.5` total). | For Tiesse Robot S.p.A., the filing reports annual average headcount (`78.97`, rounded to `79.0`) alongside a year-end 31/12/2025 category split summing to `80` (`53` white-collar, `27` blue-collar). Three OIC firms include `6` residual heads (apprentices / *altri*: Buffoli `2`, Belotti `1`, Vigel `3`), offset by Tiesse's `-1` mixed basis to a net `5.0` difference (`1,192.5 - 707.5 - 480.0`). |
| **Office & engineering share** (`pct_colletti_bianchi`) | Sum of *Dirigenti + Quadri + Impiegati* in art. 2427 table | `(white_collar / denominator) * 100` (`ROUND_HALF_UP`, 1 decimal). | Denominator is `dipendenti_medi_art2427` for 9 companies and `80` (year-end total) for Tiesse Robot (`53 / 80 = 66.25% -> 66.3%`). Aggregate white-collar share is `707.5 / 1,192.5 = 59.3%`; aggregate shop-floor share is `480.0 / 1,192.5 = 40.3%`. |
| **Revenues & YoY change** | Income Statement **A.1** (*Ricavi delle vendite e delle prestazioni*) | Aggregate FY 2025 (`EUR 359.31M -> 359.3M`) vs FY 2024 (`EUR 400.36M -> 400.4M`); `(Rev25 - Rev24) / Rev24 * 100 = -10.3%`. | IFRS *Ricavi* (Tiesse Robot `EUR 26.71M`, Fidia Parent *Ricavi netti* `EUR 21.04M`). |
| **Inventory share & days** (`giorni_rimanenze`) | Balance Sheet Assets **C.I** (*Rimanenze*, including **C.I.3** *Lavori in corso su ordinazione*) / **A.1** | Share: `Total Inventory / FY 2025 Revenues = 202.27M / 359.31M = 56.3%`. Aggregate days: `(202.27M / 359.31M) * 365 = 205.48 -> 205` days (district aggregates: BS+BG `224.94 -> 225`, Turin `153.37 -> 153`). | Under **IFRS 15**, contract work-in-progress may be presented as contract assets net of progress billings rather than inside statutory inventories. Fidia (`79` days) and Tiesse Robot (`77` days) sit at the lower end of the distribution partly due to IFRS presentation; OIC-only aggregates are noted alongside where relevant. |
| **Customer advances coverage** (`copertura_acconti_pct`) | Balance Sheet Liabilities **D.6** (*Acconti*) / Assets **C.I** (*Rimanenze*) | Like-for-like aggregate across the **9 companies** reporting standalone customer advances: `EUR 134.74M / EUR 196.63M = 68.5%` (OIC-only 8 companies: `EUR 132.98M / EUR 192.08M = 69.2%`). | Includes **Fidia S.p.A. (IFRS)** using the standalone *Acconti da clienti* line in current liabilities notes (`EUR 1.76M / EUR 4.55M = 38.7%`). Marked `N/D` (null in JSON) for **Tiesse Robot S.p.A.** because its IFRS balance sheet does not expose an equivalent standalone liability line (a `EUR 0.52M` breakdown appears only inside trade payables notes). |
| **EBITDA & margin** | OIC `(A - B) + B.10.a + B.10.b` (EBIT plus intangible and tangible depreciation, excluding credit write-downs B.10.d) | District aggregate BS+BG (6 firms): `EUR 35.27M -> 35.3M` on `EUR 261.59M` revenues (`13.5%` of revenues). | Tiesse Robot uses reported IFRS EBITDA (`EUR 3.50M`). Note on company-level examples cited in text: Belotti S.p.A. EBITDA (`EUR 10.17M`) equals `31.6%` of Value of Production (`EUR 32.18M`) and `32.1%` of A.1 revenues (`EUR 31.65M`); Gnutti Transfer (`EUR 8.54M`) equals `13.4%` of Value of Production (`EUR 63.47M`) and `13.1%` of A.1 revenues (`EUR 65.22M`). |

---

## 4. Operational AI Audit Taxonomy (`menzione_ai_relazione`)

Every FY 2025 *Relazione sulla Gestione* (Management Report) and R&D disclosure section is audited in full text and assigned to one of three mutually exclusive buckets:

1. **`si_operativo` (Operational AI project documented):** The filing names concrete internal systems, software modules, or R&D programs using AI in production or engineering workflows (Saet `InduAgent AI` and `DocAI` on pp. 52-53; Fidia `ASK FIDIA (AI)` with EKR on p. 16; Buffoli Transfer industrial AI and integrated software in R&D).
2. **`solo_macro` (Macroeconomic mention only):** AI appears exclusively inside a generic macroeconomic or GDP outlook paragraph (e.g., IMF World Economic Outlook commentary), with zero internal company initiatives described (Tiesse Robot, Vigel).
3. **`no` (No reference to AI):** Zero mentions of artificial intelligence, machine learning, or generative AI anywhere in the FY 2025 statutory report (Automha, Faccin, Belotti, Eurotherm, Gnutti Transfer).

---

## 5. Verification Scope & Script

Run `python3 scripts/verify_pilota.py` (Python 3.9+, zero dependencies) in either the GitHub repository or the Hugging Face mirror to execute four checks:

```bash
python3 scripts/verify_pilota.py
```

1. **CSV schema & row integrity:** validates all 12 columns, allowed enums, exact `ROUND_HALF_UP` white-collar percentages, and the explicit headcount residual map.
2. **Full recomputation from CSV:** recomputes total headcount (`1,192.5`), white-collar (`707.5`, `59.3%`), shop-floor (`480.0`, `40.3%`), district headcount shares (`56.5%` BS+BG, `63.5%` Turin), inventory-days median (`161.5`) and range (`56` to `417`), accounting standards (`8` OIC, `2` IFRS), and AI classification counts (`3` operational, `2` macro only, `5` none).
3. **120-cell CSV/JSON parity:** verifies field-by-field equality between the CSV and JSON company records and aggregate headcount/count fields.
4. **Internal arithmetic consistency of JSON economic aggregates:** checks revenue and inventory district sums, YoY change (`-10.3%`), inventory share (`56.3%`), inventory days within rounding intervals (`205`, `225`, `153`), BS+BG EBITDA margin (`13.5%`), and 9-company like-for-like advances coverage (`68.5%`).

Company-level revenue, inventory, EBITDA, and customer advances in euros are not in the public CSV, so those economic totals can be checked for internal arithmetic consistency, not rebuilt from scratch from the public files.

---

## 6. Nota metodologica in italiano (sintesi)

I dati del pilota `v1.0.2` derivano integralmente da 9 bilanci d'esercizio ufficiali al 31 dicembre 2025 (file XBRL e PDF acquisiti dal Registro Imprese InfoCamere il 10 dicembre 2026) e dalla Relazione Finanziaria Annuale 2025 pubblica di Fidia S.p.A. (bilancio separato Capogruppo). Le metriche sull'organico (art. 2427 c.c.), la mediana dei giorni di rimanenze (`161,5`) e la classificazione AI si ricalcolano dal CSV aperto con `python3 scripts/verify_pilota.py`. Gli aggregati economici (`359,3M` ricavi, `202,3M` rimanenze pari al `56,3%` e `205` giorni aggregati, `68,5%` copertura acconti omogenea su 9 imprese, EBITDA BS+BG `35,3M` pari al `13,5%`) derivano dai valori in euro dei singoli bilanci, che non sono pubblicati individualmente nel CSV: lo script ne controlla la coerenza aritmetica interna, non li ricostruisce da zero.

Per segnalazioni, rettifiche o note di contesto da parte delle imprese citate: **founders@yempik.ai**.
