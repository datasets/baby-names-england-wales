Parents in England and Wales spread their choices ever wider. In 1996 one baby girl in five got one of the year's 10 most popular names; in 2025 it was fewer than one in 13 (counting babies whose name was published). For boys the share halved, from one in four to one in eight. The most popular girls' name in 1996, Sophie, went to about 7,100 babies; Olivia, top in 2025, went to about 2,400. This dataset has every first name given to three or more babies each year since 1996, with its rank and count, from the Office for National Statistics (ONS).

## What stands out

- **Olivia and Muhammad top the 2025 lists.** Muhammad (about 6,000 boys) has been the top boys' name since 2023; Olivia has been the top girls' name every year since 2016.
- **Old favourites have faded.** Jack, the top boys' name every year from 1996 to 2008, was 24th in 2025; Chloe, top for girls from 1997 to 2002, was 89th.
- **Exact spellings count separately.** Mohammed (20th, about 1,700 boys) and Mohammad (55th, about 900) are ranked apart from Muhammad.

## Data

- `data/baby-names-summary.csv`: one row per year and sex: babies counted, share given a top-10 name, number of different names, and the top name.
- `data/baby-names.csv`: one row per name, year and sex (about 364,000 rows): rank and number of babies.

## Caveats

- **Names given to fewer than three babies are not published** (ONS withholds them to protect privacy), so they are missing here and left out of the summary's totals. The top-10 share is a share of babies with a published name.
- **Spellings are counted exactly as registered,** so Mohammed, Muhammad and Mohammad, or Sophia and Sofia, are different names.

## Source and licence

Office for National Statistics, [Baby names in England and Wales: 1996 to 2025](https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/livebirths/datasets/babynamesinenglandandwalesfrom1996) (released 9 July 2026), workbook retrieved 19 December 2026 and archived in `archive/`.

Source: Office for National Statistics licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

Changes made here: the two wide tables (a rank and count column per year) reshaped to one row per name, year and sex; withheld cells dropped; one name (True) listed twice in the girls' table for 2025 with identical figures, merged; the summary computed from the names.

## Upkeep

Frozen snapshot of the 1996 to 2025 edition (retrieved 19 December 2026; SHA-256 of the workbook in `datapackage.json`). ONS publishes a new edition each summer at a new address; to add 2026, download it into `archive/`, update `scripts/build.py` and rebuild.
