"""Dy/Dy* as Davidson, Turner & Plank (2013) define it.

Dy/Dy* = Dy_N / (La_N^(4/13) · Yb_N^(9/13)): Dy against the straight
line the chondrite-normalised pattern draws, on log axes, from La to Yb
(Dy, Z = 66, lies 9/13 of the way from La, 57, to Yb, 70).  B.I.R.D.S
took it from Dy's neighbours, Dy_N / √(Tb_N · Ho_N), while its
bibliography credited Davidson et al.; Darío chose the published one.
"""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from birds.stats_engine import (ANOMALY_DESCRIPTIONS,
                                CHONDRITE_SUN_MCDONOUGH_1989,
                                compute_anomalies_extended)

C = CHONDRITE_SUN_MCDONOUGH_1989
REE = ["La", "Ce", "Pr", "Nd", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er",
       "Tm", "Yb", "Lu"]
Z = dict(zip(REE, range(57, 72)))
Z["Lu"] = 71                               # Pm (61) is not analysed
for i, el in enumerate(["Sm", "Eu", "Gd", "Tb", "Dy", "Ho", "Er", "Tm",
                        "Yb"]):
    Z[el] = 62 + i


def _rock(normalised: dict) -> pd.DataFrame:
    return pd.DataFrame({el: [value * C[el]]
                         for el, value in normalised.items()})


def _straight(la_n: float, yb_n: float) -> dict:
    """A pattern straight on log axes from La_N to Yb_N, by Z."""
    slope = (np.log10(yb_n) - np.log10(la_n)) / (Z["Yb"] - Z["La"])
    return {el: 10 ** (np.log10(la_n) + slope * (Z[el] - Z["La"]))
            for el in REE}


def test_a_straight_pattern_has_no_dy_anomaly():
    rock = _rock(_straight(100.0, 10.0))
    dy = compute_anomalies_extended(rock)["Dy/Dy*"].iloc[0]
    assert dy == pytest.approx(1.0, abs=1e-3)


def test_the_value_is_davidsons():
    pattern = {"La": 80.0, "Ce": 60.0, "Pr": 45.0, "Nd": 35.0, "Sm": 20.0,
               "Eu": 15.0, "Gd": 12.0, "Tb": 10.0, "Dy": 8.0, "Ho": 9.0,
               "Er": 9.5, "Tm": 9.8, "Yb": 10.0, "Lu": 10.0}
    dy = compute_anomalies_extended(_rock(pattern))["Dy/Dy*"].iloc[0]
    expected = 8.0 / (80.0 ** (4 / 13) * 10.0 ** (9 / 13))
    assert dy == pytest.approx(expected, rel=1e-3)
    # and not the neighbours' version it replaced
    assert dy != pytest.approx(8.0 / np.sqrt(10.0 * 9.0), rel=1e-2)
    assert dy < 1                          # middle REE depleted


def test_it_needs_la_dy_and_yb_only():
    rock = _rock({"La": 50.0, "Dy": 12.0, "Yb": 8.0})
    assert "Dy/Dy*" in compute_anomalies_extended(rock).columns


def test_the_description_says_so():
    text = ANOMALY_DESCRIPTIONS["Dy/Dy*"]
    assert "4/13" in text and "9/13" in text and "Davidson" in text
