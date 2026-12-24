#!/usr/bin/env python3
"""ADELIC-PROTO-08 探测器：TOE 侧全局高度 h(T) 与全位置局部亏损预算。

执行 RESIDUE-ADELIC-01 的三项内部构造要求（外部收讫仍为 false）：
  1. h(T) 在 TOE 侧明确定义且精确可算：T=N/D 既约 ⇒ h(T)=log max(||N||_inf, D)，
     即仿射点 T∈Q^n 的标准 Weil 高度 h([T:1])，满足 h(T)=sum_v H_v(T)；
  2. 局部亏损预算闭合：H_v=log max(1,max_a|T_a|_v)、EP_v=(1/n)sum_a log^+|T_a|_v、
     ell_v=H_v-EP_v≥0 ⇒ kappa=sum_v ell_v ≤ λ h(T) 且 λ=1 渐近锐（κ/h→1-1/n）；
  3. 必败见证：只用 Archimedean 高度 H_inf 作全局预算对 T=(1/2^a,1,...,1) 必失败，
     有限位亏损 κ=(1-1/n)a log2→∞ 而 H_inf=0；标量 n=1 退化为乘积公式 κ=0。

独立性纪律：不引用 CUT-01 / LOCAL-01 的任何中间结论作支撑。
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
    """p-adic 赋值；vp(0)=+INF（以大整数哨兵表示）。"""
    if x == 0:
        return 10 ** 9
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def reduce_tensor(vals: list[Fraction]) -> tuple[list[int], int]:
    """既约清分母：返回 (N, D)，N 为整数分量，D≥1，gcd(N_全部 ∪ {D})=1。"""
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
    """全位置局部参考 H_v、期望定价 EP_v、亏损 ell_v；全为精确既约有理输入 + 实数对数。"""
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
    sum_H = H_inf + sum(v["H"] for v in finite.values())
    sum_EP = EP_inf + sum(v["EP"] for v in finite.values())
    kappa = L_inf + sum(v["ell"] for v in finite.values())
    return {
        "n": n, "N": N, "D": D, "h": h,
        "H_inf": H_inf, "EP_inf": EP_inf, "ell_inf": L_inf,
        "finite": finite, "sum_H": sum_H, "sum_EP": sum_EP,
        "kappa": kappa, "kappa_over_h": (kappa / h) if h > TOL else 0.0,
    }


def adelic_height_gate(height_defined: bool, budget_closed: bool,
                       must_fail_verified: bool,
                       external_receipt_confirmed: bool = False) -> str:
    """三态准入：内部三项声明齐备 + 外部收讫才 OK；缺外部收讫 UNTESTED；缺任一内部项 BREAK。"""
    if not (height_defined and budget_closed and must_fail_verified):
        return "BREAK"
    return "OK" if external_receipt_confirmed else "UNTESTED"


# ── 已知输入 ──────────────────────────────────────────────────────
def vec(*xs: str) -> list[Fraction]:
    return [Fraction(x) for x in xs]


SCALARS = {
    "12/35": vec("12/35"),
    "-7": vec("-7"),
    "1/8": vec("1/8"),
    "9/100": vec("9/100"),
}
WITNESS_FAMILY = {
    str(a): [Fraction(1, 2 ** a)] + [Fraction(1)] * 7 for a in (1, 2, 4, 8)
}
SHARP_FAMILY = {
    str(M): [Fraction(1)] * 7 + [Fraction(M)] for M in (2, 16, 1024)
}
INTEGER_8 = vec("1", "-3", "5", "7", "11", "13", "17", "19")
MIXED_8 = vec("3/10", "-7/25", "11/4", "1/15", "0", "-5/6", "9/20", "2/5")
UNIFORM_8 = [Fraction(1, 16)] * 8
SUB_4 = vec("2/3", "-1/5", "7/2", "3/7")
C_SCALE = Fraction(-35, 6)


def build_selftest_cases() -> list[dict]:
    cases: list[dict] = []

    def add(cid: str, desc: str, expected, actual) -> None:
        ok = (abs(expected - actual) < TOL) if isinstance(expected, (int, float)) else (expected == actual)
        cases.append({"id": cid, "description": desc,
                      "expected": round(expected, 8) if isinstance(expected, float) else expected,
                      "actual": round(actual, 8) if isinstance(actual, float) else actual, "passed": ok})

    # S1–S4 既约清分母：精确整数恒等式
    N, D = reduce_tensor(MIXED_8)
    g = math.gcd(D, *[abs(a) for a in N])
    add("S1_reduced_coprime", "MIXED_8 既约表示 gcd(N,D)=1", 1, g)
    add("S2_reduced_D", "MIXED_8 公共分母 D=300", 300, D)
    add("S3_reduced_reconstruct", "既约重构逐分量精确相等", True,
        all(Fraction(N[i], D) == MIXED_8[i] for i in range(len(N))))
    add("S4_zero_component", "含零分量张量的 ell_inf 非负", True,
        local_profile(MIXED_8)["ell_inf"] >= -TOL)

    # S5–S8 局部—整体分解 h=sum_v H_v（4 类张量）
    for idx, (name, vals) in enumerate(
        [("scalar", SCALARS["12/35"]), ("mixed", MIXED_8),
         ("witness", WITNESS_FAMILY["4"]), ("integer", INTEGER_8)], 5
    ):
        p = local_profile(vals)
        add(f"S{idx}_local_global_{name}", f"{name}: h(T)=sum_v H_v(T)", True,
            abs(p["h"] - p["sum_H"]) < TOL)

    # S9 主预算不等式（全 10 个样例）
    all_samples = list(SCALARS.values()) + list(WITNESS_FAMILY.values()) + \
        list(SHARP_FAMILY.values()) + [INTEGER_8, MIXED_8, UNIFORM_8]
    add("S9_budget_closed", "κ=sum_v ell_v ≤ 1·h(T)（全部样例）", True,
        all(local_profile(v)["kappa"] <= local_profile(v)["h"] + TOL for v in all_samples))
    add("S10_nonneg_loss", "每位亏损 ell_v≥0（全部样例）", True,
        all(local_profile(v)["ell_inf"] >= -TOL and
            all(f["ell"] >= -TOL for f in local_profile(v)["finite"].values())
            for v in all_samples))

    # S11–S12 标量退化 = 乘积公式
    add("S11_scalar_kappa_zero", "标量 n=1：κ=0（退化为乘积公式）", True,
        all(abs(local_profile(v)["kappa"]) < TOL for v in SCALARS.values()))
    add("S12_scalar_sum_log_zero", "标量：sum_v log|x|_v = 0（乘积公式）", True,
        all(abs(math.log(abs(float(x.numerator))) - math.log(float(x.denominator)) -
                sum(vp(x.numerator, p) * math.log(p) - vp(x.denominator, p) * math.log(p)
                    for p in set(primes_of(abs(x.numerator))) | set(primes_of(x.denominator)))) < TOL
            for v in SCALARS.values() for x in v))

    # S13–S14 必败见证 A：Archimedean-only 击穿
    w8 = local_profile(WITNESS_FAMILY["8"])
    add("S13_witness_arch_zero", "见证 T=(1/256,1^7)：H_inf=0", 0.0, w8["H_inf"])
    add("S14_witness_kappa_grows", "见证 T=(1/256,1^7)：κ=(1-1/8)·8ln2=4.85203",
        (1 - 1 / 8) * 8 * math.log(2), w8["kappa"])

    # S15 渐近锐性 λ=1：κ/h = 1-1/n
    add("S15_lambda_sharp", "T=(1^7,M)：κ/h=1-1/8=0.875", 0.875,
        local_profile(SHARP_FAMILY["1024"])["kappa_over_h"])

    # S16 均匀分母无亏损
    add("S16_uniform_zero_loss", "T=(1/16)^8 每位达极大 ⇒ κ=0", 0.0,
        local_profile(UNIFORM_8)["kappa"])

    # S17 标量乘次可加 h(cT)≤h(T)+h(c)
    hc = math.log(max(abs(C_SCALE.numerator), C_SCALE.denominator))
    add("S17_scalar_mult_subadditive", "h(cT)≤h(T)+h(c)", True,
        local_profile([C_SCALE * x for x in MIXED_8])["h"] <= local_profile(MIXED_8)["h"] + hc + TOL)
    add("S18_tensor_product_subadditive", "h(T⊗S)≤h(T)+h(S)", True,
        local_profile([x * y for x in MIXED_8 for y in SUB_4])["h"]
        <= local_profile(MIXED_8)["h"] + local_profile(SUB_4)["h"] + TOL)

    # S19 整数张量精确积可加
    N4 = vec("1", "-3", "5", "7")
    N4b = vec("2", "11", "-13", "17")
    prod_h = local_profile([x * y for x in N4 for y in N4b])["h"]
    add("S19_integer_exact_mult", "整数张量 h(T⊗S)=h(T)+h(S)", True,
        abs(prod_h - local_profile(N4)["h"] - local_profile(N4b)["h"]) < TOL)

    # S20 非既约表示虚高（规范化协议必要）：显式整数分子/分母对，避免 Fraction 自动约分
    raw_h = math.log(max(max(2, 2, 2, 2), 4))  # 未约分表示 (N'=(2,2,2,2), D'=4)
    red = vec("1/2", "1", "1", "1")
    add("S20_reduction_protocol", "非既约表示 (2,2,2,2)/4 使 h 虚高 log2，κ=(1-1/4)ln2 不变", True,
        abs(raw_h - local_profile(red)["h"] - math.log(2)) < TOL
        and abs(local_profile(red)["kappa"] - (1 - 1 / 4) * math.log(2)) < TOL)

    # S21–S22 门禁三态
    add("S21_gate_internal_untested", "内部三项齐备无外部收讫 ⇒ UNTESTED",
        "UNTESTED", adelic_height_gate(True, True, True, False))
    add("S22_gate_break", "缺高度构造 ⇒ BREAK", "BREAK",
        adelic_height_gate(False, True, True, True))
    return cases


def build_probes() -> list[dict]:
    probes: list[dict] = []

    # P1 高度定义与局部分解
    p1_cases = []
    for name, vals in [("scalar 12/35", SCALARS["12/35"]), ("MIXED_8", MIXED_8),
                       ("witness 1/16", WITNESS_FAMILY["4"]), ("INTEGER_8", INTEGER_8),
                       ("UNIFORM_8", UNIFORM_8)]:
        d = local_profile(vals)
        p1_cases.append({"name": name, "D": d["D"], "h": round(d["h"], 8),
                         "sum_H": round(d["sum_H"], 8),
                         "decomposition_ok": abs(d["h"] - d["sum_H"]) < TOL})
    probes.append({"probe": "P1_weil_height_decomposition",
                   "verdict": "OK" if all(c["decomposition_ok"] for c in p1_cases) else "FAIL",
                   "interpretation": "h(T)=log max(||N||_inf,D)=sum_v H_v(T)，TOE 侧全局高度精确可算",
                   "cases": p1_cases})

    # P2 主预算不等式与锐性
    p2_cases = []
    for name, vals in [("scalar 12/35", SCALARS["12/35"]), ("MIXED_8", MIXED_8),
                       ("witness 1/256", WITNESS_FAMILY["8"]),
                       ("sharp 1024", SHARP_FAMILY["1024"]), ("UNIFORM_8", UNIFORM_8)]:
        d = local_profile(vals)
        p2_cases.append({"name": name, "h": round(d["h"], 8), "kappa": round(d["kappa"], 8),
                         "ratio": round(d["kappa_over_h"], 8),
                         "closed_lambda1": d["kappa"] <= d["h"] + TOL})
    sharp = local_profile(SHARP_FAMILY["1024"])
    p2_ok = all(c["closed_lambda1"] for c in p2_cases) and abs(sharp["kappa_over_h"] - 0.875) < TOL
    probes.append({"probe": "P2_local_deficit_budget",
                   "verdict": "OK" if p2_ok else "FAIL",
                   "interpretation": "κ=sum_v(H_v-EP_v) ≤ 1·h(T)；λ=1 渐近锐（κ/h→1-1/n=0.875）",
                   "cases": p2_cases})

    # P3 标量退化 = 乘积公式
    p3_cases = []
    for name, vals in SCALARS.items():
        d = local_profile(vals)
        p3_cases.append({"scalar": name, "h": round(d["h"], 8), "kappa": round(d["kappa"], 8),
                         "product_formula_degenerate": abs(d["kappa"]) < TOL})
    probes.append({"probe": "P3_scalar_product_formula_limit",
                   "verdict": "OK" if all(c["product_formula_degenerate"] for c in p3_cases) else "FAIL",
                   "interpretation": "标量 n=1 时每位局部参考=期望定价，κ=0，退化为经典乘积公式；张量 n≥2 一般 κ>0",
                   "cases": p3_cases})

    # P4 必败见证 A：Archimedean-only 击穿
    p4_cases = []
    for a, vals in WITNESS_FAMILY.items():
        d = local_profile(vals)
        expected = (1 - 1 / 8) * int(a) * math.log(2)
        p4_cases.append({"a": int(a), "D": d["D"], "H_inf": round(d["H_inf"], 8),
                         "kappa": round(d["kappa"], 8), "h": round(d["h"], 8),
                         "arch_only_budget_fails": d["H_inf"] < TOL and d["kappa"] > TOL,
                         "closed_by_weil_height": d["kappa"] <= d["h"] + TOL,
                         "kappa_formula_ok": abs(d["kappa"] - expected) < TOL})
    p4_ok = all(c["arch_only_budget_fails"] and c["closed_by_weil_height"]
                and c["kappa_formula_ok"] for c in p4_cases)
    probes.append({"probe": "P4_archimedean_only_must_fail",
                   "verdict": "OK" if p4_ok else "FAIL",
                   "interpretation": "必败句：只用 Archimedean 高度闭合全位置亏损 → 现假（H_inf=0 而 κ=(1-1/n)a ln2→∞）；完整 Weil 高度闭合",
                   "cases": p4_cases})

    # P5 规范化协议与次可加性
    raw_h = math.log(max(max(2, 2, 2, 2), 4))  # 未约分 (N'=(2,2,2,2), D'=4) 的原始高度
    red = local_profile(vec("1/2", "1", "1", "1"))
    inflated = raw_h - red["h"]
    hc = math.log(max(abs(C_SCALE.numerator), C_SCALE.denominator))
    hcT = local_profile([C_SCALE * x for x in MIXED_8])["h"]
    hT = local_profile(MIXED_8)["h"]
    hS = local_profile(SUB_4)["h"]
    hTS = local_profile([x * y for x in MIXED_8 for y in SUB_4])["h"]
    p5_cases = {
        "nonreduced_height": round(raw_h, 8),
        "reduced_height": round(red["h"], 8),
        "inflation": round(inflated, 8),
        "kappa_reduced": round(red["kappa"], 8),
        "kappa_from_local_values": round((1 - 1 / 4) * math.log(2), 8),
        "kappa_unchanged": abs(red["kappa"] - (1 - 1 / 4) * math.log(2)) < TOL,
        "scalar_mult_subadditive": hcT <= hT + hc + TOL,
        "tensor_product_subadditive": hTS <= hT + hS + TOL,
    }
    p5_ok = p5_cases["kappa_unchanged"] and p5_cases["scalar_mult_subadditive"] \
        and p5_cases["tensor_product_subadditive"] and abs(inflated - math.log(2)) < TOL
    probes.append({"probe": "P5_normalization_and_subadditivity",
                   "verdict": "OK" if p5_ok else "FAIL",
                   "interpretation": "须声明既约清分母协议：未约分表示使 h 虚高 log g 而 κ 不变；h 满足标量乘与张量积次可加",
                   "cases": p5_cases})
    return probes


def build_core() -> tuple[dict, list[dict], list[dict]]:
    selftest, probes = build_selftest_cases(), build_probes()
    core = {
        "schema": "adelic-height-v1",
        "triple": {
            "functional": "h(T)=log max(||N||_inf,D), N/D reduced; kappa=sum_v(H_v-EP_v)",
            "normalization_protocol": "ADELIC-PROTO-08 (reduced clear-denominator, n_v=1 over M_Q)",
            "error_model": "local deficit budget kappa<=lambda*h(T), lambda=1",
        },
        "definition": {
            "H_v(T)": "log max(1, max_alpha |T_alpha|_v)",
            "EP_v(T)": "(1/n) sum_alpha log^+ |T_alpha|_v",
            "ell_v(T)": "H_v(T) - EP_v(T) >= 0",
            "h(T)": "sum_v H_v(T) = log max(||N||_inf, D)",
            "kappa(T)": "sum_v ell_v(T) = h(T) - sum_v EP_v(T)",
        },
        "must_fail_sentence": "「仅用 Archimedean 高度 H_inf 即可闭合全位置亏损」→ 现假",
        "scalar_limit": "n=1 ⇒ kappa=0（经典乘积公式退化）",
        "gate_internal": adelic_height_gate(True, True, True, False),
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
    parser = argparse.ArgumentParser(description="ADELIC-PROTO-08 TOE 侧高度预算探测器")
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
    command = "python framework/adelic_height_probe.py --generated-at %s" % generated_at
    report = build_report(generated_at, command, ".")
    if args.json:
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"summary": report["summary"], "core_sha256": report["core_sha256"]}, ensure_ascii=False))
    return 0 if report["summary"]["all_green"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
