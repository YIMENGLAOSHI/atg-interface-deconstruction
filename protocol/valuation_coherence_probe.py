#!/usr/bin/env python3
"""VALUATION-PROTO-09 探测器：赋值相容性、有效整除增益与受控 adelic 家族。

执行 RESIDUE-VALUATION-01 的内部书面声明与机器复核（外部收讫仍为 false）：
  1. 有效整除增益律：ATG 双误差下界中的整除阶 q 必须是分母赋值同一位置上的
     有效增益 gamma_{v_b}(G)=min_{i,j} v_{v_b}(G_ij)；分母位置 p 与整除位置 l
     不同时 gamma_{v_b}(G)=0，下界塌缩（混赋值 2^{-4}+3^1 得 1/16<1）；
  2. 统一载体下界：对任意整数基 m>=2，B_m(eps,b,q,r)=(1-eps^2)r(q-c_m)/(q+b)
     随 b/q 单调且 <= r，delta=b/q->0 时趋于 (1-eps^2)r；
  3. 受控 adelic 家族：coherence <=> 分母位置集 S_b 与整除位置集 S_q 有公共位置 v_*
     且 delta_*=b_*/q_*->0；ADELIC-PROTO-08 的 kappa<=h(T) 只封顶亏损，与余子式
     下界正交，标量 h(T) 不能替代位置配对声明；
  4. 链级总账：按 ERR-PROTO-05 复合地板律 (b_c,q_c)=(b_k,min_i q_i) 复核
     每步 0.1、链 10 的必败见证。

不改动任何既有探测器、回执或物理主张；不认领 ATG 的 w/P 数值结论。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

TOL = 1e-9
EPS = 0.05


def canonical_json(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


def primes_of(n: int) -> list[int]:
    out: list[int] = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def vp(x: int, p: int) -> int:
    """p-adic 赋值；vp(0)=10^9 哨兵。"""
    if x == 0:
        return 10 ** 9
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def effective_divisibility_gain(p_den: int, p_div: int, q: int) -> int:
    """有效整除增益 gamma_{v_{p_den}}(G)：同位置为 q，异位置为 0。"""
    return q if p_den == p_div else 0


def atg_lower_bound(m: int, eps: float, b: int, q_eff: int, r: int) -> float:
    """ATG Theorem 2.1 推广下界（q_eff 为分母位置的有效整除增益）。"""
    if q_eff <= 0 or eps >= 1.0:
        return 0.0
    c = math.log(1.0 + eps / math.sqrt(1.0 - eps * eps), m)
    return max(0.0, (1.0 - eps * eps) * r * (q_eff - c) / (q_eff + b))


def lattice_min_step(p_den: int, b: int, p_div: int, q: int) -> Fraction:
    """p_den^{-b} Z + p_div^{q} Z 的最小正元素（精确）。"""
    g = math.gcd(1, (p_den ** b) * (p_div ** q))
    return Fraction(g, p_den ** b)


def collapse_strict(p_den: int, b: int, p_div: int, q: int, s: int, R: int) -> bool:
    """bR > q(s-R) log_{p_den}(p_div) 的精确整数等价：p_den^{bR} > p_div^{q(s-R)}。"""
    return (p_den ** (b * R)) > (p_div ** (q * (s - R)))


def reduce_tensor(vals: list[Fraction]) -> tuple[list[int], int]:
    if not vals or all(x == 0 for x in vals):
        raise ValueError("T must be a nonzero rational vector")
    D = 1
    for x in vals:
        D = math.lcm(D, x.denominator)
    N = [int(x * D) for x in vals]
    g = D
    for a in N:
        g = math.gcd(g, abs(a))
    return [a // g for a in N], D // g


def local_profile(vals: list[Fraction]) -> dict:
    """ADELIC-PROTO-08 的高度与局部亏损（独立实现，保证本探测器自包含）。"""
    N, D = reduce_tensor(vals)
    n = len(N)
    h = math.log(max(max(abs(a) for a in N), D))
    H_inf = math.log(max(1.0, max(abs(a) for a in N) / D))
    EP_inf = sum(max(0.0, math.log(abs(a) / D)) if a != 0 else 0.0 for a in N) / n
    L_inf = H_inf - EP_inf
    ps = sorted(set(primes_of(D)) | {p for a in N for p in primes_of(abs(a))})
    finite = {}
    for p in ps:
        aD = vp(D, p)
        Hp = aD * math.log(p)
        EPp = sum(max(0, aD - vp(a, p)) * math.log(p) for a in N) / n
        finite[p] = {"H": Hp, "EP": EPp, "ell": Hp - EPp}
    kappa = L_inf + sum(v["ell"] for v in finite.values())
    return {"n": n, "N": N, "D": D, "h": h, "H_inf": H_inf,
            "kappa": kappa, "kappa_over_h": (kappa / h) if h > TOL else 0.0,
            "finite": finite}


def coherence_gate(single_place_coherence: bool, adelic_height_budget: bool,
                   rate_verified: bool, must_fail_verified: bool,
                   external_receipt_confirmed: bool = False) -> str:
    """三态准入：内部四项齐备 + 外部收讫才 OK；缺外部收讫 UNTESTED；缺任一内部项 BREAK。"""
    if not (single_place_coherence and adelic_height_budget and rate_verified
            and must_fail_verified):
        return "BREAK"
    return "OK" if external_receipt_confirmed else "UNTESTED"


def chain_floor(triples: list[tuple[float, int, int]]) -> dict:
    """ERR-PROTO-05 命题 2.2 复合预算律 (b_c,q_c)=(b_k,min_i q_i)。"""
    if not triples:
        raise ValueError("empty chain")
    return {"steps": len(triples), "b_c": triples[-1][1],
            "q_c": min(t[2] for t in triples),
            "delta_chain": triples[-1][1] / min(t[2] for t in triples),
            "max_step_delta": max(t[1] / t[2] for t in triples),
            "monotone_floors": all(triples[i][2] >= triples[i + 1][2]
                                   for i in range(len(triples) - 1))}


def build_selftest_cases() -> list[dict]:
    cases: list[dict] = []

    def add(cid: str, desc: str, expected, actual) -> None:
        ok = (abs(expected - round(actual, 8)) < TOL) if isinstance(expected, float) and isinstance(actual, float) \
            else (expected == actual)
        cases.append({"id": cid, "description": desc,
                      "expected": round(expected, 8) if isinstance(expected, float) else expected,
                      "actual": round(actual, 8) if isinstance(actual, float) else actual,
                      "passed": ok})

    # S1–S3 有效整除增益律
    add("S1_coherent_gain", "同赋值 p=2,q=8：gamma_2(G)=8", 8,
        effective_divisibility_gain(2, 2, 8))
    add("S2_incoherent_gain", "混赋值 p=2,l=3,q=8：gamma_2(G)=0", 0,
        effective_divisibility_gain(2, 3, 8))
    add("S3_gain_basis_independent", "载体独立性：p=5,q=11 同赋值 gamma=11", 11,
        effective_divisibility_gain(5, 5, 11))

    # S4–S6 格最小正步长与 1/16 锚点
    add("S4_lattice_step_anchor", "2^{-4}Z+3^1 Z 最小正步长=1/16", Fraction(1, 16),
        lattice_min_step(2, 4, 3, 1))
    add("S5_lattice_step_incoherent", "混赋值步长与整除阶 q 无关：q=1 与 q=9 同为 1/16", True,
        lattice_min_step(2, 4, 3, 1) == lattice_min_step(2, 4, 3, 9))
    add("S6_lattice_step_lt_one", "锚点 1/16 < 1（迹反证失效）", True,
        lattice_min_step(2, 4, 3, 1) < 1)

    # S7–S9 统一下界数值
    b7 = atg_lower_bound(2, EPS, 0, 8, 8)
    add("S7_coherent_bound_anchor", "m=2,eps=0.05,b=0,q=8,r=8：B=7.90970083",
        7.90970083, b7)
    add("S8_incoherent_bound_zero", "混赋值 gamma=0 ⇒ B=0（无正下界）", 0.0,
        atg_lower_bound(2, EPS, 4, 0, 1))
    add("S9_bound_le_r", "统一下界恒 <= r（m=2,3,5,7；b/q in [0,3]）", True,
        all(atg_lower_bound(m, EPS, b, 8, 8) <= 8 + TOL
            for m in (2, 3, 5, 7) for b in (0, 2, 4, 8, 12, 24)))

    # S10–S11 崩溃阈值精确整数等价
    add("S10_collapse_anchor", "p=2,b=4,l=3,q=1,s=R=1：2^4 > 3^0 崩溃", True,
        collapse_strict(2, 4, 3, 1, 1, 1))
    add("S11_threshold_boundary", "p=2,b=1,l=3,q=1,s=2,R=1：2^1 <= 3^1 未达阈值", False,
        collapse_strict(2, 1, 3, 1, 2, 1))

    # S12–S14 高度预算正交性
    a_coh = [Fraction(1, 2)] * 7 + [Fraction(3)]
    a_inc = [Fraction(1, 6)] * 8
    pc, pi = local_profile(a_coh), local_profile(a_inc)
    add("S12_height_equal", "同高度 h=ln6 的 coherent(分母仅 2) 与 incoherent(分母 2·3) 实例", True,
        abs(pc["h"] - pi["h"]) < TOL and abs(pc["h"] - math.log(6)) < TOL
        and set(primes_of(pc["D"])) == {2} and set(primes_of(pi["D"])) == {2, 3})
    add("S13_budget_both_closed", "两实例均满足 kappa<=h（高度预算闭合）", True,
        pc["kappa"] <= pc["h"] + TOL and pi["kappa"] <= pi["h"] + TOL)
    add("S14_denominator_places_differ", "incoherent 实例含 3 位分母，gain_2(G)=0", True,
        3 in pi["finite"] and effective_divisibility_gain(2, 3, 8) == 0)

    # S15–S16 链级地板律与必败见证
    chain_ok = chain_floor([(0.05, 1, 100), (0.05, 2, 80), (0.05, 4, 40)])
    chain_bad = chain_floor([(0.05, 1, 10), (0.05, 100, 1000)])
    add("S15_monotone_chain", "单调地板链 (1,100),(2,80),(4,40)：delta_c=4/40=0.1", 0.1,
        chain_ok["delta_chain"])
    add("S16_chain_must_fail", "每步 0.1 但地板非单调 (1,10),(100,1000) ⇒ delta_c=10", 10.0,
        chain_bad["delta_chain"])

    # S17–S18 门禁三态与篡改敏感性
    add("S17_gate_internal_untested", "内部四项齐备无外部收讫 ⇒ UNTESTED", "UNTESTED",
        coherence_gate(True, True, True, True, False))
    add("S18_gate_break", "缺单一位置配对声明 ⇒ BREAK", "BREAK",
        coherence_gate(False, True, True, True, True))
    add("S19_gate_ok_with_receipt", "内部齐备 + 外部收讫 ⇒ OK（仅门禁逻辑，不翻真）", "OK",
        coherence_gate(True, True, True, True, True))
    add("S20_tamper_sensitive", "core_sha256 可检出 core 篡改", True,
        core_sha256({"q_eff": 8}) != core_sha256({"q_eff": 0}))
    return cases


def build_probes() -> list[dict]:
    probes: list[dict] = []

    # P1 有效整除增益律
    p1 = []
    for p_den, p_div, q in [(2, 2, 8), (3, 3, 12), (5, 5, 6), (7, 7, 9),
                            (2, 3, 8), (3, 2, 12), (2, 5, 6), (5, 3, 9)]:
        g = effective_divisibility_gain(p_den, p_div, q)
        p1.append({"p_den": p_den, "p_div": p_div, "q": q, "gamma": g,
                   "coherent": p_den == p_div,
                   "gain_equals_q_iff_coherent": (g == q) == (p_den == p_div)})
    probes.append({"probe": "P1_effective_divisibility_gain",
                   "verdict": "OK" if all(c["gain_equals_q_iff_coherent"] for c in p1) else "FAIL",
                   "interpretation": "下界中的整除阶必须是分母赋值同一位置的有效增益 gamma_{v_b}(G)；混赋值时为 0",
                   "cases": p1})

    # P2 统一载体下界与 b/q 单调性
    p2 = []
    for m in (2, 3, 5, 7):
        row = []
        for b in (0, 2, 4, 8, 12, 24):
            row.append(round(atg_lower_bound(m, EPS, b, 8, 8), 8))
        monotone = all(row[i] >= row[i + 1] - TOL for i in range(len(row) - 1))
        p2.append({"m": m, "q": 8, "b_sequence": [0, 2, 4, 8, 12, 24],
                   "bounds_r8": row, "monotone": monotone,
                   "bounded_by_r": all(v <= 8 + TOL for v in row)})
    tiny = atg_lower_bound(2, EPS, 0, 10000, 8)
    p2_ok = all(c["monotone"] and c["bounded_by_r"] for c in p2) and abs(tiny - (1 - EPS ** 2) * 8) < 0.01
    probes.append({"probe": "P2_unified_lower_bound_monotonicity",
                   "verdict": "OK" if p2_ok else "FAIL",
                   "interpretation": "B_m(eps,b,q,r) <= r 且随 b/q 单调不增；b/q->0 时趋于 (1-eps^2)r",
                   "limit_q10000": round(tiny, 8), "cases": p2})

    # P3 混赋值崩溃锚点
    p3 = []
    for p_den, p_div, b, q in [(2, 3, 4, 1), (3, 2, 4, 1), (2, 5, 8, 2),
                               (5, 3, 2, 1), (2, 3, 8, 4)]:
        step = lattice_min_step(p_den, b, p_div, q)
        p3.append({"p_den": p_den, "p_div": p_div, "b": b, "q": q,
                   "gamma": effective_divisibility_gain(p_den, p_div, q),
                   "min_lattice_step": str(step), "step_lt_one": step < 1,
                   "collapse_threshold_s2_R1": collapse_strict(p_den, b, p_div, q, 2, 1)})
    anchor = p3[0]
    p3_ok = all(c["step_lt_one"] and c["gamma"] == 0 for c in p3) \
        and anchor["min_lattice_step"] == "1/16" and anchor["collapse_threshold_s2_R1"]
    probes.append({"probe": "P3_mixed_valuation_collapse",
                   "verdict": "OK" if p3_ok else "FAIL",
                   "interpretation": "必败句：取 Z in 2^{-b}Z、G in 3^q Z 仍得统一余子式下界 → 现假（gamma_2(G)=0，最小步长 1/16<1）",
                   "cases": p3})

    # P4 高度预算与 coherence 正交
    coherent = [Fraction(1, 2)] * 7 + [Fraction(3)]
    incoherent = [Fraction(1, 6)] * 8
    pc, pi = local_profile(coherent), local_profile(incoherent)
    p4 = {
        "coherent": {"denominator_places": [2], "S_b_inter_S_q": [2],
                     "h": round(pc["h"], 8), "kappa": round(pc["kappa"], 8),
                     "gamma_2": effective_divisibility_gain(2, 2, 8),
                     "budget_closed": pc["kappa"] <= pc["h"] + TOL},
        "incoherent": {"denominator_places": [2, 3], "S_b_inter_S_q": [],
                       "h": round(pi["h"], 8), "kappa": round(pi["kappa"], 8),
                       "gamma_2": effective_divisibility_gain(2, 3, 8),
                       "budget_closed": pi["kappa"] <= pi["h"] + TOL},
        "same_height": abs(pc["h"] - pi["h"]) < TOL,
        "orthogonal": (pc["kappa"] <= pc["h"] + TOL and pi["kappa"] <= pi["h"] + TOL
                       and abs(pc["h"] - pi["h"]) < TOL
                       and effective_divisibility_gain(2, 2, 8) > 0
                       and effective_divisibility_gain(2, 3, 8) == 0),
    }
    probes.append({"probe": "P4_height_budget_orthogonality",
                   "verdict": "OK" if p4["orthogonal"] else "FAIL",
                   "interpretation": "ADELIC-PROTO-08 的 kappa<=h 在两实例均闭合但有效整除增益不同；标量 h(T) 不能替代位置配对声明",
                   "cases": p4})

    # P5 受控 adelic 家族总账与链级地板律
    chain_ok = chain_floor([(0.05, 1, 100), (0.05, 2, 80), (0.05, 4, 40)])
    chain_bad = chain_floor([(0.05, 1, 10), (0.05, 100, 1000)])
    gate = coherence_gate(True, True, True, True, False)
    p5 = {
        "adelic_pairing_rule": "coherence <=> S_b ∩ S_q != ∅ 且存在 v_* 使 δ_*=b_*/q_*->0",
        "chain_monotone_delta": round(chain_ok["delta_chain"], 8),
        "chain_monotone_ok": chain_ok["monotone_floors"] and chain_ok["delta_chain"] <= 0.1 + TOL,
        "chain_must_fail_delta": round(chain_bad["delta_chain"], 8),
        "chain_must_fail_verified": (not chain_bad["monotone_floors"])
        and abs(chain_bad["delta_chain"] - 10.0) < TOL and chain_bad["max_step_delta"] <= 0.1 + TOL,
        "gate_internal": gate,
    }
    p5_ok = p5["chain_monotone_ok"] and p5["chain_must_fail_verified"] and gate == "UNTESTED"
    probes.append({"probe": "P5_controlled_adelic_ledger",
                   "verdict": "OK" if p5_ok else "FAIL",
                   "interpretation": "受控 adelic 家族须交位置配对 + 复合地板律总账；每步 0.1 但链 10 见证仍成立；当前门禁 UNTESTED",
                   "cases": p5})
    return probes


def build_core() -> tuple[dict, list[dict], list[dict]]:
    selftest, probes = build_selftest_cases(), build_probes()
    core = {
        "schema": "valuation-coherence-v1",
        "triple": {
            "functional": "effective divisibility gain gamma_{v_b}(G)=min_{ij} v_{v_b}(G_ij) and ATG lower bound B_m",
            "normalization_protocol": "VALUATION-PROTO-09 (denominator place v_b, divisibility place v_q, reduced clear denominator)",
            "error_model": "two-error (epsilon, b, q_eff) with q_eff=gamma_{v_b}(G); controlled adelic family with h(T) budget",
        },
        "proposition_effective_gain": "q in ATG bound must be gamma_{v_b}(G); gamma=q if p_b=p_q else 0",
        "proposition_bound": "B_m(eps,b,q_eff,r)=(1-eps^2) r (q_eff-c_m)/(q_eff+b), c_m=log_m(1+eps/sqrt(1-eps^2))",
        "must_fail_sentence": "「取 Z in 2^{-b}Z、G in 3^q Z 仍得统一余子式下界」→ 现假（gamma_2(G)=0，1/16<1）",
        "adelic_orthogonality": "kappa<=h(T) from ADELIC-PROTO-08 is orthogonal to minor lower bound",
        "anchors": {
            "mixed_step_2m4_3q1": "1/16",
            "coherent_bound_eps005_b0_q8_r8": round(atg_lower_bound(2, EPS, 0, 8, 8), 8),
            "chain_must_fail_delta": 10.0,
        },
        "gate_internal": coherence_gate(True, True, True, True, False),
        "eligible_to_promote": False,
        "external_receipt_confirmed": False,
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
    parser = argparse.ArgumentParser(description="VALUATION-PROTO-09 赋值相容性探测器")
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
    command = "python framework/valuation_coherence_probe.py --generated-at %s" % generated_at
    report = build_report(generated_at, command, ".")
    if args.json:
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"summary": report["summary"], "core_sha256": report["core_sha256"]}, ensure_ascii=False))
    return 0 if report["summary"]["all_green"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
