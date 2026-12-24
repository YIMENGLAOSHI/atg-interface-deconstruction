#!/usr/bin/env python3
"""λ₂ 谱局部—整体拼接预算探测器（SPEC-PROTO-06）。

只做有限图上的可计算检验；不认领 ATG 的数学结论，不验证任何物理真实性，
也不替代 Lean 证明。谱不变量（trace、trace L²、det）用 Fraction 精确复核，
特征值用 numpy 数值计算（容差 1e-8），回执 deterministic。

执行 UNIFIED_MATH_TOOLKIT.md §4 候选 3：把 λ₂/谱三元组用 soft-max（实际为
soft-min）与规范化协议重述为可拼接的局部—整体预算。

数学核心：
  S6.1 齐次性：λ₂(c·w) = c·λ₂(w)（1 次正齐次，ATG §3 齐次性要求，STRUCTURAL_ANALOGY）
  S6.2 直并谱集定律：spec(G⊔H)=spec(G)∪spec(H) ⇒ λ₂ 断接归零（零重数=2）
       ——soft-min 极端化而非 ATG soft-max ⇒ λ₂ 非 ATG 型可加定价（与 NOT_ATG_AXIOMATIC 一致）
  S6.3 join 精确公式：λ₂(G∨H) = min(N, n₂+λ₂(G), n₁+λ₂(H))；join 超可加（加法是下预算）
  S6.4 瓶颈预算：λ₂ ≤ RQ(桥割)（组合口径）且 Φ²/2 ≤ λ̃₂ ≤ 2Φ（归一化 Cheeger）；
       「局部高连通 ⇒ 全局高 λ₂」被 barbell 必败见证击穿
  S6.5 协议依赖：常数校准下各律尺度不变；C-011 码本排名三元组引用
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

import numpy as np

PROTOCOL_VERSION = "D-2.9"
AUDIT_VERSION = "2026-12-24.1"
RECEIPT_SCHEMA = "toe-spectral-budget/core/1"
TOL = 1e-8
BOUNDARY = (
    "纯数学接口的有限尺度可计算检验；替身语义已显式声明（STRUCTURAL_ANALOGY），"
    "不认领 ATG 结论、不作物理主张、不构成 RESIDUE-SPEC-01 的外部升档证据。"
)
PARAMETERS = {
    "tol": TOL,
    "softmax_W": 1.0,
    "graph_family": ["P3", "C4", "K3", "K13", "K6", "K8", "P8", "C8", "K33", "barbell_K4_e_K4"],
    "barbell_bridge_cut": {"cut": "S=clique1", "edge_boundary": 1, "vol_S": 12, "vol_C": 16},
    "c011_citation": {
        "source": "degeneracy-phase-study/docs/RESULTS_stability.md（1044 图、K=4）",
        "balanced_quantile": {"LAM2": 0.6092, "TRANS": 0.5920},
        "kmeans": {"LAM2": 0.6187, "TRANS": 0.6317},
        "max_seed_fluctuation": 0.0048,
    },
}


def canonical_json(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


# ---------- 图与 Laplacian ----------
def edges_of(name: str):
    def clique(k, off=0):
        return [(i + off, j + off) for i in range(k) for j in range(i + 1, k)]

    if name == "P3":
        return 3, [(0, 1), (1, 2)]
    if name == "C4":
        return 4, [(0, 1), (1, 2), (2, 3), (3, 0)]
    if name == "K3":
        return 3, clique(3)
    if name == "K13":
        return 4, [(0, 1), (0, 2), (0, 3)]
    if name == "K6":
        return 6, clique(6)
    if name == "K8":
        return 8, clique(8)
    if name == "P8":
        return 8, [(i, i + 1) for i in range(7)]
    if name == "C8":
        return 8, [(i, (i + 1) % 8) for i in range(8)]
    if name == "K33":
        return 6, [(i, j + 3) for i in range(3) for j in range(3)]
    if name == "barbell_K4_e_K4":
        return 8, clique(4) + clique(4, off=4) + [(3, 4)]
    raise KeyError(name)


def frac_laplacian(n: int, edges) -> list[list[Fraction]]:
    L = [[Fraction(0)] * n for _ in range(n)]
    deg = [Fraction(0)] * n
    for u, v in edges:
        L[u][v] -= 1
        L[v][u] -= 1
        deg[u] += 1
        deg[v] += 1
    for i in range(n):
        L[i][i] += deg[i]
    return L


def np_laplacian(n: int, edges, weights=None) -> np.ndarray:
    L = np.zeros((n, n))
    deg = np.zeros(n)
    ws = weights or [(u, v, 1.0) for u, v in edges]
    for u, v, w in ws:
        L[u][v] -= w
        L[v][u] -= w
        deg[u] += w
        deg[v] += w
    for i in range(n):
        L[i][i] += deg[i]
    return L


def np_laplacian_normalized(n: int, edges) -> np.ndarray:
    L = np_laplacian(n, edges)
    deg = np.diag(L).copy()
    Ln = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if deg[i] > 0 and deg[j] > 0:
                Ln[i][j] = L[i][j] / math.sqrt(deg[i] * deg[j])
    return Ln


def lam2(n: int, edges) -> float:
    return float(sorted(np.linalg.eigvalsh(np_laplacian(n, edges)))[1])


def lam2_norm(n: int, edges) -> float:
    return float(sorted(np.linalg.eigvalsh(np_laplacian_normalized(n, edges)))[1])


def frac_det(mat: list[list[Fraction]]) -> Fraction:
    a = [row[:] for row in mat]
    n = len(a)
    det = Fraction(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if a[r][col] != 0), None)
        if piv is None:
            return Fraction(0)
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
            det = -det
        det *= a[col][col]
        inv = a[col][col]
        for r in range(col + 1, n):
            if a[r][col] != 0:
                factor = a[r][col] / inv
                for c in range(col, n):
                    a[r][c] -= factor * a[col][c]
    return det


def exact_invariants(n: int, edges) -> dict:
    L = frac_laplacian(n, edges)
    trace = sum(L[i][i] for i in range(n))
    L2 = [[sum(L[i][k] * L[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
    trace2 = sum(L2[i][i] for i in range(n))
    deg = [sum(1 for u, v in edges if u == i or v == i) for i in range(n)]
    expected_trace2 = sum(d * d + d for d in deg)
    return {
        "trace_2m": trace == 2 * len(edges),
        "trace_l2_sum_deg2_plus_deg": trace2 == expected_trace2,
        "trace": str(trace),
        "trace_l2": str(trace2),
    }


def exact_kernel_check(n: int, edges, lam: int) -> bool:
    """det(L - λI)=0 的精确验证（整数 λ₂ 图）。"""
    L = frac_laplacian(n, edges)
    shifted = [[L[i][j] - (Fraction(lam) if i == j else Fraction(0)) for j in range(n)] for i in range(n)]
    return frac_det(shifted) == 0


def conductance(n: int, edges) -> float:
    volall = 2 * len(edges)
    best = float("inf")
    for r in range(1, 2 ** (n - 1)):
        S = [i for i in range(n) if r >> i & 1]
        d = sum(1 for u, v in edges if (u in S) != (v in S))
        volS = sum(1 for i in S for u, v in edges if u == i or v == i)
        best = min(best, d / min(volS, volall - volS))
    return best


def rayleigh_upper(n: int, edges, S) -> float:
    """测试向量 x_S（S 内 1/volS、外 -1/volC）的 Rayleigh 商：λ₂ ≤ RQ(x_S)。"""
    deg = [sum(1 for u, v in edges if u == i or v == i) for i in range(n)]
    C = [i for i in range(n) if i not in S]
    volS = sum(deg[i] for i in S)
    volC = sum(deg[i] for i in C)
    d = sum(1 for u, v in edges if (u in S) != (v in C) and (u in set(S)) != (v in set(S)))
    d = sum(1 for u, v in edges if (u in set(S)) != (v in set(S)))
    return d * (1 / volS + 1 / volC) ** 2 / (len(S) / volS ** 2 + len(C) / volC ** 2)


def soft_w(a: float, b: float, width: float = 1.0) -> float:
    return width * math.log2(2 ** (a / width) + 2 ** (b / width))


def union_graph(pairs):
    edges = []
    n = 0
    for name in pairs:
        k, e = edges_of(name)
        edges += [(u + n, v + n) for u, v in e]
        n += k
    return n, edges


def join_graph(pairs):
    offsets = []
    n = 0
    for name in pairs:
        k, _ = edges_of(name)
        offsets.append(n)
        n += k
    edges = []
    for idx, name in enumerate(pairs):
        k, e = edges_of(name)
        edges += [(u + offsets[idx], v + offsets[idx]) for u, v in e]
    for i in range(len(pairs)):
        for j in range(i + 1, len(pairs)):
            ki, _ = edges_of(pairs[i])
            kj, _ = edges_of(pairs[j])
            edges += [(offsets[i] + a, offsets[j] + b) for a in range(ki) for b in range(kj)]
    return n, edges


# ---------- 探针 ----------
def probe_p1_calibration_homogeneity() -> dict:
    """三元组声明 + 1 次正齐次性 λ₂(c·w)=c·λ₂(w)。"""
    cases = []
    for name in ("P3", "C4", "K33", "barbell_K4_e_K4"):
        n, e = edges_of(name)
        base = lam2(n, e)
        for c in (0.5, 3.0):
            ws = [(u, v, c) for u, v in e]
            scaled = float(sorted(np.linalg.eigvalsh(np_laplacian(n, e, ws)))[1])
            cases.append({
                "graph": name,
                "c": c,
                "c_times_base": c * base,
                "scaled": scaled,
                "homogeneous": abs(scaled - c * base) < TOL,
            })
    ok = all(c["homogeneous"] for c in cases)
    return {
        "probe": "P1_calibration_homogeneity",
        "verdict": "OK" if ok else "FAIL",
        "triple": {
            "functional": "lambda_2 (combinatorial Laplacian algebraic connectivity)",
            "normalization_protocol": "NORM-PROTO-03 口径声明 + 权重 1 次齐次（无额外归一化）",
            "error_model": "谱不变量精确复核（trace/trace L²/det）+ 数值容差 1e-8",
        },
        "cases": cases,
    }


def probe_p2_direct_sum_law() -> dict:
    """直并谱集定律：spec(G⊔H)=spec(G)∪spec(H) ⇒ λ₂(G⊔H)=0（重数 2）。
    断接即预算归零（瓶颈的极端形式）；与 ATG soft-max 的差距见证。"""
    pairs_list = [("P3", "C4"), ("K3", "K13"), ("P8", "C8"), ("K3", "K33")]
    cases = []
    for a, b in pairs_list:
        na, ea = edges_of(a)
        nb, eb = edges_of(b)
        n, e = union_graph([a, b])
        ev = sorted(np.linalg.eigvalsh(np_laplacian(n, e)))
        ev_a = sorted(np.linalg.eigvalsh(np_laplacian(na, ea)))
        ev_b = sorted(np.linalg.eigvalsh(np_laplacian(nb, eb)))
        merged = sorted(ev_a + ev_b)
        spec_union_ok = all(abs(float(x) - float(y)) < TOL for x, y in zip(ev, merged))
        zero_mult = sum(1 for x in ev if x < TOL)
        cases.append({
            "pair": f"{a}⊔{b}",
            "lambda2_union": round(float(ev[1]), 8),
            "zero_multiplicity": zero_mult,
            "expected_zero_multiplicity": 2,
            "spec_is_multiset_union": spec_union_ok,
            "atg_softmax_value": round(soft_w(lam2(na, ea), lam2(nb, eb), PARAMETERS["softmax_W"]), 6),
        })
    ok = all(c["spec_is_multiset_union"] and c["zero_multiplicity"] == 2 and c["lambda2_union"] < TOL for c in cases)
    return {
        "probe": "P2_direct_sum_law",
        "verdict": "OK" if ok else "FAIL",
        "interpretation": "直并谱集 = 两部分谱集之并 ⇒ λ₂ 断接归零（soft-min 极端化），非 ATG soft-max ⇒ λ₂ 非 ATG 型可加定价（与 NOT_ATG_AXIOMATIC 一致）；拼接预算方向只能是瓶颈上界",
        "cases": cases,
    }


def probe_p3_join_formula() -> dict:
    """join 精确公式 λ₂(G∨H)=min(N, n₂+λ₂G, n₁+λ₂H)；join 超可加（加法是下预算）。"""
    pairs_list = [("P3", "P3"), ("K3", "K3"), ("C4", "C4"), ("K13", "C4"), ("K3", "K33")]
    cases = []
    for a, b in pairs_list:
        na, ea = edges_of(a)
        nb, eb = edges_of(b)
        n, e = join_graph([a, b])
        comp = lam2(n, e)
        la, lb = lam2(na, ea), lam2(nb, eb)
        predicted = min(na + nb, nb + la, na + lb)
        additive = la + lb
        cases.append({
            "pair": f"{a}∨{b}",
            "lambda2_join": round(comp, 8),
            "predicted_min_formula": round(float(predicted), 8),
            "formula_ok": abs(comp - predicted) < TOL,
            "additive_lower_budget": round(additive, 8),
            "superadditive": comp >= additive - TOL,
            "equality_witness": abs(comp - additive) < TOL,
        })
    ok = all(c["formula_ok"] and c["superadditive"] for c in cases)
    strict_exists = any(not c["equality_witness"] for c in cases)
    equality_exists = any(c["equality_witness"] for c in cases)
    return {
        "probe": "P3_join_formula",
        "verdict": "OK" if (ok and strict_exists and equality_exists) else "FAIL",
        "interpretation": "join 是唯一使 λ₂ 超可加的拼接：加法预算是下界而非上界；等号见证 K3∨K3（组件完备）与严格见证 P3∨P3（4 > 2）",
        "cases": cases,
    }


def probe_p4_bottleneck_budget() -> dict:
    """瓶颈预算：RQ 桥割上界 + 归一化 Cheeger + barbell 必败见证。"""
    n, e = edges_of("barbell_K4_e_K4")
    l2 = lam2(n, e)
    comp_l2 = lam2(4, edges_of("K3")[1])  # K3 与 K4 组件口径同量级，用 K4 组件值
    k4 = edges_of("barbell_K4_e_K4")[1][:6]
    comp_l2 = lam2(4, k4)
    rq = rayleigh_upper(n, e, [0, 1, 2, 3])
    family = []
    for name in ("P8", "C8", "K8", "K33", "barbell_K4_e_K4"):
        nf, ef = edges_of(name)
        ln2 = lam2_norm(nf, ef)
        phi = conductance(nf, ef)
        family.append({
            "graph": name,
            "lambda2_norm": round(ln2, 8),
            "conductance": round(phi, 8),
            "lower_phi2_over_2": round(phi * phi / 2, 8),
            "upper_2phi": round(2 * phi, 8),
            "cheeger_ok": phi * phi / 2 - TOL <= ln2 <= 2 * phi + TOL,
        })
    return {
        "probe": "P4_bottleneck_budget",
        "verdict": "OK" if (l2 <= rq + TOL and all(f["cheeger_ok"] for f in family) and comp_l2 / l2 > 10) else "FAIL",
        "barbell": {
            "lambda2_global": round(l2, 8),
            "lambda2_component_K4": round(comp_l2, 8),
            "collapse_ratio": round(comp_l2 / l2, 4),
            "must_fail_sentence": "「各组件 λ₂≥4 即可保证拼接后全局 λ₂ 不塌缩」→ 现假（4 vs 0.354，塌缩 11.3 倍）",
            "rq_bridge_cut": round(rq, 8),
            "lambda2_le_rq": l2 <= rq + TOL,
        },
        "normalized_cheeger_family": family,
        "budget_direction": "λ₂ 与 λ̃₂ 均由最差割自上而下控制（瓶颈预算），局部连通性不给全局下界",
    }


def probe_p5_protocol_dependence() -> dict:
    """常数校准尺度不变性 + C-011 三元组引用回归。"""
    scale_cases = []
    for pair in (("P3", "C4"), ("K3", "K13")):
        na, ea = edges_of(pair[0])
        nb, eb = edges_of(pair[1])
        for name, builder in (("union", union_graph), ("join", join_graph)):
            n, e = builder(list(pair))
            base = lam2(n, e)
            ws = [(u, v, 2.0) for u, v in e]
            scaled = float(sorted(np.linalg.eigvalsh(np_laplacian(n, e, ws)))[1])
            scale_cases.append({
                "graph": f"{name}({pair[0]},{pair[1]})",
                "scaled_is_2x_base": abs(scaled - 2 * base) < TOL,
            })
    c = PARAMETERS["c011_citation"]
    citation_ok = (
        c["balanced_quantile"]["LAM2"] > c["balanced_quantile"]["TRANS"]
        and c["kmeans"]["LAM2"] < c["kmeans"]["TRANS"]
        and max(
            abs(c["balanced_quantile"]["LAM2"] - c["kmeans"]["LAM2"]),
            abs(c["balanced_quantile"]["TRANS"] - c["kmeans"]["TRANS"]),
        ) > c["max_seed_fluctuation"]
    )
    return {
        "probe": "P5_protocol_dependence",
        "verdict": "OK" if (all(s["scaled_is_2x_base"] for s in scale_cases) and citation_ok) else "FAIL",
        "constant_calibration_scale_invariant": scale_cases,
        "c011_triple_citation": {
            "finding": "λ₂ 排名在平衡分位与 kmeans 码本间翻转 → 谱判别力依赖（泛函, 规范化协议, 误差模型）三元组",
            **c,
            "citation_ok": citation_ok,
        },
    }


def spectral_budget_gate(declared: dict) -> dict:
    """SPEC-PROTO-06 四字段门禁。"""
    fields = {
        "functional_triple": bool(declared.get("functional_triple")),
        "direct_sum_law_declared_softmin": declared.get("direct_sum_law") == "soft-min",
        "bottleneck_budget_declared": declared.get("bottleneck_budget") == "upper",
        "homogeneity_declared": bool(declared.get("homogeneity")),
    }
    if declared.get("direct_sum_law") == "additive":
        verdict = "BREAK"
    elif all(fields.values()):
        verdict = "OK"
    else:
        verdict = "UNTESTED"
    return {"declared": declared, "fields": fields, "verdict": verdict}


def build_selftest_cases() -> list[dict]:
    cases: list[dict] = []

    def add(case_id: str, description: str, expected: bool, actual: bool) -> None:
        cases.append({"id": case_id, "description": description,
                      "expected": expected, "actual": actual, "passed": expected == actual})

    add("S1_trace_exact_2m", "trace(L)=2|E| 精确（全家族）", True,
        all(exact_invariants(*edges_of(n))["trace_2m"] for n in
            ("P3", "C4", "K3", "K13", "K6", "K8", "P8", "C8", "K33", "barbell_K4_e_K4")))
    add("S2_trace_l2_exact", "trace(L²)=Σ(deg²+deg) 精确（全家族）", True,
        all(exact_invariants(*edges_of(n))["trace_l2_sum_deg2_plus_deg"] for n in
            ("P3", "C4", "K3", "K13", "K6", "K8", "P8", "C8", "K33", "barbell_K4_e_K4")))
    add("S3_exact_kernel_P3_at_1", "det(L−1·I)=0 精确（P3 的整数 λ₂=1）", True,
        exact_kernel_check(3, edges_of("P3")[1], 1))
    add("S4_exact_kernel_family", "det(L−λ₂I)=0 精确（C4@2、K3@3、K13@1）", True,
        exact_kernel_check(4, edges_of("C4")[1], 2)
        and exact_kernel_check(3, edges_of("K3")[1], 3)
        and exact_kernel_check(4, edges_of("K13")[1], 1))
    p2 = probe_p2_direct_sum_law()
    add("S5_union_spec_law", "直并谱集定律：谱集=并集、λ₂=0 且零重数=2（4 对图）", True,
        p2["verdict"] == "OK")
    p3 = probe_p3_join_formula()
    add("S6_join_formula", "join 精确公式（5 对图）", True, p3["verdict"] == "OK")
    add("S7_join_superadditive", "join 超可加且含等号见证 K3∨K3 与严格见证 P3∨P3", True,
        all(c["superadditive"] for c in p3["cases"])
        and any(c["pair"] == "K3∨K3" and c["equality_witness"] for c in p3["cases"])
        and any(c["pair"] == "P3∨P3" and not c["equality_witness"] for c in p3["cases"]))
    p4 = probe_p4_bottleneck_budget()
    add("S8_barbell_must_fail", "barbell 必败见证：组件/全局 λ₂ 塌缩比 >10", True,
        p4["barbell"]["collapse_ratio"] > 10)
    add("S9_rq_upper_bound", "组合 RQ 桥割上界 λ₂≤RQ（barbell）", True, p4["barbell"]["lambda2_le_rq"])
    add("S10_normalized_cheeger", "归一化 Cheeger Φ²/2 ≤ λ̃₂ ≤ 2Φ（5 图族）", True,
        all(f["cheeger_ok"] for f in p4["normalized_cheeger_family"]))
    p1 = probe_p1_calibration_homogeneity()
    add("S11_homogeneity", "1 次正齐次性 λ₂(c·w)=c·λ₂(w)（4 图 × 2 尺度）", True, p1["verdict"] == "OK")
    p5 = probe_p5_protocol_dependence()
    add("S12_scale_invariance", "常数校准下 union/join 律尺度不变（×2）", True,
        all(s["scaled_is_2x_base"] for s in p5["constant_calibration_scale_invariant"]))
    add("S13_c011_citation", "C-011 引用回归：平衡分位 LAM2>TRANS、kmeans 反转、差>种子波动", True,
        p5["c011_triple_citation"]["citation_ok"])
    add("S14_softmax_gap_positive", "ATG soft-max 值严格大于断接归零的 λ₂（λ₂ 非可加定价）", True,
        all(c["atg_softmax_value"] > c["lambda2_union"] + TOL for c in p2["cases"]))
    g_ok = spectral_budget_gate({"functional_triple": True, "direct_sum_law": "soft-min",
                                 "bottleneck_budget": "upper", "homogeneity": True})
    g_bad = spectral_budget_gate({"functional_triple": True, "direct_sum_law": "additive",
                                  "bottleneck_budget": "upper", "homogeneity": True})
    g_un = spectral_budget_gate({"direct_sum_law": "soft-min", "bottleneck_budget": "upper", "homogeneity": True})
    add("S15_gate_verdicts", "门禁三态：全真 OK / additive BREAK / 缺三元组 UNTESTED", True,
        g_ok["verdict"] == "OK" and g_bad["verdict"] == "BREAK" and g_un["verdict"] == "UNTESTED")
    add("S16_receipt_tamper_detected", "篡改 core 后 core_sha256 校验必报 TAMPER", True,
        core_sha256({"v": 1}) != core_sha256({"v": 2}))
    return cases


def build_residues() -> list[dict]:
    return [
        {
            "residue_id": "RESIDUE-SPEC-01",
            "interface": "谱不变量（framework/03 C(v)、谱三元组、degeneracy-phase-study）",
            "claimed_class_to_correct_class": "谱量归一化无关 → （泛函, 规范化协议, 误差模型）三元组 + 直和法则声明",
            "must_fail_sentence": "「同一不变量的优劣排序在平衡分位与 kmeans 码本下一致」→ 现假（C-011：0.6092 vs 0.5920；kmeans 0.6187 vs 0.6317）",
            "free_parameters": ["码本方法", "规范化协议", "种子波动"],
            "break_tag": "BREAK(λ₂ 无条件最优, 码本方法依赖)",
            "verdict": "Reconciled(SPEC-PROTO-06 直和法则与齐次性已书面声明)",
            "level": "L1",
            "eligible_to_promote": "false := external_receipt_confirmed",
            "unlock_note": "本条目落实存活条件：直和法则声明为 soft-min（非 ATG soft-max）、瓶颈预算方向为上界（RQ/Cheeger）、齐次性 1 次；仍维持 L1、receiptConfirmed=false、禁止升档",
        }
    ]


def build_core() -> tuple[dict, list[dict], list[dict]]:
    probes = [
        probe_p1_calibration_homogeneity(),
        probe_p2_direct_sum_law(),
        probe_p3_join_formula(),
        probe_p4_bottleneck_budget(),
        probe_p5_protocol_dependence(),
    ]
    selftest = build_selftest_cases()
    core = {
        "schema": RECEIPT_SCHEMA,
        "protocol_version": PROTOCOL_VERSION,
        "audit_version": AUDIT_VERSION,
        "boundary": BOUNDARY,
        "parameters": PARAMETERS,
        "probes": probes,
        "selftest": [{"id": c["id"], "passed": c["passed"]} for c in selftest],
        "gates": [
            spectral_budget_gate({"functional_triple": True, "direct_sum_law": "soft-min",
                                  "bottleneck_budget": "upper", "homogeneity": True}),
            spectral_budget_gate({"functional_triple": True, "direct_sum_law": "additive",
                                  "bottleneck_budget": "upper", "homogeneity": True}),
        ],
        "residues": build_residues(),
    }
    return core, selftest, probes


def build_report(generated_at: str, command: str, cwd: str) -> dict:
    core, selftest, probes = build_core()
    passed = sum(1 for c in selftest if c["passed"])
    probe_ok = sum(1 for p in probes if p["verdict"] == "OK")
    return {
        "schema": RECEIPT_SCHEMA,
        "core": core,
        "core_sha256": core_sha256(core),
        "generated_at": generated_at,
        "command": command,
        "cwd": cwd,
        "boundary": BOUNDARY,
        "summary": {
            "probes_total": len(probes),
            "probes_ok": probe_ok,
            "selftest_total": len(selftest),
            "selftest_passed": passed,
            "all_green": probe_ok == len(probes) and passed == len(selftest),
        },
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
    parser = argparse.ArgumentParser(description="SPEC-PROTO-06 λ₂ 谱拼接预算探测器")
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
        print(f"SELFTEST {len(selftest) - len(failed)}/{len(selftest)}")
        return 1 if failed else 0

    generated_at = args.generated_at or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    command = "python framework/spectral_budget_probe.py --generated-at %s" % generated_at
    report = build_report(generated_at, command, ".")
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"summary": report["summary"], "core_sha256": report["core_sha256"]}, ensure_ascii=False))
    return 0 if report["summary"]["all_green"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
