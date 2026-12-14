# Yempik Research Methodology

Open, reproducible methodology for **Yempik Research** industrial studies based on Italian statutory financial statements (*bilanci d'esercizio depositati al Registro Imprese*).

This document explains how companies are selected, which exact statutory lines are extracted from OIC and IAS/IFRS filings, how ratios are computed and verified, and how operational AI disclosures are audited. Anyone can verify the published numbers by running [`scripts/verify_pilota.py`](./scripts/verify_pilota.py) against the open CSV/JSON dataset.

---

## 1. Selection Criteria (Vertical #1: Custom-Order Manufacturing)

Companies in the `2026-manifattura-su-commessa` cohort must satisfy four observable criteria verified against public company websites and Italian Business Register filings:

1. **Operating model:** Engineer-to-order (ETO) or custom-configured machinery, transfer lines, robotic cells, or industrial plants engineered against customer specifications.
2. **Geography (pilot tranche):** Registered headquarters and manufacturing plants in **Turin (TO)**, **Brescia (BS)**, or **Bergamo (BG)** (extending to Piedmont, Lombardy, Veneto, and Emilia-Romagna in the 30-company `v2.0` release).
3. **Scale window:** EUR 20M to EUR 150M annual revenue and 50 to 1,000 average employees.
4. **Primary filing availability:** Full FY 2025 statutory package (*Stato Patrimoniale*, *Conto Economico*, *Nota Integrativa*, and *Relazione sulla Gestione*) filed for fiscal year ended 31 December 2025.

---

## 2. Primary Data Sources & Accounting Perimeter

- **Sources:** Nine full FY 2025 statutory financial statements acquired on 10 December 2026 from the official Italian Business Register (**Registro Imprese / InfoCamere**, EUR 2.50 per filing, total primary source cost EUR 22.50), plus the publicly published FY 2025 Annual Financial Report of **Fidia S.p.A.** (Investor Relations).
- **Accounting standards:** Eight companies report under Italian national GAAP (**OIC**, Italian Civil Code arts. 2424 and 2425); two companies (**Fidia S.p.A. Parent** and **Tiesse Robot S.p.A.**) report under **IAS/IFRS**.
- **Privacy and licensing boundary:** Purchased InfoCamere PDF documents are not redistributed in this repository to respect InfoCamere terms. Individual company losses or distress figures are excluded from the diplomatic public CSV and reported only in district-level aggregates.

---

## 3. Statutory Line Mapping & Formulas

| Metric | Statutory Source (OIC / Italian Civil Code) | Formula / Rule | IFRS Alignment Note |
| --- | --- | --- | --- |
| **Average headcount** (`dipendenti_medi_art2427`) | *Nota Integrativa*, table required by **art. 2427, c. 1, n. 15 c.c.** | Official annual average headcount by legal category. | For Tiesse Robot S.p.A., category breakdown is reported at 31/12/2025 (80 total: 53 white-collar, 27 blue-collar; annual average 78.97 rounded to 79.0). |
| **Office & engineering share** (`pct_colletti_bianchi`) | Sum of *Dirigenti + Quadri + Impiegati* in art. 2427 table | `(white_collar / denominator) * 100` (1 decimal). | Minor residual categories (apprentices / *altri*) remain in total headcount; hence aggregate `59.3%` white-collar + `40.3%` blue-collar = `99.6%` (`0.4%` residual). |
| **Inventory days** (`giorni_rimanenze`) | Balance Sheet Assets **C.I** (*Rimanenze*, including **C.I.3** *Lavori in corso su ordinazione*) / Income Statement **A.1** (*Ricavi delle vendite*) | `(Total Inventory / FY 2025 Revenues) * 365`, rounded to nearest integer. | Same formula applied on IFRS Inventories / Revenues. |
| **Customer advances coverage** (`copertura_acconti_pct`) | Balance Sheet Liabilities **D.6** (*Acconti*) / Assets **C.I** (*Rimanenze*) | `(Customer Advances / Total Inventory) * 100`. | Marked `N/D` (null in JSON) for Tiesse Robot S.p.A. because its IFRS statement does not isolate customer advances on a standalone line equivalent to OIC D.6. |

---

## 4. Operational AI Audit Taxonomy (`menzione_ai_relazione`)

Every FY 2025 *Relazione sulla Gestione* (Management Report) and R&D disclosure section is audited in full text and assigned to one of three mutually exclusive buckets:

1. **`si_operativo` (Operational AI project documented):** The filing names concrete internal systems, software modules, or R&D programs using AI in production or engineering workflows (e.g., Saet `InduAgent AI` and `DocAI` on pp. 52-53; Fidia `ASK FIDIA (AI)` with EKR on p. 16; Buffoli Transfer industrial AI and integrated software in R&D).
2. **`solo_macro` (Macroeconomic mention only):** AI appears exclusively inside a generic macroeconomic or GDP outlook paragraph (e.g., IMF World Economic Outlook commentary), with zero internal company initiatives described (Tiesse Robot, Vigel).
3. **`no` (No reference to AI):** Zero mentions of artificial intelligence, machine learning, or generative AI anywhere in the FY 2025 statutory report (Automha, Faccin, Belotti, Eurotherm, Gnutti Transfer).

---

## 5. Reproducible Verification

Every aggregate figure published on `yempik.com/ricerca/commesse-manifattura` and `yempik.com/en/research/custom-order-manufacturing` can be verified locally with Python 3.9+ (no external packages required):

```bash
python3 scripts/verify_pilota.py
```

The script validates:
- exact CSV column schema and allowed enum values;
- headcount composition consistency per company and across districts (`59.3%` overall, `56.5%` Brescia and Bergamo weighted aggregate, `63.5%` Turin weighted aggregate);
- consistency between the CSV and JSON distributions;
- AI classification counts (`3` operational, `2` macro only, `5` none) and accounting standard split (`8` OIC, `2` IFRS).

---

## 6. Nota metodologica in italiano (sintesi)

I dati del pilota `v1.0` derivano integralmente da 9 bilanci d'esercizio ufficiali al 31 dicembre 2025 acquisiti dal Registro Imprese (InfoCamere) il 10 dicembre 2026 e dalla Relazione Finanziaria Annuale 2025 pubblica di Fidia S.p.A. Tutte le metriche pubbliche (composizione dell'organico ex art. 2427 c.c., giorni di rimanenze `C.I / A.1 * 365`, copertura acconti `D.6 / C.I`, classificazione testuale delle iniziative AI in Relazione sulla Gestione) sono verificabili in autonomia eseguendo `python3 scripts/verify_pilota.py`.

Per segnalazioni, rettifiche o note di contesto da parte delle imprese citate: **founders@yempik.ai**.
