#!/usr/bin/env python3
"""GOVERNANCE LEDGER 一致性探测器（D-协议 v3.5 治理维护门禁；不新增准入条款）。

职责：跨文件复核治理台账，防止文档/回执/收讫包/CI 之间悄悄漂移：
  1. 十四份探测器回执逐份重算 core_sha256（不篡改），且 summary 全绿；
  2. 自测计数汇总与声明一致（14 套、214/214），回执缺失/失败即报错；
  3. D-协议 §4 残余登记表共九条：八条 Reconciled、一条 Overclaim(ALPHA-03)，
     且每条均维持 eligible_to_promote=false 措辞；
  4. P0 外部收讫包共八条，status=PENDING_EXTERNAL_RECEIPT，全部
     external_receipt_confirmed=false、eligible_to_promote=false，排除项仅
     RESIDUE-ALPHA-03；任何回执 core 中出现 true 的收讫/升档标记即判伪造；
  5. 交接文件与 D-协议版本头一致（v3.5），含最新计数/八份请求名/九条残余，
     且过期表述（93/93、八套探测器、七条残余、旧收讫哈希）已清除；
  6. CI 工作流覆盖全部探测器 job（含本探针 governance-consistency，共 24 jobs）。

本探测器只读、不改任何残余裁决；CI 文件在归档库协议目录中可能不存在，
此时 CI 相关子项记为缺席（不作为失败），核心哈希随环境自然不同。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

TOL = 1e-8
HERE = Path(__file__).resolve().parent

CHECKLIST_VERSION = "v3.5"
EXPECTED_RESIDUE_RECONCILED = 8
EXPECTED_RESIDUE_OVERCLAIM = 1
EXPECTED_SELFTEST_TOTAL = 214
EXPECTED_P0 = 8
EXPECTED_CI_JOBS = 24
EXCLUDED = ["RESIDUE-ALPHA-03"]
STALE_HANDOVER = ["93/93", "八套探测器", "七条残余", "v2.0→v2.9 全程"]
STALE_CHECKLIST = ["七条残余", "e8551d61", "六条一页收讫请求"]

# (回执基名, 预期自测数, CI job 名)
DETECTORS = [
    ("interface_deconstruction", 9, "interface-deconstruction"),
    ("generalized_two_error", 11, "generalized-two-error"),
    ("locality_partition", 10, "locality-partition-probe"),
    ("alpha_normalization", 8, "alpha-normalization-audit"),
    ("local_proto_04", 9, "local-proto-04"),
    ("atg_axiom_check", 12, "atg-axiom-check"),
    ("two_error_composition", 18, "two-error-composition"),
    ("spectral_budget", 16, "spectral-budget"),
    ("external_receipt", 14, "external-receipt-package"),
    ("cut_pricing", 14, "cut-pricing"),
    ("adelic_height", 22, "adelic-height-budget"),
    ("valuation_coherence", 20, "valuation-coherence"),
    ("balance_budget", 27, "coincidence-balance"),
    ("alpha_derivation_gate", 24, "alpha-derivation-gate"),
]
SELF_JOB = "governance-consistency"


def canonical_json(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def selftest_counts(receipt: dict) -> tuple[int, int]:
    if isinstance(receipt.get("summary"), dict) and "selftest_total" in receipt["summary"]:
        s = receipt["summary"]
        return int(s["selftest_passed"]), int(s["selftest_total"])
    st = receipt["core"]["selftest"]
    return int(st["passed"]), int(st["total"])


def parse_residue_rows(checklist: str) -> dict[str, dict]:
    rows: dict[str, dict] = {}
    lines = checklist.splitlines()
    for line in lines:
        if not line.startswith("| `RESIDUE-"):
            continue
        parts = [p.strip() for p in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
        if len(parts) < 5:
            continue
        rid = parts[0].strip("`")
        rows[rid] = {"verdict": parts[3], "eligible": parts[4]}
    for i, line in enumerate(lines):
        m = re.match(r"^\| `residue_id` \| `(RESIDUE-[A-Z]+-\d+)` \|$", line.strip())
        if not m:
            continue
        rid = m.group(1)
        if rid in rows:
            continue
        verdict = eligible = ""
        for probe_line in lines[i + 1:i + 22]:
            vm = re.match(r"^\| `verdict` \| (.+) \|$", probe_line.strip())
            em = re.match(r"^\| `eligible_to_promote` \| (.+) \|$", probe_line.strip())
            if vm:
                verdict = vm.group(1)
            if em:
                eligible = em.group(1)
        if verdict or eligible:
            rows[rid] = {"verdict": verdict, "eligible": eligible}
    return rows


def find_ci() -> Path | None:
    for cand in (HERE.parent / ".github" / "workflows" / "ci.yml",
                 HERE / ".github" / "workflows" / "ci.yml"):
        if cand.exists():
            return cand
    return None


def ci_job_names(ci_text: str) -> list[str]:
    marker = chr(10) + "jobs:" + chr(10)
    idx = ci_text.find(marker)
    body = ci_text[idx:] if idx >= 0 else ci_text
    return re.findall(r"^  ([a-z0-9][a-z0-9-]*):\s*$", body, flags=re.M)


def truthy_flag_count(cores: list[dict]) -> int:
    count = 0

    def walk(x):
        nonlocal count
        if isinstance(x, dict):
            for k, v in x.items():
                if k in ("external_receipt_confirmed", "eligible_to_promote") and v is True:
                    count += 1
                walk(v)
        elif isinstance(x, list):
            for item in x:
                walk(item)

    for c in cores:
        walk(c)
    return count


def collect_state() -> dict:
    checklist_path = HERE / "INTERFACE_DECONSTRUCTION_CHECKLIST.md"
    handover_path = HERE / "WORK_STATUS_AND_HANDOVER.md"
    checklist = read_text(checklist_path)
    handover = read_text(handover_path)

    receipts = []
    missing = []
    hashes_ok = []
    counts = []
    cores = []
    for base, expected_self, job in DETECTORS:
        path = HERE / (base + "_results.json")
        if not path.exists():
            missing.append(base)
            continue
        rec = load_json(path)
        receipts.append(base)
        cores.append(rec["core"])
        hashes_ok.append(core_sha256(rec["core"]) == rec.get("core_sha256"))
        counts.append(selftest_counts(rec))

    total_self = sum(t for _, t in counts)
    passed_self = sum(p for p, _ in counts)
    declared_self_ok = all(expected == total for expected, (_, total) in zip(
        [e for _, e, _ in DETECTORS], counts))

    rows = parse_residue_rows(checklist)
    reconciled = sorted(k for k, v in rows.items() if "Reconciled" in v["verdict"])
    overclaim = sorted(k for k, v in rows.items() if "Overclaim" in v["verdict"])
    eligible_all_false = all("false" in v["eligible"] for v in rows.values())

    p0 = load_json(HERE / "external_receipt_results.json")["core"]
    p0_requests = p0["requests"]
    p0_ids = [r["residue_id"] for r in p0_requests]
    p0_all_false = all(r.get("external_receipt_confirmed") == "false"
                       and r.get("eligible_to_promote") == "false" for r in p0_requests)
    req_files = [HERE / "receipt_requests" / ("REQ-" + rid[len("RESIDUE-"):] + ".md")
                 for rid in p0_ids]
    req_present = [f.exists() for f in req_files]
    req_false = []
    for f in req_files:
        if f.exists():
            txt = read_text(f)
            req_false.append("external_receipt_confirmed: false" in txt
                             and "eligible_to_promote: false" in txt)
        else:
            req_false.append(False)

    m = re.search(r"\*\*版本\*\*：(v[0-9.]+)", checklist)
    checklist_version = m.group(1) if m else ""
    m2 = re.search(r"对应协议版本\*\*：D-协议 (v[0-9.]+)", handover)
    handover_version = m2.group(1) if m2 else ""
    stale_handover = [s for s in STALE_HANDOVER if s in handover]
    stale_checklist = [s for s in STALE_CHECKLIST if s in checklist]

    handover_has_residues = all(rid in handover for rid in rows)
    handover_has_requests = all(("REQ-" + rid[len("RESIDUE-"):] + ".md") in handover
                                for rid in p0_ids)

    ci_path = find_ci()
    ci_present = ci_path is not None
    jobs = ci_job_names(read_text(ci_path)) if ci_present else []
    expected_jobs = [job for _, _, job in DETECTORS] + [SELF_JOB]
    ci_covered = [j in jobs for j in expected_jobs]

    return {
        "checklist_version": checklist_version,
        "handover_version": handover_version,
        "detectors": receipts,
        "missing": missing,
        "hashes_ok": hashes_ok,
        "counts": counts,
        "selftest_total": total_self,
        "selftest_passed": passed_self,
        "declared_self_ok": declared_self_ok,
        "residue_rows": rows,
        "reconciled": reconciled,
        "overclaim": overclaim,
        "eligible_all_false": eligible_all_false,
        "p0_ids": p0_ids,
        "p0_status": p0.get("status"),
        "p0_excluded": p0.get("excluded_ids"),
        "p0_all_false": p0_all_false,
        "req_present": req_present,
        "req_false": req_false,
        "truthy_flags": truthy_flag_count(cores),
        "stale_handover": stale_handover,
        "stale_checklist": stale_checklist,
        "handover_has_residues": handover_has_residues,
        "handover_has_requests": handover_has_requests,
        "handover_has_count": ("238/238" in handover) and ("214/214" in handover)
        and ("十五套探测器" in handover),
        "checklist_p0_line_ok": ("八条一页收讫请求" in checklist) and ("c2df413c" in checklist),
        "ci_present": ci_present,
        "ci_jobs": len(jobs),
        "ci_covered": ci_covered,
        "expected_jobs": expected_jobs,
    }


def build_core() -> tuple[dict, list[dict], list[dict]]:
    st = collect_state()
    n_det = len(st["detectors"])
    all_hash = n_det == len(DETECTORS) and all(st["hashes_ok"])
    all_green = (st["selftest_total"] == st["selftest_passed"] == EXPECTED_SELFTEST_TOTAL
                 and st["declared_self_ok"] and not st["missing"])
    residue_total = len(st["residue_rows"])
    total = residue_total
    ci_ok = (all(st["ci_covered"]) and st["ci_jobs"] == EXPECTED_CI_JOBS) if st["ci_present"] else True

    expected_map = {base: e for base, e, _ in DETECTORS}
    per_detector = {}
    for (base, expected_self, _), (passed, tot) in zip(DETECTORS, st["counts"]):
        per_detector[base] = {
            "selftest_passed": passed,
            "selftest_total": tot,
            "expected_total": expected_self,
            "aligned": passed == tot == expected_self,
        }

    core = {
        "schema": "governance-consistency-v1",
        "checklist_version": st["checklist_version"],
        "handover_version": st["handover_version"],
        "detector_count": n_det,
        "detector_expected": len(DETECTORS),
        "receipt_hashes_recomputed_ok": sum(1 for x in st["hashes_ok"] if x),
        "per_detector": per_detector,
        "selftest_passed": st["selftest_passed"],
        "selftest_total": st["selftest_total"],
        "selftest_expected": EXPECTED_SELFTEST_TOTAL,
        "all_green": all_green,
        "residues": {
            "total": residue_total,
            "reconciled": st["reconciled"],
            "reconciled_count": len(st["reconciled"]),
            "overclaim": st["overclaim"],
            "overclaim_count": len(st["overclaim"]),
            "eligible_all_false": st["eligible_all_false"],
        },
        "p0": {
            "count": len(st["p0_ids"]),
            "ids": st["p0_ids"],
            "status": st["p0_status"],
            "excluded_ids": st["p0_excluded"],
            "all_external_false": st["p0_all_false"],
            "request_files_present": sum(1 for x in st["req_present"] if x),
            "request_files_all_false": sum(1 for x in st["req_false"] if x),
        },
        "forged_flag_count": st["truthy_flags"],
        "docs": {
            "stale_handover": st["stale_handover"],
            "stale_checklist": st["stale_checklist"],
            "handover_lists_all_residues": st["handover_has_residues"],
            "handover_lists_all_requests": st["handover_has_requests"],
            "handover_counts_ok": st["handover_has_count"],
            "checklist_p0_line_ok": st["checklist_p0_line_ok"],
        },
        "ci": {
            "present": st["ci_present"],
            "jobs_total": st["ci_jobs"],
            "jobs_expected": EXPECTED_CI_JOBS,
            "all_detector_jobs_present": all(st["ci_covered"]),
            "coverage": st["ci_covered"],
        },
        "must_fail_sentence": "文档写着全绿、回执却对不上哈希或计数立即翻车；任一 false 被写成 true 即判伪造",
        "boundary": "只读复核，不改任何残余裁决，不翻真 external_receipt_confirmed",
    }

    # ---- 自测（已知答案）----
    cases = []

    def add(cid, desc, expected, actual, tol=0.0):
        ok = (abs(expected - actual) <= tol) if isinstance(expected, float) and isinstance(actual, float) else (expected == actual)
        cases.append({"id": cid, "description": desc, "expected": expected, "actual": actual, "passed": ok})

    add("G1_detector_count", "回执套数 = 14", 14, n_det)
    add("G2_hashes_recomputed", "14 份回执哈希独立重算全过", 14, core["receipt_hashes_recomputed_ok"])
    add("G3_selftest_total", "自测总数 = 214", 214, st["selftest_total"])
    add("G4_selftest_passed", "自测通过数 = 214", 214, st["selftest_passed"])
    add("G5_all_green", "汇总全绿且每套计数与声明一致", True, all_green)
    add("G6_residue_total", "D-协议 §4 登记表共 9 条残余", 9, residue_total)
    add("G7_reconciled_count", "Reconciled 八条", 8, len(st["reconciled"]))
    add("G8_overclaim_only_alpha", "Overclaim 仅 RESIDUE-ALPHA-03", ["RESIDUE-ALPHA-03"], st["overclaim"])
    add("G9_eligible_all_false", "九条均维持 eligible_to_promote=false 措辞", True, st["eligible_all_false"])
    add("G10_p0_count", "P0 收讫包八条", 8, len(st["p0_ids"]))
    add("G11_p0_status_pending", "收讫包状态 PENDING_EXTERNAL_RECEIPT", "PENDING_EXTERNAL_RECEIPT", st["p0_status"])
    add("G12_p0_excluded", "排除项仅 RESIDUE-ALPHA-03", ["RESIDUE-ALPHA-03"], st["p0_excluded"])
    add("G13_p0_all_false", "八条均 external_receipt_confirmed=false 且 eligible=false", True, st["p0_all_false"])
    add("G14_req_files_present", "八份 REQ 请求文件在盘", 8, core["p0"]["request_files_present"])
    add("G15_req_files_false", "八份请求文件元数据均为 false", 8, core["p0"]["request_files_all_false"])
    add("G16_no_forged_flags", "全部回执 core 无 true 的收讫/升档标记", 0, st["truthy_flags"])
    add("G17_versions_match", "交接文件与 D-协议版本头一致 = v3.5", (True, True),
        (st["checklist_version"] == st["handover_version"] == CHECKLIST_VERSION,
         bool(st["checklist_version"])))
    add("G18_stale_handover_cleared", "交接文件过期表述已清除", [], st["stale_handover"])
    add("G19_stale_checklist_cleared", "D-协议过期表述与旧哈希已清除", [], st["stale_checklist"])
    add("G20_handover_lists_residues", "交接文件列出全部九条残余", True, st["handover_has_residues"])
    add("G21_handover_lists_requests", "交接文件列出八份 REQ 文件名", True, st["handover_has_requests"])
    add("G22_handover_counts", "交接文件含 238/238、214/214 与十五套探测器", True, st["handover_has_count"])
    add("G23_ci_coverage", "CI 覆盖全部 14 套回执 job 与本探针（若 ci.yml 存在）", True, ci_ok)
    add("G24_ci_job_total", "ci.yml job 总数 = 24（若存在）", 24 if st["ci_present"] else 0,
        st["ci_jobs"] if st["ci_present"] else 0)

    # ---- 探针 ----
    probes = [
        {"probe": "P1_receipt_integrity", "description": "14 份回执哈希重算与全绿",
         "cases": {"G1": n_det == 14, "G2": core["receipt_hashes_recomputed_ok"] == 14,
                   "G5": all_green},
         "verdict": "OK" if (n_det == 14 and all_hash and all_green) else "BREAK"},
        {"probe": "P2_ledger_counts", "description": "残余九条（8+1）、自测 214、P0 八条",
         "cases": {"G6": residue_total == 9, "G7": len(st["reconciled"]) == 8,
                   "G8": st["overclaim"] == ["RESIDUE-ALPHA-03"],
                   "G10": len(st["p0_ids"]) == 8},
         "verdict": "OK" if (residue_total == 9 and len(st["reconciled"]) == 8
                             and st["overclaim"] == ["RESIDUE-ALPHA-03"]
                             and len(st["p0_ids"]) == 8) else "BREAK"},
        {"probe": "P3_no_forged_receipt", "description": "八条 P0 未伪造、无 true 标记、请求文件齐备",
         "cases": {"G11": st["p0_status"] == "PENDING_EXTERNAL_RECEIPT",
                   "G12": st["p0_excluded"] == EXCLUDED,
                   "G13": st["p0_all_false"], "G14": core["p0"]["request_files_present"] == 8,
                   "G15": core["p0"]["request_files_all_false"] == 8,
                   "G16": st["truthy_flags"] == 0},
         "verdict": "OK" if (st["p0_status"] == "PENDING_EXTERNAL_RECEIPT"
                             and st["p0_excluded"] == EXCLUDED and st["p0_all_false"]
                             and core["p0"]["request_files_present"] == 8
                             and core["p0"]["request_files_all_false"] == 8
                             and st["truthy_flags"] == 0) else "BREAK"},
        {"probe": "P4_docs_synced", "description": "版本头一致、过期表述清除、交接列全残余与请求",
         "cases": {"G17": st["checklist_version"] == st["handover_version"] == CHECKLIST_VERSION,
                   "G18": not st["stale_handover"], "G19": not st["stale_checklist"],
                   "G20": st["handover_has_residues"], "G21": st["handover_has_requests"],
                   "G22": st["handover_has_count"], "G23x": st["checklist_p0_line_ok"]},
         "verdict": "OK" if (st["checklist_version"] == st["handover_version"] == CHECKLIST_VERSION
                             and not st["stale_handover"] and not st["stale_checklist"]
                             and st["handover_has_residues"] and st["handover_has_requests"]
                             and st["handover_has_count"] and st["checklist_p0_line_ok"]) else "BREAK"},
        {"probe": "P5_ci_coverage", "description": "CI 覆盖 14 套 + 本探针（若 ci.yml 存在）",
         "cases": {"G23": ci_ok, "G24": st["ci_jobs"] == (EXPECTED_CI_JOBS if st["ci_present"] else 0)},
         "verdict": "OK" if ci_ok else "BREAK"},
    ]
    return core, cases, probes


def build_selftest_cases() -> list[dict]:
    return build_core()[1]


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
    parser = argparse.ArgumentParser(description="治理台账一致性探测器（v3.5 治理维护门禁）")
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
    command = "python framework/governance_consistency_probe.py --generated-at %s" % generated_at
    report = build_report(generated_at, command, ".")
    if args.json:
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"summary": report["summary"], "core_sha256": report["core_sha256"]}, ensure_ascii=False))
    return 0 if report["summary"]["all_green"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
