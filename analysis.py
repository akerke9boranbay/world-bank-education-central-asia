"""Secondary school enrolment in Central Asia using World Development Indicators.

Run: python analysis.py
Refresh the data from the World Bank API: python analysis.py --refresh
The included CSV is a fixed snapshot so results can be reproduced offline.
"""
import argparse
import csv
import json
from pathlib import Path
from urllib.request import urlopen

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
CODES = {"SE.SEC.ENRR": "total", "SE.SEC.ENRR.FE": "female", "SE.SEC.ENRR.MA": "male"}
COUNTRIES = {"KAZ": "Kazakhstan", "KGZ": "Kyrgyz Republic", "TJK": "Tajikistan",
             "TKM": "Turkmenistan", "UZB": "Uzbekistan"}
START, END = 2000, 2025
COLORS = {"Kazakhstan": "#086788", "Kyrgyz Republic": "#D97706", "Tajikistan": "#A23B72",
          "Turkmenistan": "#648767", "Uzbekistan": "#4F46A5"}


def download():
    """Keep every country-year, including unavailable observations."""
    rows = []
    for code, group in CODES.items():
        url = (f"https://api.worldbank.org/v2/country/{';'.join(COUNTRIES)}/indicator/{code}"
               f"?date={START}:{END}&format=json&per_page=1000")
        with urlopen(url, timeout=60) as response:
            metadata, observations = json.load(response)
        if int(metadata["pages"]) != 1:
            raise ValueError("Unexpected pagination: check the API response.")
        for obs in observations:
            rows.append({"iso3": obs["countryiso3code"], "country": COUNTRIES[obs["countryiso3code"]],
                         "year": int(obs["date"]), "indicator": code, "sex": group,
                         "gross_enrolment_pct": obs["value"],
                         "wdi_last_updated": metadata["lastupdated"]})
    pd.DataFrame(rows).sort_values(["iso3", "year", "sex"]).to_csv(ROOT / "education_data.csv", index=False)


def analyse():
    df = pd.read_csv(ROOT / "education_data.csv")
    keys = ["iso3", "year", "sex"]
    assert not df.duplicated(keys).any(), "Duplicate observations"
    assert len(df) == len(COUNTRIES) * (END - START + 1) * len(CODES), "Unexpected coverage"
    assert df["gross_enrolment_pct"].dropna().ge(0).all(), "Negative ratios"
    assert set(df["iso3"]) == set(COUNTRIES), "Unexpected countries"

    # Retain missing data (including missing years); never replace them with zero.
    wide = df.pivot(index=["country", "year"], columns="sex",
                    values="gross_enrolment_pct").reset_index()
    wide["female_minus_male_pp"] = wide["female"] - wide["male"]
    wide["gender_parity_ratio"] = wide["female"] / wide["male"].where(wide["male"] > 0)
    wide.to_csv(ROOT / "country_year_summary.csv", index=False, float_format="%.6f")

    total = wide.dropna(subset=["total"])
    latest = total.sort_values("year").groupby("country").tail(1)
    common_years = total.groupby("year")["country"].nunique()
    common = common_years[common_years == len(COUNTRIES)].index.tolist()
    print("Available observations by country and sex:")
    print(df.groupby(["country", "sex"])["gross_enrolment_pct"].count().unstack())
    print("\nLatest total enrolment per country:")
    print(latest[["country", "year", "total"]].to_string(index=False))
    print("\nLatest common year:", max(common) if common else "None")
    if common:
        comparable = total[total.year == max(common)]
        print(comparable[["country", "year", "total"]].to_string(index=False))
        print("Cross-country range (pp):", round(comparable.total.max() - comparable.total.min(), 2))
    gender = wide.dropna(subset=["female", "male"])
    paired_years = gender.groupby("year")["country"].nunique()
    paired = paired_years[paired_years == len(COUNTRIES)].index.tolist()
    print("\nLatest common year with both sex-specific rates:", max(paired) if paired else "None")
    if paired:
        print(gender[gender.year == max(paired)][["country", "year", "female", "male",
                "female_minus_male_pp", "gender_parity_ratio"]].to_string(index=False))

    # Plot each country's annual series separately, leaving gaps where data are missing.
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False})
    fig, ax = plt.subplots(figsize=(10, 5.7))
    for country, group in wide.groupby("country"):
        ax.plot(group.year, group.total, color=COLORS[country], lw=2, marker="o",
                ms=3, label=country)
    ax.set(title="Secondary school enrolment in Central Asia", xlabel="Year",
           ylabel="Gross enrolment ratio (%)", xlim=(START, END))
    ax.grid(axis="y", alpha=.22)
    ax.legend(loc="upper center", bbox_to_anchor=(.5, -.15), ncol=3, frameon=False)
    fig.text(.12, .015, "Source: World Bank WDI / UNESCO UIS. Gaps = missing observations.", fontsize=9)
    fig.tight_layout(rect=(0, .07, 1, 1))
    fig.savefig(ROOT / "enrolment_trends.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    if paired:
        year = max(paired)
        snapshot = gender[gender.year == year].sort_values("female_minus_male_pp")
        fig, ax = plt.subplots(figsize=(9, 4.8))
        ax.barh(snapshot.country, snapshot.female_minus_male_pp,
                color=["#086788" if x >= 0 else "#D97706" for x in snapshot.female_minus_male_pp])
        ax.axvline(0, color="#374151", linewidth=1)
        ax.set(title=f"Gender difference in gross secondary enrolment | {year}",
               xlabel="Female minus male enrolment (percentage points)")
        ax.grid(axis="x", alpha=.2)
        fig.text(.12, .02, "Source: World Bank WDI / UNESCO UIS. Same year across all five countries.",
                 fontsize=9)
        fig.tight_layout(rect=(0, .06, 1, 1))
        fig.savefig(ROOT / "gender_gap.png", dpi=180, bbox_inches="tight")
        plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true")
    if parser.parse_args().refresh:
        download()
    analyse()
