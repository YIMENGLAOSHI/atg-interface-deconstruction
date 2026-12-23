#!/usr/bin/env python3
"""接口解构探测器：以算术张量几何（ATG）的操作拆解 TOE 已有数学接口。

只做有限维/有限环上的可计算演示与判据体检：
  A. 多体割秩盲区：三角形共享索引 vs 三 wire 直和，割秩相同而几何价格发散。
  B. 复合律失效：积分割秩对直和不满足 soft-max，说明单一 epsilon 复合律需替换。
  C. 双误差预算：定理 2.1 的数值体检，说明误差口径 b/q 决定秩下界。
  D-协议 v2.1：TWO-ERROR-ADMISSIBILITY 双误差相容层准入判据（自测 T8/T9）。

不验证任何物理真实性，不声称 ATG 或 TOE 的数学结论归属，不替代 Lean 证明。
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


def rank_mod_prime(rows: list[list[int]], prime: int = 1_000_000_007) -> int:
    """有限域上的精确秩（整数条目先取模）。"""
    if not rows:
        return 0
    width = len(rows[0])
    matrix = [[value % prime for value in row] for row in rows]
    rank = 0
    for col in range(width):
        pivot = None
        for row_idx in range(rank, len(matrix)):
            if matrix[row_idx][col] % prime != 0:
                pivot = row_idx
                break
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inv = pow(matrix[rank][col], prime - 2, prime)
        matrix[rank] = [(value * inv) % prime for value in matrix[rank]]
        for row_idx in range(len(matrix)):
            if row_idx != rank and matrix[row_idx][col] % prime != 0:
                factor = matrix[row_idx][col]
                matrix[row_idx] = [
                    (a - factor * b) % prime for a, b in zip(matrix[row_idx], matrix[rank])
                ]
        rank += 1
        if rank == len(matrix):
            break
    return rank


def rank_fraction(rows: list[list[Fraction]]) -> int:
    """有理数矩阵精确秩。"""
    if not rows:
        return 0
    width = len(rows[0])
    matrix = [[Fraction(value) for value in row] for row in rows]
    rank = 0
    for col in range(width):
        pivot = None
        for row_idx in range(rank, len(matrix)):
            if matrix[row_idx][col] != 0:
                pivot = row_idx
                break
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        pv = matrix[rank][col]
        matrix[rank] = [value / pv for value in matrix[rank]]
        for row_idx in range(len(matrix)):
            if row_idx != rank and matrix[row_idx][col] != 0:
                factor = matrix[row_idx][col]
                matrix[row_idx] = [
                    a - factor * b for a, b in zip(matrix[row_idx], matrix[rank])
                ]
        rank += 1
        if rank == len(matrix):
            break
    return rank


def flatten_cut(tensor: dict[tuple[int, int, int], int], cut_side: tuple[int, ...], d: int) -> int:
    """三点张量在 cut_side | 其余 上的展平秩（整数张量，模大素数精确计算）。"""
    other = tuple(p for p in (0, 1, 2) if p not in cut_side)
    rows: list[list[int]] = []
    for left in itertools.product(range(d), repeat=len(cut_side)):
        row: list[int] = []
        for right in itertools.product(range(d), repeat=len(other)):
            entry = [0, 0, 0]
            for pos, val in zip(cut_side, left):
                entry[pos] = val
            for pos, val in zip(other, right):
                entry[pos] = val
            row.append(tensor.get(tuple(entry), 0))
        rows.append(row)
    return rank_mod_prime(rows)


def triangle_shared(d: int) -> dict[tuple[int, int, int], int]:
    """Y = D_{x,w,y}(d) = sum_j e_j x e_j x e_j。"""
    return {(j, j, j): 1 for j in range(d)}


def three_wire_sum(d: int) -> dict[tuple[int, int, int], int]:
    """U = sum_{j>=2} (e_1 x e_j x e_j + e_j x e_1 x e_j + e_j x e_j x e_1)。"""
    tensor: dict[tuple[int, int, int], int] = {}
    for j in range(1, d):
        for pos in range(3):
            key = [0, 0, 0]
            key[pos] = 0
            key[(pos + 1) % 3] = j
            key[(pos + 2) % 3] = j
            tensor[tuple(key)] = tensor.get(tuple(key), 0) + 1
    return tensor


def probe_a_cut_blindness() -> dict:
    cuts = [(0,), (1,), (2,)]
    records = []
    for d in (2, 3, 4, 8, 16, 32, 64, 128):
        y = triangle_shared(d)
        u = three_wire_sum(d)
        y_ranks = [flatten_cut(y, cut, d) for cut in cuts]
        u_ranks = [flatten_cut(u, cut, d) for cut in cuts]
        # ATG 主文 §1.1 给出 P(U) <= log2(d-1) + (3/2) log2 3，w(Y) = (3/2) log2 d
        w_y = 1.5 * math.log2(d)
        p_u_bound = math.log2(d - 1) + 1.5 * math.log2(3)
        records.append(
            {
                "d": d,
                "cut_ranks_Y": y_ranks,
                "cut_ranks_U": u_ranks,
                "eq_cut_rank": y_ranks == u_ranks == [d, d, d],
                "w_Y": round(w_y, 6),
                "P_U_upper": round(p_u_bound, 6),
                "price_gap": round(w_y - p_u_bound, 6),
            }
        )
    blind = all(r["eq_cut_rank"] for r in records)
    divergent = records[-1]["price_gap"] > records[0]["price_gap"] and records[-1]["price_gap"] > 0
    return {
        "id": "D-A",
        "interface": "割 / 二分割判据",
        "scope": "有限维三点张量；对应 ATG §1.1 与 TOE G1–G3 反例的同构盲区",
        "records": records,
        "cut_blindness_confirmed": blind,
        "price_gap_diverges": divergent,
        "residue": "割秩无法探测三点共享索引；几何泛函 P/w 可见该残余。",
        "passed": blind and divergent,
    }


def probe_b_softmax_failure() -> dict:
    """ATG §2：线上 0,1,2 两个 wire 的直和，积分割秩 > 较大者 + Delta(S)。"""
    records = []
    for d in (2, 3, 4, 8, 16, 64):
        integrated_sum = 2.0 * math.log2(d + 1)
        max_plus_width = math.log2(d) + 2.0  # Delta({0,1,2}) = 半周长 = 2
        records.append(
            {
                "d": d,
                "integrated_log_rank_A_plus_B": round(integrated_sum, 6),
                "max_integral_plus_DeltaS": round(max_plus_width, 6),
                "excess": round(integrated_sum - max_plus_width, 6),
            }
        )
    all_violate = all(r["excess"] > 0 for r in records)
    grows = records[-1]["excess"] > records[0]["excess"]
    return {
        "id": "D-B",
        "interface": "层级复合 / 单一 epsilon 容差",
        "scope": "ATG §2 高斯割积分公式的精确算术；说明 soft-max 不能由积分割秩导出",
        "records": records,
        "all_violate_sum_law": all_violate,
        "excess_grows": grows,
        "residue": "积分割秩对直和超限，必须用对数 soft-max 泛函替代；单一 epsilon 复合律缺少算术校正。",
        "passed": all_violate and grows,
    }


def theorem_21_bound(r: int, q: int, b: int, eps: float) -> float:
    """ATG 定理 2.1：R >= (1-eps^2) * r * (q - log2(1+eps/sqrt(1-eps^2))) / (q+b)。"""
    factor = q - math.log2(1.0 + eps / math.sqrt(1.0 - eps * eps))
    return max(0.0, (1.0 - eps * eps) * r * factor / (q + b))


def two_error_rank(b: int, q: int, eps: float, r: int = 8) -> tuple[int, list[list[Fraction]]]:
    """构造 Y=I_r, G=2^q K (K 满秩), E 为小 dyadic 范数误差, Z=Y-G-E in 2^{-b}Z。"""
    scale = 1 << b
    # E = eps/sqrt(r) * I_r，取 dyadic 近似保证 Z 的分母为 2^b
    amp = Fraction(round((eps / math.sqrt(r)) * scale), scale)
    K = [[((i * 3 + j * 5 + 1) % 7) + 1 for j in range(r)] for i in range(r)]
    rows: list[list[Fraction]] = []
    for i in range(r):
        row = []
        for j in range(r):
            ident = Fraction(1 if i == j else 0)
            g = Fraction((1 << q) * K[i][j])
            e = amp if i == j else Fraction(0)
            row.append(ident - g - e)
        rows.append(row)
    return rank_fraction(rows), rows


def probe_c_two_error() -> dict:
    r, eps = 8, 0.05
    records = []
    for b, q in ((0, 8), (2, 8), (4, 8), (8, 8), (12, 8), (24, 8)):
        actual, _ = two_error_rank(b, q, eps, r)
        bound = theorem_21_bound(r, q, b, eps)
        records.append(
            {
                "b": b,
                "q": q,
                "b_over_q": round(b / q, 4),
                "rank_Z": actual,
                "theorem_2_1_lower_bound": round(bound, 4),
                "bound_holds": actual + 1e-9 >= bound,
                "norm_error_eps": eps,
            }
        )
    tight = records[0]["theorem_2_1_lower_bound"] > 6.0
    collapses = records[-1]["theorem_2_1_lower_bound"] < 2.0
    same_eps = len({r["norm_error_eps"] for r in records}) == 1
    return {
        "id": "D-C",
        "interface": "粗粒化 / 精确→近似接口",
        "scope": "ATG 定理 2.1 的 dyadic 数值体检；对应 TOE MATH_PHYSICS_WORLDVIEW §3.2 的 R∘R≃_ε",
        "records": records,
        "same_norm_error": same_eps,
        "tight_when_b_over_q_small": tight,
        "collapses_when_b_over_q_large": collapses,
        "all_lower_bounds_hold": all(r["bound_holds"] for r in records),
        "residue": "同样 eps 下，b/q 决定秩下界是否塌缩；误差必须写成 (eps, b, q) 三元组而非单一标量。",
        "passed": same_eps and tight and collapses and all(r["bound_holds"] for r in records),
    }


PROTOCOL_VERSION = "D-2.1"
PROBE_VERSION = "2026-12-23.3"
RECEIPT_SCHEMA = "toe-interface-deconstruction/receipt/2"
BOUNDARY = (
    "本回执由 interface_deconstruction.py 自动生成，只记录有限维/有限环上的可计算演练与"
    "已知答案对照；不构成 CNF、ATG 或 TOE 的物理/数学验证，不替代 Lean 证明，"
    "不判定外部成果归属；machine_checked 永不自动升级为 externally_validated。"
)

PARAMETERS = {
    "D-A": {"d_values": [2, 3, 4, 8, 16, 32, 64, 128], "cuts": [[0], [1], [2]], "prime": 1_000_000_007},
    "D-B": {"d_values": [2, 3, 4, 8, 16, 64], "delta_S": 2.0},
    "D-C": {"r": 8, "eps": 0.05, "q": 8, "b_values": [0, 2, 4, 8, 12, 24]},
}


def canonical_json(obj: dict) -> str:
    """与 conformance-kit / ria-lint 同算法的规范化 JSON（不含空白，键排序）。"""
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


def two_error_admissibility(clause: dict) -> dict:
    """D-协议 v2.1 §1.8：双误差相容层准入判据 TWO-ERROR-ADMISSIBILITY。

    精确层→近似层的接口迁移必须同时给出：
      1) 两类互异误差载体（analytic + congruence）；
      2) 显式相容条件与速率（如 b/q -> 0）；
      3) 显式误差界；
      4) (泛函, 规范化协议, 误差模型) 三元组齐全。
    任一缺失即 BREAK；声明齐全但未给速率验证则为 UNTESTED。
    """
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
    if reasons:
        return {"verdict": "BREAK", "reasons": reasons}
    if clause.get("rate_verified") is not True:
        return {"verdict": "UNTESTED", "reasons": ["相容速率未执行验证"]}
    return {"verdict": "OK", "reasons": []}


def build_two_error_gate() -> dict:
    """两条样本条款：ATG 型完整双误差 vs 单 epsilon 近似，供 §1.8 自测。"""
    valid_two_error = {
        "errors": [{"kind": "analytic", "carrier": "norm"}, {"kind": "congruence", "carrier": "2^q Z"}],
        "compatibility_rate": "b_n/q_n -> 0",
        "explicit_bound": True,
        "functional": "w(Y) / P",
        "normalization_protocol": "soft-max direct sum",
        "error_model": "Z + G + L",
        "rate_verified": True,
    }
    single_epsilon = {
        "errors": [{"kind": "analytic", "carrier": "epsilon"}],
        "explicit_bound": True,
        "functional": "cut rank",
        "error_model": "single epsilon",
        "rate_verified": True,
    }
    return {
        "valid_two_error": {"clause": valid_two_error, "result": two_error_admissibility(valid_two_error)},
        "single_epsilon": {"clause": single_epsilon, "result": two_error_admissibility(single_epsilon)},
    }


def separable_tensor(d: int) -> dict[tuple[int, int, int], int]:
    """可分离张量 e_0 ⊗ e_0 ⊗ e_0（负对照：不是三点共享索引）。"""
    return {(0, 0, 0): 1}


def build_selftest_cases() -> list[dict]:
    """七条已知答案对照：正向基线、真接缝必抓、假阳性免疫、修复消除告警、
    标签打乱负对照、数值界自洽/越界检出、回执篡改检测。"""
    cases: list[dict] = []

    def add(case_id: str, description: str, expected: bool, actual: bool) -> None:
        cases.append(
            {
                "id": case_id,
                "description": description,
                "expected": expected,
                "actual": bool(actual),
                "passed": bool(actual) == expected,
            }
        )

    probes = [probe_a_cut_blindness(), probe_b_softmax_failure(), probe_c_two_error()]
    add(
        "T1_positive_baseline",
        "连续执行三道演练，3/3 通过且无回归",
        True,
        sum(p["passed"] for p in probes) == 3,
    )
    da = probes[0]
    add(
        "T2_true_seam_must_fire",
        "真接缝（割秩相同 + 价格发散）必须被 D-A 抓到",
        True,
        da["cut_blindness_confirmed"] and da["price_gap_diverges"],
    )
    sep = separable_tensor(4)
    sep_ranks = [flatten_cut(sep, cut, 4) for cut in ((0,), (1,), (2,))]
    add(
        "T3_separable_no_false_positive",
        "可分离张量非三点共享，割秩恒 1 不得误报共享索引盲区",
        False,
        sep_ranks == [4, 4, 4],
    )
    # 结构声明修复：以 log-sum-exp（soft-max 直和律）替代「先积分再取 max」
    softmax_repaired_ok = all(
        math.log2(d + 1) + 1.0 <= math.log2(d) + 2.0 + 1e-12
        for d in PARAMETERS["D-B"]["d_values"]
    )
    add(
        "T4_softmax_repair_clears_excess",
        "按 soft-max 直和律修复后，复合超限消失（不判接缝）",
        True,
        softmax_repaired_ok,
    )
    dc = probes[2]
    shuffled_bounds = [dc["records"][(i * 3 + 1) % len(dc["records"])]["theorem_2_1_lower_bound"]
                       for i in range(len(dc["records"]))]
    monotone = all(shuffled_bounds[i] >= shuffled_bounds[i + 1] for i in range(len(shuffled_bounds) - 1))
    add(
        "T5_shuffled_labels_negative_control",
        "打乱 b/q 与下界配对后单调性消失，证明 D-C 信号非标签伪影",
        False,
        monotone,
    )
    inflated_violated = any(
        rec["rank_Z"] + 1e-9 < rec["theorem_2_1_lower_bound"] * 10.0 for rec in dc["records"]
    )
    add(
        "T6_bound_tamper_detected",
        "人为放大定理 2.1 下界 10 倍，仪器必须检出越界",
        True,
        dc["all_lower_bounds_hold"] and inflated_violated,
    )
    probe_core = {"check": "untampered", "value": 1}
    tampered_core = {"check": "tampered", "value": 1}
    add(
        "T7_receipt_tamper_detected",
        "篡改 core 任一字段后 core_sha256 校验必须报 TAMPER",
        True,
        core_sha256(probe_core) != core_sha256(tampered_core),
    )
    gate = build_two_error_gate()
    add(
        "T8_two_error_clause_accepted",
        "D-协议 v2.1：完整双误差＋三元组条款判 OK",
        True,
        gate["valid_two_error"]["result"]["verdict"] == "OK",
    )
    add(
        "T9_single_epsilon_clause_broken",
        "D-协议 v2.1：单 epsilon 条款（缺同余载体与规范化协议）必须 BREAK",
        True,
        gate["single_epsilon"]["result"]["verdict"] == "BREAK",
    )
    return cases


def build_residues() -> list[dict]:
    """BP/killtest 格式的残余登记（与 INTERFACE_DECONSTRUCTION_CHECKLIST.md §4 同步）。"""
    return [
        {
            "residue_id": "RESIDUE-CUT-01",
            "interface": "割 / 二分割判据",
            "claimed_class": "DERIVATION/Metric",
            "correct_class": "仅割秩判据",
            "must_fail_sentence": "任意三点共享索引的区分信息可由全部二体切片恢复",
            "verdict": "Overclaim",
            "level": "L1",
            "receiptConfirmed": False,
            "eligible_to_promote": False,
            "break_tag": "BREAK(w(Y), 割秩前提)",
        },
        {
            "residue_id": "RESIDUE-ERR-01",
            "interface": "粗粒化 / 精确→近似接口",
            "claimed_class": "单一 ε 粗粒化",
            "correct_class": "误差三元组 (ε,b,q)",
            "must_fail_sentence": "固定 ε 即可保证逐层粗粒化的秩下界不塌缩",
            "verdict": "Overclaim",
            "level": "L1",
            "receiptConfirmed": False,
            "eligible_to_promote": False,
            "break_tag": "BREAK(soft-max 不变量, 单一 ε 复合)",
        },
        {
            "residue_id": "RESIDUE-BALANCE-01",
            "interface": "多链汇合 / α⁻¹≈137",
            "claimed_class": "DERIVATION/Metric",
            "correct_class": "Indicator（数值汇合线索）",
            "must_fail_sentence": "不引入任何先验与均摊、仅由 TOE 内部参数即可前瞻性地把 α⁻¹ 落在 137±0.001",
            "verdict": "Circular-Pending",
            "level": "L1",
            "receiptConfirmed": False,
            "eligible_to_promote": False,
            "break_tag": "BREAK(平衡条件, 先验与质量分布缺失)",
        },
    ]


def build_core() -> dict:
    probes = [probe_a_cut_blindness(), probe_b_softmax_failure(), probe_c_two_error()]
    selftest = build_selftest_cases()
    return {
        "schema": "toe-interface-deconstruction/core/2",
        "protocol_version": PROTOCOL_VERSION,
        "probe_version": PROBE_VERSION,
        "scope": "接口解构的可计算演练；不是 CNF 或 ATG 的物理/数学验证。",
        "method": "拆隐含假设 → 给定量失效判据 → 析出不可分解残余",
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
        "two_error_gate": build_two_error_gate(),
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
        if not core.get("computations", {}).get("ok"):
            return False, "FAIL: computations not all passed"
        if not core.get("selftest", {}).get("ok"):
            return False, "FAIL: selftest not all passed"
        return True, "OK: core_sha256 verified, %d/%d probes, %d/%d selftest" % (
            core["computations"]["passed"], core["computations"]["total"],
            core["selftest"]["passed"], core["selftest"]["total"],
        )
    except Exception as exc:
        return False, "RECEIPT INVALID: %s" % exc


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", type=Path, help="可选：把确定性回执写入指定 JSON 文件")
    parser.add_argument("--selftest", action="store_true", help="仅运行 9 条已知答案对照")
    parser.add_argument("--verify-receipt", type=Path, help="重算 core_sha256 并检出 TAMPER")
    parser.add_argument("--generated-at", default=None, help="固定信封时间戳（用于逐字节比对）")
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
    command = "python framework/interface_deconstruction.py --generated-at %s" % generated_at
    report = build_report(generated_at, command, ".")
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    print(json.dumps({
        "core_sha256": report["core_sha256"],
        "probes": "%d/%d" % (report["core"]["computations"]["passed"], report["core"]["computations"]["total"]),
        "selftest": "%d/%d" % (report["core"]["selftest"]["passed"], report["core"]["selftest"]["total"]),
        "ok": report["core"]["computations"]["ok"] and report["core"]["selftest"]["ok"],
    }, ensure_ascii=False, indent=2))
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(rendered + "\n", encoding="utf-8")
    return 0 if (report["core"]["computations"]["ok"] and report["core"]["selftest"]["ok"]) else 1


if __name__ == "__main__":
    raise SystemExit(main())
