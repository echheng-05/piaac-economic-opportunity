# Data audit

| country | raw_rows | raw_columns | valid_earnings | complete_rows | removed |
| --- | --- | --- | --- | --- | --- |
| France | 6993 | 1328 | 3780 | 3126 | 3867 |
| Spain | 6055 | 1328 | 2509 | 2421 | 3634 |
| Germany | 5465 | 1328 | 3452 | 3112 | 2353 |
| United States | 5010 | 1328 | 2857 | 2721 | 2289 |

Full raw-column audit: replication/output/tables/raw_column_audit.csv; selected missingness: replication/output/tables/missingness.csv. Unique country/SEQID verified in each raw file.

## Exact file facts

| country | file | bytes | sha256 | rows | columns | url |
| --- | --- | --- | --- | --- | --- | --- |
| France | prgfrap1.csv | 24648083 | f6c425f995fe8cea8e97994323da95b9b5387b2bc93333fb2263cf6617991d37 | 6993 | 1328 | https://webfs.oecd.org/piaac/cy1-puf-data/CSV/prgfrap1.csv |
| Spain | prgespp1.csv | 21411491 | bf95ae9b11fde56742b5c0915ad624d17ef253418dc8004940dc394afff56f44 | 6055 | 1328 | https://webfs.oecd.org/piaac/cy1-puf-data/CSV/prgespp1.csv |
| Germany | prgdeup1.csv | 19687071 | 59bee8395e5fa069f10fb78a7a20890500fffacb54c3908933ca450c2cb4fde5 | 5465 | 1328 | https://webfs.oecd.org/piaac/cy1-puf-data/CSV/prgdeup1.csv |
| United States | prgusap1_2012.csv | 18029329 | c7ae6987755fd21ea52b9205e271ca5f64fd4db32fbb79bb52630afdc6be94d7 | 5010 | 1328 | https://webfs.oecd.org/piaac/cy1-puf-data/CSV/prgusap1_2012.csv |
