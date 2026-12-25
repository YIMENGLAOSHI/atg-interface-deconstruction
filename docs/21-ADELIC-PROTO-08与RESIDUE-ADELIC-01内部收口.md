# 21 · ADELIC-PROTO-08 与 RESIDUE-ADELIC-01 内部收口

> **日期**：2026-12-24 · **上游提交**：TOE-SYLVA `42d132b3`（D-协议 **v3.1**） · **状态**：内部收口 `Reconciled`，外部收讫仍 `false`（L1）。
> **独立性**：按 `docs/18` §5 独立立项，不引用 `RESIDUE-CUT-01` / `RESIDUE-LOCAL-01` 任何中间结论作支撑。

## 1. 核心构造

`protocol/ADELIC_PROTO_08.md` 在 TOE 侧给出精确可算的全局高度与全位置亏损预算（$T=N/D$ 既约，$\gcd(N_{\text{全部}}\cup\{D\})=1$，$M_{\mathbb Q}$ 上 $n_v\equiv1$）：

| 量 | 定义 | 结果 |
|---|---|---|
| 局部参考 | $H_v(T)=\log\max(1,\max_\alpha\vert T_\alpha\vert _v)$ | $h(T)=\sum_v H_v(T)$ 精确分解 |
| 局部期望定价 | $\mathbb E P_v(T)=\frac1n\sum_\alpha\log^+\vert T_\alpha\vert _v$ | $\ell_v=H_v-\mathbb E P_v\ge0$ |
| 全局高度 | $h(T)=\log\max(\|N\|_\infty,D)$ | 仿射 Weil 高度 $h([T:1])$，有限支集 |
| 总亏损 | $\kappa=\sum_v\ell_v=h-\sum_v\mathbb E P_v$ | $\kappa\le 1\cdot h(T)$，$\lambda=1$ 渐近锐 |

- **标量极限**：$n=1$ 时 $\kappa=0$，退化为经典乘积公式 $\sum_v\log|x|_v=0$；$n\ge2$ 一般 $\kappa>0$，故必须以 $h(T)$ 作总预算。
- **锐性**：$T=(1^{n-1},M)$ 时 $\kappa/h=1-1/n$（$n=8$ 精确 $0.875$）。
- **算术性质**：$h(cT)\le h(T)+h(c)$、$h(T\otimes S)\le h(T)+h(S)$，整数张量上精确积可加。

## 2. 必败见证（不可删除）

- **A · Archimedean-only 必败**：宣称「仅用实数侧极大模 $H_\infty$ 即可闭合全位置亏损」→ 现假。取 $T_a=(2^{-a},1^{7})$，$H_\infty=0$，而 $p=2$ 位亏损 $\kappa=(1-\tfrac18)a\ln2\to\infty$（$a=8$ 时 $4.85203$），任何有限 $\lambda$ 都失败；完整 Weil 高度 $h=a\ln2$ 以 $\lambda=1$ 闭合（比值 $0.875$）。这定量说明分母（有限位）不可由实数侧观测替代。
- **B · 规范化协议**：未约分表示 $(N'=(2,2,2,2),D'=4)$ 使高度虚高 $\log2$，而 $\ell_v$ 只依赖 $T_\alpha$ 故不变；须声明既约清分母协议。
- **C · 边界**：$h(T)$ 仅为 §1.8 `valuation_coherence` 提供「带高度预算的受控 adelic 家族」合法载体，**不自动收口** `RESIDUE-VALUATION-01`（混赋值 $1/16<1$ 下界崩溃仍成立）。

## 3. 落库与验证

- D-协议升 **v3.1**：§1.13 `ADELIC-HEIGHT-BUDGET-ADMISSIBILITY` 三字段门禁；§2.2/§2.3 第 4 行由「文本判据 / 未建成」更新为内部收口；`RESIDUE-ADELIC-01 → Reconciled(ADELIC-PROTO-08 h(T) 与局部亏损预算已书面声明)` / L1，`receiptConfirmed=false`、`eligible_to_promote=false`。
- 新探测器 `protocol/adelic_height_probe.py` → `protocol/adelic_height_results.json`：5/5 探针、22/22 自测、`adelic_height_gate()` 三态（内部齐备无外部收讫 = `UNTESTED`）、确定性 `core_sha256 = b09ddaaf407893f5209191bb90429d30140a1c6041b61485960ca3d5659519fa`；伪造 `external_receipt_confirmed` 实测 `exit=1`。CI 增 `adelic-height-budget` job（20 jobs）。
- P0 外部收讫包同步升为**六条**（新增 `protocol/receipt_requests/REQ-ADELIC-01.md`，新回执 `e8551d6110778bfe80879b023b395b807deb007b0d1fb97c1bfcc5cf611593a0`）；排除项仅余 `ALPHA-03` / `BALANCE-01` / `VALUATION-01`（见 `docs/19` 同步更新）。
- 十一套探测器全量回归 **143/143** 自测全绿；`hollow_guard` delta=0；两仓工作树干净。

## 4. 下一步

按 `docs/18` §5，P0（六条外部收讫）与 P1（CUT-01、ADELIC-01）内部工作均已完成；余下 P2 `RESIDUE-ALPHA-03` 四项合取（$\delta_1$ 第一性导出为硬前置），以及外部审阅方签字回执的收讫落实。
