# Materials and Final Data for OSF Registration 2xsw5

This repository hosts Amendment 1 materials and the final public data package accompanying the methodological systematic review:

- **Manuscript title:** Postoperative Urinary Retention After General Surgery: A Methodological Systematic Review of Definitions, Thresholds, and Timing
- **OSF registered title:** How Is Postoperative Urinary Retention Defined and Measured After General Surgery? A Methodological Systematic Review of Definitions, Bladder-Scan Thresholds, and Measurement Timing
- **OSF registration:** https://osf.io/2xsw5/ (registered prospectively on 15 December 2026 UTC; Amendment 1 recorded on 16 December 2026)

Because OSF registration storage nodes are immutable after registration and new OSF project creation was disabled during the OSF Projects transition, Amendment 1 materials and the final public audit dataset are archived here and linked to `https://osf.io/2xsw5/`.

## Authors

1. **Guiying Zhang** (First author; ORCID: [0009-0001-9061-2697](https://orcid.org/0009-0001-9061-2697))
   Department of General Surgery, Mianyang Central Hospital, School of Medicine, University of Electronic Science and Technology of China, 12 Changjia Lane, Fucheng District, Mianyang 621000, Sichuan, China
2. **Lijun Liang** (ORCID: [0009-0003-2687-6908](https://orcid.org/0009-0003-2687-6908))
   Mianyang Central Hospital
3. **Jinlong Xu** (Corresponding author; ORCID: [0009-0009-7906-4798](https://orcid.org/0009-0009-7906-4798))
   Department of Critical Care Medicine, Mianyang Central Hospital, School of Medicine, University of Electronic Science and Technology of China, 12 Changjia Lane, Fucheng District, Mianyang 621000, Sichuan, China

## Repository Contents

### Amendment 1 materials (repository root; 16 December 2026)

- `amendment_01.pdf`: Protocol Amendment 1 documenting the two-branch sampling design (census of all 2,413 POUR-focused records and 30-stratum proportional random sample of 701 records from 10,123 incidental records).
- `Supplementary_Table_S_sampling.csv`: 30-stratum sampling allocation table (by language, procedure group, and publication period; random seed 20261216).
- `sampling_frame_20261216.csv`: Title/abstract-eligible sampling frame (12,536 records).
- `LICENSE.txt`: CC-BY 4.0 license notice.

### Final public data package (`final_data/`)

- `final_data/Supplementary_Data.xlsx`: Six-sheet audit workbook:
  - `S3 Sampling Strata 30` (30 sampling strata, base design weights, and Kalton/Lohr retrieval-nonresponse-adjusted weights)
  - `S4 Reporting Quality` (6 reporting quality domains)
  - `S5 Definition Families` (7 definition families with base-weight sensitivity estimates)
  - `S6 Included Studies Audit` (all 2,191 unique included reports: 1,723 POUR-focused, 461 sampled incidental, and 7 unweighted verification-supplement reports; 49 study-level columns)
  - `S7 Volume Threshold Audit` (483 construct-specific threshold rows across 348 numeric-threshold reports, 11 columns)
  - `S8 Verification Supplement` (7 included incidental reports outside the original 30-stratum sampling frame, unweighted)
- `final_data/kalton_lohr_estimator.py`: Standalone Python 3.12 (NumPy) implementation of `kalton_lohr_ratio_ci` for Kalton/Lohr weighted ratio estimation with Taylor-linearized finite-population-corrected 95% confidence intervals.
- `final_data/search_strategies/`: Verbatim executed search strategies (executed 16 December 2026) for all 9 databases:
  - `pubmed_query.txt` (PubMed/MEDLINE)
  - `embase_query.txt` (Embase)
  - `wos_query.txt` (Web of Science Core Collection)
  - `cinahl_query.txt` (CINAHL Complete)
  - `scopus_query.txt` (Scopus)
  - `central_query.txt` (Cochrane CENTRAL)
  - `cnki_query.txt` (CNKI)
  - `sinomed_query.txt` (SinoMed / CBM)
  - `wanfang_query.txt` (Wanfang Data)
- `final_data/SHA256SUMS.txt`: SHA-256 checksums for all files in the repository root and `final_data/` (excluding `SHA256SUMS.txt` itself).

## License

All original materials and datasets in this repository are licensed under the Creative Commons Attribution 4.0 International License (CC-BY 4.0). See `LICENSE.txt` and https://creativecommons.org/licenses/by/4.0/legalcode.
