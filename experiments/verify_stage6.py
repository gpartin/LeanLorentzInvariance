"""Audit the finite-configuration Stage 6 ranging and Doppler receipts."""

import json
from pathlib import Path

from fringe_ranging import held_out


def load(name):
    return json.loads(Path(__file__).with_name(name).read_text(encoding="utf-8"))["validated"]


def verify_ranging(cases, controls):
    slopes, holdout_errors, near_ratios, material_ratios = [], [], [], []
    settings = {"axis": ("axis", 0.45, 1/128), "fine": ("axis", 0.45, 1/256),
                "rest": ("axis", 0, 1/128), "reverse": ("axis", -0.45, 1/128),
                "diagonal": ("diagonal", 0.45, 1/128)}
    for name, setting in settings.items():
        targets = cases[name]["trials"][:3]
        blanks = controls[name]["trials"]
        assert [row["placement"] for row in targets] == [6, 7, 8]
        assert [row["placement"] for row in blanks] == [6, 7, 8]
        for row, blank in zip(targets, blanks):
            assert not blank["target"]
            assert (row["orientation"], row["momentum"], row["dt"]) == setting
            assert row["target"] and row["comoving_probe"] and row["port_offset"] == 3
            assert row["near_marks_registered"] and row["fringe_count_stable"]
            assert row["outbound_and_return_fringe_counts"] == [row["placement"]-3]*2
            assert abs(1-row["clock_cycle_ratio"]) < 0.002
            near_ratios.append(row["echo"]["score"]/blank["echo"]["score"])
            matter = row["mirror_matter_receiver"]
            assert not matter["at_earliest_lag"] and not matter["at_latest_lag"]
            material_ratios.append(matter["score"]/blank["mirror_matter_receiver"]["score"])
            assert abs(matter["delay_ticks"]-row["mirror_matter_longer_guard"]["delay_ticks"]) < 1
            assert abs(matter["delay_ticks"]-row["mirror_port"]["delay_ticks"]) < 1
        inferred = held_out(targets)
        for method in ("matter_lag", "matter_phase"):
            slopes.append(inferred[method]["cycles_per_fringe_interval"])
            holdout_errors.append(abs(inferred[method]["third_cycle_error"]))
    assert min(near_ratios) > 100 and min(material_ratios) > 100
    assert (max(slopes)-min(slopes))/min(slopes) < 0.01
    assert max(holdout_errors) < 1
    return {"minimum_near_control_ratio": min(near_ratios), "minimum_port_control_ratio": min(material_ratios),
            "range_slope_min": min(slopes), "range_slope_max": max(slopes),
            "maximum_third_placement_error_cycles": max(holdout_errors)}


def verify_doppler(cases):
    errors, products, rates = [], [], []
    for name in ("axis", "fine", "diagonal"):
        rest, forward, reverse = cases[name]["trials"]
        assert [row["momentum"] for row in (rest, forward, reverse)] == [0, 0.45, -0.45]
        for row in (forward, reverse):
            assert row["fringes_resolved"]
            products.append(abs(1-row["opposite_doppler_product"]))
            for reading in row["incoming"]:
                errors.append(abs(reading["doppler_ratio"]-reading["reference_doppler"]))
                rates.append(abs(reading["clock_ratio"]-reading["reference_clock_ratio"]))
        for a, b in zip(forward["incoming"], reverse["incoming"][::-1]):
            assert abs(a["doppler_ratio"]-b["doppler_ratio"]) < 0.001
    assert max(errors) < 0.002
    assert max(products) < 0.001
    assert max(rates) < 0.0002
    return {"maximum_doppler_factor_error": max(errors), "maximum_reciprocal_product_error": max(products),
            "maximum_clock_ratio_error": max(rates)}


if __name__ == "__main__":
    ranging = json.loads(Path(__file__).with_name("fringe_ranging_receipt.json").read_text(encoding="utf-8"))
    verified = verify_ranging(ranging["validated"], ranging["matched_controls"])
    verified.update(verify_doppler(load("clock_doppler_receipt.json")))
    print(json.dumps(verified, indent=2))
