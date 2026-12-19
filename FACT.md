# Fact check: baby-names-england-wales

Claims to check: the README lede, "What stands out" and caveats, the `description` and the view.

Rebuild from the archive: `pip install openpyxl && python3 scripts/build.py && git diff --stat data/` (must be unchanged).

Independent checks against `archive/babynames1996to2025.xlsx` (Table_1 girls, Table_2 boys): top-10 share of babies with a published name, girls 1996 20.6%, 2025 7.6%; boys 1996 25.1%, 2025 12.5%. Top names: 1996 Sophie 7,087 and Jack 10,779; 2025 Olivia 2,386 and Muhammad 5,957. Muhammad rank 1 in 2023, 2024, 2025; Olivia rank 1 2016-2025 (and 2008-2010). Jack rank 1 1996-2008, rank 24 in 2025; Chloe rank 1 1997-2002, rank 89 in 2025. 2025 Mohammed rank 20 (1,712), Mohammad rank 55 (895). 363,706 name rows. Girls' name True appears twice in Table_1 with identical figures.

Claims not in the data: licence (workbook cover sheet: OGL); release date 9 July 2026 (ONS dataset page; the workbook cover says 2025, a typo).
