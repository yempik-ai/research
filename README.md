# Yempik Research

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25187852.svg)](https://doi.org/10.5281/zenodo.25187852)
[![Hugging Face Datasets](https://img.shields.io/badge/Hugging_Face-Dataset-FFD21E?logo=huggingface&logoColor=101110)](https://huggingface.co/datasets/Yempik/italian-custom-order-manufacturing-2026)

Open datasets, reproducible verification scripts, editorial charts, and statutory extraction methodology for **Yempik Research**, the applied industrial observatory of [Yempik](https://www.yempik.com) (Turin, Italy).

All public datasets, scripts, and charts in this repository are released under **[Creative Commons Attribution 4.0 International (CC BY 4.0)](./LICENSE)** so journalists, researchers, industrial associations, and executives can verify every aggregate figure and reuse the tables and charts with attribution.

## Active studies

| Version | Study | Scope | Interactive reports | Datasets & code |
| --- | --- | --- | --- | --- |
| `v1.0.1` (2026-12-14) | **Italian Custom-Order Manufacturing (FY 2025 Filings)** | 10 official 31/12/2025 financial statements across Turin, Brescia, and Bergamo (EUR 359.3M combined revenues, 1,192.5 avg employees) | [IT Report](https://www.yempik.com/ricerca/commesse-manifattura) / [EN Report](https://www.yempik.com/en/research/custom-order-manufacturing) | [CSV](./datasets/2026-manifattura-su-commessa/pilota-10-bilanci-2025.csv) / [JSON](./datasets/2026-manifattura-su-commessa/pilota-10-bilanci-2025.json) / [Hugging Face](https://huggingface.co/datasets/Yempik/italian-custom-order-manufacturing-2026) / [Verifier](./scripts/verify_pilota.py) |

---

## Reproducible methodology & verification

Read the full statutory extraction and AI audit protocol in **[`METHODOLOGY.md`](./METHODOLOGY.md)** and verify every published aggregate locally (Python 3.9+, zero dependencies):

```bash
python3 scripts/verify_pilota.py
```

---

## Key findings: Custom-order manufacturing 2025 (Pilot, v1.0)

*Sintesi in italiano e inglese della prima tranche su 10 costruttori italiani di macchine e impianti su commessa (Torino, Brescia, Bergamo), estratta da 9 fascicoli integrali depositati al Registro Imprese (InfoCamere) e dalla Relazione Finanziaria Annuale 2025 pubblica di Fidia S.p.A.*

1. **59.3% white-collar workforce (art. 2427 c.c.):** Across 1,192.5 average employees, 707.5 are executives, managers, or white-collar engineering/office staff versus 480 shop-floor workers (40.3%). Office and technical staff outnumber blue-collar workers in **9 out of 10 companies** (peaking at 81.0% in Automha, 76.7% in Saet, 73.2% in Fidia, and 66.2% in Tiesse Robot). Weighted white-collar share is **56.5%** across Brescia and Bergamo (400.0 / 708.0) and **63.5%** across Turin (307.5 / 484.5).
2. **EUR 202.3M tied up in inventory and work-in-progress (205 days of revenues):** Equivalent to 56% of combined 2025 revenues. Cash resilience depends on customer advances coverage (OIC balance sheet line D.6): Eurotherm holds 56 inventory days covered at **153.7%** by advances, and Faccin holds 132 days covered at **107.3%**.
3. **Sharp district divergence and 6x EBITDA spread at equal scale:** The 6 Lombardy builders (Brescia and Bergamo) grew **+4.4% YoY** to EUR 261.6M with **EUR 35.3M aggregate EBITDA (13.5%)**, while the 4 Turin builders contracted **-34.7% YoY** due to the automotive slowdown (with Eurotherm bucking the trend at +23.0%). Within the EUR 31-33M revenue tier, EBITDA ranges up to sixfold, led by Belotti S.p.A. at **31.6% EBITDA** (EUR 10.17M, EUR 6.83M net profit, EUR 178,587 value added per employee).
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

## How to cite (CC BY 4.0)

GitHub exposes structured APA and BibTeX citations via [`CITATION.cff`](./CITATION.cff), and `.zenodo.json` is configured for Zenodo DOI archiving on each release. Standard attribution:

> Yempik Research (2026), "Manifattura su commessa: sei addetti su dieci lavorano in ufficio. Analisi su 10 bilanci ufficiali 2025 tra Torino, Brescia e Bergamo (v1.0)", edited by Raffaele Zarrelli, DOI: 10.5281/zenodo.25187852, https://www.yempik.com/ricerca/commesse-manifattura

## Editorial policy, scope limits, and rectifications

All figures and project descriptions derive exclusively from public statutory financial statements for FY 2025 extracted on 10 December 2026 from Registro Imprese (InfoCamere) and Fidia S.p.A. Investor Relations. Raw purchased PDF filings remain outside this public repository. This research is strictly informational and industrial in nature: it does not constitute financial advice, credit evaluation, or commercial judgment on individual companies.

Any cited company wishing to provide context notes, clarifications, or project updates can write to **founders@yempik.ai**.

## About Yempik

- Interactive report (Italian): [https://www.yempik.com/ricerca/commesse-manifattura](https://www.yempik.com/ricerca/commesse-manifattura)
- Interactive report (English): [https://www.yempik.com/en/research/custom-order-manufacturing](https://www.yempik.com/en/research/custom-order-manufacturing)
- Methodology: [METHODOLOGY.md](./METHODOLOGY.md)
- Yempik website: [https://www.yempik.com](https://www.yempik.com)
- Research lead: [Raffaele Zarrelli](https://www.yempik.com/raffaele-zarrelli) (AI Architect & Founder) with [Simone Bova](https://www.yempik.com/simone-bova) (CTO & Founder)
