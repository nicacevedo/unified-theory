# Baseline harness trial — 13 December 2026

Frozen source: 59f2919eb8e9f5b65879e6e4cf15bafbf2c0c21f. Extracted the supplied 24-file revised package (23/23 SHA-256 entries passed). Used its exact source files, arranged in the repository paths in a temporary directory, not a new clone (GitHub connector used to verify remote blobs). All eleven source pins matched. Ran python verify.py --build --out /tmp/pulse_verify_run in the staged checkout. Python 3.13.5, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8. All requested commands exited 0. All five stdout logs matched byte for byte. Double pdfLaTeX build succeeded, targeted warning scan empty. Optional raw trace run not performed. This is not independent proof verification or a full historical suite rerun.

| Reference log | SHA-256 |
|---|---|
| certificate_results.txt | 86f2bb102363177a3e6eb7e172469ef3bcd878b8344d14fad152f6a1a30d485f |
| detection_effort_results.txt | 9ea0e67b3c064fc31a90dde1245c1dc61109f6764243c4e8d31bad4446b316c2 |
| external_models_results.txt | 1df72dfc45cd9c3ce192be17266386e90907de7fc14c0e68c568706ca2bd3c2e |
| collision_comparator_results.txt | b917308a98addc452febd64a3cd955436c034cfd6fada7078563fe3ff7387f2d |
| plot_results.txt | 86f2bb102363177a3e6eb7e172469ef3bcd878b8344d14fad152f6a1a30d485f |

Harness Git blob aa877b0f7db9c3a287cfce7f82d9d43fa67a9e87, tested source bytes. The PDF inside the supplied ZIP has SHA-256 094a225fd61e8f4557cfa9ddfa0ee64bf6b2ca1ae3e5206fdd13798f4f58a8a3; the separately delivered PDF has different binary hash e6b269d0915c710315aefa27485f919634da3ecb11873b3154216d59442f8c93, but both have 15 pages and identical pdftotext -layout output. Treat the TeX pins as authoritative, not PDF byte equality. No manuscript or script changes. Lean not installed; only formalization roadmap supplied.
