# 22 · VALUATION-PROTO-09 与 RESIDUE-VALUATION-01 内部收口

> **日期**：2026-12-24 · **上游提交**：TOE-SYLVA `b35fde85`（D-协议 **v3.2**） · **状态**：内部收口 `Reconciled`，外部收讫仍 `false`（L1）。
> **独立性**：按 `docs/18` §5 独立立项，不引用 `RESIDUE-CUT-01` / `RESIDUE-LOCAL-01` 任何中间结论；仅与 `ADELIC-PROTO-08` 的高度预算作正交性对照。

## 1. 核心定位：载体独立性的精确断点

`protocol/VALUATION_PROTO_09.md` 把 §1.8 `valuation_coherence` 的断点定位为一个可计算量：ATG 下界中的整除阶必须是**分母位置上的有效整除增益**

$$\gamma_{v_b}(G)\ :=\ \min_{i,j} v_{v_b}(G_{ij}),\qquad q_{\rm eff}=\gamma_{v_b}(G).$$

| 情形 | 有效增益 | 统一下界 | 结论 |
|---|---|---|---|
| 同赋值 $p=\ell$ | $q_{\rm eff}=q$ | $B_m(\epsilon,b,q,r)=(1-\epsilon^2)r\dfrac{q-c_m}{q+b}$，$c_m=\log_m(1+\epsilon/\sqrt{1-\epsilon^2})$ | 对 $m\in\{2,3,5,7\}$ 载体独立，随 $b/q$ 单调且 $\le r$；$b/q\to0$ 稳定 |
| 混赋值 $p\neq\ell$ | $q_{\rm eff}=0$ | $B_m=0$ | $\ell$ 为 $v_b$-单位，整除增益归零，与 $q$ 大小无关 |

- 数值锚点：$\epsilon=0.05,b=0,q_{\rm eff}=8,r=8,m=2$ ⇒ $B_2=7.90970083$，$q\to10^4$ 时趋于 $(1-\epsilon^2)r$。
- 受控 adelic 家族：须交 $S_b\cap S_q\neq\emptyset$ 的公共位置 $v_*$ 与 $\delta_*=b_*/q_*\to0$；链级按 `ERR-PROTO-05` 地板律 $(b_c,q_c)=(b_k,\min_i q_i)$ 总账。

## 2. 必败见证（不可删除）

- **A · 混赋值 $2^{-b}/3^{q}$**：$Z=2^{-4}$、$G=3^{1}$ ⇒ $\gamma_2(G)=0$、$B_2=0$，格 $2^{-4}\mathbb Z+3^1\mathbb Z$ 的最小正步长恒 $1/16<1$，与 $q$ 无关；一般整数崩溃阈值 $p^{bR}>\ell^{q(s-R)}$。必败句「取 $Z\in2^{-b}\mathbb Z$、$G\in3^q\mathbb Z$ 仍得统一余子式下界」→ 现假。
- **B · 高度预算正交**：同高度 $h=\log 6$ 的两实例 $T_{\rm coh}=(1/2)^7,3$（分母位置 $\{2\}$）与 $T_{\rm inc}=(1/6)^8$（分母位置 $\{2,3\}$）均满足 `ADELIC-PROTO-08` 的 $\kappa\le h$，但有效增益分别为 $q$ 与 $0$；标量 $h(T)$ 不是 `valuation_coherence` 的充分统计量。
- **C · 边界**：内部收口仅表示崩溃机制已书面定位、必败见证已机器复核，**不宣称**混赋值可恢复余子式下界；不触碰 `RESIDUE-ALPHA-03`（$\delta_1$ 第一性硬前置未满足）与 `RESIDUE-BALANCE-01`（降级）。

## 3. 落库与验证

- D-协议升 **v3.2**：§1.14 `VALUATION-COHERENCE-ADMISSIBILITY` 四字段门禁；`RESIDUE-VALUATION-01 → Reconciled(VALUATION-PROTO-09 位置配对与有效增益条款已书面声明)` / L1，`receiptConfirmed=false`、`eligible_to_promote=false`；`GENERALIZED_TWO_ERROR_INTERFACE.md` 同步边界说明；另顺带更正 `CUT_PROTO_07.md` §4 双误差下界数值笔误为与已提交 `cut_pricing_results.json` 一致的 $7.90970083/6.32776066/5.27313388/3.95485041$。
- 新探测器 `protocol/valuation_coherence_probe.py` → `protocol/valuation_coherence_results.json`：5/5 探针、20/20 自测、`valuation_coherence_gate()` 三态（内部齐备无外部收讫 = `UNTESTED`）、确定性 `core_sha256 = 53808d3d611d545a8f3847c3b809450954a792cf72492e2c3e8996c24a777924`；伪造 `external_receipt_confirmed` 实测 `exit=1`。CI 增 `valuation-coherence` job（21 jobs）。
- P0 外部收讫包同步扩为**七条**（新增 `protocol/receipt_requests/REQ-VALUATION-01.md`，完整性探针升 v2、新回执 `d9c04a6b5e552088d19baf85496c4ca4935cedb9cfc8ea494815a95236e37eee`）；排除项仅余 `ALPHA-03` / `BALANCE-01`（见 `docs/19` 同步更新）。
- 十二套探测器全量回归 **163/163** 自测全绿、`hollow_guard` delta=0、`verify_honest_repo.py --ci` 全绿；两仓工作树干净。

## 4. 下一步

按 `docs/18` §5：P0 七条外部收讫请求包已齐备，等待外部审阅方逐条书面签字回执后方可更新 `receiptConfirmed`；P2 `RESIDUE-ALPHA-03` 四项合取仍受 $\delta_1$ 第一性导出硬前置约束，不得越级。
