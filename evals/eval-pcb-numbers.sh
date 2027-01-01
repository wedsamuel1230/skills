#!/usr/bin/env bash
set -uo pipefail
cd "$(dirname "$0")/.."

"${PYTHON:-python3}" - <<'PY'
import json
import pathlib
import sys

passed = 0
failed = 0


def check(name, cond):
    global passed, failed
    if cond:
        print(f"PASS  {name}")
        passed += 1
    else:
        print(f"FAIL  {name}")
        failed += 1


def near(a, b, tol=1e-6):
    return isinstance(a, (int, float)) and abs(a - b) <= tol


def between(a, lo, hi):
    return isinstance(a, (int, float)) and lo <= a <= hi


d = json.loads(pathlib.Path("docs/pcb-numbers.json").read_text(encoding="utf-8"))

# --- JLCPCB/IPC/verified constants: exact ---
fab = d["jlcpcb_fabrication"]["two_layer_1oz"]
check("jlcpcb 2L min trace 0.10 mm", near(fab["min_trace_mm"], 0.10))
check("jlcpcb 2L via hole 0.15 mm", near(fab["via_min_hole_mm"], 0.15))
check("jlcpcb 2L annular recommended 0.25 mm", near(fab["pth_annular_recommended_mm"], 0.25))
check("jlcpcb copper-to-edge 0.2 mm", near(fab["copper_to_routed_edge_mm"], 0.2))
check("jlcpcb silkscreen 0.15 mm / 1.0 mm", near(fab["silkscreen_stroke_mm"], 0.15) and near(fab["silkscreen_text_height_mm"], 1.0))
check("ipc2221 1A external 0.30 mm", near(d["power"]["ipc2221_1oz_10C_external_mm"]["1A"], 0.30))
check("ipc2221 3A external 1.37 mm", near(d["power"]["ipc2221_1oz_10C_external_mm"]["3A"], 1.37))
check("mlcc CL10A106KP8NNNC @5V ~2.8 uF", near(d["mlcc_dc_bias"]["CL10A106KP8NNNC_0603_10uF_10V"]["at_5V_uF"], 2.8))
check("jlcpcb BOM max 200 refs per line", d["jlcpcb_assembly"]["bom_cpl"]["max_refs_per_bom_line"] == 200)
check("jlcpcb min designator spacing 0.2 mm", near(d["jlcpcb_assembly"]["bom_cpl"]["min_designator_spacing_mm"], 0.2))

# --- Provisional / starting-value thresholds: schema + plausible range, not exact pinning ---
power = d["power"]
check("decoupling max between 2-10 mm (stale 15 mm fails)", between(power["decoupling_cap_to_pin_max_mm"], 2, 10))
check("decoupling ordering 100nF <= generic <= 10uF+",
      power["decoupling_100nF_max_mm"] <= power["decoupling_cap_to_pin_max_mm"] <= power["decoupling_10uF_plus_max_mm"])
check("decoupling 100nF max between 1-5 mm", between(power["decoupling_100nF_max_mm"], 1, 5))
check("decoupling 10uF+ max between 3-10 mm", between(power["decoupling_10uF_plus_max_mm"], 3, 10))
check("ldo io cap max between 1-5 mm", between(power["ldo_io_cap_max_mm"], 1, 5))
check("decoupling measurement metric names pad-center", "pad-center" in power.get("decoupling_measurement", ""))

routing_v2 = d["routing_v2_2026_12_27"]
check("v3 strapping policy is per-board", "per board" in routing_v2.get("strapping_table_policy", "").lower())
check("ESP32-S31 strapping kept as example only", len(routing_v2.get("esp32s31_example_strapping_pins", [])) >= 5 and "strapping_pins_required" not in routing_v2)
check("v3 routing usb skew is project target", routing_v2.get("usb_skew_is_project_target_not_usb_spec") is True)
check("v3 routing USB via defaults 0/2/4", routing_v2.get("usb_pair_vias_preferred_2layer") == 0 and routing_v2.get("usb_pair_vias_per_trace_max_without_justification") == 2 and routing_v2.get("usb_pair_vias_per_trace_max_with_justification") == 4)
check("v3 routing signal via excludes GND/thermal/power", len(routing_v2.get("signal_via_budget_excludes", [])) >= 3)
check("v3 routing pour says dual GND pours stitched", "stitched" in routing_v2.get("pour_rule_2layer", ""))

