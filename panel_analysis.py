"""Exploratory panel analysis; execute 'python panel_analysis.py' after analysis.py.

All regressions use OLS and complete cases. Country-clustered intervals are
illustrative only: five clusters are insufficient for dependable inference.
"""
from pathlib import Path
import argparse
import json
from urllib.request import urlopen

import numpy as np
import pandas as pd
from scipy.stats import t
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
GDP = "gdp_per_capita_constant_2015_usd"
COUNTRIES = ["KAZ", "KGZ", "TJK", "TKM", "UZB"]
COLORS = {"KAZ": "#086788", "KGZ": "#D97706", "TJK": "#A23B72",
          "TKM": "#648767", "UZB": "#4F46A5"}


def refresh_gdp():
    url = (f"https://api.worldbank.org/v2/country/{';'.join(COUNTRIES)}"
           "/indicator/NY.GDP.PCAP.KD?date=2000:2025&format=json&per_page=1000")
    with urlopen(url, timeout=60) as r:
        meta, obs = json.load(r)
    assert int(meta["pages"]) == 1 and len(obs) == 130
    pd.DataFrame([
        {"iso3": o["countryiso3code"], "year": int(o["date"]), GDP: o["value"],
         "wdi_last_updated": meta["lastupdated"]}
        for o in obs
    ]).sort_values(["iso3", "year"]).to_csv(ROOT / "gdp_data.csv", index=False)


def fit(df, label, x="log_gdp", y="total", effects=()):
    """OLS with optional fixed effects; CR1 country-clustered covariance."""
    d = df.dropna(subset=[x, y]).copy()
    terms = [np.ones((len(d), 1)), d[[x]].to_numpy()]
    for effect in effects:
        terms.append(pd.get_dummies(d[effect], drop_first=True, dtype=float).to_numpy())
    X = np.column_stack(terms)
    Y = d[y].to_numpy(float)
    n, k = X.shape
    assert np.linalg.matrix_rank(X) == k and n > k
    b = np.linalg.lstsq(X, Y, rcond=None)[0]
    fitted = X @ b
    e = Y - fitted
    groups = d.iso3.to_numpy()
    unique = np.unique(groups)
    G = len(unique)
    # CR1: cluster score outer products, then finite-sample correction.
    bread = np.linalg.inv(X.T @ X)
    meat = np.zeros((k, k))
    for g in unique:
        score = X[groups == g].T @ e[groups == g]
        meat += np.outer(score, score)
    V = (G / (G - 1)) * ((n - 1) / (n - k)) * bread @ meat @ bread
    se = np.sqrt(max(0, V[1, 1]))
    scale = np.log(1.10)
    critical = t.ppf(0.975, G - 1)
    sst = np.sum((Y - Y.mean()) ** 2)
    result = {"model": label, "n": n, "countries": G,
              "first_year": int(d.year.min()), "last_year": int(d.year.max()),
              "beta_log_gdp": b[1], "pp_per_10pct_gdp": b[1] * scale,
              "ci_low": (b[1] - critical * se) * scale,
              "ci_high": (b[1] + critical * se) * scale,
              "r_squared": 1 - np.sum(e ** 2) / sst,
              "rmse_in_sample": np.sqrt(np.mean(e ** 2))}
    return result, d.assign(fitted=fitted, residual=e)


