"""Independent checks for the committed WDI data snapshot and model outputs."""
from pathlib import Path
import numpy as np
import pandas as pd

root = Path(__file__).resolve().parent
edu = pd.read_csv(root / "education_data.csv")
panel = pd.read_csv(root / "panel_data.csv")
res = pd.read_csv(root / "model_results.csv")
loo = pd.read_csv(root / "leave_one_country_out.csv")

assert len(edu) == 390 and not edu.duplicated(["iso3", "year", "sex"]).any()
assert len(panel) == 130 and not panel.duplicated(["iso3", "year"]).any()
assert set(panel.year) == set(range(2000, 2026))
d = panel.dropna(subset=["total", "log_gdp"])
assert len(d) == 92 and d.iso3.nunique() == 5
assert d.groupby("iso3").size().to_dict() == {"KAZ": 18, "KGZ": 25, "TJK": 19, "TKM": 7, "UZB": 23}

# Frisch-Waugh-Lovell: residualise both variables against country and year
# dummies, then independently estimate the GDP slope.
Z = np.column_stack([np.ones(len(d)),
                     pd.get_dummies(d.iso3, drop_first=True, dtype=float),
                     pd.get_dummies(d.year, drop_first=True, dtype=float)])
x = d.log_gdp.to_numpy()
y = d.total.to_numpy()
xr = x - Z @ np.linalg.lstsq(Z, x, rcond=None)[0]
yr = y - Z @ np.linalg.lstsq(Z, y, rcond=None)[0]
beta = (xr @ yr) / (xr @ xr)
main = res.loc[res.model.eq("Country + year fixed effects")].iloc[0]
assert np.isclose(beta, main.beta_log_gdp, atol=1e-6)
assert np.isclose(beta * np.log(1.1), main.pp_per_10pct_gdp, atol=1e-6)
assert res.n.tolist() == [92, 92, 92, 83, 60]
assert len(loo) == 5 and set(loo.countries) == {4}
assert loo.pp_per_10pct_gdp.min() < 0 < loo.pp_per_10pct_gdp.max()
assert (res.ci_low <= res.pp_per_10pct_gdp).all()
assert (res.pp_per_10pct_gdp <= res.ci_high).all()
print("Passed: unique panel keys, coverage, model sample sizes, FWL coefficient, sensitivity and intervals.")
