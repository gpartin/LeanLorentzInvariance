"""Audit the closure certificate, source pins, and optional live replays."""

import argparse
import itertools
import json
import math
from pathlib import Path
import subprocess

from verify_stage6 import verify_doppler, verify_ranging


ROOT = Path(__file__).resolve().parent.parent


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def require(predicate, message):
    if not predicate:
        raise ValueError(message)


def check_packages():
    manifest = read_json(ROOT / "lake-manifest.json")
    for entry in manifest["packages"]:
        folder = ROOT / manifest["packagesDir"] / entry["name"]
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=folder, text=True).strip()
        status = subprocess.check_output(["git", "status", "--porcelain", "-uno"], cwd=folder, text=True)
        require(head == entry["rev"], f"Dependency pin changed for {entry['name']}")
        require(not status.strip(), f"Tracked dependency changes in {entry['name']}")
    return len(manifest["packages"])


def native_transport(momentum):
    total = 0.0
    for n in itertools.product((-1, 0, 1), repeat=3):
        changed = sum(component != 0 for component in n)
        if changed in (1, 2):
            total += 4 * (3-changed) * math.sin(sum(p*j for p, j in zip(momentum, n))/2)**2
    return total


def negative_witnesses():
    # Direct enumeration is independent of the Cartesian proof's trig reduction.
    q = 1/12
    axial, oblique = (0, 0, 3*q), (2*q, 2*q, q)
    require(math.isclose(sum(p*p for p in axial), sum(p*p for p in oblique)), "Unequal witness magnitudes")
    defect = native_transport(oblique)-native_transport(axial)
    factored = 32 * (2*math.sin(q/2)**2)**3 * (1+math.cos(q))
    require(defect > 0 and math.isclose(defect, factored, rel_tol=1e-7), "Angular defect failed")

    mass, dt = 19, 1/40
    # Use the measured phase rate as the time coordinate, including finite dt.
    gap_sq = (2*math.asin(dt*mass/2)/dt)**2
    requested_rest = gap_sq-12*sum(p*p for p in axial)
    require(0 < requested_rest < gap_sq, "No centered aligned-mode obstruction")
    return {"in_band_direction_defect": defect, "centered_requested_rest_energy_sq": requested_rest,
            "centered_allowed_rest_energy_sq": [0, gap_sq]}


def same_values(a, b):
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        return a.keys() == b.keys() and all(same_values(a[key], b[key]) for key in a)
    if isinstance(a, list):
        return len(a) == len(b) and all(same_values(x, y) for x, y in zip(a, b))
    if isinstance(a, float):
        return math.isclose(a, b, rel_tol=1e-7, abs_tol=1e-10)
    return a == b


def check_replays(folder, cases):
    for group, expected in cases.items():
        for name, record in expected.items():
            replay = read_json(folder / f"{group}_{name}.json")
            require(same_values(record, replay), f"Replay differs for {group} {name}")
    require(same_values(read_json(folder / "aligned.json"),
                        read_json(ROOT / "experiments" / "aligned_interaction.json")),
            "Interaction replay differs")
    return sum(len(group) for group in cases.values())+1


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay", type=Path, help="Directory of freshly regenerated Stage 5 and 6 receipts")
    args = parser.parse_args()
    result = {"clean_dependency_pins": check_packages()}
    result.update(negative_witnesses())
    ranging = read_json(ROOT / "experiments" / "fringe_ranging_receipt.json")
    doppler = read_json(ROOT / "experiments" / "clock_doppler_receipt.json")["validated"]
    result.update(verify_ranging(ranging["validated"], ranging["matched_controls"]))
    result.update(verify_doppler(doppler))
    if args.replay:
        result["live_replays"] = check_replays(args.replay, {"range": ranging["validated"],
             "control": ranging["matched_controls"], "doppler": doppler})
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