def main():
    edu = pd.read_csv(ROOT / "education_data.csv")
    gdp = pd.read_csv(ROOT / "gdp_data.csv")
    edu = edu[edu.sex == "total"][["iso3", "country", "year", "gross_enrolment_pct"]]
    df = edu.rename(columns={"gross_enrolment_pct": "total"}).merge(
        gdp, on=["iso3", "year"], how="outer", validate="one_to_one")
    assert len(df) == 130 and set(df.iso3) == set(COUNTRIES)
    assert df[GDP].dropna().gt(0).all()
    df["log_gdp"] = np.log(df[GDP])
    df = df.sort_values(["iso3", "year"])
    df.to_csv(ROOT / "panel_data.csv", index=False)
    df["complete"] = df[["total", "log_gdp"]].notna().all(axis=1)
    complete = df[df.complete].copy()
    coverage = df.groupby("iso3").agg(
        possible_years=("year", "size"), observed_enrolment=("total", "count"),
        observed_gdp=(GDP, "count"), complete_cases=("complete", "sum")
    )
    coverage.to_csv(ROOT / "panel_coverage.csv")
    # Consecutive-year differences only. The full panel retains missing years,
    # thus differencing never bridges a gap in enrolment data.
    df["d_enrolment"] = df.groupby("iso3").total.diff()
    df["d_log_gdp"] = df.groupby("iso3").log_gdp.diff()
    assert df.groupby("iso3").year.diff().dropna().eq(1).all()
    models = []
    for label, effects in [("Pooled OLS", ()), ("Country fixed effects", ("iso3",)),
                           ("Country + year fixed effects", ("iso3", "year"))]:
        res, diag = fit(complete, label, effects=effects)
        models.append(res)
        if len(effects) == 2:
            main_diag = diag
    res, _ = fit(df, "First differences + year effects", x="d_log_gdp",
                 y="d_enrolment", effects=("year",))
    models.append(res)
    res, _ = fit(complete[complete.year.between(2010, 2024)],
                 "Two-way FE, 2010–2024", effects=("iso3", "year"))
    models.append(res)
    out = pd.DataFrame(models)
    out.to_csv(ROOT / "model_results.csv", index=False, float_format="%.6f")
    leave = []
    for country in COUNTRIES:
        res, _ = fit(complete[complete.iso3 != country], f"Exclude {country}",
                     effects=("iso3", "year"))
        leave.append(res)
    loo = pd.DataFrame(leave)
    loo.to_csv(ROOT / "leave_one_country_out.csv", index=False, float_format="%.6f")
    main_diag[["iso3", "year", "total", "fitted", "residual"]].to_csv(
        ROOT / "model_diagnostics.csv", index=False, float_format="%.6f")

    # Per-country descriptive slope: OLS against calendar year, not forecasting.
    trends = []
    for iso, g in complete.groupby("iso3"):
        b = np.polyfit(g.year, g.total, 1)[0]
        trends.append({"iso3": iso, "n": len(g), "first_year": g.year.min(),
                       "last_year": g.year.max(), "descriptive_pp_per_year": b})
    pd.DataFrame(trends).to_csv(ROOT / "trend_slopes.csv", index=False, float_format="%.6f")
    print(coverage.to_string())
    print(out.to_string(index=False))
    print(loo[["model", "n", "pp_per_10pct_gdp"]].to_string(index=False))
    print(pd.DataFrame(trends).to_string(index=False))

    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False})
    # Panel data coverage and relationship; missingness is explicitly visible.
    fig, axes = plt.subplots(2, 1, figsize=(10, 8), gridspec_kw={"height_ratios": [1, 2]})
    mat = df.pivot(index="iso3", columns="year", values="complete").reindex(COUNTRIES)
    from matplotlib.colors import ListedColormap
    axes[0].imshow(mat, aspect="auto", cmap=ListedColormap(["#e5e7eb", "#086788"]),
                   interpolation="nearest", vmin=0, vmax=1)
    axes[0].set(yticks=range(5), yticklabels=COUNTRIES,
                xticks=range(0, 26, 5), xticklabels=range(2000, 2026, 5),
                title="Where both indicators are available", xlabel="Year")
    from matplotlib.patches import Patch
    axes[0].legend(handles=[Patch(color="#086788", label="Complete"),
                            Patch(color="#e5e7eb", label="Missing")],
                   loc="upper right", bbox_to_anchor=(1, 1.3), frameon=False)
    ax = axes[1]
    for iso, g in complete.groupby("iso3"):
        ax.scatter(g[GDP], g.total, label=iso, color=COLORS[iso], alpha=.8, s=24)
    ax.set(xscale="log", xlabel="Real GDP per capita (constant 2015 US$, log scale)",
           ylabel="Gross secondary enrolment (%)",
           title="Income and enrolment — raw country-year observations")
    ax.grid(alpha=.18); ax.legend(ncol=5, frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(ROOT / "panel_coverage_income.png", dpi=170, bbox_inches="tight")
    plt.close(fig)

    # Report the estimated slope, with interval explicitly marked illustrative.
    fig, axes = plt.subplots(1, 2, figsize=(12, 5.6), gridspec_kw={"width_ratios": [1.35, 1]})
    a = axes[0]
    y = np.arange(len(out))
    a.errorbar(out.pp_per_10pct_gdp, y,
               xerr=[out.pp_per_10pct_gdp-out.ci_low, out.ci_high-out.pp_per_10pct_gdp],
               fmt="o", color="#086788", capsize=4)
    a.set(yticks=y, yticklabels=out.model, xlabel="Enrolment change (pp) per 10% higher GDP",
          title="Exploratory model estimates")
    a.invert_yaxis(); a.axvline(0, color="#64748b", lw=1, ls="--"); a.grid(axis="x", alpha=.2)
    a = axes[1]
    a.scatter(loo.pp_per_10pct_gdp, np.arange(len(loo)), color="#a23b72", s=38)
    a.set(yticks=np.arange(len(loo)), yticklabels=loo.model,
          xlabel="Estimated change (pp)", title="Leave-one-country-out")
    a.invert_yaxis(); a.axvline(out.iloc[2].pp_per_10pct_gdp, color="#086788", ls="--",
                               label="Full two-way FE")
    a.axvline(0, color="#64748b", lw=1, ls=":")
    a.legend(frameon=False, loc="best"); a.grid(axis="x", alpha=.2)
    fig.text(.05, .02, "Intervals: nominal 95%, CR1 clustered by country (5 clusters; not reliable for formal inference).",
             fontsize=9)
    fig.tight_layout(rect=(0, .06, 1, 1))
    fig.savefig(ROOT / "model_sensitivity.png", dpi=170, bbox_inches="tight")
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.5))
    ax = axes[0]
    for iso,g in main_diag.groupby("iso3"):
        ax.scatter(g.fitted, g.residual, color=COLORS[iso], label=iso, s=25, alpha=.8)
    ax.axhline(0, color="#64748b", ls="--")
    ax.set(xlabel="Fitted enrolment (%)", ylabel="Residual (pp)", title="Residuals vs fitted")
    ax.legend(fontsize=8, frameon=False)
    ax = axes[1]
    for iso,g in main_diag.groupby("iso3"):
        ax.scatter(g.year, g.residual, color=COLORS[iso], s=23, alpha=.8)
    ax.axhline(0, color="#64748b", ls="--")
    ax.set(xlabel="Year", ylabel="Residual (pp)", title="Residuals over time")
    fig.suptitle("Two-way fixed-effects model — diagnostic plots")
    fig.tight_layout()
    fig.savefig(ROOT / "model_diagnostics.png", dpi=170, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--refresh", action="store_true")
    if parser.parse_args().refresh:
        refresh_gdp()
    main()
