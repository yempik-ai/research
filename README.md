# Yempik Research

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25187851.svg)](https://doi.org/10.5281/zenodo.25187851)
[![Hugging Face Datasets](https://img.shields.io/badge/Hugging_Face-Dataset-FFD21E?logo=huggingface&logoColor=101110)](https://huggingface.co/datasets/Yempik/italian-custom-order-manufacturing-2026)

Open datasets, verification scripts, editorial charts, and statutory extraction methodology for **Yempik Research**, the applied industrial observatory of [Yempik](https://www.yempik.com) (Turin, Italy).

All public datasets, scripts, and charts in this repository are released under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](./LICENSE)** so journalists, researchers, industrial associations, and executives can audit the public records, check aggregate consistency, and reuse the tables and charts with attribution.

## Active studies

| Version | Study | Scope | Interactive reports | Datasets & code |
| --- | --- | --- | --- | --- |
| `v1.0.2` (2026-12-14) | **Italian Custom-Order Manufacturing (FY 2025 Filings)** | 10 official 31/12/2025 financial statements across Turin, Brescia, and Bergamo (EUR 359.3M combined revenues, 1,192.5 avg employees) | [IT Report](https://www.yempik.com/ricerca/commesse-manifattura) / [EN Report](https://www.yempik.com/en/research/custom-order-manufacturing) | [CSV](./datasets/2026-manifattura-su-commessa/pilota-10-bilanci-2025.csv) / [JSON](./datasets/2026-manifattura-su-commessa/pilota-10-bilanci-2025.json) / [Hugging Face](https://huggingface.co/datasets/Yempik/italian-custom-order-manufacturing-2026) / [Verifier](./scripts/verify_pilota.py) |

---

## Methodology & verification

Read the full statutory extraction, formula definitions, and AI audit protocol in **[`METHODOLOGY.md`](./METHODOLOGY.md)**. Run `python3 scripts/verify_pilota.py` (Python 3.9+, zero dependencies) to recompute the headcount, district, inventory-days median, and AI aggregates from the open CSV, verify 120-cell CSV/JSON parity, and check that the published economic aggregates are arithmetically consistent with each other:

```bash
python3 scripts/verify_pilota.py
```

Company-level revenue, inventory, EBITDA, and customer advances in euros are not in the public files, so those economic totals can be checked for internal arithmetic consistency rather than rebuilt from scratch from the open CSV.

---

## Key findings: Custom-order manufacturing 2025 (Pilot, v1.0.2)

*Sintesi in italiano e inglese della prima tranche su 10 costruttori italiani di macchine e impianti su commessa (Torino, Brescia, Bergamo), estratta da 9 fascicoli integrali (XBRL/PDF) depositati al Registro Imprese (InfoCamere) e dalla Relazione Finanziaria Annuale 2025 pubblica di Fidia S.p.A. (bilancio separato Capogruppo).*

1. **59.3% white-collar workforce (art. 2427 c.c.):** Across 1,192.5 average employees, 707.5 are executives, managers, or white-collar engineering/office staff versus 480.0 shop-floor workers (40.3%). Office and technical staff outnumber blue-collar workers in **9 out of 10 companies** (peaking at 81.0% in Automha, 76.7% in Saet, 73.2% in Fidia, and 66.3% in Tiesse Robot on its 80-head year-end split). Aggregate white-collar share is **56.5%** across Brescia and Bergamo (400.0 / 708.0) and **63.5%** across Turin (307.5 / 484.5).
2. **EUR 202.3M tied up in inventory and work-in-progress (56.3% of revenues, 205 aggregate days; 161.5 median days):** Cash resilience depends on customer advances coverage (OIC line D.6 plus Fidia IFRS standalone customer advances line): across the **9 companies** reporting standalone customer advances, aggregate coverage is **68.5%** (EUR 134.7M on EUR 196.6M inventory; 69.2% on the 8 OIC firms only), led by Eurotherm (56 days, **153.7%**) and Faccin (132 days, **107.3%**).
3. **Sharp district divergence and 6x EBITDA spread at equal scale:** The 6 Lombardy builders (Brescia and Bergamo) grew **+4.4% YoY** to EUR 261.6M with **EUR 35.3M aggregate EBITDA (13.5% of revenues)**, while the 4 Turin builders contracted **-34.7% YoY** due to the automotive slowdown (with Eurotherm bucking the trend at +23.0%). Within the EUR 31-33M revenue tier, EBITDA ranges up to sixfold, led by Belotti S.p.A. at **EUR 10.17M EBITDA** (31.6% of Value of Production / 32.1% of A.1 revenues, EUR 6.83M net profit, EUR 178,587 value added per employee).
4. **Operational AI adoption in 2025 management reports (3 out of 10):** Only three companies document concrete AI systems in their 2025 *Relazione sulla Gestione*: **Saet S.p.A.** (`InduAgent AI` offline/online technical assistants on induction machines and `DocAI` for 50+ language technical translation across Word manuals, PLC Excel alarm lists, and CAD DXF files), **Fidia S.p.A.** (`ASK FIDIA (AI)` secure generative knowledge base with EKR), and **Buffoli Transfer S.p.A.** (industrial AI and integrated software in R&D). Two cite AI only in macroeconomic GDP context; five make no mention of AI.

## Downloadable publication charts (CC BY 4.0)

Ready-to-embed 2x PNG and vector SVG charts with source attribution live in [`charts/2026-manifattura-su-commessa/`](./charts/2026-manifattura-su-commessa/):

- **Italian:** [01 Organico (PNG)](./charts/2026-manifattura-su-commessa/it/01-organico-uffici-vs-operai.png) | [02 Rimanenze e acconti (PNG)](./charts/2026-manifattura-su-commessa/it/02-rimanenze-e-copertura-acconti.png) | [03 Adozione AI (PNG)](./charts/2026-manifattura-su-commessa/it/03-adozione-ai-bilanci-2025.png)
- **English:** [01 Workforce mix (PNG)](./charts/2026-manifattura-su-commessa/en/01-workforce-office-vs-shop-floor.png) | [02 Inventory & advances (PNG)](./charts/2026-manifattura-su-commessa/en/02-inventory-days-and-advances-coverage.png) | [03 AI adoption (PNG)](./charts/2026-manifattura-su-commessa/en/03-ai-adoption-fy2025-filings.png)

## Quickstart (Python / Pandas)

```python
import pandas as pd

url = "https://raw.githubusercontent.com/yempik-ai/research/main/datasets/2026-manifattura-su-commessa/pilota-10-bilanci-2025.csv"
df = pd.read_csv(url)
print(df[["azienda", "provincia", "pct_colletti_bianchi", "giorni_rimanenze", "menzione_ai_relazione"]])
```

## Changelog

- **`v1.0.2` (2026-12-14):** Independent forensic audit pass reconciled against all 10 unrounded statutory FY 2025 filings (8 XBRL + 2 IFRS PDFs): fixed JSON `inventory_share_of_revenues_pct` (`56.0` -> `56.3`), moved aggregate customer advances coverage to like-for-like 9-company base (`66.6%` -> `68.5%`, EUR 134.7M / EUR 196.6M; 69.2% OIC-only), updated median inventory days (`161.5`) and Tiesse Robot half-up share (`66.2` -> `66.3`), fixed Chart 01 shop-floor bar scaling and Chart 02 legend, tightened `verify_pilota.py` with 120-cell CSV/JSON parity + JSON economic consistency assertions + Hugging Face path support, and aligned reproducibility claims with the exact scope verified by the script.
- **`v1.0.1` (2026-12-14):** Added `METHODOLOGY.md`, JSON export, `verify_pilota.py`, Zenodo metadata, Hugging Face mirror, and IT/EN SVG+PNG charts.
- **`v1.0.0` (2026-12-10):** Initial open CSV release and Frictionless `datapackage.json`.

## How to cite (CC BY 4.0)

GitHub exposes structured APA and BibTeX citations via [`CITATION.cff`](./CITATION.cff), and `.zenodo.json` is configured for Zenodo DOI archiving on each release (Concept DOI `10.5281/zenodo.25187851` always resolves to the latest version). Standard attribution:

> Yempik Research (2026), "Manifattura su commessa: sei addetti su dieci lavorano in ufficio. Analisi su 10 bilanci ufficiali 2025 tra Torino, Brescia e Bergamo (v1.0.2)", edited by Raffaele Zarrelli, DOI: 10.5281/zenodo.25187851, https://www.yempik.com/ricerca/commesse-manifattura

## Editorial policy, scope limits, and rectifications

All figures and project descriptions derive exclusively from public statutory financial statements for FY 2025 extracted on 10 December 2026 from Registro Imprese (InfoCamere) and Fidia S.p.A. Investor Relations. Raw purchased PDF/XBRL filings remain outside this public repository. This research is strictly informational and industrial in nature: it does not constitute financial advice, credit evaluation, or commercial judgment on individual companies.

Any cited company wishing to provide context notes, clarifications, or project updates can write to **founders@yempik.ai**.

## About Yempik

- Interactive report (Italian): [https://www.yempik.com/ricerca/commesse-manifattura](https://www.yempik.com/ricerca/commesse-manifattura)
- Interactive report (English): [https://www.yempik.com/en/research/custom-order-manufacturing](https://www.yempik.com/en/research/custom-order-manufacturing)
- Methodology: [METHODOLOGY.md](./METHODOLOGY.md)
- Technical office AI acceptance testing (MIT CLI + CC BY 4.0 protocol): [yempik-ai/collaudo](https://github.com/yempik-ai/collaudo) ([IT](https://www.yempik.com/protocollo-ufficio-tecnico-ai) / [EN](https://www.yempik.com/en/technical-office-ai-acceptance-test))
- Yempik website: [https://www.yempik.com](https://www.yempik.com)
- Research lead: [Raffaele Zarrelli](https://www.yempik.com/raffaele-zarrelli) (AI Architect & Founder) with [Simone Bova](https://www.yempik.com/simone-bova) (CTO & Founder)
