# 算术张量几何（ATG）GitHub 源仓库调查 · 与 TOE 仓库的联系

> 调查日期：2026-12-23 · 调查范围：openai/math 公开仓库 + 本地 TOE-SYLVA（`YIMENGLAOSHI/TOE-SYLVA`）全库文本检索

---

## 一、源仓库定位

**「算术张量几何」（Arithmetic Tensor Geometry, ATG）的 GitHub 源仓库是 OpenAI 官方数学研究仓库 [`github.com/openai/math`](https://github.com/openai/math)**，不是独立仓库。

| 项 | 内容 |
|---|---|
| 核心预印本目录 | `preprints/Arithmetic-tensor-geometry-December-11-2026/`（含 `paper.pdf`、LaTeX 源、README） |
| 仓库性质 | 未具名内部 OpenAI 模型产出的「原始研究数据」（官方定性，非同行评议论文） |
| 当前目录口径 | **756 manuscripts / 381 families**（README 最新；TOE 文档引用的 719/372 是 10 月旧口径） |
| 形式化口径 | 约 **42% top-line results** 配有 Lean；`lean/formalization.yaml` v0.4 整体 `scope: "Partial progress."` |
| 核心公式 | 共享指标的几何成本 = ½·Per(conv S)·log₂ d（凸包周长 × 取值数对数）；双误差（欧氏小误差 + 2 的大幂可除误差）下的渐近下界 |

### ATG 理论谱系（据 `history.md`）

1. **2026-11-24 · family 379**：张量欧氏几何（渐近谱中的欧氏几何）→ 宣称矩阵乘法指数 ω = 9/4、整数乘法、有限 Fourier 变换、太阳花界等复杂性结果。
2. **2026-12-11/12 · family 382–384**：张量欧氏几何「长成」104 页算术张量几何，切入超越数与数论——
   - 382：Schanuel 猜想、p-adic Schanuel、Mumford–Tate、奇 ζ 值代数独立、Leopoldt / Gross–Kuz'min；
   - 383：abc 猜想（显式界）、Vojta 截断高度不等式 / 强 Bombieri–Lang、混合 Shimura 簇有效 Zilber–Pink；
   - 384：Dedekind ζ 函数广义黎曼猜想（有理数域即经典 RH）。
3. **2026-12-14 · family 385**：Beal 猜想 + 费马大定理新证明、Erdős–Mollin–Walsh；配套《Simultaneous adelic comparison and arithmetic tensor geometry》与《Absolute spectral height inequalities on the projective line》。
4. **2026-12-19 · family 386**：BSD 秩猜想（896 页主文，2026-12-20 MIT Sutherland 独立跑通其 Lean 核）、Tate–Shafarevich 有限性、椭圆曲线及其对称幂 RH、正特征 Tate 猜想。

### 形式化侧（`lean/formalization.yaml`）

- ATG 主文本身未单列 main_results 条目；其工具链结果分散在各应用论文的声明中。
- 关键 Lean 声明（节选）：`OAI.NumberTheory.Transcendence.schanuel`、`OAI.NumberTheory.ABC.abc`、`BealConjecture.beal_conjecture`、`OAI.NumberTheory.Beal.fermatLastTheorem`、`ExtendedRiemannHypothesis.riemannHypothesis` / `GRH.generalized_riemann_hypothesis`、`WeierstrassCurve.Affine.Rat.weakBSD` 等。
- Comparator 配置限定仅 `propext` / `Quot.sound` / `Classical.choice` 三标准公理。
- 官方自己划界：Lean 中的 Beal 证明路径与首篇论文不相同；family 385 中其余三篇的核心结论未进机器验证；整体仍是「部分进展」。

---

## 二、与 TOE 仓库（TOE-SYLVA）的联系

**结论：双方没有任何代码、形式化库或生成物依赖。联系是三层的——「审计对象 + 战略对照 + 主题同名平行」。**

### 层 A：文献 / 审计联系（TOE 侧单向引用 openai/math）

| TOE 文件 | 引用内容 |
|---|---|
| `framework/MATH_PHYSICS_WORLDVIEW_2026.md` §4 + [R7][R8][R9] | 直接引用 openai/math README、history.md、OpenAI 博文；记录 719/372、42% 形式化、约 4000 题 / 平均 3 小时算力、10-07 撤回 3 篇 |
| `framework/TOE_RESEARCH_ATLAS_2026.md` [A15] | 「用于成果数量、形式化、复核与成本治理边界」 |
| `framework/AI_MATH_LEDGER.md` | 登记 OpenAI 系成果 L-001（孪生素数 186）、L-025（非 sofic 群）、L-026（单位距离证伪）、L-032（NS 爆破）、L-033（100+ 开放问题） |
| `framework/THEORY_GENEALOGY.md` C-17、同盟 11 | 战略定位：「**OpenAI 的产出是我方信任层的原料（核验即夺取）**」；阴平小道 = 信任路线 |
| `framework/INSIGHT_阴平小道_2026-10-12.md`、`STRATEGY_弯道超车_2026-10.md` | 治理 719 篇的方法不是读 719 篇，是让「未验证」比「错误」更刺眼；不与 OpenAI 拼算力 |

**注意**：AI_MATH_LEDGER 的登记止于 2026-09 口径（L-033），**12 月 ATG 系 family 382–386 尚未入册**——这是台账缺口。

### 层 B：主题同名平行（各自独立发展，数学内容不同）

| 主题 | openai/math 的 ATG | TOE-SYLVA 的对应模块 | 关系 |
|---|---|---|---|
| 张量 | 渐近谱中的张量欧氏几何 / 共享指标几何价格（复杂性下界） | `SYLVA_TensorNetwork.lean` 系列（MPS/PEPS/MERA、HaPPY 码、全息—量子信息） | **只是都叫「张量」**，研究对象、定理、引用链完全不重叠 |
| 阿代尔 | Simultaneous adelic comparison（数论张量的局部—整体比较） | `SYLVA_AdelicGeometry.lean`、`SYLVA_AdelesIcosians.lean`、`framework/100_padic_adelic_to_toe_bridge.md`（DT 配分函数的阿代尔完备化、α⁻¹≈137 素数截断） | **术语撞车**：一个是数论比较定理，一个是物理配分函数完备化；100 号桥接文档自标「推测性骨架」，无 ATG 引用 |
| 高度 | Absolute spectral height inequalities（射影直线） | 无对应 | ATG 独有 |
| 黎曼 / BSD | family 384/386 的 ERH、BSD | `academic/BSD_RH_latest.md` 等综述材料、千禧问题追踪 | TOE 只是课题追踪，未消化 ATG 证明 |

全库检索确认：TOE-SYLVA 的 Lean 源码**零处**引用 ATG / openai/math / Schanuel 形式化声明；`SYLVA_AdelicGeometry.lean` 经我们 12-23 空心降级后满文件是 `TODO(claim): foundation_1..4` 空壳，更谈不上移植 ATG。

### 层 C：方法论对照（与我们 12 月治理工作的直接呼应）

| 维度 | openai/math（ATG 所在） | TOE-SYLVA（本方） |
|---|---|---|
| 规模 | 756 篇 / 381 族 | 142,316 Lean 文件；claim-proof-graph 547,712 claims |
| 真实性手段 | 约 42% top-line 配 Lean + Comparator 锁三公理；部分论文明确未形式化 | 空心降级（544,130 → 0）、hollow_guard 棘轮 CI、证据分级 L1–L4、负对照 |
| 诚实边界 | 自称「原始研究数据」；history.md 记撤稿（10-07 符号错误 3 篇） | README 明言「不是已完成的万物理论」；生成规模不计入理论规模 |
| 未决 | 58% top-line 未形式化；学界评审未完成（Clay 对 BSD 未认可） | 全库 lake build 未过；C-012 选择偏倚；evidential coverage 0.51% |

**对照意义**：ATG 正是 TOE 信任层（阴平小道）的理想审计对象——与 L-001「孪生素数 186 第三方核验包」同一模式：不生产声称，只做可核验信任。ATG 的 Comparator 三公理配置、`formalization.yaml` 条目、family 间依赖（BSD 引 ERH、Beal 引 adelic comparison）都适合进 claim-proof-graph 式的全量追踪。

---

## 三、联系强度总判

| 问题 | 答案 |
|---|---|
| ATG 源仓库是哪个？ | `openai/math` 下的 `preprints/Arithmetic-tensor-geometry-December-11-2026/`（及 family 382–386 的应用预印本） |
| TOE 仓库依赖 ATG 吗？ | **否**。零代码/形式化/生成物依赖 |
| ATG 引用 TOE 吗？ | **否**。单向关系 |
| 有实质交集吗？ | **有，但在治理层**：TOE 把 openai/math 整体当作信任层的原料与对照组；ATG 系成果是当前最大规模的「AI 声称 + 部分 Lean」样本 |
| 术语上像有交集吗？ | 张量、阿代尔两处**同名平行**，数学内容不相通，切勿混淆 |

## 四、可选下一步（未执行，待指令）

1. **台账补册**：按 L-034+ 把 family 382–386（Schanuel/abc/Beal/ERH/BSD）登记进 `AI_MATH_LEDGER.md`，状态默认 ⚪【对方声称】，BSD 的 Sutherland Lean 复核可记 🟡（内核层）。
2. **口径刷新**：`MATH_PHYSICS_WORLDVIEW_2026.md` 的 719/372 → 756/381，补 12 月 history 条目。
3. **审计立线**：把 `BealConjecture.beal_conjecture`、`OAI.NumberTheory.Transcendence.schanuel` 等声明拉进 claim-proof-graph / 反向蒸馏标注样本，做第三方 Comparator 复跑（L-001 模式）。
4. **澄清文档**：在 TOE 的 `SYLVA_AdelicGeometry` 模块头注明「与 openai/math 的 adelic comparison 无引用关系」，防止后续混同。