# --- Placement interfaces (mixed: verified standard values exact; threshold ranges loose) ---
pir = d["placement_interface_rules"]
dp = pir["differential_pairs"]
check("usb2 differential 90 ohm", near(dp["usb2_differential_ohm"], 90))
check("high-speed intra-pair skew in 0.1-1.27 mm", between(dp["high_speed_intra_pair_skew_mm"], 0.1, 1.27))
check("USB2 board skew is not painted as USB spec", dp.get("usb2_board_skew_is_usb_spec") is False)
check("USB2 2-layer impedance not controlled", dp.get("usb2_impedance_controlled_2layer") is False)
check("USB2 HS on 2-layer forbidden", dp.get("usb2_hs_on_2layer_allowed") is False)
check("USB2 0.25 mm target and 1.27 mm hard/waiver", between(dp["usb2_intra_pair_skew_target_mm"], 0.1, 1.27) and near(dp["usb2_intra_pair_skew_conservative_waiver_mm"], 1.27))
check("USB2 via defaults 0/2/4 and symmetry", dp.get("usb2_default_vias_2layer") == 0 and dp.get("usb2_vias_per_trace_default_max") == 2 and dp.get("usb2_vias_per_trace_with_justification_max") == 4 and dp.get("usb2_via_symmetry_required") is True)
check("USB2 corridor void clearance 1.5 trace widths", between(dp.get("usb2_pair_corridor_void_clearance_trace_widths"), 1.0, 3.0))
check("USB2 corridor exempts datasheet SMD pad voids", dp.get("usb2_pair_corridor_exempt_smd_pad_voids") is True)
check("USB2 peripheral 100 mm labeled vendor limit", "vendor" in dp.get("usb2_max_peripheral_fs_note", "").lower())
check("stitching corridor exempts datasheet SMD pad voids", d["stitching_vias"].get("usb_pair_corridor_smd_pad_voids_exempt") is True and "SMD pad voids" in d["stitching_vias"].get("usb_pair_corridor_exemption_note", ""))
check("spi characteristic 50 ohm", near(pir["spi"]["characteristic_ohm"], 50))
check("spi length match 100 mil", pir["spi"]["length_match_tolerance_mils"] == 100)
check("spi series resistor <=5 mm from driver", between(pir["spi"]["series_resistor_max_distance_from_driver_mm"], 1, 10))
check("buck input cap <=3 mm", between(pir["switching_regulator_inductor"]["input_cap_to_vin_pgnd_mm"], 1, 5))
check("buck SW node path <=4 mm", between(pir["switching_regulator_inductor"]["sw_node_path_mm"], 2, 10))
check("buck SW copper <=100 mm2", between(pir["switching_regulator_inductor"]["sw_node_copper_area_max_mm2"], 50, 200))
check("crystal trace <=5 mm", between(pir["crystal"]["xtal_trace_max_mm"], 1, 10))
check("crystal stray capacitance 0.3-0.5 pF/mm", pir["crystal"]["stray_capacitance_pf_per_mm"] == [0.3, 0.5])

# --- v3 schematic / layout sections ---
sg = d["schematic_gates_v3"]
check("schematic gates v3 present and starting_value", sg.get("status") == "starting_value")
check("schematic five-zone map", sg.get("zone_count") == 5 and len(sg.get("zone_map", [])) == 5 and sg.get("zone_frames_required") is True)
check("schematic label overlap / title block / one-pin / expected diff all zero max",
      sg.get("net_label_overlap_max") == 0 and sg.get("title_block_intrusion_max") == 0 and sg.get("one_pin_net_max") == 0 and sg.get("expected_nets_diff_max") == 0)
check("schematic title block checked first", sg.get("title_block_checked_first") is True)
check("schematic overlap method names measured + PENDING", "measured" in sg.get("net_label_overlap_method", "") and "PENDING" in sg.get("net_label_overlap_method", ""))
check("schematic component-overlap unchecked 0 + blind review", sg.get("component_overlap_unchecked_max") == 0 and sg.get("blind_review_required") is True)

st = d["stitching_vias"]
check("stitching vias present and starting_value", st.get("status") == "starting_value")
check("stitching target 3-6 mm and hard max >= target <=12", between(st.get("target_max_neighbor_mm"), 3, 6) and between(st.get("hard_max_neighbor_mm"), st.get("target_max_neighbor_mm", 0), 12))
check("stitching keepout 0 and USB corridor 0", st.get("keepout_intrusion_max") == 0 and st.get("usb_pair_corridor_intrusion_max") == 0)
check("stitching metric names nearest-neighbor", "nearest-neighbor" in st.get("metric", ""))
check("stitching reports island count and separates via counts", "island_count" in st.get("report_counts", []) and len(st.get("report_counts", [])) >= 4)
check("stitching API marked UNVERIFIED", "UNVERIFIED" in st.get("api_status", ""))

bt = d["buttons"]
check("buttons present and starting_value", bt.get("status") == "starting_value")
check("buttons same board edge", bt.get("same_board_edge_required") is True)
check("buttons pair centre in 10-50 mm", between(bt.get("pair_center_distance_max_mm"), 10, 50))
check("buttons body gap min 2-15 and preferred >= min", between(bt.get("body_edge_gap_min_mm"), 2, 15) and bt.get("body_edge_gap_preferred_mm", 0) >= bt.get("body_edge_gap_min_mm", 99))
check("buttons edge target and conditional max ordered", between(bt.get("edge_distance_target_max_mm"), 1, 10) and between(bt.get("edge_distance_conditional_max_mm"), bt.get("edge_distance_target_max_mm", 99), 25))
check("buttons finger access + chord + mated tests", between(bt.get("finger_access_radius_mm"), 5, 15) and bt.get("one_handed_chord_test_required") is True and bt.get("mated_header_or_enclosure_test_required") is True)

