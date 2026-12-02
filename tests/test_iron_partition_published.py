"""The iron split of Pre-process, as Middlemost (1989) and Le Maitre
(1976) publish it -- read in the papers Darío supplied (2026-12-02).

Until then both rules were approximations under those names:
Middlemost's took 0.15-0.40 by SiO2 bins as Fe2O3/(Fe2O3+FeO), where his
Table I gives Fe2O3/FeO for each TAS field; Le Maitre's took SiO2 bins
where he gives a regression on SiO2 and the alkalis, one for volcanic
rocks and one for plutonic.  Total iron is conserved either way.
"""

from __future__ import annotations

import pandas as pd
import pytest

from birds.preprocess import (FE2O3_TO_FEO, IronOptions, le_maitre_ox,
                              middlemost_fe2o3_feo, partition_iron)


def _rock(sio2: float, alkalis: float, feot: float = 10.0, **extra):
    """A composition on the TAS: alkalis split evenly, iron as FeOt."""
    return pd.DataFrame({"SiO2": [sio2], "Na2O": [alkalis / 2],
                         "K2O": [alkalis / 2], "FeOt": [feot], **extra})


def _split(df, rule="middlemost"):
    out = partition_iron(df, IronOptions(rule=rule))
    return float(out["Fe2O3"].iloc[0]), float(out["FeO"].iloc[0])


# Middlemost (1989), Table I, one composition inside each TAS field.
@pytest.mark.parametrize("sio2, alkalis, field, ratio", [
    (43.0, 1.0, "Picrobasalt", 0.15),
    (48.0, 3.0, "Basalt", 0.20),
    (54.0, 4.0, "Basaltic andesite", 0.30),
    (60.0, 5.0, "Andesite", 0.35),
    (66.0, 4.0, "Dacite", 0.40),
    (75.0, 6.0, "Rhyolite", 0.50),
    (48.0, 6.0, "Trachybasalt", 0.30),
    (52.0, 7.0, "Basaltic trachyandesite", 0.35),
    (57.0, 8.0, "Trachyandesite", 0.40),
    (62.0, 10.0, "Trachyte / trachydacite", 0.50),
    (48.0, 9.0, "Phonotephrite", 0.35),
    (52.0, 11.0, "Tephriphonolite", 0.40),
    (57.0, 13.0, "Phonolite", 0.50),
    # tephrite / basanite: 0.2 below 6 % alkalis, 0.3 above (p. 24)
    (44.0, 5.5, "Tephrite / basanite", 0.20),
    (44.0, 6.5, "Tephrite / basanite", 0.30),
    # foidite: by the alkalis
    (38.0, 1.0, "Foidite", 0.10),
    (39.0, 5.0, "Foidite", 0.20),
    (39.0, 8.5, "Foidite", 0.30),
    (40.0, 12.0, "Foidite", 0.40),
])
def test_middlemost_gives_each_tas_field_its_ratio(sio2, alkalis, field,
                                                    ratio):
    fe2o3, feo = _split(_rock(sio2, alkalis))
    assert fe2o3 / feo == pytest.approx(ratio, abs=1e-5), field


def test_the_ratio_is_fe2o3_over_feo_not_over_the_sum():
    """A basalt: Fe2O3/FeO = 0.20, so Fe2O3 is a sixth of the two."""
    fe2o3, feo = _split(_rock(48.0, 3.0))
    assert fe2o3 / (fe2o3 + feo) == pytest.approx(0.2 / 1.2, abs=1e-5)


def test_le_maitre_volcanic_and_plutonic():
    si, alk = pd.Series([49.0, 49.0]), pd.Series([3.0, 3.0])
    ox = le_maitre_ox(si, alk, pd.Series([False, True]))
    assert ox.iloc[0] == pytest.approx(0.93 - 0.0042 * 49 - 0.022 * 3)
    assert ox.iloc[1] == pytest.approx(0.88 - 0.0016 * 49 - 0.027 * 3)


@pytest.mark.parametrize("rock_type, ox", [
    ("Volcanic", 0.93 - 0.0042 * 49 - 0.022 * 3),
    ("Plutonic", 0.88 - 0.0016 * 49 - 0.027 * 3),
    (None, 0.93 - 0.0042 * 49 - 0.022 * 3),        # blank: volcanic
])
def test_le_maitre_reads_the_rock_type(rock_type, ox):
    fe2o3, feo = _split(_rock(49.0, 3.0, Rock_Type=[rock_type]),
                        rule="le_maitre")
    assert feo / (feo + fe2o3) == pytest.approx(ox, abs=1e-5)


@pytest.mark.parametrize("rule", ["middlemost", "le_maitre"])
def test_total_iron_is_kept(rule):
    fe2o3, feo = _split(_rock(57.0, 8.0, feot=7.3), rule=rule)
    assert feo + FE2O3_TO_FEO * fe2o3 == pytest.approx(7.3, abs=1e-5)


def test_a_rock_without_silica_keeps_its_iron():
    df = pd.DataFrame({"SiO2": [None], "Na2O": [3.0], "K2O": [1.0],
                       "Fe2O3": [2.0], "FeO": [8.0]})
    out = partition_iron(df, IronOptions(rule="middlemost"))
    assert (out["Fe2O3"].iloc[0], out["FeO"].iloc[0]) == (2.0, 8.0)


def test_middlemost_reads_the_table_by_name():
    ratio = middlemost_fe2o3_feo(pd.Series([48.0, 60.0]),
                                 pd.Series([3.0, 5.0]))
    assert list(ratio) == [0.20, 0.35]
