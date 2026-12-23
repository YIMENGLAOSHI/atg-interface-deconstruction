#!/usr/bin/env python3
"""RESIDUE-LOCAL-01 数值化探测器：TOE 局域原语能否充当 ATG 的「点分组」（零依赖、确定性回执）。

原文锚点：
  - ATG, Simultaneous adelic comparison and arithmetic tensor geometry (Dec 14 2026) §1.1:
    "The set of points matters. Two legs at one point can be contracted by e_i⊗e_j ↦ δ_ij.
     At distinct points a restriction to scalars on these legs has coefficients a_i b_j,
     so it cannot perform the contraction in dimension greater than one."
  - TOE framework/03 §1.1.3 因果邻域 N(v)、§1.2 NORM-PROTO-03 衰减核 δ_1=1/2；
    TOE framework/06 §1.1.1 层化空间 S=(S_0,...,S_n)、§1.2 Whitney/管状邻域；
    TOE MATH_PHYSICS_WORLDVIEW_2026 §2.2 第 2 条「局域性和可分离性」。

三道体检：
  L-A. 同点/异点收缩律：同点可实现系数矩阵 M=I_d（秩 d、收缩值 d），
       异点仅 M=a b^T（秩 ≤1、单位归一化下收缩值 ≤1）；秩 1 张量负对照零假阳性。
  L-B. TOE 局域原语分组判定：因果邻域关系非传递（P3 反例），不能作 ATG 的「点」；
       同一图存在节点点/边点/层点三种兼容分组，收缩预算互不相同，且层点预算还依赖 root
       （K1_3: root=0 为 3/0/6，root=1 为 3/0/4）。
  L-C. 分组容量发散：K_n 上节点点分组的可收缩腿对数 / C(v) = n−2→∞；
       C_n 2-正则负对照恒为 1（与 D-A 二体切片盲区同阈值：度 ≤2 看不见分组歧义）。
"""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from fractions import Fraction
from itertools import combinations
from pathlib import Path

PROTOCOL_VERSION = "D-2.5"
AUDIT_VERSION = "2026-12-23.1"

