"""Combine 18 years of raw FARS files (2007-2024) into one crash-level table.

Usage: python build_crash_data.py FOLDER_WITH_FARS_ZIPS
Needs one FARS<year>NationalCSV.zip per year from
https://www.nhtsa.gov/file-downloads?p=nhtsa/downloads/FARS/

ACCIDENT has one row per fatal crash. MIDRVACC has ten estimates (A1-A10) of the highest
driver BAC in that crash (MIACC also counts pedestrians, so it is not used), in hundredths of g/dL (8 means 0.08). When a driver was tested
the ten values agree; when not, they vary. Averaging over the ten is NHTSA's method.
"""
import sys, re, glob, zipfile
import pandas as pd
folder = sys.argv[1]
A = [f"A{i}" for i in range(1, 11)]
KEEP = ["STATE", "COUNTY", "MONTH", "DAY_WEEK", "HOUR", "FATALS", "ST_CASE"]
out, names = [], {}
for year in range(2007, 2025):
    z = zipfile.ZipFile(glob.glob(f"{folder}/*FARS{year}NationalCSV*.zip")[0])
    def read(name, **k):
        hit = [n for n in z.namelist() if re.search(rf"(^|/){name}\.csv$", n, re.I)]
        assert len(hit) == 1, (year, name, hit)
        return pd.read_csv(z.open(hit[0]), encoding="latin-1", low_memory=False, **k).rename(columns=lambda c: c.strip("\ufeffï»¿ ").upper())
    acc, mi = read("accident"), read("midrvacc")
    if "COUNTYNAME" in acc: names.update({(s, c): re.sub(r"\s*\(\d+\)", "", str(n)).title() for s, c, n in zip(acc.STATE, acc.COUNTY, acc.COUNTYNAME)})
    m = acc[KEEP].merge(mi[["ST_CASE"] + A], on="ST_CASE", how="left", validate="one_to_one")
    print(year, len(m), "crashes;", int(m.A1.isna().sum()), "with no driver BAC record, counted as no alcohol")
    m[A] = m[A].fillna(0)
    m.insert(0, "YEAR", year); out.append(m)
d = pd.concat(out, ignore_index=True)
for label, lo, hi in [("p_any", 1, 999), ("p_05_07", 5, 7), ("p_08", 8, 999), ("p_15", 15, 999)]:
    d[label] = ((d[A] >= lo) & (d[A] <= hi)).mean(axis=1)
d = d.drop(columns=A).rename(columns=str.lower)
d.to_csv("data/crashes.csv.gz", index=False)
c = pd.DataFrame([(s, k, n) for (s, k), n in names.items() if s == 17], columns=["state", "county", "county_name"]).sort_values("county")
c.to_csv("data/illinois_counties.csv", index=False)
print(len(d), "fatal crashes,", int(d.fatals.sum()), "deaths")
