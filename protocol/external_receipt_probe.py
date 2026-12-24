#!/usr/bin/env python3
"""外部收讫包完整性探测器（EXTERNAL_RECEIPT_PACKAGE / D-协议 v2.9 后续 P0）。

职责：验证八条 Reconciled 残余的一页外部收讫请求齐备、元数据完整、
未伪造外部收讫、引用回执 core_sha256 可独立重算、条款与必败句锚点对齐、
排除项未被夹带、签名栏为空。不产生任何外部收讫结论。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
INDEX_FILE = "EXTERNAL_RECEIPT_PACKAGE.md"
CHECKLIST_FILE = "INTERFACE_DECONSTRUCTION_CHECKLIST.md"

EXPECTED_IDS = ["RESIDUE-ERR-01", "RESIDUE-LOCAL-01", "RESIDUE-SPEC-01",
                "RESIDUE-NORM-02", "RESIDUE-CUT-01", "RESIDUE-ADELIC-01",
                "RESIDUE-VALUATION-01", "RESIDUE-BALANCE-01"]
EXCLUDED_IDS = [
    "RESIDUE-ALPHA-03",
]
REQ_FILE = {
    "RESIDUE-ERR-01": "receipt_requests/REQ-ERR-01.md",
    "RESIDUE-LOCAL-01": "receipt_requests/REQ-LOCAL-01.md",
    "RESIDUE-SPEC-01": "receipt_requests/REQ-SPEC-01.md",
    "RESIDUE-NORM-02": "receipt_requests/REQ-NORM-02.md",
    "RESIDUE-CUT-01": "receipt_requests/REQ-CUT-01.md",
    "RESIDUE-ADELIC-01": "receipt_requests/REQ-ADELIC-01.md",
    "RESIDUE-VALUATION-01": "receipt_requests/REQ-VALUATION-01.md",
    "RESIDUE-BALANCE-01": "receipt_requests/REQ-BALANCE-01.md",
}
REQUIRED_FIELDS = [
    "residue_id", "current_verdict", "eligible_to_promote",
    "external_receipt_confirmed", "clause", "clause_doc", "clause_marker",
    "gate_script", "receipt_file", "core_sha256", "checklist_anchor",
]
FORM_FIELDS = ["reviewer", "date", "decision (ACCEPT / REJECT)", "comment"]


def canonical_json(obj: dict) -> str:
    return json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def core_sha256(core: dict) -> str:
    return hashlib.sha256(canonical_json(core).encode("utf-8")).hexdigest()


def read_text(name: str) -> str:
    return (HERE / name).read_text(encoding="utf-8")


def parse_request(name: str) -> tuple[dict, str]:
    """解析一页请求开头的 ```text 元数据块；返回 (metadata, body)。"""
    text = read_text(name)
    m = re.search(r"```text\s*\n(.*?)\n```", text, re.S)
    meta: dict = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        body = text[m.end():]
    else:
        body = text
    return meta, body


def parse_form_values(body: str) -> dict:
    """解析末尾外部回执空表的填写值。"""
    out: dict = {}
    in_form = False
    for line in body.splitlines():
        if "外部收讫回执（由审阅方填写）" in line:
            in_form = True
            continue
        if not in_form:
            continue
        m = re.match(r"^\|\s*(.+?)\s*\|\s*(.*?)\s*\|$", line.strip())
        if m:
            key, val = m.group(1), m.group(2)
            if key in ("内容", "---") or set(key) <= {"-", ":"}:
                continue
            out[key] = val
    return out


def load_receipt_hash(name: str) -> tuple[str | None, str | None]:
    """从已提交回执独立重算 core_sha256（不信任其自报字段）。"""
    try:
        data = json.loads(read_text(name))
    except (OSError, ValueError):
        return None, None
    core = data.get("core")
    if not isinstance(core, dict):
        return None, data.get("core_sha256")
    return core_sha256(core), data.get("core_sha256")


def build_selftest_cases() -> list[dict]:
    cases: list[dict] = []

    def add(cid: str, desc: str, expect, actual) -> None:
        cases.append({"id": cid, "description": desc, "expected": expect,
                      "actual": actual, "passed": expect == actual})

    index = read_text(INDEX_FILE)
    checklist = read_text(CHECKLIST_FILE)
    reqs = {rid: parse_request(REQ_FILE[rid]) for rid in EXPECTED_IDS
            if (HERE / REQ_FILE[rid]).exists()}

    add("E01_index_lists_eight_requests", "总索引列出八条请求 ID", True,
        all(f"`{REQ_FILE[rid]}`" in index for rid in EXPECTED_IDS))
    add("E02_eight_request_files_present", "八份一页请求文件齐备", 8, len(reqs))
    add("E03_metadata_complete", "每份请求 11 个元数据字段齐全", True,
        len(reqs) == 8 and all(all(k in m for k in REQUIRED_FIELDS) for m, _ in reqs.values()))
    add("E04_residue_id_match", "元数据 residue_id 与文件名映射一致", True,
        all(m.get("residue_id") == rid for rid, (m, _) in reqs.items()))
    add("E05_eligible_to_promote_false", "八条均保持 eligible_to_promote=false", True,
        all(m.get("eligible_to_promote") == "false" for m, _ in reqs.values()))
    add("E06_external_receipt_not_forged", "八条均未伪造 external_receipt_confirmed=true", True,
        all(m.get("external_receipt_confirmed") == "false" for m, _ in reqs.values()))

    declared_ok = []
    recomputed_ok = []
    for rid, (m, _) in reqs.items():
        f = m.get("receipt_file", "")
        declared_ok.append(m.get("core_sha256") == load_receipt_hash(f)[1] and bool(m.get("core_sha256")))
        recomputed_ok.append(m.get("core_sha256") == load_receipt_hash(f)[0] and bool(m.get("core_sha256")))
    add("E07_declared_hash_matches_receipt", "请求声明哈希与回执自报 core_sha256 一致", 8, sum(declared_ok))
    add("E08_hash_independently_recomputed", "回执 core 重算哈希与请求声明一致", 8, sum(recomputed_ok))

    add("E09_gate_script_exists", "门禁脚本文件存在", 8,
        sum((HERE / m["gate_script"]).exists() for m, _ in reqs.values() if "gate_script" in m))
    add("E10_clause_doc_marker_exists", "条款文档含对应条款标记", 8,
        sum(m["clause_marker"] in read_text(m["clause_doc"])
            for m, _ in reqs.values() if "clause_marker" in m and "clause_doc" in m
            and (HERE / m["clause_doc"]).exists()))
    add("E11_checklist_anchor_aligned", "必败句锚点出现在 D-协议 §4 登记表", 8,
        sum(m["checklist_anchor"] in checklist for m, _ in reqs.values() if "checklist_anchor" in m))

    add("E12_index_hash_table_aligned", "总索引哈希表与八份请求一致", 8,
        sum(m.get("core_sha256", "") in index for m, _ in reqs.values()))

    add("E13_exclusions_declared", "总索引列明一条排除项且无对应请求文件", True,
        all(rid in index and rid not in REQ_FILE.values() for rid in EXCLUDED_IDS)
        and not any((HERE / f"receipt_requests/REQ-{rid.removeprefix('RESIDUE-')}.md").exists()
                    for rid in EXCLUDED_IDS))
    add("E14_receipt_forms_blank", "外部回执四栏全部为空（无伪造签字/日期/裁决）", True,
        all(parse_form_values(body).get(k, "") == ""
            for _, body in reqs.values() for k in FORM_FIELDS))
    return cases


def build_probes() -> list[dict]:
    c = build_selftest_cases()
    by_id = {x["id"]: x["passed"] for x in c}

    def probe(name: str, desc: str, cond: bool) -> dict:
        return {"probe": name, "verdict": "OK" if cond else "FAIL", "description": desc}

    tamper_sensitive = core_sha256({"a": 1}) != core_sha256({"a": 2})
    return [
        probe("P1_package_completeness", "索引、八份请求、11 字段元数据齐备",
              all(by_id[k] for k in ("E01_index_lists_eight_requests", "E02_eight_request_files_present",
                                     "E03_metadata_complete", "E04_residue_id_match"))),
        probe("P2_no_forged_receipt", "未伪造收讫且签名栏空白",
              all(by_id[k] for k in ("E05_eligible_to_promote_false",
                                     "E06_external_receipt_not_forged", "E14_receipt_forms_blank"))),
        probe("P3_hash_integrity", "八份回执哈希声明与独立重算一致",
              all(by_id[k] for k in ("E07_declared_hash_matches_receipt",
                                     "E08_hash_independently_recomputed", "E12_index_hash_table_aligned"))),
        probe("P4_clause_and_witness_alignment", "门禁脚本、条款标记、必败句锚点对齐",
              all(by_id[k] for k in ("E09_gate_script_exists", "E10_clause_doc_marker_exists",
                                     "E11_checklist_anchor_aligned"))),
        probe("P5_exclusion_and_tamper_guard", "排除项未夹带且摘要机制可检出篡改",
              by_id["E13_exclusions_declared"] and tamper_sensitive),
    ]


def build_core() -> tuple[dict, list[dict], list[dict]]:
    selftest = build_selftest_cases()
    probes = build_probes()
    requests = []
    for rid in EXPECTED_IDS:
        p = HERE / REQ_FILE[rid]
        if p.exists():
            meta, _ = parse_request(REQ_FILE[rid])
            requests.append(meta)
    hashes = {}
    for rid in EXPECTED_IDS:
        f = requests[[r["residue_id"] for r in requests].index(rid)]["receipt_file"] if any(
            r["residue_id"] == rid for r in requests) else None
        if f:
            recalc, declared = load_receipt_hash(f)
            hashes[f] = {"declared": declared, "recomputed": recalc}
    core = {
        "schema": "external-receipt-package-v3",
        "index_file": INDEX_FILE,
        "checklist_file": CHECKLIST_FILE,
        "expected_ids": EXPECTED_IDS,
        "excluded_ids": EXCLUDED_IDS,
        "requests": requests,
        "receipt_hashes": hashes,
        "form_fields": FORM_FIELDS,
        "status": "PENDING_EXTERNAL_RECEIPT",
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
    parser = argparse.ArgumentParser(description="外部收讫包完整性探测器")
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
    command = "python framework/external_receipt_probe.py --generated-at %s" % generated_at
    report = build_report(generated_at, command, ".")
    if args.json:
        args.json.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    s = report["summary"]
    print(json.dumps({"summary": report["summary"], "core_sha256": report["core_sha256"]}, ensure_ascii=False))
    return 0 if s["all_green"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
