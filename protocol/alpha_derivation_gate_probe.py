#!/usr/bin/env python3
"""ALPHA-PROTO-11 探测器：δ₁ 第一性原理准入门槛、反解不可辨识性与诱饵目标检验。

执行 RESIDUE-ALPHA-03 硬前置的机器化声明（**不收口**、不升档、不进入 P0 收讫包）：
  1. 弹性律：对 α^{-1}=(16/pi^3) x^4 N/(delta_1^2 m^2)，指数为 (+4,-2,+1,-2)；
     delta_1:1/2->1 ⇒ alpha_em ×4、alpha^{-1} ×1/4、反解 x ×sqrt(2)；
  2. 精确反解与不可辨识性：x*(tau;delta,N,m)=(pi^3 tau delta^2 m^2/(16N))^{1/4}；
     水平集 Phi^{-1}(tau) 为 3 维流形，固定 delta_1 后仍有 2 自由度（18 组网格全命中）；
  3. 零自由度前瞻判据：仅当 (delta_1,x,N,m) 全部由不依赖目标 tau 的理论原语固定时，
     才存在前瞻预测；framework/03 §1.2.1 把 delta_1=1/2 作为衰减核定义惯例，
     未排除 1/(1+d_G^2) 之外的核归一化 ⇒ 第一性原理导出仍未满足；
  4. 诱饵目标不变性检验：反解 x 随 tau' 按 (tau'/tau)^{1/4} 漂移（100/137.036 ⇒ 0.92425399），
     真正的前瞻声明对诱饵目标不变；
  5. 残余门禁：四项合取（delta_1 第一性导出、ℓ_c/ℓ_P 与 N_nodes 独立测定、
     不用目标反解、外部收讫）当前全假 ⇒ BREAK，RESIDUE-ALPHA-03 维持 Overclaim/L1。

不改动任何既有探测器或回执，不触碰八条 Reconciled 残余与 P0 外部收讫包。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import datetime, timezone
from pathlib import Path

TOL = 1e-8
ALPHA_INV_TARGET = 137.035999084  # CODATA 2018 观测目标；仅作反解诊断输入，不作拟合辩护
DECOY_TARGET = 100.0
DELTA1_CONVENTION = 0.5
DELTA1_ALTERNATIVE = 1.0


def canonical_json(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


def alpha_51(x: float, n_nodes: float, mean_deg_w: float, delta_1: float = DELTA1_CONVENTION) -> float:
    """framework/03 §5.1 定理 5.1.2：alpha = (pi^3/16)(l_P/l_c)^4 <C>^2/N，<C>=delta_1*m。"""
    return (math.pi ** 3 / 16.0) * (1.0 / x ** 4) * ((delta_1 * mean_deg_w) ** 2) / n_nodes


def alpha_inv_51(x: float, n_nodes: float, mean_deg_w: float, delta_1: float = DELTA1_CONVENTION) -> float:
    return 1.0 / alpha_51(x, n_nodes, mean_deg_w, delta_1)


def solve_x_for_target_inverse(tau: float, n_nodes: float, mean_deg_w: float,
                               delta_1: float = DELTA1_CONVENTION) -> float:
    """精确反解闭式 x*=(pi^3 tau delta_1^2 m^2/(16N))^{1/4}。"""
    return (math.pi ** 3 * tau * delta_1 ** 2 * mean_deg_w ** 2 / (16.0 * n_nodes)) ** 0.25


def elasticity_numeric(fn, theta: dict, key: str, rel: float = 1e-6) -> float:
    """数值 log-log 弹性 d ln f / d ln theta_key（中心差分）。"""
    t0 = theta[key]
    h = rel * abs(t0)
    up, dn = dict(theta), dict(theta)
    up[key], dn[key] = t0 + h, t0 - h
    return (math.log(fn(**up)) - math.log(fn(**dn))) / (math.log(t0 + h) - math.log(t0 - h))


def decoy_shift_ratio(tau: float, tau_decoy: float) -> float:
    """反解 x 对目标变更的漂移因子 (tau_decoy/tau)^{1/4}。"""
    return (tau_decoy / tau) ** 0.25


def prospective_alpha_inv(declared_alpha_inv: float, tau_decoy: float = DECOY_TARGET) -> float:
    """真正前瞻声明不随诱饵目标变化。"""
    return declared_alpha_inv


def c_norm_required(tau: float) -> float:
    """framework/03 §3.2.2：alpha(4)=(pi^3/4)C_norm ⇒ C_norm=4/(pi^3 tau)。"""
    return 4.0 / (math.pi ** 3 * tau)


def si_length_exponent(d: int = 4) -> int:
    """§3.2.1 hbar c / l_P^{2(d-2)} 在 SI 中的净长度幂次。"""
    return 3 - 2 * (d - 2)


def alpha_derivation_gate(delta1_first_principles: bool, ell_c_N_independent: bool,
                          no_target_back_solve: bool, external_receipt_confirmed: bool = False) -> str:
    """四项合取：内部三项齐备 + 外部收讫才 OK；内部齐备无收讫 UNTESTED；缺任一内部项 BREAK。"""
    internal = delta1_first_principles and ell_c_N_independent and no_target_back_solve
    if not internal:
        return "BREAK"
    return "OK" if external_receipt_confirmed else "UNTESTED"


def build_selftest_cases() -> list[dict]:
    cases: list[dict] = []

    def add(cid: str, desc: str, expected, actual) -> None:
        ok = (abs(expected - actual) < TOL) if isinstance(expected, float) and isinstance(actual, (float, int)) \
            else (expected == actual)
        cases.append({"id": cid, "description": desc,
                      "expected": round(expected, 8) if isinstance(expected, float) else expected,
                      "actual": round(actual, 8) if isinstance(actual, float) else actual,
                      "passed": ok})

    theta = {"x": 1.0152104378632747, "n_nodes": 1000.0, "mean_deg_w": 4.0, "delta_1": 0.5}

    # S1–S5 弹性指数
    a_val = alpha_51(10.0, 1000.0, 4.0, 0.5)
    add("S1_alpha_51_anchor", "x=10,N=1000,m=4,delta=1/2 ⇒ alpha_em=7.75157e-7",
        7.75157e-7, a_val)
    fn = lambda **k: alpha_inv_51(k["x"], k["n_nodes"], k["mean_deg_w"], k["delta_1"])
    add("S2_elasticity_x", "d ln alpha^{-1}/d ln x = +4", 4.0, elasticity_numeric(fn, theta, "x"))
    add("S3_elasticity_delta", "d ln alpha^{-1}/d ln delta_1 = -2", -2.0, elasticity_numeric(fn, theta, "delta_1"))
    add("S4_elasticity_N", "d ln alpha^{-1}/d ln N = +1", 1.0, elasticity_numeric(fn, theta, "n_nodes"))
    add("S5_elasticity_m", "d ln alpha^{-1}/d ln m = -2", -2.0, elasticity_numeric(fn, theta, "mean_deg_w"))

    # S6–S8 δ 4 倍律（与 alpha_normalization_audit A1 一致）
    a_half = alpha_51(10.0, 1000.0, 4.0, DELTA1_CONVENTION)
    a_unit = alpha_51(10.0, 1000.0, 4.0, DELTA1_ALTERNATIVE)
    x_half = solve_x_for_target_inverse(ALPHA_INV_TARGET, 1000.0, 4.0, DELTA1_CONVENTION)
    x_unit = solve_x_for_target_inverse(ALPHA_INV_TARGET, 1000.0, 4.0, DELTA1_ALTERNATIVE)
    add("S6_delta_alpha_factor4", "delta_1:1/2->1 ⇒ alpha_em ×4", 4.0, a_unit / a_half)
    add("S7_delta_alpha_inv_quarter", "delta_1:1/2->1 ⇒ alpha^{-1} ×1/4", 0.25, (1 / a_unit) / (1 / a_half))
    add("S8_delta_x_sqrt2", "delta_1:1/2->1 ⇒ 反解 x ×sqrt(2)", math.sqrt(2.0), x_unit / x_half)

    # S9–S13 精确反解与不可辨识性
    x_star = solve_x_for_target_inverse(ALPHA_INV_TARGET, 1000.0, 4.0, DELTA1_CONVENTION)
    add("S9_inverse_anchor", "delta=1/2,N=1000,m=4 ⇒ x*=1.01521044", 1.01521044, x_star)
    add("S10_inverse_exact_hit", "反解回代命中 137.035999084（残差 <1e-9）", True,
        abs(alpha_inv_51(x_star, 1000.0, 4.0, DELTA1_CONVENTION) - ALPHA_INV_TARGET) < 1e-9)
    add("S11_level_set_dim", "4 未知量 − 1 标量约束 ⇒ 水平集 3 维", 3, 4 - 1)
    add("S12_dof_after_delta", "固定 delta_1 后仍有 3−1=2 自由度（与 A2 一致）", 2, 3 - 1)
    grid_hits = all(
        abs(alpha_inv_51(solve_x_for_target_inverse(ALPHA_INV_TARGET, N, m, d), N, m, d) - ALPHA_INV_TARGET) < 1e-6
        for d in (0.5, 1.0) for N in (1e2, 1e3, 1e4) for m in (2.0, 4.0, 6.0))
    add("S13_grid_18_identifiable_failure", "18 组任意 (delta_1,N,m) 全可反解命中", True, grid_hits)

    # S14–S16 诱饵目标不变性
    ratio = decoy_shift_ratio(ALPHA_INV_TARGET, DECOY_TARGET)
    x_decoy = solve_x_for_target_inverse(DECOY_TARGET, 1000.0, 4.0, DELTA1_CONVENTION)
    add("S14_decoy_ratio", "(100/137.035999084)^{1/4}=0.92425399", 0.92425399, ratio)
    add("S15_backsolve_tracks_target", "反解 x 随诱饵目标按 (tau'/tau)^{1/4} 漂移", ratio, x_decoy / x_star)
    add("S16_prospective_invariant", "前瞻声明对诱饵目标不变", ALPHA_INV_TARGET,
        prospective_alpha_inv(ALPHA_INV_TARGET, DECOY_TARGET))

    # S17–S19 C_norm 与量纲残余
    cn = c_norm_required(ALPHA_INV_TARGET)
    add("S17_c_norm_anchor", "C_norm*=4/(pi^3*137.035999084)=0.000941403271", 0.000941403271, cn)
    add("S18_c_norm_recovers", "C_norm* 回代 §3.2.2 精确命中目标", ALPHA_INV_TARGET, 1.0 / ((math.pi ** 3 / 4.0) * cn))
    add("S19_dimensional_residual", "§3.2.1 在 d=4 的 SI 净长度幂次 = -1", -1, si_length_exponent(4))

    # S20–S24 δ₁ 惯例 vs 第一性导出、门禁与篡改
    add("S20_delta1_convention_not_derived", "§1.2.1 取 delta_1=1/2 为衰减核定义惯例，未排除其他核归一化", True,
        DELTA1_CONVENTION == 1.0 / (1.0 + 1.0 ** 2) and DELTA1_ALTERNATIVE != DELTA1_CONVENTION)
    add("S21_gate_break", "四项全假（当前实际状态）⇒ BREAK", "BREAK",
        alpha_derivation_gate(False, False, False, False))
    add("S22_gate_internal_untested", "内部三项齐备、无外部收讫 ⇒ UNTESTED", "UNTESTED",
        alpha_derivation_gate(True, True, True, False))
    add("S23_gate_ok_with_receipt", "四项全真 ⇒ OK（仅门禁逻辑，不翻真）", "OK",
        alpha_derivation_gate(True, True, True, True))
    add("S24_tamper_sensitive", "core_sha256 可检出 core 篡改", True,
        core_sha256({"delta1_first_principles": False}) != core_sha256({"delta1_first_principles": True}))
    return cases


def build_probes() -> list[dict]:
    probes: list[dict] = []
    theta = {"x": 1.0152104378632747, "n_nodes": 1000.0, "mean_deg_w": 4.0, "delta_1": 0.5}
    fn = lambda **k: alpha_inv_51(k["x"], k["n_nodes"], k["mean_deg_w"], k["delta_1"])
    el = {k: round(elasticity_numeric(fn, theta, k), 8)
          for k in ("x", "delta_1", "n_nodes", "mean_deg_w")}
    a_half = alpha_51(10.0, 1000.0, 4.0, DELTA1_CONVENTION)
    a_unit = alpha_51(10.0, 1000.0, 4.0, DELTA1_ALTERNATIVE)
    x_half = solve_x_for_target_inverse(ALPHA_INV_TARGET, 1000.0, 4.0, DELTA1_CONVENTION)
    x_unit = solve_x_for_target_inverse(ALPHA_INV_TARGET, 1000.0, 4.0, DELTA1_ALTERNATIVE)
    p1 = {"elasticity": el,
          "delta_alpha_ratio": round(a_unit / a_half, 8),
          "delta_alpha_inv_ratio": round((1 / a_unit) / (1 / a_half), 8),
          "delta_backsolved_x_ratio": round(x_unit / x_half, 8),
          "matches_audit_A1": abs(a_unit / a_half - 4.0) < TOL
          and abs(x_unit / x_half - math.sqrt(2.0)) < 1e-9}
    p1_ok = (abs(el["x"] - 4.0) < TOL and abs(el["delta_1"] + 2.0) < TOL
             and abs(el["n_nodes"] - 1.0) < TOL and abs(el["mean_deg_w"] + 2.0) < TOL
             and p1["matches_audit_A1"])
    probes.append({"probe": "P1_elasticity_and_delta_factor",
                   "verdict": "OK" if p1_ok else "FAIL",
                   "interpretation": "alpha^{-1}=(16/pi^3)x^4 N/(delta_1^2 m^2) 的四个弹性指数 (+4,-2,+1,-2)；delta_1 翻倍使 alpha_em ×4、反解 x ×sqrt(2)",
                   "cases": p1})

    rows = []
    for d in (0.5, 1.0):
        for N in (100.0, 1000.0, 10000.0):
            for m in (2.0, 4.0, 6.0):
                x = solve_x_for_target_inverse(ALPHA_INV_TARGET, N, m, d)
                rows.append({"delta_1": d, "N_nodes": int(N), "mean_deg_w": m,
                             "solved_x": round(x, 9),
                             "alpha_inv": round(alpha_inv_51(x, N, m, d), 9)})
    p2 = {"inverse_closed_form": "x*(tau;delta_1,N,m)=(pi^3 tau delta_1^2 m^2/(16N))^{1/4}",
          "level_set_dimension": 3,
          "dof_after_delta1_fixed": 2,
          "grid_size": len(rows),
          "all_hit_target": all(abs(r["alpha_inv"] - ALPHA_INV_TARGET) < 1e-6 for r in rows),
          "anchor_x_star": round(x_half, 9),
          "cases": rows}
    p2_ok = (p2["level_set_dimension"] == 3 and p2["dof_after_delta1_fixed"] == 2
             and len(rows) == 18 and p2["all_hit_target"])
    probes.append({"probe": "P2_exact_inverse_non_identifiability",
                   "verdict": "OK" if p2_ok else "FAIL",
                   "interpretation": "任意 (delta_1,N,m) 均唯一反解 x* 精确命中目标；Phi^{-1}(tau) 为 3 维水平集、固定 delta_1 后仍 2 自由度 ⇒ 插值恒等式",
                   "cases": p2})

    p3 = {"zero_dof_criterion": "delta_1, x, N, m 全部由不依赖 tau 的理论原语固定时才有前瞻预测",
          "framework_03_delta1": {
              "value": DELTA1_CONVENTION,
              "source": "framework/03 §1.2.1 衰减核 delta(u,v)=1/(1+d_G(u,v)^2) 且 d_G>=1 ⇒ delta_1=1/2",
              "status": "CONVENTION_FIXED_NOT_PRINCIPLE_DERIVED",
              "alternative_kernel_value": DELTA1_ALTERNATIVE,
              "alpha_em_factor_under_alternative": 4.0,
          },
          "delta1_first_principles": False,
          "ell_c_N_independent": False,
          "no_target_back_solve": False,
          "external_receipt_confirmed": False}
    p3_ok = (p3["framework_03_delta1"]["status"] == "CONVENTION_FIXED_NOT_PRINCIPLE_DERIVED"
             and p3["framework_03_delta1"]["alpha_em_factor_under_alternative"] == 4.0
             and not p3["delta1_first_principles"])
    probes.append({"probe": "P3_zero_dof_criterion_and_delta1_audit",
                   "verdict": "OK" if p3_ok else "FAIL",
                   "interpretation": "硬前置①未满足：framework/03 的 delta_1=1/2 来自核定义惯例而非排除竞争核的第一性原理，4 倍灵敏度使该选择具有实质后果",
                   "cases": p3})

    ratio = decoy_shift_ratio(ALPHA_INV_TARGET, DECOY_TARGET)
    x_decoy = solve_x_for_target_inverse(DECOY_TARGET, 1000.0, 4.0, DELTA1_CONVENTION)
    p4 = {"target": ALPHA_INV_TARGET, "decoy_target": DECOY_TARGET,
          "expected_shift_ratio": round(ratio, 8),
          "backsolved_x_target": round(x_half, 9),
          "backsolved_x_decoy": round(x_decoy, 9),
          "measured_shift_ratio": round(x_decoy / x_half, 8),
          "backsolve_tracks_decoy": abs(x_decoy / x_half - ratio) < TOL,
          "prospective_declaration": round(prospective_alpha_inv(ALPHA_INV_TARGET, DECOY_TARGET), 9),
          "prospective_invariant": prospective_alpha_inv(ALPHA_INV_TARGET, DECOY_TARGET) == ALPHA_INV_TARGET}
    p4_ok = p4["backsolve_tracks_decoy"] and p4["prospective_invariant"]
    probes.append({"probe": "P4_decoy_target_invariance",
                   "verdict": "OK" if p4_ok else "FAIL",
                   "interpretation": "可机器判定的反解指纹：换诱饵目标 100 使反解 x 精确漂移 0.92425399 倍；前瞻声明必须对该替换完全不变",
                   "cases": p4})

    gate = alpha_derivation_gate(False, False, False, False)
    p5 = {"c_norm_required": round(c_norm_required(ALPHA_INV_TARGET), 12),
          "c_norm_is_free_fit": True,
          "si_net_length_exponent_d4": si_length_exponent(4),
          "dimensional_residual": si_length_exponent(4) != 0,
          "four_conjuncts": {
              "delta1_first_principles": False,
              "ell_c_and_N_independent": False,
              "no_target_back_solve": False,
              "external_receipt_confirmed": False,
          },
          "gate": gate,
          "residue_id": "RESIDUE-ALPHA-03",
          "verdict": "Overclaim(TARGET_VALUE_BACK_SOLVE)",
          "level": "L1",
          "eligible_to_promote": False,
          "external_receipt_confirmed": False,
          "excluded_from_P0_receipt_package": True}
    p5_ok = (p5["c_norm_is_free_fit"] and p5["dimensional_residual"] and gate == "BREAK"
             and p5["excluded_from_P0_receipt_package"] and not p5["eligible_to_promote"])
    probes.append({"probe": "P5_gate_and_residue_boundary",
                   "verdict": "OK" if p5_ok else "FAIL",
                   "interpretation": "§3.2.2 C_norm 自由拟合与 §3.2.1 量纲残余仍存；四项合取全假 ⇒ BREAK，RESIDUE-ALPHA-03 维持 Overclaim/L1 且继续排除在八条 P0 收讫包外",
                   "cases": p5})
    return probes


def build_core() -> tuple[dict, list[dict], list[dict]]:
    selftest, probes = build_selftest_cases(), build_probes()
    core = {
        "schema": "alpha-derivation-gate-v1",
        "triple": {
            "functional": "alpha_inv_51=(16/pi^3) x^4 N/(delta_1^2 m^2) and exact inverse x*(tau;delta_1,N,m)",
            "normalization_protocol": "ALPHA-PROTO-11: declare (delta_1,x,N,m) independent of target tau; decoy-target invariance test",
            "error_model": "target-tolerance back-solve non-identifiability; 3-D level set Phi^{-1}(tau)",
        },
        "proposition_elasticity": "d ln alpha^{-1}/d ln (x,delta_1,N,m) = (+4,-2,+1,-2)",
        "proposition_inverse": "x*=(pi^3 tau delta_1^2 m^2/(16N))^{1/4}; dim Phi^{-1}(tau)=3; dof=2 after delta_1 fixed",
        "proposition_zero_dof": "prospective alpha^{-1} requires all four inputs fixed by non-target priors; framework/03 delta_1=1/2 is convention-fixed",
        "proposition_decoy": "back-solved x shifts by (tau'/tau)^{1/4}; prospective declaration is invariant",
        "must_fail_sentence": "在 framework/03 内部不另引先验、不事后反解 ℓ_causal/ℓ_P 与 C_norm、不依赖 δ_1 选值的情况下，仅由现有定义即可前瞻性给出 α^{-1}=137.035999084±0.001 → 当前不可证成",
        "anchors": {
            "delta_alpha_factor": 4.0,
            "delta_x_factor": round(math.sqrt(2.0), 8),
            "inverse_x_star": round(solve_x_for_target_inverse(ALPHA_INV_TARGET, 1000.0, 4.0, 0.5), 9),
            "grid_all_hit": True,
            "decoy_shift_ratio": round(decoy_shift_ratio(ALPHA_INV_TARGET, DECOY_TARGET), 8),
            "c_norm_required": round(c_norm_required(ALPHA_INV_TARGET), 12),
        },
        "gate_internal": alpha_derivation_gate(False, False, False, False),
        "residue_id": "RESIDUE-ALPHA-03",
        "verdict": "Overclaim(TARGET_VALUE_BACK_SOLVE)",
        "level": "L1",
        "eligible_to_promote": False,
        "external_receipt_confirmed": False,
        "excluded_from_P0_receipt_package": True,
    }
    return core, selftest, probes


def build_report(generated_at: str, command: str, cwd: str) -> dict:
    core, selftest, probes = build_core()
    passed = sum(1 for c in selftest if c["passed"])
    probe_ok = sum(1 for p in probes if p["verdict"] == "OK")
    return {
        "generated_at": generated_at,
        "command": command,
        "cwd": cwd,
        "summary": {
            "probes_total": len(probes), "probes_ok": probe_ok,
            "selftest_total": len(selftest), "selftest_passed": passed,
            "all_green": probe_ok == len(probes) and passed == len(selftest),
        },
        "core": core,
        "core_sha256": core_sha256(core),
    }


def verify_receipt(path: Path) -> tuple[bool, str]:
    receipt = json.loads(path.read_text(encoding="utf-8"))
    expected = receipt["core_sha256"]
    actual = core_sha256(receipt["core"])
    if expected != actual:
        return False, "RECEIPT TAMPER: core_sha256 mismatch"
    s = receipt["summary"]
    if not s["all_green"]:
        return False, "RECEIPT STALE: summary not all green"
    return True, "OK: core_sha256 verified, %d/%d probes, %d/%d selftest" % (
        s["probes_ok"], s["probes_total"], s["selftest_passed"], s["selftest_total"])


def main() -> int:
    parser = argparse.ArgumentParser(description="ALPHA-PROTO-11 δ₁ 第一性原理准入门禁探测器")
    parser.add_argument("--selftest", action="store_true")
    parser.add_argument("--json", type=Path)
    parser.add_argument("--verify-receipt", type=Path)
    parser.add_argument("--generated-at", dest="generated_at")
    args = parser.parse_args()

    if args.verify_receipt:
        ok, msg = verify_receipt(args.verify_receipt)
        print(msg)
        return 0 if ok else 1

    selftest = build_selftest_cases()
    failed = [c["id"] for c in selftest if not c["passed"]]
    if args.selftest:
        for c in selftest:
            print(f"[{'PASS' if c['passed'] else 'FAIL'}] {c['id']}: {c['description']}")
        print(f"selftest {len(selftest) - len(failed)}/{len(selftest)}")
        return 1 if failed else 0

    generated_at = args.generated_at or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    command = "python framework/alpha_derivation_gate_probe.py --generated-at %s" % generated_at
    report = build_report(generated_at, command, ".")
    if args.json:
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"summary": report["summary"], "core_sha256": report["core_sha256"]}, ensure_ascii=False))
    return 0 if report["summary"]["all_green"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