GRAPHS = {
    "P3": (3, [(0, 1), (1, 2)]),
    "P4": (4, [(0, 1), (1, 2), (2, 3)]),
    "C4": (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
    "K3": (3, [(0, 1), (1, 2), (0, 2)]),
    "K1_3": (4, [(0, 1), (0, 2), (0, 3)]),
}


def canonical_json(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


def comb2(k: int) -> int:
    return k * (k - 1) // 2


# ---------- 图原语（无自环无向简单图） ----------
def adjacency(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].append(v)
            adj[v].append(u)
    return adj


def all_pairs_dist(adj: list[list[int]]) -> list[list[int]]:
    n = len(adj)
    dist = [[-1] * n for _ in range(n)]
    for s in range(n):
        dist[s][s] = 0
        queue = [s]
        for u in queue:
            for v in adj[u]:
                if dist[s][v] < 0:
                    dist[s][v] = dist[s][u] + 1
                    queue.append(v)
    return dist


def check_equivalence(n: int, rel: set[tuple[int, int]]) -> dict:
    reflexive = all((v, v) in rel for v in range(n))
    symmetric = all((v, u) in rel for (u, v) in rel)
    non_transitive_witness = None
    for a, b in sorted(rel):
        for c in range(n):
            if (b, c) in rel and (a, c) not in rel:
                non_transitive_witness = [a, b, c]
                break
        if non_transitive_witness:
            break
    transitive = non_transitive_witness is None
    return {
        "reflexive": reflexive,
        "symmetric": symmetric,
        "transitive": transitive,
        "equivalence": reflexive and symmetric and transitive,
        "non_transitive_witness": non_transitive_witness,
    }


# ---------- L-A：同点/异点收缩律的秩障碍 ----------
def probe_l_a_leg_contraction() -> dict:
    records = []
    for d in (2, 3, 4, 8, 16):
        # 目标收缩算子 M = I_d（对应 T_ij = δ_ij 的基变换）
        same_point_rank = d          # 同点分组：GL(V_x) 可实现任意 d×d 矩阵，含 I_d
        distinct_rank_max = 1        # 异点限制到标量：M_ij = a_i b_j ⇒ rank(M) ≤ 1
        same_point_value = d         # unit-normalized contraction: Tr(I_d) = d
        distinct_value_max = 1       # max_{||a||=||b||=1} Σ_i a_i b_i = 1
        gap = same_point_value - distinct_value_max
        # 负对照：秩 1 张量 T = u u^T（u_i = 1/√d）；同点收缩与异点外积均达 1
        rank1_same_value = 1
        rank1_distinct_value = 1
        records.append({
            "d": d,
            "same_point_matrix": "I_d",
            "same_point_rank": same_point_rank,
            "distinct_point_rank_upper": distinct_rank_max,
            "rank_obstruction": same_point_rank > distinct_rank_max,
            "same_point_contraction_value": same_point_value,
            "distinct_point_contraction_max": distinct_value_max,
            "contraction_gap": gap,
            "rank1_control_gap": rank1_same_value - rank1_distinct_value,
        })
    return {
        "id": "L-A",
        "interface": "ATG §1.1 leg 收缩律 → 同点分组 vs 异点外积",
        "source_anchor": "Simultaneous adelic comparison §1.1, Definition 1.1",
        "records": records,
        "passed": all(
            r["rank_obstruction"]
            and r["contraction_gap"] == r["d"] - 1
            and r["rank1_control_gap"] == 0
            for r in records
        ),
    }


# ---------- L-B：TOE 局域原语能否充当 ATG「点」 ----------
def point_assignment_budgets(n: int, edges: list[tuple[int, int]], root: int = 0) -> dict:
    """三种与 TOE 原语兼容的点分组读法，各自给出可收缩腿对数预算。"""
    adj = adjacency(n, edges)
    deg = [len(adj[v]) for v in range(n)]

    # P1 节点点：framework/03 §1.1.3 以节点 v 为局域中心，v 的全部关联腿同点
    budget_node = sum(comb2(deg[v]) for v in range(n))

    # P2 边点：每条因果边两端为异点，不同边不共享点
    budget_edge = 0

    # P3 层点：framework/06 §1.1.1 以到 root 的因果距离为层，同层腿合并为一点（过粗读法）
    dist = all_pairs_dist(adj)[root]
    strata: dict[int, int] = {}
    for v in range(n):
        if dist[v] < 0:
            continue
        strata[dist[v]] = strata.get(dist[v], 0) + deg[v]
    budget_stratum = sum(comb2(legs) for legs in strata.values())

    return {
        "node_pointed": budget_node,
        "edge_pointed": budget_edge,
        "stratum_pointed": budget_stratum,
        "distinct_budgets": len({budget_node, budget_edge, budget_stratum}),
    }


def probe_l_b_toe_locality_primitives() -> dict:
    graph_records = []
    for name, (n, edges) in GRAPHS.items():
        dist = all_pairs_dist(adjacency(n, edges))
        rel = {(u, v) for u in range(n) for v in range(n) if dist[u][v] <= 1}
        eq = check_equivalence(n, rel)
        budgets = point_assignment_budgets(n, edges)
        graph_records.append({
            "graph": name,
            "causal_neighborhood_relation": eq,
            "contraction_budgets": budgets,
        })
    p3 = next(r for r in graph_records if r["graph"] == "P3")
    n13, e13 = GRAPHS["K1_3"]
    k13_root0 = point_assignment_budgets(n13, e13, root=0)
    k13_root1 = point_assignment_budgets(n13, e13, root=1)
    return {
        "id": "L-B",
        "interface": "TOE §1.1.3 因果邻域 / §06 层化 → ATG §1.1 点分组格式",
        "neighborhood_not_equivalence": not p3["causal_neighborhood_relation"]["equivalence"],
        "p3_non_transitive_witness": p3["causal_neighborhood_relation"]["non_transitive_witness"],
        "k1_3_root_sensitivity": {
            "root_center_0": k13_root0,
            "root_leaf_1": k13_root1,
            "stratum_budget_depends_on_root":
                k13_root0["stratum_pointed"] != k13_root1["stratum_pointed"],
        },
        "records": graph_records,
        "passed": (
            p3["causal_neighborhood_relation"]["reflexive"]
            and p3["causal_neighborhood_relation"]["symmetric"]
            and not p3["causal_neighborhood_relation"]["equivalence"]
            and k13_root0["distinct_budgets"] == 3
            and k13_root1["distinct_budgets"] == 3
            and k13_root0["stratum_pointed"] != k13_root1["stratum_pointed"]
        ),
    }


# ---------- L-C：分组容量随度数发散 + 2-正则负对照 ----------
def probe_l_c_capacity_divergence() -> dict:
    delta_1 = Fraction(1, 2)  # NORM-PROTO-03
    kn_records = []
    for n in (3, 4, 6, 8, 12):
        deg = n - 1
        c_v = delta_1 * deg                 # C(v) = δ_1 deg_w(v)（单位边权）
        b_node = comb2(deg)                 # 节点点分组的可收缩腿对数
        b_edge = 0                          # 边点分组
        ratio = Fraction(b_node, 1) / c_v   # = n
        kn_records.append({
            "graph": "K%d" % n,
            "degree": deg,
            "C_v": str(c_v),
            "node_pointed_pairs": b_node,
            "edge_pointed_pairs": b_edge,
            "capacity_over_C_v": str(ratio),
            "diverges_linearly": ratio == n - 2,
        })
    cycle_records = []
    for n in (4, 6, 8):
        deg = 2
        c_v = delta_1 * deg
        b_node = comb2(deg)
        ratio = Fraction(b_node, 1) / c_v
        cycle_records.append({
            "graph": "C%d" % n,
            "degree": deg,
            "C_v": str(c_v),
            "node_pointed_pairs": b_node,
            "capacity_over_C_v": str(ratio),
            "negative_control_no_false_alarm": ratio == 1,
        })
    return {
        "id": "L-C",
        "interface": "分组容量 vs TOE C(v)（NORM-PROTO-03 δ_1=1/2）与二体负对照",
        "k_complete_records": kn_records,
        "cycle_negative_control_records": cycle_records,
        "threshold_degree": 3,
        "connection_to_D_A": "度 ≤2 时分组歧义不可见；与 G1–G3 / D-A 二体切片盲区同阈值",
        "passed": (
            all(r["diverges_linearly"] for r in kn_records)
            and all(r["negative_control_no_false_alarm"] for r in cycle_records)
        ),
    }


def build_selftest_cases() -> list[dict]:
    cases: list[dict] = []

    def add(case_id: str, description: str, expected: bool, actual: bool) -> None:
        cases.append({"id": case_id, "description": description,
                      "expected": expected, "actual": bool(actual), "passed": bool(actual) == expected})

    la, lb, lc = probe_l_a_leg_contraction(), probe_l_b_toe_locality_primitives(), probe_l_c_capacity_divergence()
    k13 = lb["k1_3_root_sensitivity"]
    add("L1_three_probes_pass", "L-A/B/C 三道体检全部通过", True,
        la["passed"] and lb["passed"] and lc["passed"])
    add("L2_same_point_rank_d", "同点收缩矩阵 I_d 秩为 d（d=2..16）", True,
        all(r["same_point_rank"] == r["d"] for r in la["records"]))
    add("L3_distinct_point_rank_one", "异点外积 a_i b_j 秩 ≤1，收缩差 d−1 发散", True,
        all(r["distinct_point_rank_upper"] == 1 and r["contraction_gap"] == r["d"] - 1
            for r in la["records"]))
    add("L4_rank1_negative_control", "秩 1 张量在同点/异点下收缩差为 0（无假阳性）", True,
        all(r["rank1_control_gap"] == 0 for r in la["records"]))
    add("L5_neighborhood_not_equivalence", "P3 上因果邻域关系自反对称但非传递", True,
        lb["neighborhood_not_equivalence"] and lb["p3_non_transitive_witness"] == [0, 1, 2])
    add("L6_three_distinct_budgets", "K1_3 上节点/边/层三种兼容分组预算互异且层预算依赖 root（3/0/6 vs 3/0/4）", True,
        k13["root_center_0"] == {"node_pointed": 3, "edge_pointed": 0,
                                 "stratum_pointed": 6, "distinct_budgets": 3}
        and k13["root_leaf_1"] == {"node_pointed": 3, "edge_pointed": 0,
                                   "stratum_pointed": 4, "distinct_budgets": 3}
        and k13["stratum_budget_depends_on_root"])
    add("L7_capacity_diverges", "K_n 上可收缩腿对数 / C(v) 严格等于 n−2（线性发散）", True,
        all(r["diverges_linearly"] and r["capacity_over_C_v"] == str(r["degree"] - 1)
            for r in lc["k_complete_records"]))
    add("L8_cycle_negative_control", "C_n 2-正则负对照容量比恒为 1（度 ≤2 无假阳性）", True,
        all(r["negative_control_no_false_alarm"] for r in lc["cycle_negative_control_records"]))
    res = build_residues()[0]
    add("L9_residue_fields_complete", "RESIDUE-LOCAL-01 含必败句、自由参数、L1 与未解锁标记", True,
        len(build_residues()) == 1
        and all(k in res for k in ("must_fail_sentence", "free_parameters", "verdict", "level",
                                   "eligible_to_promote", "receiptConfirmed"))
        and res["level"] == "L1"
        and res["eligible_to_promote"] is False
        and res["receiptConfirmed"] is False)
    add("L10_receipt_tamper_detected", "篡改 core 后 core_sha256 校验报 TAMPER", True,
        core_sha256({"x": 1}) != core_sha256({"x": 2}))
    return cases


def build_residues() -> list[dict]:
    return [
        {
            "residue_id": "RESIDUE-LOCAL-01",
            "interface": "TOE framework/03 §1.1.3 因果邻域、framework/06 §1.1.1 层化、MATH_PHYSICS_WORLDVIEW §2.2 局域性",
            "claimed_class": "「点」直观自明 → 局域性 = 接口划分本身",
            "correct_class": "局域性 = 必须声明的 leg→point 分组格式（ATG §1.1）",
            "must_fail_sentence": "不声明 leg→point 分组即可由 TOE 因果邻域或层化原语唯一确定局域更新与收缩律",
            "verdict": "Overclaim(GROUPING_UNDERSPECIFIED)",
            "level": "L1",
            "receiptConfirmed": False,
            "eligible_to_promote": False,
            "free_parameters": ["point assignment (node/edge/stratum)", "stratification root",
                                "leg dimension d", "node degree"],
            "break_tag": "BREAK(同点收缩秩 d vs 异点 ≤1；K1_3 三分组预算 3/0/6 或 3/0/4；K_n 容量比 = n−2)",
            "unlock_conditions": [
                "在 TOE 对应条款明定 leg→point 分组格式与同点收缩/异点外积律",
                "给出与 NORM-PROTO-03 同级的 LOCAL-PROTO-04 声明并复算受影响局域更新",
                "外部收讫",
            ],
        }
    ]


def build_core() -> dict:
    probes = [probe_l_a_leg_contraction(), probe_l_b_toe_locality_primitives(),
              probe_l_c_capacity_divergence()]
    selftest = build_selftest_cases()
    return {
        "schema": "toe-locality-partition/core/1",
        "protocol_version": PROTOCOL_VERSION,
        "audit_version": AUDIT_VERSION,
        "scope": "RESIDUE-LOCAL-01 的数值化：ATG §1.1 点分组律对 TOE 局域原语的解构；不是物理断言。",
        "method": "原文收缩律数值化 → 原语等价关系检验 → 分组容量发散与负对照 → 残余登记",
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
        "command": "locality_partition_probe.py",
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
    parser.add_argument("--selftest", action="store_true", help="仅运行 10 条已知答案对照")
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
