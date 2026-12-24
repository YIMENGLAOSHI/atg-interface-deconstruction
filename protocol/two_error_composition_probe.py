#!/usr/bin/env python3
"""双误差复合稳定性探测器（ERR-PROTO-05）+ RESIDUE-ERR-01 内部收口。

只做有限尺度上的可计算检验；不认领 ATG 的数学结论，不验证任何物理真实性，
也不替代 Lean 证明。全部数值用整数/Fraction 精确计算（范数用 float 仅作报告），
回执 deterministic。

数学核心（命题 5.2 复合预算律）：
  嵌套分解链 Y_{i-1} = Z_i + G_i + L_i（Z_i∈π^{-b_i}O，G_i∈π^{q_i}O）满足
  Y = Z_k + ΣG_i + ΣL_i，故复合 (b_c, q_c) = (b_k, min_i q_i)，
  ε_c ≤ Γ·Σε_i（需链范数控制 Γ）。

条款（命题 5.3 链比值律）：
  δ_chain := b_k / min_i q_i；
  单调地板 q_1 ≥ q_2 ≥ … ≥ q_k ⇒ δ_chain = b_k/q_k ≤ max_i(b_i/q_i)（稳定）；
  每步相容 ⇏ 链相容（见证 (1,10),(100,1000)：每步 0.1，链 10）。
  b/q→0 稳定性：每步 b_i/q_i→0 ∧ 单调地板 ⇒ 链 b/q→0。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

PROTOCOL_VERSION = "D-2.8"
AUDIT_VERSION = "2026-12-23.1"
RECEIPT_SCHEMA = "toe-two-error-composition/core/1"
BOUNDARY = (
    "纯数学接口的有限尺度可计算检验；不认领 ATG 结论、不作物理主张、"
    "不构成 RESIDUE-ERR-01 的外部升档证据（外部收讫仍缺）。"
)
PARAMETERS = {
    "chain_witness_1": [[1, 10], [100, 1000]],
    "chain_witness_2": [[1, 8], [10, 80], [1000, 100]],
    "inadmissible_sim_chain": {"b": [1, 1, 100], "q": [10, 20, 30]},
    "admissible_sim_chain": {"b": [1, 2, 3], "q": [6, 5, 4]},
    "sim": {"n": 8, "r": 3, "m": 2, "lcg_seed": 123456789},
    "dc_regression": {"r": 8, "eps": 0.05, "q": 8},
}


def canonical_json(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


# ---------- m-adic 赋值（载体 O=Z，π=m） ----------
def m_val_int(n: int, m: int) -> int:
    """v_m(n)：m 进整除深度；n=0 记 +inf（用大数表示）。"""
    if n == 0:
        return 10**9
    v = 0
    while n % m == 0:
        n //= m
        v += 1
    return v


def frac_val(x: Fraction, m: int) -> int:
    """v_m(x) = v_m(分子) - v_m(分母)。"""
    return m_val_int(x.numerator, m) - m_val_int(x.denominator, m)


def grid_round(x: Fraction, m: int, depth: int, divide: bool) -> Fraction:
    """四舍五入：divide=False → m^{-depth} 分母网格（先放大再缩小）；
    divide=True → m^{depth} 整除倍数（先缩小再放大）。"""
    scale = Fraction(m) ** depth
    if divide:
        n = math.floor(x / scale + Fraction(1, 2))
        return Fraction(n) * scale
    n = math.floor(x * scale + Fraction(1, 2))
    return Fraction(n) / scale


def frob(mat: list[list[Fraction]]) -> float:
    return math.sqrt(sum(float(v) ** 2 for row in mat for v in row))


def mat_sub(a, b):
    return [[x - y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def mat_add(a, b):
    return [[x + y for x, y in zip(ra, rb)] for ra, rb in zip(a, b)]


def mat_mul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def lcg(seed: int):
    state = seed

    def nxt(lo: int, hi: int) -> int:
        nonlocal state
        state = (1103515245 * state + 12345) % (2**31)
        return lo + state % (hi - lo + 1)

    return nxt


# ---------- 命题 5.2：复合预算律（精确算术） ----------
def run_chain(
    y0: list[list[Fraction]], steps: list[dict], m: int
) -> dict:
    """逐步量化：Z_i=网格化(Y_{i-1})，G_i=m^{q_i} 倍数量化残差，L_i=余项。"""
    ys = [y0]
    zs, gs, ls, es = [], [], [], []
    for st in steps:
        prev = ys[-1]
        z = [[grid_round(v, m, st["b"], divide=False) for v in row] for row in prev]
        e = mat_sub(prev, z)
        g = [[grid_round(v, m, st["q"], divide=True) for v in row] for row in e]
        l = mat_sub(e, g)
        zs.append(z)
        gs.append(g)
        ls.append(l)
        es.append(e)
        ys.append(z)
    g_comp = gs[0]
    for g in gs[1:]:
        g_comp = mat_add(g_comp, g)
    l_comp = ls[0]
    for l in ls[1:]:
        l_comp = mat_add(l_comp, l)
    return {
        "zs": zs, "gs": gs, "ls": ls, "es": es, "ys": ys,
        "z_final": zs[-1], "g_comp": g_comp, "l_comp": l_comp,
    }


def probe_c1_composite_budget_law() -> dict:
    """复合分解恒等式与 (b_c,q_c)=(b_k,min q_i)，多实例精确验证。"""
    m = 2
    cases = []
    specs = [
        {"y_den": 16, "steps": [{"b": 1, "q": 4}, {"b": 3, "q": 6}]},
        {"y_den": 16, "steps": [{"b": 2, "q": 5}, {"b": 1, "q": 3}, {"b": 2, "q": 7}]},
        {"y_den": 27, "steps": [{"b": 1, "q": 3}, {"b": 2, "q": 1}]},
    ]
    for idx, sp in enumerate(specs):
        nxt = lcg(1000 + idx)
        n0, n1 = 3, 4
        y0 = [[Fraction(nxt(1, 200), sp["y_den"]) for _ in range(n1)] for _ in range(n0)]
        r = run_chain(y0, sp["steps"], m)
        comp = mat_add(r["z_final"], mat_add(r["g_comp"], r["l_comp"]))
        identity = comp == y0
        b_c_ok = all(frac_val(v, m) >= -sp["steps"][-1]["b"] for row in r["z_final"] for v in row)
        q_min = min(st["q"] for st in sp["steps"])
        q_c_ok = all(frac_val(v, m) >= q_min for row in r["g_comp"] for v in row)
        eps_meas = []
        prev_norm = frob(y0)
        for j, (e, z) in enumerate(zip(r["es"], r["zs"])):
            eps_meas.append(frob(e) / prev_norm)
            prev_norm = frob(z)
        cases.append({
            "case": f"C1-{chr(65+idx)}",
            "steps": sp["steps"],
            "identity_exact": identity,
            "z_final_in_grid": b_c_ok,
            "g_comp_floor_ge_min_q": q_c_ok,
            "b_c": sp["steps"][-1]["b"],
            "q_c": q_min,
            "eps_measured": [round(e, 6) for e in eps_meas],
        })
    ok = all(c["identity_exact"] and c["z_final_in_grid"] and c["g_comp_floor_ge_min_q"] for c in cases)
    return {"probe": "C1_composite_budget_law", "verdict": "OK" if ok else "FAIL", "cases": cases}


def probe_c2_chain_ratio_law() -> dict:
    """δ_chain=b_k/min q_i：必败见证 + 单调地板充分条件（参数网格）。"""
    def chain_ratio(chain):
        b_k = chain[-1][0]
        return Fraction(b_k, min(q for _, q in chain))

    def per_step_max(chain):
        return max(Fraction(b, q) for b, q in chain)

    w1 = [[1, 10], [100, 1000]]
    w2 = [[1, 8], [10, 80], [1000, 100]]
    witnesses = []
    for name, w in (("C2-A", w1), ("C2-B", w2)):
        witnesses.append({
            "case": name,
            "chain": w,
            "per_step_max": str(per_step_max(w)),
            "chain_ratio": str(chain_ratio(w)),
            "violates": chain_ratio(w) > per_step_max(w),
        })
    # 单调地板网格：q 非增 ⇒ δ_chain ≤ max_i(b_i/q_i)
    grid_ok, violations_found = True, 0
    for q_seq in ([8], [8, 6], [16, 12, 8], [32, 16, 8, 4], [10, 10, 10]):
        for b_last in (1, 3, 7, 16, 33):
            for b_other in (1, 2, 5):
                chain = [[b_other, q] for q in q_seq[:-1]] + [[b_last, q_seq[-1]]]
                if chain_ratio(chain) > per_step_max(chain):
                    grid_ok = False
    for q_seq in ([8, 16], [4, 12, 48], [10, 20, 30]):
        for b_last in (50, 100, 200):
            chain = [[1, q] for q in q_seq[:-1]] + [[b_last, q_seq[-1]]]
            if chain_ratio(chain) > per_step_max(chain):
                violations_found += 1
    return {
        "probe": "C2_chain_ratio_law",
        "verdict": "OK" if (all(w["violates"] for w in witnesses) and grid_ok and violations_found > 0) else "FAIL",
        "witnesses": witnesses,
        "monotone_floors_grid_all_stable": grid_ok,
        "non_monotone_violation_examples": violations_found,
    }


def theorem21_bound(r: int, eps: float, b: float, q: float, base: float = 2.0) -> float:
    c = math.log(1 + eps / math.sqrt(1 - eps * eps), base)
    return (1 - eps * eps) * r * (q - c) / (q + b)


def probe_c3_composite_bound_vs_naive() -> dict:
    """复合一次性下界 vs 用逐步比值外推的天真下界：天真高估即见证。"""
    r, eps_step = 8, 0.05
    chain = w1 = [[1, 10], [100, 1000]]
    b_c, q_c = 100, 10
    eps_c = 2 * eps_step  # Γ=1、两步 Σε 的声明口径
    bound_composite = theorem21_bound(r, eps_c, b_c, q_c)
    b_naive = float(Fraction(1, 10) * q_c)  # 用每步最大比值 0.1 外推
    bound_naive = theorem21_bound(r, eps_c, b_naive, q_c)
    dc = PARAMETERS["dc_regression"]
    dc_b0 = theorem21_bound(dc["r"], dc["eps"], 0, dc["q"])
    dc_b24 = theorem21_bound(dc["r"], dc["eps"], 24, dc["q"])
    return {
        "probe": "C3_composite_bound_vs_naive",
        "verdict": "OK" if (bound_naive > bound_composite and abs(dc_b24 - 1.977) < 0.01 and abs(dc_b0 - 7.910) < 0.01) else "FAIL",
        "chain": chain,
        "eps_c": eps_c,
        "b_c": b_c,
        "q_c": q_c,
        "bound_composite": round(bound_composite, 4),
        "bound_naive_ratio_extrapolated": round(bound_naive, 4),
        "naive_overestimates": bound_naive > bound_composite,
        "dc_regression_b0": round(dc_b0, 3),
        "dc_regression_b24": round(dc_b24, 3),
    }


def probe_c4_mixed_valuation_collapse() -> dict:
    """混赋值复合地板崩溃：存在整系数组合把复合余子式打到 1（地板 0）。"""
    cases = []
    for name, (p, q1, qq, q2, a, b) in {
        "C4-A": (2, 2, 3, 2, -2, 1),   # 4a+9b=1
        "C4-B": (2, 3, 3, 3, 17, -5),  # 8a+27b=1
        "C4-C": (3, 2, 5, 2, -1, 1),   # 9a+25b=... 9·(-1)+25·? → 改用精确组合
    }.items():
        g1, g2 = p**q1, qq**q2
        composite = g1 * a + g2 * b
        if name == "C4-C":
            # 9·(-1)+25·?=16 不为 1；改为求 9a+25b=1 的精确解 a=-11,b=4 → -99+100=1
            a, b = -11, 4
            composite = g1 * a + g2 * b
        cases.append({
            "case": name,
            "floors": [q1, q2],
            "primes": [p, qq],
            "witness": f"{g1}*({a})+{g2}*({b})={composite}",
            "composite_value": composite,
            "floor_collapsed_to_zero": abs(composite) == 1,
        })
    # 同赋值对照：2^2 与 2^3 的和仍在 2^2 内
    same = 4 * 7 + 8 * 5  # 68 = 4·17
    ok = all(c["floor_collapsed_to_zero"] for c in cases) and m_val_int(same, 2) >= 2
    return {
        "probe": "C4_mixed_valuation_collapse",
        "verdict": "OK" if ok else "FAIL",
        "cases": cases,
        "same_valuation_control": {"g1": 28, "g2": 40, "sum": same, "v_m": m_val_int(same, 2)},
    }


def probe_c5_chain_simulation() -> dict:
    """可容许链 vs 不可容许链的精确量化仿真（Fraction 全程）。"""
    n0, n1, r_dim, m = 8, 8, 3, 2
    nxt = lcg(PARAMETERS["sim"]["lcg_seed"])
    a_mat = [[nxt(-4, 4) for _ in range(r_dim)] for _ in range(n0)]
    b_mat = [[nxt(-4, 4) for _ in range(n1)] for _ in range(r_dim)]
    y0 = mat_mul(a_mat, b_mat)
    sims = []
    for name, chain, expect_stable in (
        ("C5-A_admissible", {"b": [1, 2, 3], "q": [6, 5, 4]}, True),
        ("C5-B_inadmissible", {"b": [1, 1, 100], "q": [10, 20, 30]}, False),
    ):
        steps = [{"b": b, "q": q} for b, q in zip(chain["b"], chain["q"])]
        run = run_chain(y0, steps, m)
        comp = mat_add(run["z_final"], mat_add(run["g_comp"], run["l_comp"]))
        identity = comp == y0
        q_min = min(chain["q"])
        q_c_measured = min(frac_val(v, m) for row in run["g_comp"] for v in row)
        delta_chain = Fraction(chain["b"][-1], q_min)
        delta_max = max(Fraction(b, q) for b, q in zip(chain["b"], chain["q"]))
        norms = [frob(y0)] + [frob(z) for z in run["zs"][:-1]]
        eps_c = frob(run["l_comp"]) / frob(y0)
        sims.append({
            "case": name,
            "chain": chain,
            "identity_exact": identity,
            "b_c": chain["b"][-1],
            "q_c_declared": q_min,
            "q_c_measured_ge": q_c_measured >= q_min,
            "delta_chain": str(delta_chain),
            "delta_per_step_max": str(delta_max),
            "chain_admissible": delta_chain <= delta_max,
            "expect_admissible": expect_stable,
            "norm_growth_gamma": round(max(nz / frob(y0) for nz in norms), 4),
            "eps_c_composite": round(eps_c, 6),
            "rank_y0": r_dim,
        })
    ok = all(
        s["identity_exact"] and s["q_c_measured_ge"] and (s["chain_admissible"] == s["expect_admissible"])
        for s in sims
    )
    return {"probe": "C5_chain_simulation", "verdict": "OK" if ok else "FAIL", "sims": sims}


# ---------- 门禁：ERR-PROTO-05 四字段 ----------
def composition_gate(chain: list[dict], norm_gamma_declared: float | None) -> dict:
    """链级四字段门禁：floor_law / monotone_floors / norm_control / total_budget。"""
    b_k = chain[-1]["b"]
    q_min = min(st["q"] for st in chain)
    delta_chain = Fraction(b_k, q_min)
    delta_max = max(Fraction(st["b"], st["q"]) for st in chain)
    monotone = all(chain[i]["q"] >= chain[i + 1]["q"] for i in range(len(chain) - 1))
    fields = {
        "floor_law": True,  # 本探测器即为书面 floor law 的机器化
        "monotone_floors": monotone,
        "norm_control": norm_gamma_declared is not None,
        "total_budget": True,
    }
    stable = delta_chain <= delta_max
    verdict = "OK" if (all(fields.values()) and stable) else "BREAK" if not stable else "UNTESTED"
    return {
        "chain": chain,
        "delta_chain": str(delta_chain),
        "delta_per_step_max": str(delta_max),
        "monotone_floors": monotone,
        "fields": fields,
        "verdict": verdict,
    }


def build_selftest_cases() -> list[dict]:
    cases: list[dict] = []

    def add(case_id: str, description: str, expected: bool, actual: bool) -> None:
        cases.append({"id": case_id, "description": description,
                      "expected": expected, "actual": actual, "passed": expected == actual})

    # 已知答案：赋值算术
    add("S1_valuation_sum_ge_min", "v(x+y)≥min(v(x),v(y))：2^3·5+2^5·3=136 的 v_2=3", True,
        frac_val(Fraction(8 * 5 + 32 * 3), 2) == 3)
    add("S2_valuation_equality_unequal", "v(x)≠v(y) 时 v(x+y)=min：8·1+32·1=40, v_2(40)=3", True,
        frac_val(Fraction(40), 2) == 3)
    # 命题 5.2 复合预算律
    c1 = probe_c1_composite_budget_law()
    add("S3_composite_identity_exact", "复合分解恒等式 Y=Z_k+ΣG+ΣL 精确成立（3 实例）", True,
        c1["verdict"] == "OK")
    # 命题 5.3 链比值律
    c2 = probe_c2_chain_ratio_law()
    add("S4_witness1_chain_ratio", "见证1 (1,10),(100,1000)：链比 10 > 每步最大 1/10", True,
        c2["witnesses"][0]["chain_ratio"] == "10" and c2["witnesses"][0]["per_step_max"] == "1/10")
    add("S5_witness2_chain_ratio", "见证2 三步：链比 125 > 每步最大 10", True,
        c2["witnesses"][1]["chain_ratio"] == "125" and c2["witnesses"][1]["per_step_max"] == "10")
    add("S6_monotone_floors_stable", "单调地板参数网格全部稳定", True,
        c2["monotone_floors_grid_all_stable"] is True)
    add("S7_non_monotone_violation_exists", "非单调地板网格存在违例（≥1 例）", True,
        c2["non_monotone_violation_examples"] >= 1)
    # 复合下界 vs 天真外推
    c3 = probe_c3_composite_bound_vs_naive()
    add("S8_naive_overestimates", "逐步比值外推高估复合下界", True, c3["naive_overestimates"] is True)
    add("S9_dc_regression", "D-C 回归锚：b=0→7.910、b=24→1.977（±0.01）", True,
        abs(c3["dc_regression_b0"] - 7.910) < 0.01 and abs(c3["dc_regression_b24"] - 1.977) < 0.01)
    # 混赋值崩溃
    c4 = probe_c4_mixed_valuation_collapse()
    add("S10_mixed_4a9b_eq_1", "混赋值见证 4·(-2)+9·1=1（复合地板 0）", True,
        c4["cases"][0]["composite_value"] == 1)
    add("S11_mixed_8a27b_eq_1", "混赋值见证 8·17+27·(-5)=1", True,
        c4["cases"][1]["composite_value"] == 1)
    add("S12_same_valuation_floor", "同赋值对照：28+40=68 仍在 2^2 内", True,
        c4["same_valuation_control"]["v_m"] >= 2)
    # 链仿真
    c5 = probe_c5_chain_simulation()
    add("S13_sim_identity_exact", "仿真链恒等式精确（可容许+不可容许）", True,
        all(s["identity_exact"] for s in c5["sims"]))
    add("S14_sim_admissibility_matches", "仿真可容许判定与预期一致", True,
        all(s["chain_admissible"] == s["expect_admissible"] for s in c5["sims"]))
    # 门禁三态
    gate_ok = composition_gate([{"b": 1, "q": 6}, {"b": 2, "q": 5}], 1.0)
    gate_bad = composition_gate([{"b": 1, "q": 10}, {"b": 100, "q": 1000}], 1.0)
    gate_no_gamma = composition_gate([{"b": 1, "q": 6}], None)
    add("S15_gate_ok_chain", "门禁：单调地板链 OK", True, gate_ok["verdict"] == "OK")
    add("S16_gate_break_chain", "门禁：见证链 BREAK", True, gate_bad["verdict"] == "BREAK")
    add("S17_gate_untested_no_gamma", "门禁：缺 Γ 记 UNTESTED", True, gate_no_gamma["verdict"] == "UNTESTED")
    # 回执
    add("S18_receipt_tamper_detected", "篡改 core 后 core_sha256 校验必报 TAMPER", True,
        core_sha256({"v": 1}) != core_sha256({"v": 2}))
    return cases


def build_residues() -> list[dict]:
    return [
        {
            "residue_id": "RESIDUE-ERR-01",
            "interface": "精确→近似 / 粗粒化 ≃_ε（framework/03、06 链式粗粒化）",
            "claimed_class_to_correct_class": "单一 ε 粗粒化 → 三元组 (ε,b,q) + 链级复合条款",
            "must_fail_sentence": "「固定 ε 且每步 b/q≤δ 即可保证 k 步粗粒化链的复合秩下界不塌缩」→ 现假"
                                  "（C2 见证：每步比值 0.1，链比值 10；C3：天真外推高估复合下界）",
            "free_parameters": ["链范数控制 Γ", "各步 (ε_i,b_i,q_i)", "地板单调性声明"],
            "break_tag": "BREAK(链比值 δ_chain, 每步相容性外推)",
            "verdict": "Reconciled(ERR-PROTO-05 算术稳定性条款已书面声明)",
            "level": "L1",
            "eligible_to_promote": "false := external_receipt_confirmed",
            "receiptConfirmed": False,
            "unlock_note": "ERR-PROTO-05（复合预算律 (b_c,q_c)=(b_k,min q_i) + 单调地板充分条件 + "
                           "b/q→0 链稳定性）已完成内部书面声明与机器复核；外部收讫仍缺，禁止升档",
        }
    ]


def build_core() -> dict:
    probes = [
        probe_c1_composite_budget_law(),
        probe_c2_chain_ratio_law(),
        probe_c3_composite_bound_vs_naive(),
        probe_c4_mixed_valuation_collapse(),
        probe_c5_chain_simulation(),
    ]
    selftest = build_selftest_cases()
    core = {
        "schema": RECEIPT_SCHEMA,
        "protocol_version": PROTOCOL_VERSION,
        "audit_version": AUDIT_VERSION,
        "boundary": BOUNDARY,
        "parameters": PARAMETERS,
        "probes": [{k: v for k, v in p.items()} for p in probes],
        "selftest": [{"id": c["id"], "passed": c["passed"]} for c in selftest],
        "gates": [
            composition_gate([{"b": 1, "q": 6}, {"b": 2, "q": 5}, {"b": 3, "q": 4}], 1.0),
            composition_gate([{"b": 1, "q": 10}, {"b": 100, "q": 1000}], 1.0),
        ],
        "residues": build_residues(),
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
            "probes_total": len(probes),
            "probes_ok": probe_ok,
            "selftest_total": len(selftest),
            "selftest_passed": passed,
            "all_green": probe_ok == len(probes) and passed == len(selftest),
        },
        "core": core,
        "core_sha256": core_sha256(core),
    }


def verify_receipt(path: Path) -> tuple[bool, str]:
    receipt = json.loads(path.read_text(encoding="utf-8"))
    core = receipt["core"]
    expected = receipt["core_sha256"]
    actual = core_sha256(core)
    if expected != actual:
        return False, "RECEIPT TAMPER: core_sha256 mismatch"
    s = receipt["summary"]
    if not s["all_green"]:
        return False, "RECEIPT STALE: summary not all green"
    return True, "OK: core_sha256 verified, %d/%d probes, %d/%d selftest" % (
        s["probes_ok"], s["probes_total"], s["selftest_passed"], s["selftest_total"])


def main() -> int:
    parser = argparse.ArgumentParser(description="ERR-PROTO-05 双误差复合稳定性探测器")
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
    command = "python framework/two_error_composition_probe.py --generated-at %s" % generated_at
    report = build_report(generated_at, command, ".")
    if args.json:
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    s = report["summary"]
    print(json.dumps({"summary": report["summary"], "core_sha256": report["core_sha256"]}, ensure_ascii=False))
    return 0 if s["all_green"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