dt = d["debug_test_points"]
check("debug/test points present and starting_value", dt.get("status") == "starting_value")
check("debug header edge, dual-row even pins, <=75 mm", dt.get("debug_header_at_edge") is True and dt.get("dual_row_even_pins_toward_edge") is True and between(dt.get("debug_header_to_mcu_max_mm"), 25, 100))
check("required test points include rails/EN/BOOT/UART0", all(x in dt.get("required_test_points", []) for x in ["5V", "3V3", "GND", "EN", "BOOT", "UART0_TX", "UART0_RX"]))
check("test pad >=0.8 mm and pitch >=1.27 mm", dt.get("test_pad_min_diameter_mm", 0) >= 0.8 and dt.get("test_point_pitch_min_mm", 0) >= 1.27)

ak = d["antenna_keepout"]
check("antenna keepout requires dimensions and never shrink", ak.get("fail_if_dimensions_missing") is True and ak.get("never_shrink_to_fit") is True)
check("antenna clean/housing zone 15 mm official value", near(ak.get("clean_zone_outside_antenna_mm"), 15) and near(ak.get("housing_clearance_mm"), 15))
check("antenna keepout zero copper/track/via/component all layers", ak.get("all_layers") is True and ak.get("both_sides") is True and all(ak.get(k) == 0 for k in ["copper_max", "tracks_max", "vias_max", "components_max"]))
check("antenna no metal shell, IPEX all-layers clear", ak.get("metal_shell_allowed") is False and ak.get("ipex_all_layers_clear") is True)
check("antenna source names datasheet + hardware guidelines", "hardware design guidelines" in ak.get("source_policy", ""))
check("antenna S31 unlabelled margins marked open", "open" in ak.get("s31_unlabelled_margins", "").lower())
check("antenna measurement method named", "geometry" in ak.get("measurement", "") and "hash" in ak.get("measurement", ""))

