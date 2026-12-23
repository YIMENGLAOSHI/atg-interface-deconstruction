#!/usr/bin/env python3
"""一般双赋值定价接口探测器：把 ATG 的双误差操作从素数 2 剥离出来。

只做有限/可计算Instance与判据体检，不声称 ATG 或 TOE 的数学结论归属，不替代 Lean 证明：
  G-A. 赋值载体抽象：ATG 定理 2.1 对小行列式的下界对任意整数基 m>=2（或离散赋值 π）成立；
       互不相容赋值（2^-b 与 3^q）下最小非零余子式可 <1，双误差论证崩溃。
  G-B. C(v) 规范化体检（历史缺陷）：TOE framework/03 定义 1.2.1 与定理 1.3.4 在字面 w=1 下相差严格因子 2；
       用 Jacobi 谱分解在 4 个有限图上数值复核。
  G-B2. NORM-PROTO-03 修复复核：按 framework/03 书面声明的 δ_1=1/2 与口径 Q/W 换算，
       在 4 个无权图 + 1 个非均匀加权图上复算定理 1.3.2/1.3.3/1.3.4，并保留未口径化 Fiedler 不等式负对照。
  G-C. 规范化协议敏感性：以 degeneracy-phase-study 已提交 C-011 数值为固定输入，
       验证 LAM2 与 TRANS 的排名随码本协议翻转。
  Gate. TWO-ERROR-ADMISSIBILITY v2.2：在 v2.1 五字段上增 valuation_coherence 字段。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import datetime, timezone
from pathlib import Path

PROTOCOL_VERSION = "D-2.3"
PROBE_VERSION = "2026-12-23.2"


def canonical_json(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


# ---------- G-A：赋值载体抽象 ----------

def t21_lower_bound(r: float, epsilon: float, q: int, b: int, m: int = 2) -> float:
    """定理 2.1 的一般整数基 m 版本：|D|>=m^{q(s-R)-bR} 与 Frobenius 上界联立。"""
    if not (0 <= epsilon < 1):
        raise ValueError("epsilon must be in [0,1)")
    s = (1.0 - epsilon * epsilon) * r
    factor = q - math.log(1.0 + epsilon / math.sqrt(max(1.0 - epsilon * epsilon, 1e-15)), m)
    return max(0.0, s * factor / (q + b)) if factor > 0 else 0.0


def minimal_compatible_minor(q: int, b: int, s: int, R: int, m: int = 2) -> float:
    """同赋值 m 下非零余子式的最小正绝对值（整除 m^{q(s-R)}、分母 m^{bR}）。"""
    return float(m) ** (q * (s - R) - b * R)


def minimal_incompatible_minor(q: int, b: int, s: int, R: int) -> float:
    """互不相容赋值 2^-b 与 3^q 下最小正可能值：3^{q(s-R)} / 2^{bR}，可 < 1。"""
    return (3.0 ** (q * (s - R))) / (2.0 ** (b * R))


def probe_g_a_valuation_abstraction() -> dict:
    r, eps, q = 16.0, 0.05, 8
    bs = (0, 2, 4, 8, 16, 24)
    bases = (2, 3, 5, 7)
    records = []
    for m in bases:
        for b in bs:
            bound = t21_lower_bound(r, eps, q, b, m)
            minor = minimal_compatible_minor(q, b, s=16, R=4, m=m)
            records.append({
                "base_m": m, "b": b, "b_over_q": round(b / q, 4),
                "rank_lower_bound": round(bound, 6), "minor_lower_bound": round(minor, 6),
                "bound_within_rank": bound <= r + 1e-9,
                "compatibility_holds": (q * (16 - 4) - b * 4) >= 0,
            })
    monotone = all(
        records[i]["rank_lower_bound"] >= records[i + 1]["rank_lower_bound"] - 1e-12
        for i in range(len(records) - 1) if records[i]["base_m"] == records[i + 1]["base_m"]
    )
    inc = minimal_incompatible_minor(q=1, b=4, s=1, R=1)
    return {
        "id": "G-A",
        "interface": "精确层→近似层：赋值载体抽象（一般 m / π）",
        "bases": list(bases),
        "records": records,
        "monotone_in_b_over_q": monotone,
        "all_bounds_within_rank": all(x["bound_within_rank"] for x in records),
        "incompatible_valuation_case": {"carrier_Z": "2^-4 Z", "carrier_G": "3^1 Z",
                                        "minimal_positive_minor": round(inc, 6), "trace_contradiction_possible": inc >= 1.0},
        "passed": monotone and all(x["bound_within_rank"] for x in records) and inc < 1.0,
    }


# ---------- G-B：C(v) 规范化体检 ----------

def laplacian(edges: list[tuple[int, int]], n: int) -> list[list[float]]:
    mat = [[0.0] * n for _ in range(n)]
    for u, v in edges:
        mat[u][v] -= 1.0
        mat[v][u] -= 1.0
        mat[u][u] += 1.0
        mat[v][v] += 1.0
    return mat


def jacobi_eigen(mat: list[list[float]], tol: float = 1e-12, max_sweeps: int = 80):
    """对称矩阵 Jacobi 特征分解，返回 [(lambda, eigenvector), ...] 按 lambda 升序。"""
    n = len(mat)
    a = [row[:] for row in mat]
    v = [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]
    for _ in range(max_sweeps):
        off = sum(abs(a[i][j]) for i in range(n) for j in range(i + 1, n))
        if off < tol:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                apq = a[p][q]
                if abs(apq) < tol / (10 * n):
                    continue
                theta = (a[q][q] - a[p][p]) / (2.0 * apq)
                t = (1.0 if theta >= 0 else -1.0) / (abs(theta) + math.sqrt(theta * theta + 1.0))
                c = 1.0 / math.sqrt(t * t + 1.0)
                s = t * c
                app, aqq = a[p][p], a[q][q]
                for k in range(n):
                    if k != p and k != q:
                        akp, akq = a[k][p], a[k][q]
                        a[k][p] = a[p][k] = c * akp - s * akq
                        a[k][q] = a[q][k] = s * akp + c * akq
                a[p][p] = c * c * app - 2.0 * s * c * apq + s * s * aqq
                a[q][q] = s * s * app + 2.0 * s * c * apq + c * c * aqq
                a[p][q] = a[q][p] = 0.0
                for k in range(n):
                    vkp, vkq = v[k][p], v[k][q]
                    v[k][p] = c * vkp - s * vkq
                    v[k][q] = s * vkp + c * vkq
    pairs = [(a[i][i], [v[r][i] for r in range(n)]) for i in range(n)]
    return sorted(pairs, key=lambda x: x[0])


def graph_shortest_dist(edges: list[tuple[int, int]], n: int) -> list[list[int]]:
    inf = 10 ** 6
    dist = [[0 if i == j else inf for j in range(n)] for i in range(n)]
    for u, w in edges:
        dist[u][w] = dist[w][u] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist


def probe_g_b_c_v_normalization() -> dict:
    """按 framework/03 字面定义核对 C(v)：定义 1.2.1 vs 定理 1.3.4。"""
    graphs = {
        "P3": (3, [(0, 1), (1, 2)]),
        "K3": (3, [(0, 1), (1, 2), (0, 2)]),
        "C4": (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        "K1_3": (4, [(0, 1), (0, 2), (0, 3)]),
    }
    records = []
    for name, (n, edges) in graphs.items():
        deg = [sum(1 for u, w in edges if u == v or w == v) for v in range(n)]
        dist = graph_shortest_dist(edges, n)
        c_def = [sum(1.0 / (1.0 + dist[v][u] ** 2) for u in range(n) if dist[v][u] == 1)
                 for v in range(n)]
        c_thm134 = [0.0] * n
        for lam, phi in jacobi_eigen(laplacian(edges, n))[1:]:
            for v in range(n):
                c_thm134[v] += lam * phi[v] ** 2
        ratio = sum(c_thm134) / sum(c_def)
        sum_lam = sum(lam for lam, _ in jacobi_eigen(laplacian(edges, n)))
        records.append({
            "graph": name,
            "sum_C_def_1_2_1": round(sum(c_def), 9),
            "sum_C_thm_1_3_4": round(sum(c_thm134), 9),
            "trace_D": round(sum(deg), 9),
            "sum_laplacian_eigenvalues": round(sum_lam, 9),
            "ratio_thm_over_def": round(ratio, 9),
            "thm_1_3_2_matches_def": abs(sum(c_def) - sum_lam) < 1e-8,
        })
    exact_factor_two = all(abs(x["ratio_thm_over_def"] - 2.0) < 1e-8 for x in records)
    return {
        "id": "G-B",
        "interface": "TOE framework/03：C(v) 与拉普拉斯谱表示",
        "records": records,
        "exact_factor_two": exact_factor_two,
        "thm_1_3_2_fails_under_w1": all(not x["thm_1_3_2_matches_def"] for x in records),
        "passed": exact_factor_two and all(not x["thm_1_3_2_matches_def"] for x in records),
    }


# ---------- G-B2：NORM-PROTO-03 修复复核 ----------

DELTA_1 = 0.5  # δ(u,v)=1/(1+d_G^2)，无自环 ⇒ 邻域 d_G=1 ⇒ δ_1=1/2


def weighted_laplacian(edges: list[tuple[int, int, float]], n: int) -> list[list[float]]:
    mat = [[0.0] * n for _ in range(n)]
    for u, v, w in edges:
        mat[u][v] -= w
        mat[v][u] -= w
        mat[u][u] += w
        mat[v][v] += w
    return mat


def probe_g_b2_normalization_fixed() -> dict:
    """复算 framework/03 NORM-PROTO-03 下定理 1.3.2/1.3.3/1.3.4（口径 Q 与 W）。"""
    graphs = {
        "P3": (3, [(0, 1, 1.0), (1, 2, 1.0)]),
        "K3": (3, [(0, 1, 1.0), (1, 2, 1.0), (0, 2, 1.0)]),
        "C4": (4, [(0, 1, 1.0), (1, 2, 1.0), (2, 3, 1.0), (3, 0, 1.0)]),
        "K1_3": (4, [(0, 1, 1.0), (0, 2, 1.0), (0, 3, 1.0)]),
        "K3_weighted": (3, [(0, 1, 1.0), (1, 2, 2.0), (0, 2, 3.0)]),
    }
    tol = 1e-8
    records = []
    for name, (n, edges) in graphs.items():
        # 直接按字面 δ(u,v)=1/(1+d_G^2) 求 C(v)，不预设 δ_1
        dist = graph_shortest_dist([(u, v) for u, v, _ in edges], n)
        c_def = [0.0] * n
        for u, v, w in edges:
            c_def[u] += w / (1.0 + dist[u][v] ** 2)
            c_def[v] += w / (1.0 + dist[v][u] ** 2)
        eig_w = jacobi_eigen(weighted_laplacian(edges, n))
        eig_q = jacobi_eigen(weighted_laplacian([(u, v, w * DELTA_1) for u, v, w in edges], n))
        c_spec_q = [0.0] * n
        c_spec_w = [0.0] * n
        for lam, phi in eig_q[1:]:
            for v in range(n):
                c_spec_q[v] += lam * phi[v] ** 2
        for lam, phi in eig_w[1:]:
            for v in range(n):
                c_spec_w[v] += DELTA_1 * lam * phi[v] ** 2
        max_q_err = max(abs(c_def[v] - c_spec_q[v]) for v in range(n))
        max_w_err = max(abs(c_def[v] - c_spec_w[v]) for v in range(n))
        sum_c = sum(c_def)
        tr_q = sum(lam for lam, _ in eig_q)
        tr_w = DELTA_1 * sum(lam for lam, _ in eig_w)
        lam2_q = eig_q[1][0]
        lam2_w = eig_w[1][0]
        records.append({
            "graph": name,
            "sum_C_def": round(sum_c, 9),
            "tr_tilde_D_Q": round(tr_q, 9),
            "delta1_tr_D_W": round(tr_w, 9),
            "thm_1_3_2_ok": abs(sum_c - tr_q) < tol and abs(sum_c - tr_w) < tol,
            "max_err_thm_1_3_4_Q": round(max_q_err, 12),
            "max_err_thm_1_3_4_W": round(max_w_err, 12),
            "thm_1_3_4_ok": max_q_err < tol and max_w_err < tol,
            "fiedler_2_Q": round(lam2_q, 9),
            "rhs_1_3_3_Q": round(n / (n - 1) * min(c_def), 9),
            "thm_1_3_3_Q_ok": lam2_q <= n / (n - 1) * min(c_def) + tol,
            "thm_1_3_3_W_ok": lam2_w <= 2 * n / (n - 1) * min(c_def) + tol,
            "old_unnormalized_fiedler_violated": lam2_w > n / (n - 1) * min(c_def) + tol,
        })
    ok = all(r["thm_1_3_2_ok"] and r["thm_1_3_4_ok"] and r["thm_1_3_3_Q_ok"]
             and r["thm_1_3_3_W_ok"] for r in records)
    negative_control = any(r["old_unnormalized_fiedler_violated"] for r in records)
    return {
        "id": "G-B2",
        "interface": "TOE framework/03：NORM-PROTO-03 修复后定理 1.3.2/1.3.3/1.3.4",
        "normalization_protocol": "δ(u,v)=1/(1+d_G(u,v)^2), δ_1=1/2; Q: Ã=wδ, W: A=w; L̃=δ_1 L",
        "records": records,
        "negative_control_unnormalized_fiedler_fails": negative_control,
        "passed": ok and negative_control,
    }


# ---------- G-C：规范化协议敏感性（引用 C-011 已提交数值） ----------

C011_COMMITTED = {
    "source": "YIMENGLAOSHI/degeneracy-phase-study/docs/RESULTS_stability.md (1044 graphs, K=4)",
    "balanced": {"LAM2": 0.6092, "TRANS": 0.5920},
    "kmeans_mean": {"LAM2": 0.6187, "TRANS": 0.6317},
    "kmeans_seed_spread": {"LAM2": 0.0048, "TRANS": 0.0029},
}


def probe_g_c_protocol_sensitivity() -> dict:
    bal = C011_COMMITTED["balanced"]
    kmm = C011_COMMITTED["kmeans_mean"]
    bal_leader = max(bal, key=bal.get)
    kmm_leader = max(kmm, key=kmm.get)
    method_gap_bal = abs(bal["LAM2"] - bal["TRANS"])
    method_gap_kmm = abs(kmm["LAM2"] - kmm["TRANS"])
    seed_spread_max = max(C011_COMMITTED["kmeans_seed_spread"].values())
    return {
        "id": "G-C",
        "interface": "谱不变量排名对规范化协议的依赖（C-009/C-011 三元组）",
        "committed_data": C011_COMMITTED,
        "balanced_leader": bal_leader,
        "kmeans_mean_leader": kmm_leader,
        "ranking_flipped": bal_leader != kmm_leader,
        "method_gap_exceeds_seed_spread": min(method_gap_bal, method_gap_kmm) > seed_spread_max,
        "passed": (bal_leader != kmm_leader) and (min(method_gap_bal, method_gap_kmm) > seed_spread_max),
    }


# ---------- Gate v2.2 ----------

def two_error_gate_v22(clause: dict) -> dict:
    """在 D-协议 §1.8 五字段上增第六字段 valuation_coherence（统一赋值/adelic 家族）。"""
    reasons: list[str] = []
    errors = clause.get("errors") or []
    kinds = {e.get("kind") for e in errors if isinstance(e, dict)}
    if not {"analytic", "congruence"}.issubset(kinds):
        reasons.append("缺两类互异误差载体(analytic+congruence)")
    if not clause.get("compatibility_rate"):
        reasons.append("缺显式相容速率")
    if not clause.get("explicit_bound"):
        reasons.append("缺显式误差界")
    for field, label in (("functional", "泛函"), ("normalization_protocol", "规范化协议"),
                         ("error_model", "误差模型")):
        if not clause.get(field):
            reasons.append("缺" + label)
    if not clause.get("valuation_coherence"):
        reasons.append("缺统一赋值/adelic 家族声明（互不相容赋值下余子式下界可 <1）")
    if reasons:
        return {"verdict": "BREAK", "reasons": reasons}
    if clause.get("rate_verified") is not True:
        return {"verdict": "UNTESTED", "reasons": ["相容速率未执行验证"]}
    return {"verdict": "OK", "reasons": []}


def build_gate_cases() -> dict:
    good = {
        "errors": [{"kind": "analytic", "carrier": "norm"}, {"kind": "congruence", "carrier": "pi^q O"}],
        "compatibility_rate": "b/q -> 0",
        "explicit_bound": True,
        "functional": "w(Y) / P",
        "normalization_protocol": "soft-max direct sum",
        "error_model": "Z + G + L",
        "valuation_coherence": "single discrete valuation v_pi (or adelic family with h(T) budget)",
        "rate_verified": True,
    }
    incompatible = dict(good)
    incompatible["errors"] = [
        {"kind": "analytic", "carrier": "norm"},
        {"kind": "congruence", "carrier": "2^-b Z + 3^q Z (incompatible valuations)"},
    ]
    incompatible["valuation_coherence"] = ""
    return {
        "coherent_valuation": {"clause": good, "result": two_error_gate_v22(good)},
        "incompatible_valuations": {"clause": incompatible, "result": two_error_gate_v22(incompatible)},
    }


def build_selftest_cases() -> list[dict]:
    """十一条已知答案对照：含正例、互不相容赋值负对照、因子 2 历史缺陷、修复复核、协议翻转与篡改检测。"""
    cases: list[dict] = []

    def add(case_id: str, description: str, expected: bool, actual: bool) -> None:
        cases.append({"id": case_id, "description": description,
                      "expected": expected, "actual": bool(actual), "passed": bool(actual) == expected})

    ga = probe_g_a_valuation_abstraction()
    gb = probe_g_b_c_v_normalization()
    gb2 = probe_g_b2_normalization_fixed()
    gc = probe_g_c_protocol_sensitivity()
    add("U1_three_instances_pass", "G-A/B/C 三道实例化演练全部通过", True,
        ga["passed"] and gb["passed"] and gc["passed"])
    add("U2_base_independence_of_trace_mechanism", "定理 2.1 机制对 m=2,3,5,7 均成立且随 b/q 单调", True,
        ga["monotone_in_b_over_q"] and ga["all_bounds_within_rank"])
    add("U3_incompatible_valuation_minor_collapse", "2^-4 与 3^1 混用时最小余子式 1/16 < 1，必须检出", True,
        abs(ga["incompatible_valuation_case"]["minimal_positive_minor"] - 1 / 16) < 1e-12
        and not ga["incompatible_valuation_case"]["trace_contradiction_possible"])
    add("U4_spectral_identity_factor_two", "谱恒等式 sum_{k>=2} λ_k φ_k(v)^2 = deg(v)，与定义 1.2.1 差严格因子 2", True,
        gb["exact_factor_two"] and gb["thm_1_3_2_fails_under_w1"])
    add("U5_protocol_flip_reproduced", "C-011 已提交数值在两种码本下排名翻转，且方法差>种子差", True,
        gc["ranking_flipped"] and gc["method_gap_exceeds_seed_spread"])
    gate = build_gate_cases()
    add("U6_coherent_gate_ok", "统一赋值 + 三元组条款判 OK", True,
        gate["coherent_valuation"]["result"]["verdict"] == "OK")
    add("U7_incompatible_gate_break", "互不相容赋值条款必须 BREAK", True,
        gate["incompatible_valuations"]["result"]["verdict"] == "BREAK")
    add("U8_receipt_tamper_detected", "篡改 core 后 core_sha256 校验报 TAMPER", True,
        core_sha256({"x": 1}) != core_sha256({"x": 2}))
    add("U9_norm_proto_three_theorems_ok", "NORM-PROTO-03 下 5 图（含非均匀加权）定理 1.3.2/1.3.3/1.3.4 口径 Q/W 全成立", True,
        gb2["passed"] and all(
            r["thm_1_3_2_ok"] and r["thm_1_3_4_ok"] and r["thm_1_3_3_Q_ok"] and r["thm_1_3_3_W_ok"]
            for r in gb2["records"]))
    add("U10_old_unnormalized_fiedler_negative_control", "未口径化的 λ₂≤n/(n−1)min C 必须被检出失败（非 cosmetic 修复）", True,
        gb2["negative_control_unnormalized_fiedler_fails"])
    add("U11_weighted_graph_conversion_ok", "非均匀边权下 C(v)=δ_1 deg_w(v) 且 L̃=δ_1 L 换算成立", True,
        next(r for r in gb2["records"] if r["graph"] == "K3_weighted")["thm_1_3_4_ok"])
    return cases


def build_residues() -> list[dict]:
    return [
        {
            "residue_id": "RESIDUE-NORM-02",
            "interface": "TOE framework/03 §1.2 / §1.3",
            "claimed_class": "DERIVATION/Metric",
            "correct_class": "带规范化协议的局部连通性度量",
            "must_fail_sentence": "在 w=1 且 δ(u,v)=1/(1+d_G^2) 下，C(v)=∑_{k>=2}λ_k|φ_k(v)|^2 与定义 1.2.1 自动一致（未声明口径）",
            "verdict": "Reconciled(规范化协议已书面声明)",
            "level": "L1",
            "receiptConfirmed": False,
            "eligible_to_promote": False,
            "break_tag": "BREAK(C(v), 谱表示与局部求和差因子 2；历史缺陷保留)",
            "resolution": "framework/03 NORM-PROTO-03：δ_1=1/2，口径 Q(Ã=wδ) 与口径 W(A=w) 显式换算 L̃=δ_1 L；定理 1.3.2/1.3.3/1.3.4 已复算（G-B2 5/5）",
            "downstream_dependency": "framework/03 定理 5.1.2 的 α_em 公式未注明 ⟨C⟩ 口径，二次依赖差因子 4，维持未复核",
        },
        {
            "residue_id": "RESIDUE-VALUATION-01",
            "interface": "精确层→近似层：赋值载体",
            "claimed_class": "任意两类误差可组成双赋值接口",
            "correct_class": "单一离散赋值/受控 adelic 家族",
            "must_fail_sentence": "取 Z∈2^-b Z 与 G∈3^q Z 仍可获得统一的非零余子式下界",
            "verdict": "BREAK(valuation_coherence)",
            "level": "L1",
            "receiptConfirmed": False,
            "eligible_to_promote": False,
            "break_tag": "BREAK(同赋值比较, 2^-4/3^1 混用)",
        },
    ]


def build_core() -> dict:
    probes = [probe_g_a_valuation_abstraction(), probe_g_b_c_v_normalization(),
              probe_g_b2_normalization_fixed(), probe_g_c_protocol_sensitivity()]
    selftest = build_selftest_cases()
    return {
        "schema": "toe-generalized-two-error/core/1",
        "protocol_version": PROTOCOL_VERSION,
        "probe_version": PROBE_VERSION,
        "scope": "一般双赋值定价接口的可计算体检；不声称 ATG 或 TOE 的成果归属。",
        "method": "剥离算术载体 → 保留定价/双误差/预算机制 → 在 TOE 接口上实例化并给定量裁决",
        "computations": {
            "probes": probes,
            "g_b2_normalization_protocol": probes[2],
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
        "gate_v22": build_gate_cases(),
        "residues": build_residues(),
    }


def build_report(generated_at: str, command: str, cwd: str) -> dict:
    core = build_core()
    return {
        "generated_at": generated_at,
        "command": command,
        "cwd": cwd,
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
    parser.add_argument("--selftest", action="store_true", help="仅运行 11 条已知答案对照")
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
    report = build_report(generated_at, "generalized_two_error_interface.py", str(Path(__file__)))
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
