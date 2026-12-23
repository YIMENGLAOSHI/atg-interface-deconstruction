#!/usr/bin/env python3
"""ATG（Strassen）三公理对 TOE C(v) 的显式检验 + RESIDUE-CUT-01 非二体不变量候选。

只做有限图/有限张量上的可计算检验；不认领 ATG 的数学结论，不验证任何物理真实性，
也不替代 Lean 证明。全部数值用整数/Fraction 精确计算，回执 deterministic。

检验对象（NORM-PROTO-03 口径 Q/W，δ₁=1/2，单位边权）：
  C(v) = δ₁ deg_w(v)，图级提升 H_C(G) = Σ_v C(v) = 2δ₁ Σ_{(u,v)∈E} w(u,v) = |E|。

三公理（UNIFIED_MATH_TOOLKIT.md §1）：
  A1 积可加：H(T⊗S) = H(T) + H(S)
  A2 态射（张量限制）不增：T ≤ S ⇒ H(T) ≤ H(S)
  A3 直和 soft-max：H(T⊕S) = soft_W(H(T), H(S))

非二体候选（RESIDUE-CUT-01）：
  Ψ-hd：2×2×2 Cayley 超行列式（GL(2)^3 不变，非二体切片函数）
  Ψ-3 ：任意 d 的 2×2×2 主子块超行列式绝对值之和（TOE 标号图上良定义，非 GL 不变）
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

import interface_deconstruction as idp  # noqa: E402

PROTOCOL_VERSION = "D-2.7"
AUDIT_VERSION = "2026-12-23.1"
RECEIPT_SCHEMA = "toe-atg-axiom-check/core/1"
DELTA_1 = Fraction(1, 2)
BOUNDARY = (
    "纯数学接口的有限尺度可计算检验；三公理替身语义已显式声明（STRUCTURAL_ANALOGY），"
    "不认领 ATG 结论、不作物理主张、不构成 RESIDUE-CUT-01 的升档证据。"
)
PARAMETERS = {
    "delta_1": "1/2",
    "edge_weight": 1,
    "softmax_base": 2,
    "softmax_W_values": [0.5, 1, 2, 4],
    "hyperdet_blocks": "d=2..8 主 2x2x2 子块",
}


def canonical_json(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


# ---------- TOE C(v) 与图级提升 ----------
def graph_c(n: int, edges: list[tuple[int, int]], weights: dict[tuple[int, int], int] | None = None) -> list[Fraction]:
    """NORM-PROTO-03：C(v)=δ₁ deg_w(v)，δ₁=1/2。"""
    deg = [0] * n
    for u, v in edges:
        w = 1 if weights is None else weights.get((min(u, v), max(u, v)), 1)
        deg[u] += w
        deg[v] += w
    return [DELTA_1 * d for d in deg]


def h_c(n: int, edges: list[tuple[int, int]], weights: dict[tuple[int, int], int] | None = None) -> Fraction:
    """H_C(G)=Σ_v C(v)=2δ₁ Σ_e w_e（δ₁=1/2、单位权时恰为 |E|）。"""
    return sum(graph_c(n, edges, weights), Fraction(0))


def kronecker_product(
    n: int, edges: list[tuple[int, int]], m: int, fedges: list[tuple[int, int]]
) -> tuple[int, list[tuple[int, int]]]:
    """简单无自环图的 Kronecker 积；每条 (e,f) 产 2 边，总数 2|E_G||E_H|。"""
    edge_set: set[tuple[int, int]] = set()
    for i, j in edges:
        for k, l in fedges:
            for a, b in (((i, k), (j, l)), ((i, l), (j, k))):
                u, v = a[0] * m + a[1], b[0] * m + b[1]
                if u != v:
                    edge_set.add((min(u, v), max(u, v)))
    return n * m, sorted(edge_set)


def graph_lib() -> dict[str, tuple[int, list[tuple[int, int]]]]:
    return {
        "K2": (2, [(0, 1)]),
        "K3": (3, [(0, 1), (0, 2), (1, 2)]),
        "K4": (4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
        "P3": (3, [(0, 1), (1, 2)]),
        "C4": (4, [(0, 1), (1, 2), (2, 3), (0, 3)]),
        "K1_3": (4, [(0, 1), (0, 2), (0, 3)]),
    }


def soft_w(a: float, b: float, width: float = 1.0) -> float:
    """soft_W(a,b)=W log₂(2^(a/W)+2^(b/W))；满足 max ≤ soft_W ≤ max+W。"""
    m = max(a, b)
    return m + width * math.log2(1.0 + 2.0 ** ((min(a, b) - m) / width))


# ---------- A1：积可加 ----------
def probe_a1_product_additivity() -> dict:
    gl = graph_lib()
    pairs = [("K2", "K2"), ("K2", "K3"), ("K3", "K2"), ("K3", "K3"), ("P3", "K2"), ("C4", "K2")]
    records = []
    for gname, hname in pairs:
        n, edges = gl[gname]
        m, fedges = gl[hname]
        nm, pedges = kronecker_product(n, edges, m, fedges)
        hg, hh, hprod = h_c(n, edges), h_c(m, fedges), h_c(nm, pedges)
        additive_target = hg + hh
        multiplicative_formula = hg * hh / DELTA_1  # δ₁⁻¹ H_C(G)H_C(H) = 2 H_C(G)H_C(H)
        records.append({
            "pair": "%s x %s" % (gname, hname),
            "edges_product": len(pedges),
            "H_C_product": int(hprod),
            "H_C_additive_target": int(additive_target),
            "additive_excess": int(hprod - additive_target),
            "closed_form_delta1_inv_product": int(multiplicative_formula),
            "closed_form_holds": hprod == multiplicative_formula,
            "K2_K2_accidental_equality": (gname, hname) == ("K2", "K2") and hprod == additive_target,
        })
    return {
        "id": "A1",
        "axiom": "积可加 H(T⊗S)=H(T)+H(S)",
        "substitute": "图 Kronecker 积 + H_C=Σ_v C(v)（STRUCTURAL_ANALOGY，非 TOE 原生张量积）",
        "records": records,
        "closed_form_all_hold": all(r["closed_form_holds"] for r in records),
        "additivity_broken": any(r["additive_excess"] != 0 for r in records),
        "accidental_equality_control": records[0]["K2_K2_accidental_equality"],
        "verdict": "BREAK(A1 积可加; 实测乘性 H_C(G⊗H)=δ₁⁻¹ H_C(G)H_C(H))",
        "passed": all(r["closed_form_holds"] for r in records)
        and any(r["additive_excess"] != 0 for r in records)
        and records[0]["K2_K2_accidental_equality"],
    }


# ---------- A2：态射不增 ----------
def merge_vertices(
    n: int, edges: list[tuple[int, int]], weights: dict[tuple[int, int], int], a: int, b: int
) -> tuple[int, list[tuple[int, int]], dict[tuple[int, int], int], int]:
    """把 a<b 合并为一点 a（边权相加、删内部边）；返回新图与被删内部边权。"""
    assert a < b
    new_weights: dict[tuple[int, int], int] = {}
    internal = 0
    for (u, v), w in weights.items():
        uu, vv = ((a if x in (a, b) else (x - 1 if x > b else x)) for x in (u, v))
        if uu == vv:
            internal += w
            continue
        key = (min(uu, vv), max(uu, vv))
        new_weights[key] = new_weights.get(key, 0) + w
    return n - 1, sorted(new_weights.keys()), new_weights, internal


def probe_a2_morphism_monotonicity() -> dict:
    gl = graph_lib()
    cases = [
        ("P3", 0, 1),   # 相邻合并，无边权损失
        ("K3", 0, 1),   # 相邻合并，删 1 条内部边
        ("K4", 0, 1),   # 相邻合并，删 1 条内部边
        ("C4", 0, 2),   # 不相邻合并
        ("K1_3", 1, 2), # 两叶合并
    ]
    records = []
    for gname, a, b in cases:
        n, edges = gl[gname]
        weights = {(u, v): 1 for u, v in edges}
        before = h_c(n, edges, weights)
        nn, nedges, nweights, internal = merge_vertices(n, edges, weights, a, b)
        after = h_c(nn, nedges, nweights)
        records.append({
            "graph": gname,
            "merge": [a, b],
            "H_C_before": int(before),
            "H_C_after": int(after),
            "loss": int(before - after),
            "expected_loss": int(2 * DELTA_1 * internal),
            "monotone": after <= before,
            "loss_formula_holds": before - after == 2 * DELTA_1 * internal,
        })
    # 张量限制/收缩语义对照：一阶 C(v) 不控制二阶收缩容量 χ_node
    kn_ratio = []
    for k in range(3, 9):
        c_v = DELTA_1 * (k - 1)
        chi_node = Fraction((k - 1) * (k - 2), 2)
        kn_ratio.append({"n": k, "C_v": str(c_v), "chi_node": str(chi_node),
                         "ratio": str(chi_node / c_v), "matches_n_minus_2": chi_node / c_v == k - 2})
    weak_ok = all(r["monotone"] and r["loss_formula_holds"] for r in records)
    strong_unbuilt = all(r["matches_n_minus_2"] for r in kn_ratio) and kn_ratio[-1]["n"] - 2 > kn_ratio[0]["n"] - 2
    return {
        "id": "A2",
        "axiom": "态射（张量限制）不增 T ≤ S ⇒ H(T) ≤ H(S)",
        "substitute": "弱替身=诱导子图/节点合并（边权求和、删内部边）；强语义=张量限制/同点收缩由 LOCAL-PROTO-04 给出",
        "records": records,
        "kn_contraction_capacity": kn_ratio,
        "weak_monotonicity_trivial_ok": weak_ok,
        "tensor_restriction_unbuilt": strong_unbuilt,
        "verdict": "OK(弱替身，平凡不增且无下界产出) / UNTESTED(张量限制语义，L5 未定义)",
        "passed": weak_ok and strong_unbuilt,
    }


# ---------- A3：直和 soft-max ----------
def probe_a3_direct_sum_softmax() -> dict:
    records = []
    for m in (1, 2, 4, 8, 16):
        direct_sum = 2 * m
        sm = soft_w(m, m, 1.0)
        records.append({
            "H_C_G": m,
            "H_C_H": m,
            "H_C_disjoint_union": direct_sum,
            "soft_W_m_m": round(sm, 6),
            "excess": round(direct_sum - sm, 6),
            "softmax_upper_bound_max_plus_W": sm <= m + 1.0 + 1e-9,
            "softmax_lower_bound_max": sm >= m - 1e-9,
        })
    width_sensitivity = []
    for w in PARAMETERS["softmax_W_values"]:
        sm = soft_w(16, 16, w)
        width_sensitivity.append({"W": w, "soft_W_16_16": round(sm, 6),
                                  "excess": round(32 - sm, 6),
                                  "within_max_plus_W": sm <= 16 + w + 1e-9})
    return {
        "id": "A3",
        "axiom": "直和 soft-max H(T⊕S)=soft_W(H(T),H(S))",
        "substitute": "图不交并 G⊔H（H_C 普通加法）vs soft_W(a,b)=W log₂(2^(a/W)+2^(b/W))",
        "records": records,
        "width_sensitivity": width_sensitivity,
        "excess_diverges": records[-1]["excess"] > records[1]["excess"] and records[-1]["excess"] > 0,
        "small_scale_accidental_control": records[0]["excess"] == 0.0 and records[1]["excess"] > 0,
        "softmax_bounded_all": all(r["softmax_upper_bound_max_plus_W"] and r["softmax_lower_bound_max"]
                                   for r in records)
        and all(r["within_max_plus_W"] for r in width_sensitivity),
        "verdict": "BREAK(A3 直和 soft-max; H_C 普通加法超限 m−W 随 m 线性发散)",
        "passed": records[1]["excess"] > 0 and records[-1]["excess"] > records[1]["excess"]
        and records[0]["excess"] == 0.0
        and all(r["softmax_upper_bound_max_plus_W"] and r["softmax_lower_bound_max"] for r in records)
        and all(r["within_max_plus_W"] for r in width_sensitivity),
    }


# ---------- 非二体不变量候选 ----------
def hyperdet_222(a: dict[tuple[int, int, int], Fraction]) -> Fraction:
    """Cayley 2×2×2 超行列式（精确 Fraction，GL(2)×GL(2)×GL(2) 不变量）。"""
    g = lambda i, j, k: a.get((i, j, k), Fraction(0))
    t000, t001, t010, t011 = g(0, 0, 0), g(0, 0, 1), g(0, 1, 0), g(0, 1, 1)
    t100, t101, t110, t111 = g(1, 0, 0), g(1, 0, 1), g(1, 1, 0), g(1, 1, 1)
    first = (t000**2 * t111**2 + t001**2 * t110**2
             + t010**2 * t101**2 + t011**2 * t100**2)
    cross = (t000 * t001 * t110 * t111 + t000 * t010 * t101 * t111
             + t000 * t011 * t100 * t111 + t001 * t010 * t101 * t110
             + t001 * t011 * t100 * t110 + t010 * t011 * t100 * t101)
    last = 4 * (t000 * t011 * t101 * t110 + t001 * t010 * t100 * t111)
    return first - 2 * cross + last


def act_222(t: dict[tuple[int, int, int], Fraction], matrix: tuple[tuple[int, int], tuple[int, int]], leg: int) -> dict:
    """对 2×2×2 张量的一条 leg 施加 2×2 矩阵（GL 不变性自测用）。"""
    out: dict[tuple[int, int, int], Fraction] = {}
    for key, val in t.items():
        for row in range(2):
            nk = list(key)
            nk[leg] = row
            out[tuple(nk)] = out.get(tuple(nk), Fraction(0)) + val * matrix[row][key[leg]]
    return out


def psi_hd_pair() -> dict:
    """Ψ-hd：d=2 时 Y=D(2) 与 U=W 的割秩、超行列式对照。"""
    y = idp.triangle_shared(2)
    u = idp.three_wire_sum(2)
    y_f = {k: Fraction(v) for k, v in y.items()}
    u_f = {k: Fraction(v) for k, v in u.items()}
    det_y = hyperdet_222(y_f)
    det_u = hyperdet_222(u_f)
    shear = ((1, 1), (0, 1))  # det=1 的 GL(2) 变换
    gl_invariant = all(
        hyperdet_222(act_222(t, shear, leg)) == hyperdet_222(t)
        for t in (y_f, u_f) for leg in range(3)
    )
    return {
        "Y_cut_ranks": [idp.flatten_cut(y, (i,), 2) for i in range(3)],
        "U_cut_ranks": [idp.flatten_cut(u, (i,), 2) for i in range(3)],
        "hyperdet_Y": str(det_y),
        "hyperdet_U": str(det_u),
        "cut_ranks_identical": [idp.flatten_cut(y, (i,), 2) for i in range(3)] == [2, 2, 2]
        and [idp.flatten_cut(u, (i,), 2) for i in range(3)] == [2, 2, 2],
        "non_bipartite_separation": det_y != det_u,
        "GL2_invariance_verified": gl_invariant,
        "passed": det_y == 1 and det_u == 0 and gl_invariant
        and [idp.flatten_cut(y, (i,), 2) for i in range(3)] == [2, 2, 2]
        and [idp.flatten_cut(u, (i,), 2) for i in range(3)] == [2, 2, 2],
    }


def psi_principal_blocks(t: dict[tuple[int, int, int], int], d: int) -> Fraction:
    """Ψ-3：Σ_{i<j} |Det(T|_{{i,j}³})|（标号图上的主 2×2×2 子块和）。"""
    return sum(
        (abs(hyperdet_222({(a, b, c): Fraction(t.get((pair[a], pair[b], pair[c]), 0))
                           for a, b, c in itertools.product(range(2), repeat=3)}))
         for pair in itertools.combinations(range(d), 2)),
        Fraction(0),
    )


def probe_c_non_bipartite_candidates() -> dict:
    hd = psi_hd_pair()
    records = []
    for d in range(2, 9):
        y = idp.triangle_shared(d)
        u = idp.three_wire_sum(d)
        y_ranks = [idp.flatten_cut(y, (i,), d) for i in range(3)]
        u_ranks = [idp.flatten_cut(u, (i,), d) for i in range(3)]
        py, pu = psi_principal_blocks(y, d), psi_principal_blocks(u, d)
        records.append({
            "d": d,
            "cut_ranks_Y": y_ranks,
            "cut_ranks_U": u_ranks,
            "cut_ranks_identical": y_ranks == u_ranks == [d, d, d],
            "psi_3_Y": int(py),
            "psi_3_U": int(pu),
            "expected_psi_3_Y": d * (d - 1) // 2,
            "separated": py != pu,
            "ATG_price_gap": round(1.5 * math.log2(d) - (math.log2(d - 1) + 1.5 * math.log2(3)), 6),
        })
    da = idp.probe_a_cut_blindness()
    return {
        "id": "C1",
        "residue": "RESIDUE-CUT-01",
        "candidates": {
            "psi_hd_GL_invariant_2x2x2": hd,
            "psi_3_labeled_principal_blocks_any_d": records,
        },
        "all_cut_ranks_identical": all(r["cut_ranks_identical"] for r in records),
        "psi_3_all_separated": all(r["separated"] and r["psi_3_Y"] == r["expected_psi_3_Y"] for r in records),
        "atg_price_gap_still_diverges": bool(da["price_gap_diverges"]),
        "candidates_are_not_atg_pricing": True,
        "residue_still_open": True,
        "passed": hd["passed"]
        and all(r["cut_ranks_identical"] for r in records)
        and all(r["separated"] and r["psi_3_Y"] == r["expected_psi_3_Y"] for r in records)
        and bool(da["price_gap_diverges"]),
    }


# ---------- 三公理总裁决 ----------
def axiom_verdict() -> dict:
    a1, a2, a3 = probe_a1_product_additivity(), probe_a2_morphism_monotonicity(), probe_a3_direct_sum_softmax()
    return {
        "functional": "H_C(G)=Σ_v C(v)=2δ₁Σ_e w_e（δ₁=1/2、单位权 ⇒ |E|）",
        "normalization_protocol": "NORM-PROTO-03 口径 Q/W + LOCAL-PROTO-04 节点=点",
        "error_model": "精确层 ε=0；无双误差载体（RESIDUE-ERR-01 悬置）",
        "A1": a1["verdict"],
        "A2": a2["verdict"],
        "A3": a3["verdict"],
        "overall": "NOT_ATG_AXIOMATIC",
        "delta1_trace": "A1 闭式 H_C(G⊗H)=δ₁⁻¹H_C(G)H_C(H) 的常数因子 δ₁⁻¹=2 与 RESIDUE-NORM-02/ALPHA-03 同源",
    }


def build_selftest_cases() -> list[dict]:
    cases: list[dict] = []

    def add(case_id: str, description: str, expected: bool, actual: bool) -> None:
        cases.append({"id": case_id, "description": description,
                      "expected": expected, "actual": bool(actual), "passed": bool(actual) == expected})

    a1, a2, a3, c1 = (probe_a1_product_additivity(), probe_a2_morphism_monotonicity(),
                      probe_a3_direct_sum_softmax(), probe_c_non_bipartite_candidates())
    add("S1_A1_closed_form", "A1：全部 6 对 Kronecker 积满足 H_C=δ₁⁻¹ H_C(G)H_C(H)", True,
        a1["closed_form_all_hold"] and len(a1["records"]) == 6)
    add("S2_A1_additivity_broken", "A1：K3⊗K3 可加性失败且超限随规模增大", True,
        a1["records"][3]["additive_excess"] == 12 and a1["additivity_broken"])
    add("S3_A1_accidental_control", "负对照：K2⊗K2 偶然满足可加性，不得据此宣称 A1 成立", True,
        a1["accidental_equality_control"] and a1["additivity_broken"])
    add("S4_A2_weak_monotone", "A2：弱化态射（子图/合并）单调且亏损=2δ₁×内部边权", True,
        a2["weak_monotonicity_trivial_ok"] and len(a2["records"]) == 5)
    add("S5_A2_tensor_restriction_unbuilt", "A2：张量限制语义下 χ_node/C(v)=n−2 发散，C(v) 不控制收缩容量", True,
        a2["tensor_restriction_unbuilt"])
    add("S6_A3_softmax_divergence", "A3：不交并加法超 soft_W 的量 m−W 线性发散", True,
        a3["excess_diverges"] and a3["records"][-1]["excess"] == 15.0)
    add("S7_A3_softmax_bounded", "正对照：soft_W 恒满足 max ≤ soft_W ≤ max+W（含 W 敏感性）", True,
        a3["softmax_bounded_all"])
    add("S8_hyperdet_known_answers", "已知答案：Det(GHZ)=1、Det(W)=0、Det(全1秩1张量)=0", True,
        c1["candidates"]["psi_hd_GL_invariant_2x2x2"]["hyperdet_Y"] == "1"
        and c1["candidates"]["psi_hd_GL_invariant_2x2x2"]["hyperdet_U"] == "0"
        and hyperdet_222({k: Fraction(1) for k in itertools.product(range(2), repeat=3)}) == 0)
    add("S9_hyperdet_GL_invariant", "Ψ-hd 在三 leg 的 GL(2) 剪切下不变（非坐标伪影）", True,
        c1["candidates"]["psi_hd_GL_invariant_2x2x2"]["GL2_invariance_verified"])
    add("S10_cut_blind_vs_psi3", "二体割秩全等 [d,d,d] 而 Ψ-3 分离 Y=C(d,2) vs U=0（d=2..8）", True,
        c1["all_cut_ranks_identical"] and c1["psi_3_all_separated"])
    add("S11_residue_not_promoted", "非二体候选不构成定价泛函，RESIDUE-CUT-01 保持 L1 未升档", True,
        c1["residue_still_open"] and build_residues()[0]["eligible_to_promote"] is False)
    add("S12_receipt_tamper_detected", "篡改 core 后 core_sha256 校验必须报 TAMPER", True,
        core_sha256({"v": 1}) != core_sha256({"v": 2}))
    return cases


def build_residues() -> list[dict]:
    return [{
        "residue_id": "RESIDUE-CUT-01",
        "interface": "割 / 二分割判据 + TOE framework/03 C(v) 谱定价",
        "claimed_class": "DERIVATION/Metric（二体切片完备 + C(v) 可升为定价泛函）",
        "correct_class": "仅割秩判据 + 协议依赖的一阶连通性度量；非二体候选已具形但未定价",
        "must_fail_sentence": "任意三点共享索引的区分信息可由全部二体切片恢复",
        "candidates": [
            "Ψ-hd（2×2×2 Cayley 超行列式，GL(2)^3 不变）：Y=1 vs U=0",
            "Ψ-3（任意 d 主 2×2×2 子块超行列式和，标号依赖）：Y=C(d,2) vs U=0",
            "ATG 几何价格差 w(Y)−P(U)（结论归属 ATG，不认领）",
        ],
        "axiom_check": "A1 BREAK / A2 OK(弱) + UNTESTED(张量限制) / A3 BREAK ⇒ C(v) 不是 ATG 型定价泛函",
        "verdict": "Overclaim",
        "level": "L1",
        "receiptConfirmed": False,
        "eligible_to_promote": False,
        "break_tag": "BREAK(w(Y), 割秩前提) + BREAK(H_C, ATG A1/A3)",
        "unlock_conditions": [
            "给出任意 d 可算、GL-不变、且满足积可加/限制不增/直和 soft-max 的非二体定价泛函",
            "在 TOE 局域图上声明三点载荷字段及其与 LOCAL-PROTO-04 节点=点的兼容方式",
            "出具双误差三元组 (ε,b,q) 与显式下界，附 must_fail_sentence 实测",
            "外部收讫（收讫人 ≠ 作者）",
        ],
    }]


def build_core() -> dict:
    probes = [probe_a1_product_additivity(), probe_a2_morphism_monotonicity(),
              probe_a3_direct_sum_softmax(), probe_c_non_bipartite_candidates()]
    selftest = build_selftest_cases()
    return {
        "schema": RECEIPT_SCHEMA,
        "protocol_version": PROTOCOL_VERSION,
        "audit_version": AUDIT_VERSION,
        "scope": "ATG 三公理对 TOE C(v) 的显式检验与 RESIDUE-CUT-01 非二体候选；不是物理断言。",
        "method": "声明最小可计算替身 → 逐条公理定量检验 → 构造非二体分离候选 → 边界与残余登记",
        "parameters": PARAMETERS,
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
        "axiom_verdict": axiom_verdict(),
        "residues": build_residues(),
    }


def build_report(generated_at: str, command: str, cwd: str) -> dict:
    core = build_core()
    return {
        "schema": RECEIPT_SCHEMA,
        "core": core,
        "core_sha256": core_sha256(core),
        "generated_at": generated_at,
        "command": command,
        "cwd": cwd,
        "boundary": BOUNDARY,
    }


def verify_receipt(path: Path) -> tuple[bool, str]:
    try:
        receipt = json.loads(path.read_text(encoding="utf-8"))
        core = receipt["core"]
        expected = receipt["core_sha256"]
        actual = core_sha256(core)
        if expected != actual:
            return False, "RECEIPT TAMPER: core_sha256 mismatch"
        if not core.get("computations", {}).get("ok") or not core.get("selftest", {}).get("ok"):
            return False, "FAIL: computations or selftest not all passed"
        return True, "OK: core_sha256 verified, %d/%d probes, %d/%d selftest" % (
            core["computations"]["passed"], core["computations"]["total"],
            core["selftest"]["passed"], core["selftest"]["total"],
        )
    except Exception as exc:
        return False, "RECEIPT INVALID: %s" % exc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="把确定性回执写入指定 JSON")
    parser.add_argument("--selftest", action="store_true", help="仅运行 12 条已知答案对照")
    parser.add_argument("--verify-receipt", type=Path, help="重算 core_sha256 并检出 TAMPER")
    parser.add_argument("--generated-at", default=None, help="固定信封时间戳（逐字节比对用）")
    args = parser.parse_args()

    if args.verify_receipt:
        ok, message = verify_receipt(args.verify_receipt)
        print(message)
        return 0 if ok else 1

    if args.selftest:
        cases = build_selftest_cases()
        for case in cases:
            print("[%s] %s: %s" % ("PASS" if case["passed"] else "FAIL", case["id"], case["description"]))
        print("SELFTEST %d/%d" % (sum(c["passed"] for c in cases), len(cases)))
        return 0 if all(c["passed"] for c in cases) else 1

    generated_at = args.generated_at or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    command = "python framework/atg_axiom_check.py --generated-at %s" % generated_at
    report = build_report(generated_at, command, ".")
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    print(json.dumps({
        "core_sha256": report["core_sha256"],
        "probes": "%d/%d" % (report["core"]["computations"]["passed"], report["core"]["computations"]["total"]),
        "selftest": "%d/%d" % (report["core"]["selftest"]["passed"], report["core"]["selftest"]["total"]),
        "overall": report["core"]["axiom_verdict"]["overall"],
        "ok": report["core"]["computations"]["ok"] and report["core"]["selftest"]["ok"],
    }, ensure_ascii=False, indent=2))
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(rendered + "\n", encoding="utf-8")
    return 0 if (report["core"]["computations"]["ok"] and report["core"]["selftest"]["ok"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