wv = d["workflow_v3"]
check("workflow v3 ticket model S1-S6/T1-T8", wv.get("ticket_model", {}).get("schematic") == ["S1", "S2", "S3", "S4", "S5", "S6"] and wv.get("ticket_model", {}).get("layout") == ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8"])
check("workflow v3 WIP=1, named evidence, fail-stop", wv.get("ticket_model", {}).get("wip_limit") == 1 and wv.get("ticket_model", {}).get("named_evidence_per_ticket") is True and wv.get("ticket_model", {}).get("fail_stops_line") is True)
check("workflow v3 threshold policy mentions Gate A + starting_value", "Gate A" in wv.get("threshold_policy", "") and "starting_value" in wv.get("threshold_policy", ""))
check("workflow v3 recurrence rule exists", "machine check" in wv.get("recurrence_rule", ""))
check("workflow v3 unverified list covers label/stitch/antenna/2-layer", len(wv.get("unverified", [])) >= 4 and any("label" in x.lower() for x in wv.get("unverified", [])) and any("suture" in x.lower() or "stitching" in x.lower() for x in wv.get("unverified", [])) and any("keepout" in x.lower() for x in wv.get("unverified", [])))

wv4 = d["workflow_v4"]
check("workflow v4 status/ticket model S1-S6/T1-T10",
      wv4.get("status") == "starting_value" and wv4.get("ticket_model", {}).get("schematic") == ["S1", "S2", "S3", "S4", "S5", "S6"] and wv4.get("ticket_model", {}).get("layout") == ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T10"])
check("workflow v4 new tickets T9 DFM + T10 3D", "T9" in wv4.get("ticket_model", {}).get("new_tickets", {}) and "T10" in wv4.get("ticket_model", {}).get("new_tickets", {}))

pg = wv4["polarity_gate"]
check("v4 polarity categories include diode/LED/electrolytic/IC/connector",
      all(x in pg.get("polarized_categories", []) for x in ["diode", "led", "electrolytic_capacitor", "tantalum_capacitor", "ic", "polarized_connector"]))
check("v4 polarity list generated from BOM + netlist readback + pin-name map",
      pg.get("list_generated_from_bom_at_gate_a") is True and pg.get("netlist_readback_required") is True and pg.get("verify_library_pin_name_to_pad_map") is True)
check("v4 polarity silk marker zero missing + S4/T8 gate", pg.get("silk_polarity_marker_required") is True and pg.get("no_polarity_marker_count_max") == 0 and pg.get("gate") == ["S4", "T8"])

rc = wv4["ratings_vs_claims"]
check("v4 ratings margins cap/diode 1.25 and inductor 1.2", near(rc.get("capacitor_voltage_margin_min"), 1.25) and near(rc.get("diode_reverse_voltage_margin_min"), 1.25) and near(rc.get("inductor_saturation_margin_min"), 1.2))
check("v4 ratings blank/unknown fails and unverified claim downgraded", rc.get("unknown_rating_allowed") is False and rc.get("empty_cell_means_unverified") is True and rc.get("unverified_claim_must_be_downgraded") is True and rc.get("silk_claim_requires_all_rows_verified") is True)
check("v4 connector rating covers claimed peak", rc.get("connector_current_must_cover_claimed_peak") is True)

vf = wv4["value_fields"]
check("v4 Gate B value field missing max 0", vf.get("gate") == "Gate B" and vf.get("schematic_value_field_missing_max") == 0 and vf.get("schematic_displayed_value_missing_max") == 0)
cy = wv4["courtyard"]
check("v4 courtyard overlap pairs 0 + non-critical hand-solder recommendation 2 mm", cy.get("gate") == "Gate C before routing" and cy.get("overlap_pairs_max") == 0 and near(cy.get("non_critical_hand_solder_body_gap_recommended_mm"), 2.0))
check("v4 courtyard tall-part iron-access rule", "iron access" in cy.get("high_low_rule", "").lower() or "solder" in cy.get("high_low_rule", "").lower())

dfm4 = wv4["dfm_gate"]
lim = dfm4["limits"]
check("v4 T9 DFM after T8 severe 0 + warnings dispositioned", dfm4.get("ticket") == "T9" and dfm4.get("runs_after") == "T8" and dfm4.get("severe_max") == 0 and dfm4.get("warning_disposition_required") is True)
check("v4 T9 DFM limits match JLCPCB 2L 1oz constants",
      near(lim.get("min_trace_mm"), 0.10) and near(lim.get("min_space_mm"), 0.10) and near(lim.get("design_min_trace_mm"), 0.15) and near(lim.get("via_hole_min_mm"), 0.15) and near(lim.get("via_diameter_min_mm"), 0.25) and near(lim.get("silk_stroke_min_mm"), 0.15) and near(lim.get("silk_text_height_min_mm"), 1.0) and near(lim.get("copper_to_board_edge_min_mm"), 0.20))
check("v4 T9 DFM checklist covers orientation/silk/height/edge",
      all(k in dfm4.get("checks", []) for k in ["component_orientation_polarity", "silk_on_pad_count", "silk_stroke_text_height", "via_hole_diameter_annular", "courtyard_overlap", "component_height_table", "board_edge_mark_fiducial"]))
td = wv4["three_d_gate"]
check("v4 T10 3D seven views + interference 0", td.get("ticket") == "T10" and len(td.get("views", [])) == 7 and td.get("interference_pairs_max") == 0 and td.get("missing_models_require_alternate_verification") is True)
check("v4 T10 timing windows", "Gate C placement" in td.get("runs_after", [])[0] and "T8/T9" in td.get("runs_after", [])[1])
check("v4 T10 3D checks connector/screw/LED/height/polarity",
      all(k in td.get("checks", []) for k in ["body_interference", "connector_orientation_and_mating_clearance", "screw_hole_and_tool_access", "button_switch_led_access", "max_height_vs_enclosure", "polarity_silk_3d_consistency"]))
br = wv4["blind_review"]
check("v4 blind review additions polarity/ratings/courtyard/DFM/3D",
      all(k in br.get("stage_a_additions", []) for k in ["polarity_table_vs_netlist", "current_path_trace", "ratings_table_no_blanks"]) and len(br.get("stage_b_additions", [])) >= 4)

tv = d["workflow_v4_1"]
check("v4.1 evidence states/record fields/preconditions",
      tv.get("evidence_states") == ["PASS", "FAIL", "BLOCKED", "N/A"] and len(tv.get("evidence_record_required_fields", [])) >= 8 and tv["evidence_preconditions"].get("gate_b_requires_all_s1_s6_evidence") is True and tv["evidence_preconditions"].get("gate_c_requires_all_pre_routing_evidence") is True and tv["evidence_preconditions"].get("gate_d_requires_all_release_evidence") is True and tv["evidence_preconditions"].get("missing_evidence_state") == "BLOCKED")
iv = tv["independent_verifier"]
check("v4.1 independent assertions and mutation tests",
      iv.get("assertions_file") == "design/assertions.json" and iv.get("written_from_spec_not_finished_schematic") is True and iv.get("runs_on_schematic_and_pcb") is True and all(x in iv.get("must_test_injected_defects", []) for x in ["reverse_d1", "reverse_d2", "reverse_only_silk_marking", "move_c4_into_c3_envelope", "wrong_pour_net", "substitute_xl1509_adje1", "obsolete_gerber_zip"]) and iv.get("unavailable_verifier_state") == "BLOCKED")
bi = tv["bom_identity"]
check("v4.1 exact BOM identity and procurement reconciliation",
      all(x in bi.get("fields", []) for x in ["manufacturer", "full_mpn", "lcsc_c_code", "package_drawing", "approved_substitutions"]) and bi.get("family_name_only_insufficient") is True and bi.get("reconcile_procurement_bom_at_gate_b_and_release") is True and "ADJE1" in bi.get("forbidden_example", ""))
pl = tv["polarity_chain"]
check("v4.1 default all polarized + TVS/MOSFET/BJT + full chain",
      pl.get("default_all_parts_polarized") is True and all(x in pl.get("include_categories", []) for x in ["TVS", "MOSFET", "BJT", "electrolytic", "diode"]) and all(x in pl.get("chain", []) for x in ["datasheet_terminal_definition", "schematic_symbol_pin_name_number", "footprint_pad_number", "actual_pad_net", "physical_package_orientation", "exported_silkscreen_marking", "assembly_placement_rotation"]) and pl.get("reverse_only_silkscreen_must_fail") is True)
tc = tv["courtyard"]
check("v4.1 courtyard 2 mm non-critical recommendation + critical loop priority",
      near(tc.get("non_critical_hand_solder_body_gap_recommended_mm"), 2.0) and tc.get("non_critical_only") is True and "electrical distance" in tc.get("high_frequency_loop_priority", "").lower())
oe = tv["operating_envelope"]
check("v4.1 operating envelope margins and ripple/thermal",
      all(x in oe.get("matrix_required", []) for x in ["vin_min_nominal_max_terminal", "vin_after_series_drop", "vout_tolerance", "load_min_nominal_max", "startup_no_load", "thermal"]) and oe.get("mlcc_effective_capacitance_after_dc_bias") is True and near(oe.get("tantalum_voltage_margin_min"), 2.0) and "delta_I/2" in oe.get("inductor_peak_formula", "") and oe.get("ic_and_diode_power_thermal_required") is True and oe.get("capacitor_ripple_current_required") is True)
pw = tv["power_layout_review"]
check("v4.1 switching power loop review not pass by 3 mm/pour alone", pw.get("cannot_pass_by_3mm_rule_or_pour_presence_alone") is True and "numeric" in pw.get("loop_area_limit", "") and len(pw.get("evidence_required", [])) >= 6)
ic = tv["interface_contract"]
check("v4.1 mating/backfeed/reverse-insertion interface contract", ic.get("mating_drawing_required") is True and "powered_unpowered_backfeed" in ic.get("checks", []) and "connector_interchangeability_reverse_insertion" in ic.get("checks", []))
pv = tv["package_verification"]
check("v4.1 T11 package hashes/overwrite/DFM exact package/rerun from T8",
      pv.get("ticket") == "T11" and "export_candidate_gerber_drill_to_clean_revision_dir" in pv.get("sequence", []) and pv.get("artifact_hashes_required") is True and "false" in pv.get("overwrite_refusal_check", "") and pv.get("truncated_or_unrecognized_report") == "BLOCKED" and pv.get("any_layout_change_invalidates_t8_t9_t10_rerun_from_t8") is True)
fa = tv["first_article"]
check("v4.1 T12 current-limited first power-up + polarity restart",
      fa.get("ticket") == "T12" and fa.get("required_before_claim_working_or_production") is True and all(x in fa.get("steps", []) for x in ["unpowered_resistance_and_diode_check", "current_limited_supply_low_voltage_start", "no_load_vout", "load_steps_with_current_temperature", "thermal_u1_d1_d2_l1"]) and fa.get("any_polarity_fix_restart_step_1") is True and fa.get("tp1_downstream_d1_warning") is True and fa.get("en_active_low_for_xl1509") is True)
ip = tv["inspection_profiles"]
check("v4.1 inspection profiles and overkill downgrades",
      all(x in ip.get("classes", []) for x in ["passive_carrier", "digital_module", "switching_power", "rf_high_speed"]) and all(x in ip.get("switching_power_mandatory", []) for x in ["polarity_chain", "ratings_envelope", "power_layout_review", "first_article"]) and ip.get("angle_90_non_high_speed") == "advisory" and "return-path" in ip.get("stitching_grid", "") and len(ip.get("trace_width_requires_inputs", [])) >= 5)
check("v4.1 ticket model T1-T11 + T12 post-fab + order + rerun from T8",
      tv.get("ticket_model", {}).get("layout") == ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T10", "T11"] and tv.get("ticket_model", {}).get("post_fab") == ["T12"] and tv.get("ticket_model", {}).get("order") == ["S1-S6", "T1-T7", "T10a", "T8", "T9", "T10b", "T11", "T12"] and tv.get("ticket_model", {}).get("any_layout_change_reruns_from") == "T8")

# --- Docs & templates integration ---
# --- Docs & templates integration ---
g = pathlib.Path("docs/pcb-design-guardrails.md").read_text(encoding="utf-8")
check("guardrails cover schematic gates S1-S6 + T1-T8", "S1–S6" in g and "T1–T8" in g)
check("guardrails mention stitching nearest-neighbor/keepout", "nearest-neighbor" in g and "stitching" in g.lower() and "keepout" in g.lower())
check("guardrails mention title-block + label overlap", "title-block" in g.lower() and "label overlap" in g.lower())
check("guardrails mention starting_value + UNVERIFIED", "starting_value" in g and "UNVERIFIED" in g)
check("guardrails mention hardware design guidelines antenna rule", "hardware design guidelines" in g)
check("guardrails mention fail-stop + recurrence", "fail-stop" in g and "Recurrence" in g)
check("guardrails mention 5.1k CC + buttons gap", "5.1 kΩ" in g and "≥6 mm" in g)
check("guardrails v4 polarity/ratings/courtyard/DFM/3D sections",
      "0.3 v4" in g and "有極性元件 gate" in g and "額定對宣稱表" in g and "Courtyard" in g and "DFM gate（新票 T9" in g and "3D model check（新票 T10" in g)
check("guardrails v4.1 verifier/BOM/chain/envelope/package/first-article",
      "0.4 v4.1" in g and "獨立 assertion" in g and "精確 BOM identity" in g and "極性完整鏈" in g and "Worst-case operating envelope" in g and "Power-layout review" in g and "T11" in g and "T12 首次上電" in g)
check("guardrails evidence checklist extended", all(x in g for x in ["S1–S6 證據", "GND stitching", "T6 按鍵", "Threshold calibration log"]))

w = pathlib.Path("docs/easyeda-workflow.md").read_text(encoding="utf-8")
check("workflow doc says v3 hard gates", "v3 hard gates" in w)
check("workflow doc ticket model S1-S6/T1-T8", "S1–S6" in w and "T1–T8" in w)
check("workflow doc USB skew is project target", "0.25 mm is a project target" in w.replace("**", ""))
check("workflow doc USB 0 preferred/2/4 + corridor", "0 preferred" in w and "1.5× trace width" in w)
check("workflow doc antenna hardware guidelines", "hardware design guidelines" in w)
check("workflow doc starting_value + UNVERIFIED", "starting_value" in w and "[UNVERIFIED]" in w)
check("workflow doc v4 hard gates and polarity/ratings/courtyard/DFM/3D",
      "v4 hard gates" in w and "T1–T10" in w and "polarized component list" in w and "courtyard overlap pairs" in w and "T9 DFM" in w and "3D (T10)" in w)
check("workflow doc v4.1 verifier/BOM chain/envelope/package/first-article",
      "v4.1 independent verification" in w and "assertions.json" in w and "Complete polarity chain" in w and "Operating envelope" in w and "Power-layout review" in w and "T11" in w and "T12 first-article" in w)
check("workflow doc buttons + debug rules", "body edge-to-edge gap" in w and "10 mm radius" in w and "UART0 TX/RX" in w)

run = pathlib.Path("easyeda-official-skill-workflow/RUNBOOK.md").read_text(encoding="utf-8")
check("runbook mentions startAutoLayout and vision check", "startAutoLayout" in run and "vision check" in run.lower())
check("runbook v4 ticket order/fail-stop", "S1–S6" in run and "T1–T10" in run and "Fail-stop" in run and "T1–T8（layout）" not in run)
check("runbook v3 templates + research notes", "templates/RULES.md" in run and "templates/tickets.md" in run and "2026-12-27-pcb-workflow-v3/research" in run)
check("runbook v3 gates mention hardware guidelines/stitching", "hardware design guidelines" in run and "nearest-neighbor" in run)
check("runbook v4 T9 DFM/T10 3D + T1-T10",
      "7.3 v4" in run and "T1–T10" in run and "T9 DFM" in run and "T10 3D" in run and "polarity" in run.lower())
check("runbook v4.1 verifier/T11/T12/first-article",
      "7.4 v4.1" in run and "assertions.json" in run and "T11" in run and "T12" in run and "first-article" in run.lower())
check("runbook mentions UNVERIFIED + starting_value", "UNVERIFIED" in run and "starting_value" in run)

cmd = pathlib.Path(".opencode/commands/easyeda.md").read_text(encoding="utf-8")
check("command pipeline names S1-S6/T1-T10 v4 (no stale T1-T8 pipeline line)", "mandatory-adaptive" in cmd and "S1–S6" in cmd and "T1–T10" in cmd and "PCB T1–T8 ->" not in cmd)
check("command mentions UNVERIFIED + starting_value", "UNVERIFIED" in cmd and "starting_value" in cmd)
check("command v4 polarity/ratings/courtyard/T9/T10",
      "v4 hard gates" in cmd and "polarity" in cmd.lower() and "courtyard" in cmd.lower() and "T9 DFM" in cmd and "T10" in cmd)
check("command v4.1 verifier/exact BOM/package/first-article",
      "v4.1 refinements" in cmd and "assertions.json" in cmd and "Exact BOM identity" in cmd and "T11" in cmd and "T12 first-article" in cmd)
check("command mentions title-block / measured check", "title-block" in cmd and "measured" in cmd)

rules_tpl = pathlib.Path("easyeda-official-skill-workflow/templates/RULES.md")
tickets_tpl = pathlib.Path("easyeda-official-skill-workflow/templates/tickets.md")
check("Gate A rule template exists and covers class/status/waiver", rules_tpl.is_file() and all(x in rules_tpl.read_text(encoding="utf-8") for x in ["Class (H/P/M)", "starting_value", "Antenna keepout", "Waiver policy"]))
rules_txt = rules_tpl.read_text(encoding="utf-8")
tickets_txt = tickets_tpl.read_text(encoding="utf-8")
check("v4.1 T10a/T10b/T11/T12 ticket dependencies", "| T3, T6, T7 |" in tickets_txt and "| T9 |" in tickets_txt and "| T9, T10b |" in tickets_txt and "| T11 (prototype) |" in tickets_txt)
check("v4.1 docs supersede stale PENDING/REWORK wording", "v4.1 supersedes v3 state vocabulary" in run and "PENDING" not in tickets_txt and "PASS | FAIL | BLOCKED | N/A" in tickets_txt)
check("v4 Gate A template ratings/polarity/DFM/3D inputs",
      all(x in rules_txt for x in ["Ratings vs claims table", "Polarized component table", "DFM and 3D inputs", "T10"]))
check("v4.1 Gate A template exact BOM/envelope/power-layout/contract/profile",
      all(x in rules_txt for x in ["Exact BOM identity", "Operating envelope", "Power-layout review", "Interface/mating contract", "Inspection profile", "T12"]))
check("v4 tickets template T9 DFM/T10 3D + polarity/courtyard",
      all(x in tickets_txt for x in ["T9", "T10a", "T10b", "polarity", "courtyard", "DFM"]))
check("v4.1 tickets template T11/T12/assertions/polarity chain/rerun",
      all(x in tickets_txt for x in ["T11", "T12", "assertions.json", "polarity chain", "any layout/copper change", "BLOCKED"]))
check("S/T ticket template exists and covers S1-S6/T1-T8/evidence/fail", tickets_tpl.is_file() and all(x in tickets_tpl.read_text(encoding="utf-8") for x in ["S1", "S6", "T1", "T8", "evidence/", "fail"]))

dfm = pathlib.Path("docs/pcb-dfm-jlcpcb.md").read_text(encoding="utf-8")
check("dfm doc v4 T9 DFM gate checklist", "5.1 v4 T9 DFM gate" in dfm and "severe = 0" in dfm and "T9-dfm.json" in dfm)
check("dfm doc v4.1 package verification T11", "5.2 v4.1 package verification" in dfm and "saveFileToFileSystem" in dfm and "BLOCKED" in dfm)
check("dfm doc has BOM/CPL contract and 200 refs", "BOM / CPL" in dfm and "200" in dfm)

# --- v5 authoritative rules, executable controls, fixtures and downgraded contradictions ---
wv5 = d["workflow_v5"]
check("v5 precedence workflow_v5 > v4.1 > v4 > v3", wv5.get("precedence") == ["workflow_v5", "workflow_v4_1", "workflow_v4", "workflow_v3"])
ar5 = wv5["authoritative_rules"]
check("v5 courtyard/body gap contradiction resolved",
      ar5.get("courtyard_overlap_pairs_max") == 0 and near(ar5.get("non_critical_hand_solder_body_gap_recommended_mm"), 2.0)
      and "non-critical parts only" in ar5.get("hand_solder_gap_scope", ""))
check("v5 USB skew/impedance/endpoint priority fixed",
      ar5.get("usb_skew_0_25_is_project_target_not_usb_spec") is True
      and ar5.get("usb_priority_order", [])[:3] == ["correct_peripheral", "correct_endpoint_mapping", "correct_orientation"]
      and "90 ohm" in ar5.get("usb_hs_requires", "") and near(ar5.get("usb_fs_skew_waiver_max_mm"), 5.0))
check("v5 universal geometry contradictions downgraded",
      ar5.get("non_high_speed_90_corner") == "advisory_not_release_blocker"
      and "no universal" in ar5.get("via_budget", "").lower()
      and "return-path coverage" in ar5.get("stitching", "")
      and "example only" in ar5.get("schematic_zone_policy", "")
      and "unexplained single-pin" in ar5.get("single_pin_nets", ""))
check("v5 pour/decoupling/pin mapping/authority rules",
      "allowed" in ar5.get("full_board_3v3_pour", "")
      and "verified" in ar5.get("pour_can_substitute_trunk_if", "")
      and "actual copper path" in ar5.get("decoupling_rule", "")
      and "datasheet->symbol->footprint" in ar5.get("pin_mapping", "")
      and ar5.get("unknown_state_blocks_release") is True
      and "human approves" in ar5.get("release_authority", ""))
check("v5 superseded rules map explicit", len(wv5.get("superseded_rules", [])) >= 10
      and all(r.get("status") in ("downgraded", "superseded", "refined") for r in wv5.get("superseded_rules", [])))
prof5 = wv5["profiles"]
check("v5 additive profiles with unknown/empty FAIL",
      prof5.get("additive") is True and prof5.get("unknown_profile") == "FAIL"
      and prof5.get("gate_a_requires_declared_profiles") is True
      and all(p in prof5.get("base", []) for p in ["passive_carrier", "digital_module", "esp32_carrier", "ldo_power", "buck_power", "rf_high_speed", "enclosure_dependent"])
      and all(prof5.get("mandatory_check_ids", {}).get(p) for p in prof5.get("base", [])))
ev5 = wv5["evidence_schema"]
check("v5 evidence schema state/revision/digest/coverage binding",
      "UNKNOWN" in ev5.get("states", []) and "UNKNOWN" in ev5.get("release_blocking_states", [])
      and all(x in ev5.get("required_fields", []) for x in ["artifact_digest", "rule_digest", "coverage", "raw_evidence", "status"])
      and ev5.get("unknown_cannot_be_passed") is True)
ig5 = wv5["invalidation_graph"]
check("v5 invalidation graph covers typed changes",
      all(k in ig5 for k in ["component_mpn", "schematic_connectivity", "component_position", "routing", "pour", "stackup", "export_settings", "rule_change", "verifier_code_change"]))
g05 = wv5["gate0"]
check("v5 Gate 0 fixtures + coverage fail closed + live blocked",
      len(g05.get("fixtures", [])) >= 7 and len(g05.get("geometry_coverage", [])) >= 8
      and "NEVER_PASS" in g05.get("empty_or_partial_coverage_result", "")
      and g05.get("live_qualification_status") == "BLOCKED_UNTIL_REAL_EASYEDA_RUN")
check("v5 docs guardrails/runbook/command/template include v5 section",
      "v5 authoritative rules" in w and "## 20. v5" in g and "7.5 v5" in run and "v5 authoritative layer" in cmd
      and "v5 profile / contract / evidence / Gate 0" in rules_txt)
ask5 = wv5.get("asking_state", {})
check("v5 asking state AWAITING_USER gates T1 with explicit user choice",
      ask5.get("state") == "AWAITING_USER" and ask5.get("alias") == "ASKING"
      and ask5.get("decision_point") == "pcb_draft_layout_mode"
      and set(ask5.get("options", {}).keys()) == {"manual_draft_user", "ai_automatic"}
      and ask5.get("default") is None and ask5.get("no_silent_default") is True
      and "AWAITING_USER" in wv5.get("workflow_states", [])
      and "do not start T1" in ask5.get("wait_condition", "")
      and ask5.get("invalid_or_missing") == "AWAITING_USER")
check("v5 asking state documented in guide/runbook/tickets/command/RULES",
      "AWAITING_USER" in w and "manual_draft_user" in w and "ai_automatic" in w
      and "Asking state before T1" in run and "v5 asking state before T1" in tickets_txt
      and "Asking state before T1" in cmd and "manual_draft_user" in rules_txt)
for p in ["scripts/pcb_v5/user_decision.py", "evals/pcb_v5/test_user_decision.py"]:
    check("v5 asking-state control exists: " + p, pathlib.Path(p).is_file())
for p in ["scripts/pcb_v5/check_evidence.py", "scripts/pcb_v5/invalidate.py", "scripts/pcb_v5/gate0_offline.py",
          "scripts/pcb_v5/freeze_contract.py", "scripts/pcb_v5/verify_electrical.py", "scripts/pcb_v5/power_calc.py",
          "scripts/pcb_v5/verify_layout.py", "scripts/pcb_v5/check_package.py", "scripts/pcb_v5/check_first_article.py",
          "scripts/pcb_v5/verify_release.py", "evals/pcb_v5/test_defect_suite.py"]:
    check("v5 executable control exists: " + p, pathlib.Path(p).is_file())

shot = pathlib.Path("easyeda-official-skill-workflow/research/auto-place-test/04-pcb-autoplaced.png")
check("auto-place vision screenshot exists", shot.is_file() and shot.stat().st_size > 50000)
vision = pathlib.Path("easyeda-official-skill-workflow/research/auto-place-test/README.md")
check("auto-place vision report exists", vision.is_file() and "Vision check" in vision.read_text(encoding="utf-8"))

print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)
PY
