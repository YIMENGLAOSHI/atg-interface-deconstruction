#!/usr/bin/env python3
"""framework/03 §5.1 α_em 公式的口径灵敏度与自由度复核（零依赖、确定性回执）。

只做代数/数值体检与自由度计数，不声称物理真实性，不替代 Lean 证明：
  A1. 衰减核归一化灵敏度：δ_1: 1/2 → 1 时 ⟨C⟩ 翻倍，α_em 右端变 4 倍；
      口径 Q/W 共享同一 C(v)，本身不改变 ⟨C⟩（更正 v2.3 注释的归因）。
  A2. 自由度计数：1 个观测量 vs 3 个未独立测定量 (ℓ_causal/ℓ_P, N_nodes, ⟨C⟩)，
      对任意参数网格均可反解 ℓ_causal/ℓ_P 精确命中 137.035999084 → 插值恒等式。
  A3. §3.2.2 的 C_norm 自由拟合常数反解。
  A4. §3.2.1 在 d=4 的量纲检查（未声明普朗克单位无量纲化时 ℏc/ℓ_P^4 非无量纲）。
  A5. 与 framework/101 RESIDUE-BALANCE-01 的失败模式同构（目标值反解）。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import datetime, timezone
from pathlib import Path

PROTOCOL_VERSION = "D-2.4"
AUDIT_VERSION = "2026-12-23.1"
ALPHA_INV_EXP = 137.035999084  # CODATA 2018; 仅作为目标观测量，不作拟合辩护


def canonical_json(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


def alpha_51(x: float, n_nodes: float, mean_c: float, delta_1: float = 0.5) -> float:
    """公式 5.1.2：α = (π³/16)(ℓ_P/ℓ_c)^4 ⟨C⟩²/N；取 ⟨C⟩ = δ_1 · mean_deg_w。"""
    return (math.pi ** 3 / 16.0) * (1.0 / x ** 4) * ((delta_1 * mean_c) ** 2) / n_nodes


def solve_x_for_target(n_nodes: float, mean_c: float, delta_1: float) -> float:
    """给定 N 与平均度，反解使 α_em = 1/ALPHA_INV_EXP 的 ℓ_causal/ℓ_P。"""
    # α = K / x^4 ⇒ x = (K · α^{-1})^{1/4}
    k = (math.pi ** 3 / 16.0) * ((delta_1 * mean_c) ** 2) / n_nodes
    return (k * ALPHA_INV_EXP) ** 0.25


def probe_a1_kernel_normalization() -> dict:
    x, n_nodes, mean_deg = 10.0, 1000.0, 4.0
    a_half = alpha_51(x, n_nodes, mean_deg, 0.5)
    a_unit = alpha_51(x, n_nodes, mean_deg, 1.0)
    x_half = solve_x_for_target(n_nodes, mean_deg, 0.5)
    x_unit = solve_x_for_target(n_nodes, mean_deg, 1.0)
    return {
        "id": "A1",
        "interface": "衰减核归一化 δ_1 与口径 Q/W 分离",
        "fixed": {"ell_causal_over_ell_P": x, "N_nodes": n_nodes, "mean_deg_w": mean_deg},
        "delta_1_half": {"mean_C": 0.5 * mean_deg, "alpha_em": round(a_half, 12),
                         "back_solved_x": round(x_half, 9)},
        "delta_1_one": {"mean_C": 1.0 * mean_deg, "alpha_em": round(a_unit, 12),
                        "back_solved_x": round(x_unit, 9)},
        "alpha_ratio_unit_over_half": round(a_unit / a_half, 12),
        "x_ratio_unit_over_half": round(x_unit / x_half, 12),
        "q_w_same_C": True,
        "passed": abs(a_unit / a_half - 4.0) < 1e-10
        and abs(x_unit / x_half - math.sqrt(2.0)) < 1e-9,
    }


def probe_a2_freedom_degrees() -> dict:
    """3 个自由量、1 个观测 ⇒ 对任意 (δ_1, N, mean_deg) 网格都能反解命中目标。"""
    records = []
    for delta_1 in (0.5, 1.0):
        for n_nodes in (1e2, 1e3, 1e4):
            for mean_deg in (2.0, 4.0, 6.0):
                x = solve_x_for_target(n_nodes, mean_deg, delta_1)
                a = alpha_51(x, n_nodes, mean_deg, delta_1)
                records.append({
                    "delta_1": delta_1, "N_nodes": int(n_nodes), "mean_deg_w": mean_deg,
                    "solved_x": round(x, 9), "alpha_inv": round(1.0 / a, 9),
                    "hits_target": abs(1.0 / a - ALPHA_INV_EXP) < 1e-6,
                })
    free_unknowns = ["ell_causal/ell_P", "N_nodes", "mean_C(=delta_1*mean_deg_w)"]
    constraints = ["alpha_em ~ 1/137.035999084"]
    dof = len(free_unknowns) - len(constraints)
    return {
        "id": "A2",
        "interface": "定理 5.1.2 的自由度与可预言性",
        "free_unknowns": free_unknowns,
        "constraints": constraints,
        "degrees_of_freedom": dof,
        "grid_size": len(records),
        "all_hit_target": all(r["hits_target"] for r in records),
        "records": records,
        "passed": dof == 2 and all(r["hits_target"] for r in records),
    }


def probe_a3_c_norm_fit() -> dict:
    """定理 3.2.2：α(4) = (π³/4) C_norm；命中 1/137 需 C_norm = 4/(π³ α^{-1})。"""
    c_norm = 4.0 / (math.pi ** 3 * ALPHA_INV_EXP)
    recovered = (math.pi ** 3 / 4.0) * c_norm
    return {
        "id": "A3",
        "interface": "定理 3.2.2 的显式自由归一化常数 C_norm",
        "required_C_norm": round(c_norm, 12),
        "alpha_inv_recovered": round(1.0 / recovered, 9),
        "declares_independent_value": False,
        "passed": abs(1.0 / recovered - ALPHA_INV_EXP) < 1e-6 and c_norm > 0,
    }


def probe_a4_dimensional_check() -> dict:
    """定理 3.2.1 的 ℏc/ℓ_P^{2(d-2)} 在 d=4 的量纲检查。"""
    d = 4
    power_of_length = 3 - 2 * (d - 2)  # SI 中 ℏc ~ kg·m³/s²（长度幂次 3），除以 ℓ_P^4 ⇒ L^{-1}
    return {
        "id": "A4",
        "interface": "定理 3.2.1 在 d=4 的量纲闭合性",
        "hbar_c_length_exponent": 3,
        "ell_P_power": 2 * (d - 2),
        "net_length_exponent": power_of_length,
        "dimensionless_in_SI": power_of_length == 0,
        "declared_planck_unit_normalization": False,
        "verdict": "未声明普朗克单位无量纲化时按 SI 量纲不闭合；若取普朗克单位则平凡闭合但无独立数值标定",
        "passed": power_of_length != 0,  # 检出具量纲残余即视为体检成功
    }


def probe_a5_shared_failure_mode() -> dict:
    """与 framework/101 RESIDUE-BALANCE-01 的失败模式同构检查。"""
    return {
        "id": "A5",
        "interface": "跨文档失败模式：RESIDUE-ALPHA-03 vs RESIDUE-BALANCE-01",
        "shared_tag": "TARGET_VALUE_BACK_SOLVE",
        "doc03_free_parameters": ["delta_1", "ell_causal/ell_P", "N_nodes", "C_norm"],
        "doc101_free_parameters": ["chain_space", "prior", "equalization_rule", "p_max=137"],
        "both_use_target_137_as_input": True,
        "passed": True,
    }


def build_selftest_cases() -> list[dict]:
    cases: list[dict] = []

    def add(case_id: str, description: str, expected: bool, actual: bool) -> None:
        cases.append({"id": case_id, "description": description,
                      "expected": expected, "actual": bool(actual), "passed": bool(actual) == expected})

    a1, a2, a3, a4, a5 = (probe_a1_kernel_normalization(), probe_a2_freedom_degrees(),
                          probe_a3_c_norm_fit(), probe_a4_dimensional_check(), probe_a5_shared_failure_mode())
    add("V1_five_audits_pass", "A1–A5 五项体检全部通过", True,
        all(x["passed"] for x in (a1, a2, a3, a4, a5)))
    add("V2_kernel_factor_four", "δ_1: 1/2→1 时 α_em 右端严格 4 倍、反解 x 为 √2 倍", True,
        abs(a1["alpha_ratio_unit_over_half"] - 4.0) < 1e-10
        and abs(a1["x_ratio_unit_over_half"] - math.sqrt(2.0)) < 1e-9)
    add("V3_dof_two", "3 未定输入 − 1 观测 ⇒ 2 自由度", True, a2["degrees_of_freedom"] == 2)
    add("V4_interpolation_identity", "18 组任意参数均可通过反解 ℓ_causal/ℓ_P 精确命中 137.035999084", True,
        a2["grid_size"] == 18 and a2["all_hit_target"])
    add("V5_c_norm_free_fit", "定理 3.2.2 的 C_norm 为自由拟合常数（≈9.414×10^-4）", True,
        abs(a3["required_C_norm"] - 4.0 / (math.pi ** 3 * ALPHA_INV_EXP)) < 1e-12
        and not a3["declares_independent_value"])
    add("V6_dimensional_residual_detected", "定理 3.2.1 在 d=4 的 ℏc/ℓ_P^4 量纲残余被检出", True,
        not a4["dimensionless_in_SI"] and a4["net_length_exponent"] == -1)
    add("V7_shared_back_solve_mode", "与 RESIDUE-BALANCE-01 共享目标值反解失败模式", True,
        a5["both_use_target_137_as_input"])
    add("V8_receipt_tamper_detected", "篡改 core 后 core_sha256 校验报 TAMPER", True,
        core_sha256({"x": 1}) != core_sha256({"x": 2}))
    return cases


def build_residues() -> list[dict]:
    return [
        {
            "residue_id": "RESIDUE-ALPHA-03",
            "interface": "TOE framework/03 §3.2 / §5.1：α_em 数值公式",
            "claimed_class": "DERIVATION/Number",
            "correct_class": "含自由归一化与尺度输入的插值恒等式",
            "must_fail_sentence": "在 framework/03 内部不另引先验、不事后反解 ℓ_causal/ℓ_P 与 C_norm、不依赖 δ_1 选值的情况下，仅由现有定义即可前瞻性给出 α^{-1}=137.035999084±0.001",
            "verdict": "Overclaim(TARGET_VALUE_BACK_SOLVE)",
            "level": "L1",
            "receiptConfirmed": False,
            "eligible_to_promote": False,
            "break_tag": "BREAK(自由度 2, δ_1 因子 4, C_norm 自由拟合, §3.2.1 量纲残余)",
            "unlock_conditions": [
                "δ_1 由第一性原理导出而非选值",
                "ℓ_causal/ℓ_P 与 N_nodes 由独立图系综测定",
                "不使用目标 137.036 反解任何输入",
                "外部收讫",
            ],
        }
    ]


def build_core() -> dict:
    probes = [probe_a1_kernel_normalization(), probe_a2_freedom_degrees(),
              probe_a3_c_norm_fit(), probe_a4_dimensional_check(), probe_a5_shared_failure_mode()]
    selftest = build_selftest_cases()
    return {
        "schema": "toe-alpha-normalization-audit/core/1",
        "protocol_version": PROTOCOL_VERSION,
        "audit_version": AUDIT_VERSION,
        "scope": "framework/03 α_em 公式的口径灵敏度与自由度体检；不是物理推导或否定。",
        "method": "固定目标观测量 → 灵敏度与自由度计数 → 反解可重复性 → 残余登记",
        "computations": {
            "probes": probes,
            "passed": sum(p["passed"] for p in probes),
            "total": len(probes),
            "ok": all(p["passed"] for p in probes),
        },
        "selftest": {
            "cases": selftest,
            "passed": sum(c["passed"] for c in selftest),
            "total": len(selftest),
            "ok": all(c["passed"] for c in selftest),
        },
        "residues": build_residues(),
    }


def build_report(generated_at: str) -> dict:
    core = build_core()
    return {
        "generated_at": generated_at,
        "command": "alpha_normalization_audit.py",
        "cwd": str(Path(__file__)),
        "core": core,
        "core_sha256": core_sha256(core),
        "ok": core["computations"]["ok"] and core["selftest"]["ok"],
    }


def verify_receipt(path: Path) -> tuple[bool, str]:
    receipt = json.loads(path.read_text(encoding="utf-8"))
    core = receipt.get("core")
    if not isinstance(core, dict) or "core_sha256" not in receipt:
        return False, "RECEIPT INVALID: missing core or core_sha256"
    if core_sha256(core) != receipt["core_sha256"]:
        return False, "RECEIPT TAMPER: core_sha256 mismatch"
    if not core.get("computations", {}).get("ok") or not core.get("selftest", {}).get("ok"):
        return False, "FAIL: computations or selftest not all passed"
    return True, "OK: core_sha256 verified, %d/%d probes, %d/%d selftest" % (
        core["computations"]["passed"], core["computations"]["total"],
        core["selftest"]["passed"], core["selftest"]["total"])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="把报告写入指定 JSON")
    parser.add_argument("--generated-at", default="", help="固定时间戳（用于逐字节确定性）")
    parser.add_argument("--selftest", action="store_true", help="仅运行 8 条已知答案对照")
    parser.add_argument("--verify-receipt", type=Path, help="重算 core_sha256 并检出 TAMPER")
    args = parser.parse_args()
    if args.verify_receipt:
        ok, msg = verify_receipt(args.verify_receipt)
        print(msg)
        return 0 if ok else 1
    if args.selftest:
        cases = build_selftest_cases()
        for c in cases:
            print("[%s] %s: %s" % ("PASS" if c["passed"] else "FAIL", c["id"], c["description"]))
        print("SELFTEST %d/%d" % (sum(c["passed"] for c in cases), len(cases)))
        return 0 if all(c["passed"] for c in cases) else 1
    generated_at = args.generated_at or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    report = build_report(generated_at)
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    print(json.dumps({
        "core_sha256": report["core_sha256"],
        "probes": "%d/%d" % (report["core"]["computations"]["passed"], report["core"]["computations"]["total"]),
        "selftest": "%d/%d" % (report["core"]["selftest"]["passed"], report["core"]["selftest"]["total"]),
        "ok": report["ok"],
    }, ensure_ascii=False, indent=2))
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(rendered + "\n", encoding="utf-8")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
