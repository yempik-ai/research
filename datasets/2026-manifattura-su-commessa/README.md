# Manifattura italiana su commessa 2025 (Pilota 10 bilanci, v1.0)

Dataset strutturale pubblico estratto da **10 bilanci ufficiali chiusi al 31 dicembre 2025** di costruttori italiani di macchine e impianti su commessa nelle province di Torino, Brescia e Bergamo.

- **Rapporto editoriale completo e grafici interattivi:** [https://www.yempik.com/ricerca/commesse-manifattura](https://www.yempik.com/ricerca/commesse-manifattura)
- **File dati:** [`pilota-10-bilanci-2025.csv`](./pilota-10-bilanci-2025.csv)
- **Schema Frictionless Data Package:** [`datapackage.json`](./datapackage.json)
- **Licenza:** CC BY 4.0

## Fonti primarie e perimetro contabile

- **Fonti:** 9 fascicoli integrali (Stato Patrimoniale, Conto Economico, Nota Integrativa, Relazione sulla Gestione) acquisiti il 10 dicembre 2026 dal Registro Imprese (InfoCamere, 2,50 EUR ciascuno) più la Relazione Finanziaria Annuale 2025 pubblica di Fidia S.p.A. (Investor Relations). Costo complessivo delle fonti primarie: 22,50 EUR.
- **Principi contabili:** 8 società redigono il bilancio in principi nazionali OIC (artt. 2424 e 2425 c.c.) e 2 in principi internazionali IAS/IFRS (Fidia S.p.A. Capogruppo e Tiesse Robot S.p.A.).

## Formule e definizioni

1. **Personale d'ufficio e tecnico (`pct_colletti_bianchi`):** somma di dirigenti, quadri e impiegati nella tabella art. 2427, c. 1, n. 15 c.c. divisa per il numero medio dei dipendenti. Per Tiesse Robot S.p.A. la ripartizione per qualifica è al 31/12/2025 su 80 addetti (media annua 78,97).
2. **Giorni di rimanenze (`giorni_rimanenze`):** `(Totale rimanenze al 31/12/2025 / Ricavi 2025) * 365`.
3. **Copertura acconti (`copertura_acconti_pct`):** `(Acconti da clienti voce D.6 / Totale rimanenze) * 100`. Per Tiesse Robot S.p.A. il valore è `N/D` perché lo schema IFRS non espone gli acconti su una riga autonoma analoga alla voce D.6 OIC.
4. **Classificazione AI (`menzione_ai_relazione`):**
   - `si_operativo`: descrive sistemi o programmi operativi di intelligenza artificiale nella Relazione sulla Gestione o nei paragrafi R&S 2025 (Saet, Fidia, Buffoli Transfer).
   - `solo_macro`: cita l'intelligenza artificiale unicamente nella cornice macroeconomica sul PIL (Tiesse Robot, Vigel).
   - `no`: nessun riferimento all'intelligenza artificiale nel fascicolo 2025 (Automha, Faccin, Belotti, Eurotherm, Gnutti Transfer).

## Versionamento e piano di aggiornamento

- **v1.0.0 (10 dicembre 2026):** edizione pilota su 10 bilanci ufficiali 2025 (Torino, Brescia, Bergamo), prima tranche delle 30 imprese qualificate nel Nord Italia.
- **v2.0.0 (in preparazione):** estensione al campione completo di 30 costruttori su commessa (Piemonte, Lombardia, Veneto, Emilia-Romagna) integrata con i risultati aggregati anonimi della Parte 2.

## Limiti dichiarati e rettifiche

I dati descrivono il perimetro delle 10 società analizzate e non rappresentano statisticamente l'intera industria manifatturiera nazionale. Il dataset ha finalità esclusivamente informativa e di ricerca industriale e non costituisce consulenza finanziaria né giudizio sulle singole imprese. Per precisazioni, note di contesto o aggiornamenti: **founders@yempik.ai**.
