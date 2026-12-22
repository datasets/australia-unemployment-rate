# Provenance

- File: `abs-lf-2026-12-23.csv.gz` (gzip of the CSV the ABS Data API returned)
- URL: https://data.api.abs.gov.au/rest/data/ABS,LF,1.0.0/M13+M12.1+2+3.1599.10+20+30.AUS+1+2+3+4+5+6+7+8.M (GET with header `Accept: application/vnd.sdmx.data+csv`)
- Key order: MEASURE (M13 unemployment rate, M12 participation rate), SEX (1 men, 2 women, 3 persons), AGE (1599 all ages 15+), TSEST (10 original, 20 seasonally adjusted, 30 trend), REGION, FREQ
- Retrieved: 2026-12-23; reference month November 2026, released 17 December 2026
- sha256 of the uncompressed CSV: f59480a04b521ada9a532c9ea5cb58662353466d3cbf1ff7364ed385f7601391
- sha256 of the .gz: fea0f10a9443b2fdee430076a45a74432d434cc12727bd70e2fca4defcb8a108
- Cross-check: all 18 national series (unemployment and participation; persons, males, females; three series types) match Table 1 of the same release (62020001.xlsx) in every month.
- Standard errors quoted in the README: "Standard errors on level estimates", November 2026, https://www.abs.gov.au/methodologies/labour-force-australia-methodology/nov-2026
- JobKeeper: "People who are paid through the JobKeeper scheme will be classified as employed, regardless of the hours they work (e.g. even if they are stood down)." https://www.abs.gov.au/articles/classifying-people-labour-force-survey-during-covid-19-period

## Licence

https://www.abs.gov.au/website-privacy-copyright-and-disclaimer (read 2026-12-23): "All material presented on this website is provided under a Creative Commons Attribution 4.0 International licence, with the exception of: the Commonwealth Coat of Arms, the ABS logo, material protected by a trade mark, unit record data (microdata), content supplied by third parties, ..." None of the exceptions covers these series.

The API needs no key: "The Data API is freely accessible without the need for an API key." (ABS Data API user guide)
