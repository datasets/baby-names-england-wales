"""Write datapackage.json (metadata only; data comes from scripts/build.py)."""
import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
F = lambda name, type_, desc, **kw: {"name": name, "type": type_, "description": desc, **kw}
PAGE = "https://www.ons.gov.uk/peoplepopulationandcommunity/birthsdeathsandmarriages/livebirths/datasets/babynamesinenglandandwalesfrom1996"
FILE = "https://www.ons.gov.uk/file?uri=/peoplepopulationandcommunity/birthsdeathsandmarriages/livebirths/datasets/babynamesinenglandandwalesfrom1996/1996to2025/babynames1996to2025.xlsx"
SEX = F("sex", "string", "girl or boy.", constraints={"enum": ["girl", "boy"]})
pkg = {
    "name": "baby-names-england-wales",
    "title": "Baby Names in England and Wales since 1996",
    "description": "Parents in England and Wales spread their choices ever wider: in 2025 fewer than one baby girl in 13 got a top-10 name, down from one in five in 1996, and one boy in eight, down from one in four. Olivia and Muhammad were the most popular names in 2025. Every first name given to three or more babies each year since 1996, with its rank and count, from the Office for National Statistics.",
    "status": "structured",
    "version": "2026.12.0",
    "keywords": [
        "baby names England and Wales", "most popular baby names 2025", "ONS baby names", "top baby names UK", "baby girl names",
        "baby boy names", "Olivia Muhammad most popular", "baby name trends since 1996", "name popularity by year", "first names dataset",
        "rare baby names", "baby name rank and count",
    ],
    "licenses": [{"name": "OGL-UK-3.0", "title": "Open Government Licence v3.0. Source: Office for National Statistics licensed under the Open Government Licence.",
                  "path": "https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/"}],
    "sources": [{"title": "Office for National Statistics, Baby names in England and Wales: 1996 to 2025 (released 9 July 2026)", "path": PAGE}],
    "upkeep": {"mode": "frozen", "snapshot": "2026-12-19", "upstreamVersion": "1996 to 2025 edition, released 9 July 2026",
               "url": FILE, "sha256": "bf7b10486ab20d0b32e4bc87385112f4555210f61e34eaac3574a0d8a658c0d4"},
    "resources": [
        {"path": "data/baby-names-summary.csv", "name": "summary", "title": "How spread out names are, girls and boys, each year since 1996",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("year", "integer", "Year of birth."), SEX,
             F("babies", "integer", "Babies whose name was given to three or more babies of that sex that year (the rest are not published)."),
             F("top_10_share_pct", "number", "Share of those babies given one of the year's 10 most popular names, in percent."),
             F("distinct_names", "integer", "Number of different names given to three or more babies."),
             F("top_name", "string", "Most popular name that year."),
             F("top_name_count", "integer", "Babies given the most popular name."),
         ], "primaryKey": ["year", "sex"]}},
        {"path": "data/baby-names.csv", "name": "names", "title": "Every name given to three or more babies, each year since 1996",
         "mediatype": "text/csv", "encoding": "utf-8",
         "schema": {"fields": [
             F("year", "integer", "Year of birth."), SEX,
             F("name", "string", "First name as registered, exact spelling (Mohammed and Muhammad are separate names)."),
             F("rank", "integer", "Rank among names for that sex and year (1 = most popular; tied names share a rank)."),
             F("count", "integer", "Number of babies given the name."),
         ], "primaryKey": ["year", "sex", "name"]}},
    ],
    "views": [{
        "name": "top-10-share",
        "title": "In 2025 fewer than one baby girl in 13 got a top-10 name, down from one in five in 1996",
        "description": "Share of babies in England and Wales given one of that year's 10 most popular names, girls and boys, 1996 to 2025.",
        "resourceName": "summary",
        "specType": "plot",
        "spec": {
            "height": 320, "marginLeft": 45,
            "x": {"tickFormat": "d", "label": "Year of birth"},
            "y": {"grid": True, "label": "Babies with a top-10 name (%)", "domain": [0, 30]},
            "marks": [
                {"type": "line", "x": "year", "y": "top_10_share_pct", "stroke": "#c2410c", "strokeWidth": 2.5, "filter": {"field": "sex", "eq": "girl"}},
                {"type": "line", "x": "year", "y": "top_10_share_pct", "stroke": "#1d4ed8", "strokeWidth": 2.5, "filter": {"field": "sex", "eq": "boy"}},
                {"type": "text", "staticData": [{"x": 2019, "y": 15.5, "t": "Boys"}, {"x": 2019, "y": 7, "t": "Girls"}],
                 "x": "x", "y": "y", "text": "t", "fontSize": 13},
            ],
        },
    }],
}
(ROOT / "datapackage.json").write_text(json.dumps(pkg, indent=2, ensure_ascii=False) + "\n")
