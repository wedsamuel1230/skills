"""Power budget / regulator / thermal calculator (V5-10).

Conservative offline calculations only; results are not physical measurements.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path


def buck_calc(p: dict) -> dict:
    vin = float(p["vin_v"])
    vout = float(p["vout_v"])
    iout = float(p["iout_a"])
    f_hz = float(p["f_sw_khz"]) * 1000.0
    l_h = float(p["inductance_uh"]) * 1e-6
    tol = float(p.get("inductor_tolerance", 0.0))
    d = vout / vin
    delta_i = vout * (1.0 - d) / (l_h * f_hz)
    peak_i = iout + delta_i / 2.0
    min_l = l_h * (1.0 - tol)
    delta_i_min_l = vout * (1.0 - d) / (min_l * f_hz)
    peak_i_min_l = iout + delta_i_min_l / 2.0
    margin = float(p.get("inductor_saturation_margin", 1.2))
    ic_limit = p.get("ic_current_limit_a")
    i_basis = max(peak_i_min_l, float(ic_limit)) if ic_limit is not None else peak_i_min_l
    isat_required = i_basis * margin
    input_cap_rms = iout * math.sqrt(d * (1.0 - d))
    voltage_margin = float(p.get("input_cap_voltage_margin", 1.25))
    input_cap_voltage_required = vin * voltage_margin
    checks = []

    def add(cid, ok, detail, measured, limit, unit):
        checks.append({"check_id": cid, "status": "PASS" if ok else "FAIL", "detail": detail,
                       "measurement": {"value": measured, "unit": unit}, "acceptance": {"limit": limit}})

    isat = p.get("inductor_isat_a")
    if isat is not None:
        add("inductor_saturation", float(isat) >= isat_required,
            f"Isat {isat} A vs required {isat_required:.3f} A (1.2x max(peak, Ilim))",
            float(isat), isat_required, "A")
    irms = p.get("inductor_irms_a")
    if irms is not None:
        add("inductor_rms", float(irms) >= iout * 1.2, "inductor thermal RMS margin", float(irms), iout * 1.2, "A")
    cap_v = p.get("input_cap_voltage_v")
    if cap_v is not None:
        add("input_cap_voltage", float(cap_v) >= input_cap_voltage_required,
            f"input cap rating {cap_v} V vs required {input_cap_voltage_required:.3f} V (actual net {vin} V)",
            float(cap_v), input_cap_voltage_required, "V")
    cap_ripple = p.get("input_cap_ripple_rating_a")
    if cap_ripple is not None:
        add("input_cap_ripple", float(cap_ripple) >= input_cap_rms,
            f"input cap ripple rating {cap_ripple} A vs calculated RMS {input_cap_rms:.3f} A",
            float(cap_ripple), input_cap_rms, "A")
    # output ripple estimate if ESR/C supplied
    esr = p.get("output_cap_esr_ohm")
    cout = p.get("output_cap_uf")
    if esr is not None and cout is not None:
        dv = delta_i_min_l * (float(esr) + 1.0 / (8.0 * f_hz * float(cout) * 1e-6))
        max_dv = vout * float(p.get("output_ripple_percent_max", 2.0)) / 100.0
        add("output_ripple", dv <= max_dv, f"estimated output ripple {dv*1000:.2f} mV vs {max_dv*1000:.2f} mV",
            dv, max_dv, "V")
    status = "FAIL" if any(c["status"] == "FAIL" for c in checks) else "PASS"
    return {
        "kind": "buck", "status": status,
        "derived": {"duty": d, "delta_i_a": delta_i, "peak_i_a": peak_i,
                    "delta_i_min_l_a": delta_i_min_l, "peak_i_min_l_a": peak_i_min_l,
                    "isat_required_a": isat_required, "input_cap_rms_a": input_cap_rms,
                    "input_cap_voltage_required_v": input_cap_voltage_required},
        "checks": checks,
    }


def ldo_calc(p: dict) -> dict:
    vin, vout, iout = float(p["vin_v"]), float(p["vout_v"]), float(p["iout_a"])
    theta = float(p["theta_ja_c_per_w"])
    ambient = float(p.get("ambient_c", 25.0))
    max_tj = float(p.get("max_tj_c", 125.0))
    margin = float(p.get("tj_margin_c", 20.0))
    pd = (vin - vout) * iout
    dt = pd * theta
    tj = ambient + dt
    limit = max_tj - margin
    checks = [
        {"check_id": "ldo_thermal_margin", "status": "PASS" if tj <= limit else "FAIL",
         "detail": f"P_D={pd:.3f} W, dT={dt:.1f} C, Tj={tj:.1f} C vs limit {limit:.1f} C (max {max_tj} - margin {margin})",
         "measurement": {"value": tj, "unit": "C"}, "acceptance": {"limit": limit}},
    ]
    if p.get("dropout_v") is not None:
        drop = float(p["dropout_v"])
        need = vout + drop
        checks.append({"check_id": "ldo_dropout", "status": "PASS" if vin >= need else "FAIL",
                       "detail": f"Vin {vin} V vs Vout+dropout {need} V",
                       "measurement": {"value": vin, "unit": "V"}, "acceptance": {"limit": need}})
    status = "FAIL" if any(c["status"] == "FAIL" for c in checks) else "PASS"
    return {"kind": "ldo", "status": status,
            "derived": {"pd_w": pd, "delta_t_c": dt, "tj_c": tj, "tj_limit_c": limit}, "checks": checks}


def evaluate(doc: dict) -> dict:
    kind = doc.get("kind")
    if kind == "buck":
        return buck_calc(doc.get("inputs", doc))
    if kind == "ldo":
        return ldo_calc(doc.get("inputs", doc))
    return {"status": "BLOCKED", "errors": [f"unknown power kind: {kind!r}"], "checks": []}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args(argv)
    result = evaluate(json.loads(Path(args.input).read_text(encoding="utf-8")))
    Path(args.out).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    expected = None
    doc = json.loads(Path(args.input).read_text(encoding="utf-8"))
    expected = doc.get("expect_status")
    ok = result["status"] == expected if expected else result["status"] == "PASS"
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
