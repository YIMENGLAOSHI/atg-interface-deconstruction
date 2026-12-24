# 23 · BALANCE-PROTO-10 与 RESIDUE-BALANCE-01 内部收口

> **日期**：2026-12-24 · **上游提交**：TOE-SYLVA `5326c4d5`（D-协议 **v3.3**） · **状态**：判据内部收口 `Reconciled`，`framework/101` 原主张仍 `BREAK(平衡条件未满足)`，外部收讫仍 `false`（L1）。
> **独立性**：按 `docs/18` §5 独立立项，不引用 `CUT-PROTO-07` / `ADELIC-PROTO-08` / `VALUATION-PROTO-09` 的中间结论；**不触碰** `RESIDUE-ALPHA-03` 的 $\delta_1$ 第一性原理导出硬前置，不重建、不背书 `framework/101` 的数值推导。

## 1. 核心定位：巧合概率的合法载体与平衡条件

`protocol/BALANCE_PROTO_10.md` 把「三链汇合把巧合概率压到不可能」拆成可机器复核的声明三元组 $(\mathcal C,\pi,m)$（有限候选链空间、归一化先验、链质量共轭均摊规则）与 ATG 绝对谱高度预算：

$$\beta(\mu)=\max_i\mu_i\le\frac12\iff h_\infty(\mu)=-\log_2\beta(\mu)\ge1\ \text{bit},\qquad h_\infty\le H\le\log_2N .$$

| 命题 | 精确结论 | 数值锚点（示意 $\mathcal C=\{100,\dots,200\},N=101$） |
|---|---|---|
| 有限空间天花板 | 前瞻均匀先验命中 $s$ 条线代价 $h_t=\log_2(N/s)\le\log_2N$ | $\tau=0$：$6.65821148$ bit；$\tau=1$：$5.07324898$ bit |
| 选择偏倚崩溃律 | $\mu_t=s/k+(k-s)/(kN)$；有限 $N$ 存在 $\iff 2s<k$ 且 $N\ge\lceil2(k-s)/(k-2s)\rceil$ | $k=3,s=2$ ⇒ 任意有限 $N$ 击穿；$N=101$ 时 $\beta=203/303\approx0.669966997$ |
| 独立性可加 vs 相关性塌缩 | 前瞻独立 $k$ 链联合命中 $N^{-k}$、代价 $k\log_2N$；共享目标选择塌缩到 $1$、$0$ bit | 三链前瞻 $19.97463445$ bit；共享选择 $0$ bit |

## 2. 必败见证（不可删除）

- **A · 五项声明全缺**：`framework/101` 未给出 $\mathcal C$、$\pi$、$m$，且 $p_{\max}=137$、$n_{\rm CS}=137$ 直接取目标整数值；`balance_gate()` 五项全 `false` ⇒ `BREAK`，巧合概率未定义。原 `must_fail_sentence`「不引入任何先验与均摊、仅由 TOE 内部参数即可前瞻性地把 $\alpha^{-1}$ 落在 $137\pm0.001$」→ 现假。
- **B · 两条目标反解链击穿任意有限枚举**：$k=3,s=2$ 时 $\mu_t=\tfrac23+\tfrac1{3N}>\tfrac12$ 对 $N\in\{1,2,10,101,10^6\}$ 全部成立；增加按目标挑选的链不降低巧合代价，反而摧毁平衡。
- **C · 接近度≠高度**：报告值 $137.0/137.036/137.036$ 的最大偏差 $0.036$，但在见证 B 分布下 $\beta=203/303>1/2$、$h_t\approx0.57783807$ bit。精细数值吻合不能替代全空间高度预算。
- **D · 边界**：内部收口仅表示判据与必败见证已书面声明并机器复核，**不宣称** `framework/101` 三链汇合主张成立，亦不连带升级 `RESIDUE-ALPHA-03`。

## 3. 落库与验证

- D-协议升 **v3.3**：§1.15 `COINCIDENCE-BALANCE-ADMISSIBILITY` 五字段门禁；§4.2 登记卡 `RESIDUE-BALANCE-01 → Reconciled(BALANCE-PROTO-10 链空间/先验/均摊与平衡判据已书面声明)` / L1，同时显式保留 `balance_status_on_101=BREAK(平衡条件未满足)` 与 `eligible_to_promote=false`（五项合取全未满足）。
- 新探测器 `protocol/balance_budget_probe.py` → `protocol/balance_budget_results.json`：5/5 探针、27/27 自测、`balance_gate()` 三态、确定性 `core_sha256 = 85c76336cb49e3531583eccb8fc9e6f41bf92979dbc67f7cd0dbff8c481b6718`；伪造 `external_receipt_confirmed` 实测 `exit=1`。CI 增 `coincidence-balance` job（22 jobs）。
- P0 外部收讫包同步扩为**八条**（新增 `protocol/receipt_requests/REQ-BALANCE-01.md`，完整性探针升 v3、新回执 `c2df413c4217be4251809cf7b33c6fff997aa07120bf3296884922716b4e953e`）；排除项仅余 `RESIDUE-ALPHA-03`（见 `docs/19` 同步更新）。
- 十三套探测器全量回归 **190/190** 自测全绿、回执验证与逐字节确定性 diff 全通过；`hollow_guard` delta=0、`verify_honest_repo.py --ci` 全绿。

## 4. 下一步

按 `docs/18` §5：P0 八条外部收讫请求已齐备，等待外部审阅方逐条书面签字回执后方可更新 `receiptConfirmed`；P2 `RESIDUE-ALPHA-03` 四项合取仍受 $\delta_1$ 第一性导出硬前置约束，不得越级触碰。
