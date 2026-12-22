"""Build Australia's monthly unemployment and participation rates since February 1978 from the
Australian Bureau of Statistics Labour Force dataflow (ABS Data API, no key needed).

Writes data/national.csv (Australia: all people, men, women) and data/by-state.csv (Australia, six states,
two territories), each with the seasonally adjusted, trend and original series kept apart in a column.
Standard library only. Run: python3 scripts/build.py
"""
import csv
import io
import time
import urllib.request
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Key order: MEASURE.SEX.AGE.TSEST.REGION.FREQ
URL = ("https://data.api.abs.gov.au/rest/data/ABS,LF,1.0.0/"
       "M13+M12.1+2+3.1599.10+20+30.AUS+1+2+3+4+5+6+7+8.M")
HEADERS = {"User-Agent": "DataHub (+https://datahub.io)", "Accept": "application/vnd.sdmx.data+csv"}
COLUMNS = ["MEASURE", "SEX", "AGE", "TSEST", "REGION", "FREQ", "TIME_PERIOD", "OBS_VALUE", "UNIT_MEASURE",
           "OBS_STATUS", "OBS_COMMENT"]
REGIONS = {"AUS": "Australia", "1": "New South Wales", "2": "Victoria", "3": "Queensland", "4": "South Australia",
           "5": "Western Australia", "6": "Tasmania", "7": "Northern Territory", "8": "Australian Capital Territory"}
TERRITORIES = {"7", "8"}  # ABS publishes no seasonally adjusted series for these
SERIES = {"20": "Seasonally adjusted", "30": "Trend", "10": "Original"}
SEXES = {"3": "All", "1": "Men", "2": "Women"}
NOTE_TREND = "ABS urges caution: trend breaks in the pandemic"
NOTE_SAMPLE = "ABS: sampling error too high for most uses"


def fetch():
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(URL, headers=HEADERS), timeout=180) as r:
                return r.read().decode("utf-8-sig")
        except OSError:
            if attempt == 3:
                raise
            time.sleep(20 * (attempt + 1))


def one_decimal(text):
    v = Decimal(text)
    assert 0 < v < 100, text
    return str(v.quantize(Decimal("0.1"), ROUND_HALF_UP))


def main():
    reader = csv.DictReader(io.StringIO(fetch()))
    missing = [c for c in COLUMNS if c not in reader.fieldnames]
    assert not missing, f"columns missing from the ABS file: {missing}"
    value, note = {}, {}
    for r in reader:
        assert (r["AGE"], r["FREQ"], r["UNIT_MEASURE"]) == ("1599", "M", "PCT"), r
        key = (r["SEX"], r["TSEST"], r["REGION"], r["TIME_PERIOD"])
        assert (r["MEASURE"], *key) not in value, key
        value[(r["MEASURE"], *key)] = one_decimal(r["OBS_VALUE"])
        if r["MEASURE"] == "M13":  # notes describe the unemployment rate
            assert r["OBS_STATUS"] in ("", "w"), r
            if r["OBS_STATUS"] == "w":
                note[key] = NOTE_SAMPLE
            elif "recommends caution when using trend" in r["OBS_COMMENT"]:
                note[key] = NOTE_TREND
            else:
                assert not r["OBS_COMMENT"], r["OBS_COMMENT"]

    months = sorted({k[-1] for k in value})
    n = len(months)
    first, last = months[0], months[-1]
    assert first == "1978-02" and n >= 586, (first, n)
    assert (int(last[:4]) - 1978) * 12 + int(last[5:]) - 2 + 1 == n, "gap in the months"

    def rows(sex, region):
        for ts, series in SERIES.items():
            if ts == "20" and region in TERRITORIES:
                assert ("M13", sex, ts, region, last) not in value, "ABS now adjusts the territories: update the README"
                continue
            for m in months:
                key = (sex, ts, region, m)
                yield [f"{m}-01", series, value[("M13", *key)], value[("M12", *key)], note.get(key, "")]

    national = [[d, label, *rest] for s, label in SEXES.items() for d, *rest in rows(s, "AUS")]
    states = [[d, label, *rest] for c, label in REGIONS.items() for d, *rest in rows("3", c)]
    assert len(national) == 9 * n and len(states) == 25 * n, (len(national), len(states))
    adjusted = {r[0]: float(r[3]) for r in national if r[1] == "All" and r[2] == "Seasonally adjusted"}
    assert 10.5 < max(adjusted.values()) < 12 and max(adjusted, key=adjusted.get)[:4] == "1992"

    for name, column, table in [("national", "sex", national), ("by-state", "region", states)]:
        with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(["date", column, "series", "unemployment_rate", "participation_rate", "note"])
            w.writerows(table)
    print(f"{n} months, {first} to {last}; {len(national)} national rows, {len(states)} state rows; "
          f"latest seasonally adjusted rate {adjusted[last + '-01']}%")


if __name__ == "__main__":
    main()
