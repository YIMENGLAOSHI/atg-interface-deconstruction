#!/usr/bin/env python3
"""BALANCE-PROTO-10 探测器：链空间先验、ATG 平衡条件与选择偏倚崩溃律。

执行 RESIDUE-BALANCE-01 的内部书面声明与机器复核（外部收讫仍为 false）：
  1. 声明三元组 (C, pi, m)：有限候选链空间 C、归一化先验 pi、链质量均摊规则 m；
  2. ATG 绝对谱高度与平衡条件：beta(mu)=max_i mu_i <= 1/2 等价于 h_inf(mu)>=1 bit；
     命中窗口的巧合代价 h_t=-log2 mu(L_t) 必须以全空间高度为预算，不得用三数接近度替代；
  3. 有限空间天花板：均匀先验下 h_t=log2(N/s)，有限枚举不可能给出「不可能巧合」；
  4. 选择偏倚崩溃律：k 条等权链中 s 条按目标反解、其余 k-s 条均匀覆盖 N 条线时
     mu_t=s/k+(k-s)/(kN)，平衡存在有限 N 当且仅当 2s<k，且 N>=ceil(2(k-s)/(k-2s))；
     k=3,s=2 时对任意有限 N 都有 mu_t>1/2，平衡必破（必败见证）；
  5. 独立性可加 vs 相关性塌缩：k 条前瞻独立链的联合命中质量=(1/N)^k、代价=k log2 N；
     共享目标选择时联合命中质量塌缩到 1、代价 0。

本探测器使用示意枚举（如 C={100..200}），不重建 framework/101 中缺失的链空间；
不触碰 alpha^{-1}=137 的数值推导，不认领 RESIDUE-ALPHA-03 的任何前置。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

TOL = 1e-8


def canonical_json(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


def uniform_profile(n: int) -> list[Fraction]:
    if n < 1:
        raise ValueError("chain space must be nonempty")
    return [Fraction(1, n)] * n


def point_profile(n: int, index: int) -> list[Fraction]:
    if not 0 <= index < n:
        raise ValueError("index out of chain space")
    return [Fraction(1 if i == index else 0) for i in range(n)]


def chain_weights_equal(k: int) -> list[Fraction]:
    if k < 1:
        raise ValueError("need at least one chain")
    return [Fraction(1, k)] * k


def aggregate(m_j: list[list[Fraction]], w: list[Fraction]) -> list[Fraction]:
    """m_j[i] 为第 j 条链均摊到空间第 i 条线的质量；按链权重 w 汇总。"""
    n = len(m_j[0])
    if len(m_j) != len(w) or any(len(row) != n for row in m_j):
        raise ValueError("shape mismatch")
    if sum(w) != 1 or any(x < 0 for x in w):
        raise ValueError("chain weights must be a probability vector")
    return [sum(w[j] * m_j[j][i] for j in range(len(w))) for i in range(n)]


def total_mass(mu: list[Fraction]) -> Fraction:
    return sum(mu, Fraction(0))


def balance_ratio(mu: list[Fraction]) -> Fraction:
    """beta(mu)=max_i mu_i（总质量归一化为 1 时；否则按总质量归一化）。"""
    t = total_mass(mu)
    if t <= 0:
        raise ValueError("zero total mass")
    return max(mu) / t


def balanced(mu: list[Fraction]) -> bool:
    return balance_ratio(mu) <= Fraction(1, 2)


def min_entropy_height(mu: list[Fraction]) -> float:
    """ATG 绝对谱高度 h_inf=-log2 beta；平衡 <=> h_inf>=1。"""
    val = -math.log2(float(balance_ratio(mu)))
    return 0.0 if val == 0.0 else val


def shannon_entropy(mu: list[Fraction]) -> float:
    t = float(total_mass(mu))
    return -sum((float(x) / t) * math.log2(float(x) / t) for x in mu if x > 0)


def targeted_profile(k: int, s: int, n: int, target_index: int) -> list[Fraction]:
    """k 条等权链中 s 条按目标反解（点质量），k-s 条前瞻均匀覆盖 n 条线。"""
    if not (0 <= s <= k):
        raise ValueError("s must be in [0,k]")
    if not 0 <= target_index < n:
        raise ValueError("target_index out of range")
    return aggregate(
        [point_profile(n, target_index)] * s + [uniform_profile(n)] * (k - s),
        chain_weights_equal(k),
    )


def targeted_target_mass(k: int, s: int, n: int) -> Fraction:
    """精确闭式 mu_t = s/k + (k-s)/(k n)。"""
    return Fraction(s, k) + Fraction(k - s, k * n)


def target_window(space: list[int], target: int, tau: float) -> list[int]:
    return [i for i, c in enumerate(space) if abs(c - target) <= tau + TOL]


def window_mass(mu: list[Fraction], win: list[int]) -> Fraction:
    return sum((mu[i] for i in win), Fraction(0)) / total_mass(mu)


def coincidence_cost(p: Fraction) -> float | None:
    """命中代价 h_t=-log2 mu(L_t)；零质量记 None（无穷代价）。"""
    if p <= 0:
        return None
    return -math.log2(float(p))


def min_space_size(k: int, s: int) -> int | None:
    """使 s 条反解链 + k-s 条均匀链满足 beta<=1/2 的最小有限 N；2s>=k 时无解。"""
    if 2 * s >= k:
        return None
    return math.ceil(Fraction(2 * (k - s), k - 2 * s))


def joint_hit_mass_prospective(k: int, n: int) -> Fraction:
    """k 条前瞻独立链均匀覆盖 n 条线时联合命中同一目标线的质量。"""
    return Fraction(1, n ** k)


def balance_gate(chain_space_enumerated: bool, prior_weights_declared: bool,
                 mass_equalization_defined: bool, balance_satisfied: bool,
                 target_value_not_used_in_selection: bool,
                 external_receipt_confirmed: bool = False) -> str:
    """五项内部条件齐备 + 外部收讫才 OK；五项齐备无收讫 UNTESTED；缺任一内部项 BREAK。"""
    internal = (chain_space_enumerated and prior_weights_declared
                and mass_equalization_defined and balance_satisfied
                and target_value_not_used_in_selection)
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

    # S1–S4 归一化与高度
    u101 = uniform_profile(101)
    add("S1_uniform_beta", "N=101 均匀先验 beta=1/101", Fraction(1, 101), balance_ratio(u101))
    add("S2_uniform_h_inf", "N=101 均匀先验 h_inf=log2(101)=6.65821", 6.65821148, min_entropy_height(u101))
    add("S3_uniform_shannon", "均匀先验 H=h_inf=log2(N)", 6.65821148, shannon_entropy(u101))
    add("S4_uniform_balanced", "N>=2 均匀先验恒满足平衡条件", True, balanced(u101))

    # S5–S7 平衡边界
    add("S5_point_mass_break", "点质量 beta=1>1/2 击穿平衡", False, balanced(point_profile(101, 50)))
    half = [Fraction(1, 2), Fraction(1, 2), Fraction(0)]
    add("S6_balance_equality", "beta=1/2 恰在边界 ⇒ OK", True, balanced(half))
    over = [Fraction(5000001, 10000000), Fraction(4999999, 10000000)]
    add("S7_balance_strict_break", "beta=0.5000001>1/2 ⇒ BREAK", False, balanced(over))

    # S8–S11 命中窗口与有限空间天花板
    space = list(range(100, 201))
    win1 = target_window(space, 137, 0)
    win3 = target_window(space, 137, 1)
    add("S8_window_size_1", "C={100..200}, tau=0：命中窗口 1 条线", 1, len(win1))
    add("S9_window_mass_1", "均匀先验 tau=0 命中质量 1/101", Fraction(1, 101), window_mass(u101, win1))
    add("S10_window_mass_3", "tau=1：3 条线，命中质量 3/101", Fraction(3, 101), window_mass(u101, win3))
    add("S11_coincidence_cost", "tau=0 巧合代价 h_t=log2(101)=6.65821", 6.65821148,
        coincidence_cost(window_mass(u101, win1)))
    add("S11b_window_cost_3", "tau=1 巧合代价 h_t=log2(101/3)=5.07325", 5.07324898,
        coincidence_cost(window_mass(u101, win3)))

    # S12–S16 选择偏倚崩溃律与最小空间闭式
    t_idx = 137 - 100
    p32 = targeted_profile(3, 2, 101, t_idx)
    add("S12_targeted_mass_formula", "k=3,s=2,N=101：mu_t=2/3+1/303",
        Fraction(203, 303), targeted_target_mass(3, 2, 101))
    add("S13_targeted_profile_matches", "均摊汇总与闭式一致", Fraction(203, 303), p32[t_idx])
    add("S14_two_selected_break_all_N", "k=3,s=2 对任意有限 N 击穿平衡",
        True, all(not balanced(targeted_profile(3, 2, n, 0)) for n in (1, 2, 10, 101, 1000000)))
    p31 = targeted_profile(3, 1, 101, 0)
    add("S15_one_selected_balanced", "k=3,s=1,N=101：mu_t=103/303<1/2 平衡成立",
        True, balanced(p31) and p31[0] == Fraction(103, 303))
    add("S16_min_space_k3s1", "k=3,s=1 的最小空间 N_min=4", 4, min_space_size(3, 1))
    add("S17_min_space_k3s2_none", "k=3,s=2 ⇒ 2s>=k 无有限 N", None, min_space_size(3, 2))
    add("S18_min_space_k3s0", "k=3,s=0 的最小空间 N_min=2", 2, min_space_size(3, 0))
    add("S19_min_space_k5s2", "k=5,s=2 的最小空间 N_min=6 且边界 beta=1/2",
        True, min_space_size(5, 2) == 6 and balanced(targeted_profile(5, 2, 6, 0))
        and balance_ratio(targeted_profile(5, 2, 6, 0)) == Fraction(1, 2))

    # S20–S22 独立性可加与相关性塌缩
    add("S20_joint_mass_101_3", "3 条前瞻独立链联合命中质量=(1/101)^3",
        Fraction(1, 101 ** 3), joint_hit_mass_prospective(3, 101))
    add("S21_joint_cost_additive", "联合代价=k log2(101)=19.97463（对 k 可加）",
        19.97463445, coincidence_cost(joint_hit_mass_prospective(3, 101)))
    add("S22_correlation_collapse", "共享目标选择时联合命中质量=1、代价=0",
        (1.0, 0.0), (float(balance_ratio(targeted_profile(3, 3, 101, 137 - 100))),
                     coincidence_cost(window_mass(targeted_profile(3, 3, 101, 137 - 100), win1))))

    # S23–S25 门禁三态与篡改敏感
    add("S23_gate_internal_untested", "五项内部齐备、无外部收讫 ⇒ UNTESTED", "UNTESTED",
        balance_gate(True, True, True, True, True, False))
    add("S24_gate_break_selection", "缺目标值未参与选择 ⇒ BREAK", "BREAK",
        balance_gate(True, True, True, True, False, True))
    add("S25_gate_ok_with_receipt", "五项齐备 + 外部收讫 ⇒ OK（仅门禁逻辑，不翻真）", "OK",
        balance_gate(True, True, True, True, True, True))
    add("S26_tamper_sensitive", "core_sha256 可检出 core 篡改", True,
        core_sha256({"beta": "1/2"}) != core_sha256({"beta": "2/3"}))
    return cases


def build_probes() -> list[dict]:
    probes: list[dict] = []
    space = list(range(100, 201))
    n = len(space)
    t = 137
    t_idx = t - 100
    win1 = target_window(space, t, 0)
    win3 = target_window(space, t, 1)

    # P1 声明三元组与绝对谱高度
    u = uniform_profile(n)
    pt = point_profile(n, t_idx)
    p1 = {
        "triple": "(C, pi, m): finite candidate line space, normalized prior, chain mass-equalization rule",
        "N": n,
        "uniform_beta": str(balance_ratio(u)),
        "uniform_h_inf": round(min_entropy_height(u), 8),
        "uniform_shannon": round(shannon_entropy(u), 8),
        "point_beta": str(balance_ratio(pt)),
        "point_h_inf": round(min_entropy_height(pt), 8),
        "mass_conserved": total_mass(u) == 1 and total_mass(pt) == 1,
        "shannon_ge_min_entropy": shannon_entropy(u) >= min_entropy_height(u) - TOL,
    }
    p1_ok = (p1["mass_conserved"] and p1["shannon_ge_min_entropy"]
             and balance_ratio(u) == Fraction(1, n)
             and abs(p1["uniform_h_inf"] - math.log2(n)) < TOL
             and balance_ratio(pt) == 1 and p1["point_h_inf"] == 0.0)
    probes.append({"probe": "P1_declaration_triple_and_height",
                   "verdict": "OK" if p1_ok else "FAIL",
                   "interpretation": "绝对谱高度 h_inf=-log2 beta 度量全空间最差单行集中；均匀 N 条线给 log2 N，点质量塌缩为 0",
                   "cases": p1})

    # P2 平衡条件与有限空间天花板
    half = [Fraction(1, 2), Fraction(1, 2), Fraction(0)]
    over = [Fraction(5000001, 10000000), Fraction(4999999, 10000000)]
    p2 = {
        "balance_law": "beta(mu)=max_i mu_i <= 1/2 <=> h_inf(mu)>=1 bit",
        "boundary_beta_1_2_ok": balanced(half),
        "strict_over_1_2_break": not balanced(over),
        "uniform_tau0_mass": str(window_mass(u, win1)),
        "uniform_tau0_cost": round(coincidence_cost(window_mass(u, win1)), 8),
        "uniform_tau1_mass": str(window_mass(u, win3)),
        "uniform_tau1_cost": round(coincidence_cost(window_mass(u, win3)), 8),
        "finite_space_ceiling_bits": round(math.log2(n / len(win1)), 8),
        "balanced_single_line_cost_at_least_1": all(
            coincidence_cost(window_mass(targeted_profile(3, 1, N, 0), [0])) >= 1.0 - TOL
            for N in (4, 10, 101, 1000)),
    }
    p2_ok = (p2["boundary_beta_1_2_ok"] and p2["strict_over_1_2_break"]
             and window_mass(u, win1) == Fraction(1, n)
             and abs(p2["uniform_tau0_cost"] - math.log2(n)) < TOL
             and abs(p2["finite_space_ceiling_bits"] - math.log2(n)) < TOL
             and p2["balanced_single_line_cost_at_least_1"])
    probes.append({"probe": "P2_balance_and_finite_ceiling",
                   "verdict": "OK" if p2_ok else "FAIL",
                   "interpretation": "平衡 ⇒ 单线命中代价至少 1 bit；前瞻均匀有限枚举的巧合代价封顶 log2(N/s)，不得声称「不可能巧合」",
                   "cases": p2})

    # P3 选择偏倚崩溃律与必败见证
    rows = []
    for k, s, N in [(3, 0, 101), (3, 1, 101), (3, 1, 4), (3, 1, 3),
                    (3, 2, 101), (3, 3, 101), (5, 2, 6), (5, 2, 5)]:
        mu = targeted_profile(k, s, N, 0)
        rows.append({"k": k, "s_selected": s, "N": N,
                     "mu_t": str(targeted_target_mass(k, s, N)),
                     "beta": str(balance_ratio(mu)),
                     "h_inf": round(min_entropy_height(mu), 8),
                     "h_t": round(coincidence_cost(window_mass(mu, [0])), 8),
                     "balance_ok": balanced(mu),
                     "N_min": min_space_size(k, s),
                     "formula_consistent": mu[0] == targeted_target_mass(k, s, N)})
    p3_ok = all(r["formula_consistent"] and (r["balance_ok"] == (Fraction(r["beta"]) <= Fraction(1, 2)))
                for r in rows) \
        and all(Fraction(r["beta"]) > Fraction(1, 2) for r in rows if r["k"] == 3 and r["s_selected"] >= 2) \
        and all(not balanced(targeted_profile(3, 2, N, 0)) for N in (1, 2, 10, 101, 1000000)) \
        and min_space_size(3, 1) == 4 and min_space_size(3, 2) is None
    probes.append({"probe": "P3_selection_bias_collapse",
                   "verdict": "OK" if p3_ok else "FAIL",
                   "interpretation": "必败见证：k=3 中任意 2 条按目标反解时 mu_t=2/3+(1/3)/N>1/2 对任意有限 N 击穿平衡；有限 N 存在当且仅当 2s<k 且 N>=ceil(2(k-s)/(k-2s))",
                   "cases": rows})

    # P4 独立性可加 vs 相关性塌缩；接近度不是高度
    j1, j2, j3 = (joint_hit_mass_prospective(k, n) for k in (1, 2, 3))
    costs = [coincidence_cost(j) for j in (j1, j2, j3)]
    corr = targeted_profile(3, 3, n, t_idx)
    reported = [137.0, 137.036, 137.036]
    closeness = max(abs(v - t) for v in reported)
    p4 = {
        "prospective_joint_mass": [str(j1), str(j2), str(j3)],
        "prospective_cost_bits": [round(c, 8) for c in costs],
        "cost_additive_in_k": all(abs(costs[i] - (i + 1) * costs[0]) < TOL for i in range(3)),
        "correlated_mass": str(balance_ratio(corr)),
        "correlated_cost_bits": coincidence_cost(window_mass(corr, win1)),
        "reported_values": reported,
        "reported_max_closeness": closeness,
        "closeness_not_height": (not balanced(corr)) and coincidence_cost(window_mass(corr, win1)) == 0.0,
    }
    p4_ok = (p4["cost_additive_in_k"] and p4["correlated_mass"] == "1"
             and p4["correlated_cost_bits"] == 0.0 and p4["closeness_not_height"])
    probes.append({"probe": "P4_independence_vs_correlation",
                   "verdict": "OK" if p4_ok else "FAIL",
                   "interpretation": "前瞻独立三链代价 3log2(101)=19.97463 bit 对 k 可加；共享目标选择塌缩为 0 bit，数值接近度 0.036 不能替代全空间高度",
                   "cases": p4})

    # P5 门禁三态与 framework/101 声明体检
    audit_101 = balance_gate(False, False, False, False, False, False)
    illustrative_101 = targeted_profile(3, 2, n, t_idx)
    p5 = {
        "framework_101_declaration_audit": {
            "chain_space_enumerated": False,
            "prior_weights_declared": False,
            "mass_equalization_defined": False,
            "balance_satisfied": False,
            "target_value_not_used_in_selection": False,
            "gate": audit_101,
        },
        "illustrative_two_selected_beta": str(balance_ratio(illustrative_101)),
        "illustrative_two_selected_balanced": balanced(illustrative_101),
        "gate_internal_prospective": balance_gate(True, True, True, True, True, False),
        "gate_break_missing_declaration": balance_gate(True, False, True, True, True, False),
        "eligible_to_promote": False,
        "external_receipt_confirmed": False,
        "alpha_03_untouched": True,
    }
    p5_ok = (audit_101 == "BREAK" and not p5["illustrative_two_selected_balanced"]
             and p5["gate_internal_prospective"] == "UNTESTED"
             and p5["gate_break_missing_declaration"] == "BREAK"
             and p5["eligible_to_promote"] is False
             and p5["external_receipt_confirmed"] is False)
    probes.append({"probe": "P5_gate_and_101_audit",
                   "verdict": "OK" if p5_ok else "FAIL",
                   "interpretation": "framework/101 五项声明全缺 ⇒ BREAK；示意两链反解模型亦击穿平衡；内部条款书面声明后仍维持 L1/eligible_to_promote=false，不触碰 RESIDUE-ALPHA-03",
                   "cases": p5})
    return probes


def build_core() -> tuple[dict, list[dict], list[dict]]:
    selftest, probes = build_selftest_cases(), build_probes()
    core = {
        "schema": "coincidence-balance-v1",
        "triple": {
            "functional": "line mass mu on enumerated candidate chain space C, balance ratio beta=max_i mu_i",
            "normalization_protocol": "BALANCE-PROTO-10 (C, pi, m) declaration triple and equal chain weights",
            "error_model": "target window tau on C; absolute spectral height h_inf=-log2 beta over whole space",
        },
        "proposition_balance": "beta(mu)<=1/2 <=> h_inf(mu)>=1 bit; uniform prior on N lines gives h_t=log2(N/s)",
        "proposition_selection_collapse": "mu_t=s/k+(k-s)/(kN); finite N exists iff 2s<k and N>=ceil(2(k-s)/(k-2s))",
        "proposition_independence": "k prospective independent chains: joint hit=(1/N)^k, cost=k log2 N; shared selection collapses to 1 and 0 bits",
        "must_fail_sentence": "「不引入先验与均摊、仅由 TOE 内部参数即可前瞻性地把 alpha^{-1} 落在 137±0.001」→ 现假（五项声明缺失；k=3,s=2 时 beta>1/2 对任意有限 N）",
        "anchors": {
            "illustrative_N": 101,
            "uniform_h_inf_bits": round(math.log2(101), 8),
            "three_chain_prospective_cost_bits": round(3 * math.log2(101), 8),
            "two_selected_beta": "203/303",
            "min_space_k3_s1": 4,
        },
        "gate_internal": balance_gate(False, False, False, False, False, False),
        "eligible_to_promote": False,
        "external_receipt_confirmed": False,
        "alpha_03_untouched": True,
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
    parser = argparse.ArgumentParser(description="BALANCE-PROTO-10 巧合概率平衡条件探测器")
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
    command = "python framework/balance_budget_probe.py --generated-at %s" % generated_at
    report = build_report(generated_at, command, ".")
    if args.json:
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"summary": report["summary"], "core_sha256": report["core_sha256"]}, ensure_ascii=False))
    return 0 if report["summary"]["all_green"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
