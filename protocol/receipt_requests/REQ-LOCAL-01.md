# REQ-LOCAL-01 — `RESIDUE-LOCAL-01` 外部收讫请求（一页）

```text
residue_id: RESIDUE-LOCAL-01
current_verdict: Reconciled(LOCAL-PROTO-04 格式已书面声明)/L1
eligible_to_promote: false
external_receipt_confirmed: false
clause: LOCAL-PROTO-04（D-协议 §4.3）
clause_doc: LOCAL_PROTO_04.md
clause_marker: LOCAL-PROTO-04
gate_script: local_proto_04_probe.py
receipt_file: local_proto_04_results.json
core_sha256: 8ff3ea268c99e4bbc71957498974a8bfdfb7ab8785536864283327f9cebebc3e
checklist_anchor: 不声明 leg→point 分组即可由 TOE 因果邻域或层化原语唯一确定局域更新与收缩律
```

## 1. 声明正文（内部已完成）

`LOCAL-PROTO-04` 固定最小格式：**节点 = 点**；同点 leg 收缩 $e_i\otimes e_j\mapsto\delta_{ij}$（秩 $d$），异点只能得 $a_ib_j$（秩 $\le1$）；一阶 $C(v)$ 与二阶 $\chi$ 分离。因果邻域 $\mathcal N(v)$ 是异点集合、不是等价关系（P3 上 $d_G\le1$ 非传递），因此不能充当点划分。`NORM-PROTO-03` 无回归；N1–N5 复算 5/5。

## 2. 必败见证对照

- `must_fail_sentence`：「不声明 leg→point 分组即可由 TOE 因果邻域或层化原语唯一确定局域更新与收缩律」→ **现假**。
- 定量 L-A/B/C：同点收缩秩 $d$ vs 异点 $\le1$；$K_{1,3}$ 三分组预算 3/0/6（root=0）或 3/0/4（root=1）；$K_n$ 容量比 $=n-2$ 发散。
- 边界声明：`RESIDUE-CUT-01` 与 `RESIDUE-ADELIC-01` 独立悬置，**不得因本条收讫连带升级**。

## 3. 机器复核入口

`python framework/local_proto_04_probe.py --verify-receipt framework/local_proto_04_results.json`（5/5 探针、9/9 自测；`core_sha256 = 8ff3ea26…c3e`）。局域性定量证据另见 `locality_partition_results.json`（`dcdb2b20…dd168`）。

## 4. 请求审阅方确认

仅请确认「节点=点」格式声明与 L-A/B/C 必败证据，以及不连带升级的边界；**收讫前 `external_receipt_confirmed=false`、`eligible_to_promote=false` 保持不变**。

| 外部收讫回执（由审阅方填写） | 内容 |
|---|---|
| reviewer | |
| date | |
| decision (ACCEPT / REJECT) | |
| comment | |
