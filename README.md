Australia's unemployment rate was 4.8% in November 2026. That is up from 3.4% in October 2022, the lowest since monthly records began in February 1978, and less than half the peak of 11.2% in December 1992. This dataset has the monthly unemployment and participation rates for Australia, every state and territory, and men and women, from the Australian Bureau of Statistics (ABS).

## What stands out

- **Unemployment is rising again.** The 4.9% of October 2026 was the highest in five years, and November's 4.8% is half a point up on a year earlier.
- **The pandemic spike was sharp and short.** The rate went from 5.2% in March 2020 to 7.4% in June, and was back below 5% by July 2021. The ABS counted people paid through the JobKeeper wage subsidy as employed, even if they had no work to do.
- **The states have converged.** In February 1999 the trend rate was 9.7% in Tasmania and 3.3% in the Northern Territory, a gap of 6.4 points. In November 2026 the gap between the highest (Tasmania, 5.4%) and the lowest (the Australian Capital Territory, 4.2%) was 1.2 points.
- **Many more women are in the workforce.** 63% of women were working or looking for work in November 2026, against 44% in February 1978. For men the share fell from 80% to 70%.

## Data

- `data/national.csv`: Australia, for all people, men and women.
- `data/by-state.csv`: Australia, the six states and the two territories.

Each row is one month, one place or sex, and one series, with the unemployment rate and the participation rate in percent, rounded to one decimal as the ABS reports them.

The `series` column matters: **seasonally adjusted** is the headline figure, **trend** is a smoothed version, and **original** is as surveyed. Use one at a time. The ABS publishes no seasonally adjusted series for the Northern Territory or the Australian Capital Territory, so use trend to compare all eight.

## Caveats

- These are survey estimates. In November 2026 the standard error was 0.1 points for Australia, 0.2 to 0.4 for the states, 0.4 for the Australian Capital Territory and 0.6 for the Northern Territory. Small differences between places, or from one month to the next, may be chance.
- The ABS suspended its trend series in April 2020 and brought it back in September 2022. It urges caution with trend figures from April 2020 to March 2022; the `note` column marks them.
- Past months are revised with each release, mostly slightly.
- Redesigned survey questions left a small break in the unemployment rate at April 2001.

## Source and licence

Australian Bureau of Statistics, [Labour Force, Australia](https://www.abs.gov.au/statistics/labour/employment-and-unemployment/labour-force-australia/latest-release), November 2026, through the ABS Data API, retrieved 23 December 2026. Licensed under [Creative Commons Attribution 4.0](https://www.abs.gov.au/website-privacy-copyright-and-disclaimer): reuse it with credit to the ABS. The averages in the second chart are our own calculation. The JobKeeper rule is in the ABS's [guide to classifying people during COVID-19](https://www.abs.gov.au/articles/classifying-people-labour-force-survey-during-covid-19-period).

## Upkeep

Updated monthly. The ABS usually publishes on the third Thursday of the month; the next release is on 21 January 2027. An automatic job checks every Friday and replaces the whole history, so revisions come through. The figures quoted above are from the 17 December 2026 release.
