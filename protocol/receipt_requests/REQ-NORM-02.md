# REQ-NORM-02 — `RESIDUE-NORM-02` 外部收讫请求（一页）

```text
residue_id: RESIDUE-NORM-02
current_verdict: Reconciled(规范化协议已书面声明)/L1
eligible_to_promote: false
external_receipt_confirmed: false
clause: NORM-PROTO-03（03_mathematical_framework.md §1.2）
clause_doc: 03_mathematical_framework.md
clause_marker: NORM-PROTO-03
gate_script: generalized_two_error_interface.py
receipt_file: generalized_two_error_results.json
core_sha256: 7c6749f1a3ef9043971e87d30b838bc5a9e25006df907f10cb29d8804bde9b3a
checklist_anchor: 未声明口径即可令谱表示与定义 1.2.1 自动一致
```

## 1. 声明正文（内部已完成）

`NORM-PROTO-03` 固定 $\delta_1=1/2$ 与口径 Q/W 换算 $\tilde L=\delta_1 L$，并同步修订 `03_mathematical_framework.md` 定理 1.3.2/1.3.3/1.3.4：定理 1.3.2 $\langle C\rangle=\frac1n\mathrm{Tr}(\tilde D)=\frac{\delta_1}{n}\mathrm{Tr}(D)$；定理 1.3.3 改为 $x_{v_*}=-(n-1)$、其余 $x_j=1$，得 $\tilde\lambda_2\le\frac{n}{n-1}\min C\Leftrightarrow\lambda_2\le\frac{2n}{n-1}\min C$；定理 1.3.4 口径 Q 无因子、口径 W 带 $\delta_1$。

## 2. 必败见证对照

- `must_fail_sentence`：「在 $w=1$、$\delta=1/(1+d^2)$ 下，未声明口径即可令谱表示与定义 1.2.1 自动一致」→ **现假**（严格因子 2）。
- G-B2 在 P3/K3/C4/K1_3/K3_weighted 五图口径 Q/W 全一致（误差 $<10^{-8}$）；未口径化的旧 Fiedler 不等式 $\lambda_2\le\frac{n}{n-1}\min C$ 作负对照 5/5 失败。
- **单独悬置项**：§5.1 $\alpha$ 口径复核仍待完成（`ALPHA_NORMALIZATION_AUDIT.md`：口径 Q/W 不改 $\langle C\rangle$，4 倍灵敏度来自 $\delta_1$；`RESIDUE-ALPHA-03` 独立维持 `Overclaim`），本条收讫**不覆盖** §5.1。

## 3. 机器复核入口

`python framework/generalized_two_error_interface.py --verify-receipt framework/generalized_two_error_results.json`（4/4 演练、11/11 自测；`core_sha256 = 7c6749f1…de9b3a`）。

## 4. 请求审阅方确认

仅请确认 `NORM-PROTO-03` 口径声明与 G-B2 五图复核；§5.1 α 口径不含在内，**收讫前 `external_receipt_confirmed=false`、`eligible_to_promote=false` 保持不变**。

| 外部收讫回执（由审阅方填写） | 内容 |
|---|---|
| reviewer | |
| date | |
| decision (ACCEPT / REJECT) | |
| comment | |
