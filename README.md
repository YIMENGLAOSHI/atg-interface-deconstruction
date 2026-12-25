# 算术张量几何 × TOE：接口解构与大一统数学工具

> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `Python` · 最近推送 2026-12-24 · 提交历史见 [commits](https://github.com/YIMENGLAOSHI/atg-interface-deconstruction/commits/main) · **地基线 · TOE-SYLVA**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

> 归档日期：2026-12-23 · 作者：YIMENGLAOSHI
> 本仓库完整收录当日围绕「算术张量几何（ATG）与 TOE」的全部思考、立场修正、可复跑协议与核心裁决。

## 边界声明

TOE 内嵌的是**解构操作**，不是 ATG 的成果归属；不认领 Beal / abc / Schanuel / BSD，不从术语同名推出统一。ATG 原始文本来自 [`openai/math`](https://github.com/openai/math)，本仓库只作方法论分析与可复跑探针。

## 一句话总纲

**ATG 不是被 TOE 使用的数论分支，也不是 TOE 的外部审计对象；它是「统一理论拆解自身数学接口」这一操作在数学基础层拿到的最锋利、可定量的执行器。** 在纯数学内部，它定义了一类大一统工具：**可加定价泛函 + 局部—整体亏损预算 + 旧接口必败探针**。

## 文档索引

| 文件 | 内容 |
|---|---|
| [`docs/00-总纲_思想脉络与核心裁决.md`](docs/00-总纲_思想脉络与核心裁决.md) | 七次推进、五条概念同构、六道接口解构、四条筛选器、总判与文档地图 |
| [`docs/01-源仓库调查_ATG与TOE仓库联系.md`](docs/01-源仓库调查_ATG与TOE仓库联系.md) | `openai/math` 源定位、family 382–386 谱系、与 TOE 三层联系 |
| [`docs/02-论文文本概念与方法论对照.md`](docs/02-论文文本概念与方法论对照.md) | 四篇 ATG PDF × TOE framework 原文；五条同构与两条发展逻辑 |
| [`docs/03-统一理论的接口解构定位.md`](docs/03-统一理论的接口解构定位.md) | 立场修正：一般理论做接口对接，统一理论做接口解构；六道接口表 |
| [`docs/04-接口解构深入推进_探测器与演练.md`](docs/04-接口解构深入推进_探测器与演练.md) | D-A/B/C 三道演练数值与 `framework/101` 平衡条件降级 L1 |
| [`docs/05-本账号理论仓库经验盘点.md`](docs/05-本账号理论仓库经验盘点.md) | 131 仓盘点；E1–E6 六项机制；D-协议 v0.1 四处短板与 R1–R3 |
| [`docs/06-接口解构v2回流.md`](docs/06-接口解构v2回流.md) | CDSI 六元组、BP/killtest 残余、7/7 自测与 `core_sha256` CI 门禁 |
| [`docs/07-数学方向四条筛选与ATG符合性裁决.md`](docs/07-数学方向四条筛选与ATG符合性裁决.md) | 四条筛选器逐条压回 ATG 原文核对，3 OK 带限定 / 1 部分符合 |
| [`docs/08-大一统数学工具清单与生成工艺.md`](docs/08-大一统数学工具清单与生成工艺.md) | 三件套定义、三层清单、五步生成工艺、抽象双赋值定价接口路线 |
| [`docs/09-思想演化时间线与立场修正记录.md`](docs/09-思想演化时间线与立场修正记录.md) | T1–T11 时间线，完整保留三次被推翻的立场 |
| [`docs/10-一般双赋值定价接口实例化裁决.md`](docs/10-一般双赋值定价接口实例化裁决.md) | 续篇：剥离素数 2 载体、TOE 三接口实例化、`C(v)` 因子 2 与码本协议翻转 |
| [`docs/11-RESIDUE-NORM-02收口与NORM-PROTO-03.md`](docs/11-RESIDUE-NORM-02收口与NORM-PROTO-03.md) | `NORM-PROTO-03` 口径化、三定理复算、G-B2 与负对照、α 口径下游边界 |
| [`docs/12-α口径灵敏度与自由度审计.md`](docs/12-α口径灵敏度与自由度审计.md) | §5.1 归因更正、五项体检、`RESIDUE-ALPHA-03` 与 `RESIDUE-BALANCE-01` 同构 |
| [`docs/13-RESIDUE-LOCAL-01局域分组数值化裁决.md`](docs/13-RESIDUE-LOCAL-01局域分组数值化裁决.md) | ATG §1.1 leg 收缩律数值化、TOE 局域原语非等价、三分组预算与容量发散 |
| [`docs/14-LOCAL-PROTO-04与RESIDUE-LOCAL-01收口.md`](docs/14-LOCAL-PROTO-04与RESIDUE-LOCAL-01收口.md) | P4.1–P4.4 格式声明、五项复算、内部收口与边界 |
| [`docs/15-ATG三公理检验与非二体不变量候选.md`](docs/15-ATG三公理检验与非二体不变量候选.md) | A1/A2/A3 对 `C(v)` 显式裁决、Ψ-hd/Ψ-3 非二体候选、`RESIDUE-CUT-01` 升档边界 |
| [`receipts/atg_paper_anchors.md`](receipts/atg_paper_anchors.md) | 四篇 PDF 关键定理与页码锚点 |
| [`protocol/`](protocol/) | 与 TOE-SYLVA `b138dcea` 同源的协议、探测器与 TOE 原文 |

## 复跑协议

```bash
python protocol/interface_deconstruction.py --selftest
python protocol/interface_deconstruction.py --generated-at "1970-01-01T00:00:00Z" --json /tmp/receipt.json
diff -u protocol/interface_deconstruction_results.json /tmp/receipt.json
python protocol/interface_deconstruction.py --verify-receipt protocol/interface_deconstruction_results.json
```

期望：自测 9/9（含 v2.1 双误差门禁 T8/T9）、演练 3/3、逐字节一致、`core_sha256 = 4075e186c648afbe0b6782b757cf852746b1cf61d162ffa55af224fd5eb695aa`。

v2.1 增补见 `protocol/UNIFIED_MATH_TOOLKIT.md` 与 `protocol/INTERFACE_DECONSTRUCTION_CHECKLIST.md` §1.8 `TWO-ERROR-ADMISSIBILITY`（TOE-SYLVA `cd30fbcb`）。

**v2.2 续篇**：`protocol/GENERALIZED_TWO_ERROR_INTERFACE.md` + `protocol/generalized_two_error_interface.py`（TOE-SYLVA `af84cefc`）把双赋值定价剥离素数 2 并实例化到 TOE 三接口；8/8 自测、3/3 演练、`core_sha256 = d407fd9b26ae59812be09cbf9ab4d6c578161eb2b52a8b982e5b3899750ccd55`。

**v2.3 收口**：`protocol/03_mathematical_framework.md` + `protocol/GENERALIZED_TWO_ERROR_INTERFACE.md`（TOE-SYLVA `95fdb529`）以 `NORM-PROTO-03` 收口 `RESIDUE-NORM-02`；11/11 自测、4/4 演练、`core_sha256 = 7c6749f1a3ef9043971e87d30b838bc5a9e25006df907f10cb29d8804bde9b3a`。

**v2.4 续篇**：`protocol/ALPHA_NORMALIZATION_AUDIT.md` + `protocol/alpha_normalization_audit.py`（TOE-SYLVA `739524f3`）复核 §5.1 α_em 口径灵敏度与自由度，登记 `RESIDUE-ALPHA-03`；8/8 自测、5/5 体检、`core_sha256 = 134f6990a05d3a993b888b2f54abe128ff6d1c4568b9773942a7623b08f4833e`。

**v2.5 续篇**：`protocol/LOCALITY_PARTITION_AUDIT.md` + `protocol/locality_partition_probe.py`（TOE-SYLVA `844a4861`）把 `RESIDUE-LOCAL-01` 数值化并升级为 `Overclaim(GROUPING_UNDERSPECIFIED)`；10/10 自测、3/3 演练、`core_sha256 = dcdb2b20258d6c66280208cfce91c202663965ba70ee7c3da305ac98425dd168`。

**v2.6 收口**：`protocol/LOCAL_PROTO_04.md` + `protocol/local_proto_04_probe.py`（TOE-SYLVA `b138dcea`）以 P4.1–P4.4 书面声明「节点=点、同点收缩/异点外积、一阶 $C(v)$ 与二阶 $\chi$ 分离」，内部收口 `RESIDUE-LOCAL-01 → Reconciled`；9/9 自测、5/5 复算、`core_sha256 = 8ff3ea268c99e4bbc71957498974a8bfdfb7ab8785536864283327f9cebebc3e`。

**v2.7 续篇**：`protocol/ATG_AXIOM_CHECK.md` + `protocol/atg_axiom_check.py`（TOE-SYLVA `d6a314e4`）对 TOE `C(v)` 做 Strassen 三公理显式检验（A1/A3 `BREAK`、A2 弱 `OK`/张量限制 `UNTESTED` ⇒ `NOT_ATG_AXIOMATIC`），并为 `RESIDUE-CUT-01` 构造 Ψ-hd（Cayley 超行列式，GL(2)³ 不变）与 Ψ-3（任意 d 主子块和）非二体候选，明确其非定价泛函、`RESIDUE-CUT-01` 保持 `Overclaim`/L1 未升档；12/12 自测、4/4 探针、`core_sha256 = c6615bef5c44cad2340a02106a3fb74627de6b38f3988036443236a4a91fdc86`。

**v2.8 收口**：`docs/16-双误差复合稳定性条款与RESIDUE-ERR-01收口.md` + `protocol/ERR_PROTO_05.md` + `protocol/two_error_composition_probe.py`（TOE-SYLVA `68030ca4`）执行 `UNIFIED_MATH_TOOLKIT.md` §4 候选 2，把 $R_{t\to u}\circ R_{s\to t}\simeq_\varepsilon R_{s\to u}$ 升为链级双参数相容条款（复合预算律 $(b_c,q_c)=(b_k,\min_i q_i)$、每步相容⇏链相容见证、单调地板充分条件、$b/q\to0$ 链稳定性），内部收口 `RESIDUE-ERR-01 → Reconciled`（仅余外部收讫）；18/18 自测、5/5 探针、`core_sha256 = 28a5d152f783e780bdb23b7c881a088d542004bbf866f1be6309ff8852d6c20d`。

**v2.9 收口（§4 三候选全完）**：`docs/17-谱拼接预算条款与RESIDUE-SPEC-01落实.md` + `protocol/SPEC_PROTO_06.md` + `protocol/spectral_budget_probe.py`（TOE-SYLVA `e55763af`）执行候选 3：λ₂ 拼接法则实测为 soft-min（直并谱集定律 λ₂ 断接归零）与 join 精确公式超可加（加法是下预算）、预算方向为最差割上界（RQ 桥割 + 归一化 Cheeger，K₈ 饱和 8/7）、barbell 必败见证（组件 4 vs 全局 0.354，塌缩 11.3 倍）、1 次正齐次性实测；`RESIDUE-SPEC-01 → Reconciled`；16/16 自测、5/5 探针、`core_sha256 = 933010a3f4e7d04aa9a5d97f69f135a5b981bd356086d8310baf7ed9db6ea2ed`。

**工作情况说明与交接（2026-12-24）**：`docs/18-工作情况说明与工作交接.md` + `protocol/WORK_STATUS_AND_HANDOVER.md`——v2.0→v2.9 全程时间线与提交锚点、八套探测器资产清单、七条 `RESIDUE-*` 状态表（四条 `Reconciled` 仅余外部收讫、CUT-01/ALPHA-03 维持 `Overclaim` 且解锁条件已书面固定、BALANCE-01 降级、ADELIC-01 独立悬置）、后续工作交代（P0 外部收讫包 → P1 CUT-01 定价泛函与 $h(T)$ 高度预算 → P2 ALPHA-03 四项合取）与交接纪律（三态动词、L1 不越级、`STRUCTURAL_ANALOGY` 标注、探测器约定）。

**P0 外部收讫请求包（2026-12-24，执行交接 §5）**：`docs/19-P0外部收讫请求包.md` + `protocol/EXTERNAL_RECEIPT_PACKAGE.md` + `protocol/receipt_requests/REQ-*.md`（ERR-01/LOCAL-01/SPEC-01/NORM-02 + v3.0 增补 CUT-01 + v3.1 增补 ADELIC-01，共六条一页收讫请求，均为 `PENDING_EXTERNAL_RECEIPT`，`external_receipt_confirmed=false`）+ `protocol/external_receipt_probe.py`（TOE-SYLVA `0e3927e9`→`84cb8ed4`→`42d132b3`；14/14 自测、5/5 探针、`core_sha256 = e8551d6110778bfe80879b023b395b807deb007b0d1fb97c1bfcc5cf611593a0`，篡改 exit=1；CI `external-receipt-package` job 独立复核六份引用回执）；剩余三条排除项禁止夹带升级。

**v3.0 CUT-PROTO-07（2026-12-24，执行交接 §5 P1）**：`docs/20-CUT-PROTO-07与RESIDUE-CUT-01内部收口.md` + `protocol/CUT_PROTO_07.md` + `protocol/cut_pricing_probe.py`（TOE-SYLVA `84cb8ed4`）落实 `RESIDUE-CUT-01` 内部三项解锁条件：GL-不变任意 d 三公理向量价格 $W_\mu=(\log_2 r_i)$（A1 精确可加/A2 限制单调/A3 soft-max 宽 1）、三点奇异载荷 $\Lambda_3=\deg\gcd(\Delta_T,\partial\Delta_T)$（$d=2..6$ 闭式精确有理点认证；与 `LOCAL-PROTO-04` 一阶割秩分列）、`ERR-PROTO-05` 双误差显式下界；必败见证 $W_\mu$ 割盲（$d=2..8$）与 $\Lambda_3$ 在 $d=3$ 失效随探测器入库，不认领 ATG 价格。`RESIDUE-CUT-01 → Reconciled(CUT-PROTO-07 内部三项已书面声明)`/L1，`external_receipt_confirmed=false`；5/5 探针、14/14 自测、`core_sha256 = e474e698a87edc5e30048f7e00950c44e935fc91bcabf4e68d275c63e9cffe4d`；D-协议 §1.12 门禁 + CI `cut-pricing` job。

**v3.1 ADELIC-PROTO-08（2026-12-24，执行交接 §5 P1）**：`docs/21-ADELIC-PROTO-08与RESIDUE-ADELIC-01内部收口.md` + `protocol/ADELIC_PROTO_08.md` + `protocol/adelic_height_probe.py`（TOE-SYLVA `42d132b3`）独立构造 TOE 侧全局高度 $h(T)=\log\max(\|N\|_\infty,D)$（$T=N/D$ 既约，$h=\sum_v H_v$ 精确）与全位置亏损预算 $\kappa=\sum_v(H_v-\mathbb E P_v)\le 1\cdot h(T)$（$\lambda=1$ 渐近锐、标量退化为乘积公式）；必败见证：仅用 Archimedean 高度在 $T=(2^{-a},1^7)$ 上击穿（$H_\infty=0$，$\kappa\to\infty$）。`RESIDUE-ADELIC-01 → Reconciled(ADELIC-PROTO-08 h(T) 与局部亏损预算已书面声明)`/L1，`external_receipt_confirmed=false`；不自动收口 `RESIDUE-VALUATION-01`；5/5 探针、22/22 自测、`core_sha256 = b09ddaaf407893f5209191bb90429d30140a1c6041b61485960ca3d5659519fa`；D-协议 §1.13 门禁 + CI `adelic-height-budget` job（20 jobs）。

**v3.2 VALUATION-PROTO-09（2026-12-24，内部收口 `RESIDUE-VALUATION-01`）**：`docs/22-VALUATION-PROTO-09与RESIDUE-VALUATION-01内部收口.md` + `protocol/VALUATION_PROTO_09.md` + `protocol/valuation_coherence_probe.py`（TOE-SYLVA `b35fde85`）定位赋值相容性的精确断点：ATG 下界中的整除阶须取分母位置的有效增益 $q_{\rm eff}=\gamma_{v_b}(G)=\min_{ij}v_{v_b}(G_{ij})$（同赋值 $=q$、混赋值 $=0$），统一下界 $B_m$ 对 $m\in\{2,3,5,7\}$ 载体独立且随 $b/q$ 单调（$B_2=7.90970083$）；必败见证：混赋值 $2^{-4}/3^1$ 格最小步长 $1/16<1$、崩溃阈值 $p^{bR}>\ell^{q(s-R)}$，以及同高度 $\log 6$ 两实例下 `ADELIC-PROTO-08` 的 $\kappa\le h$ 与余子式下界正交。`RESIDUE-VALUATION-01 → Reconciled(VALUATION-PROTO-09 位置配对与有效增益条款已书面声明)`/L1，`external_receipt_confirmed=false`；顺带更正 `CUT_PROTO_07.md` 双误差下界数值笔误；P0 外部收讫包扩为七条（新增 `REQ-VALUATION-01.md`，新回执 `d9c04a6b5e552088d19baf85496c4ca4935cedb9cfc8ea494815a95236e37eee`）；5/5 探针、20/20 自测、`core_sha256 = 53808d3d611d545a8f3847c3b809450954a792cf72492e2c3e8996c24a777924`；D-协议 §1.14 门禁 + CI `valuation-coherence` job（21 jobs；十二套探测器 163/163 自测全绿）。

**v3.3 BALANCE-PROTO-10（2026-12-24，内部收口 `RESIDUE-BALANCE-01` 判据）**：`docs/23-BALANCE-PROTO-10与RESIDUE-BALANCE-01内部收口.md` + `protocol/BALANCE_PROTO_10.md` + `protocol/balance_budget_probe.py`（TOE-SYLVA `5326c4d5`）把「三链汇合降低巧合概率」写成声明三元组 $(\mathcal C,\pi,m)$ 与 ATG 平衡条件 $\beta(\mu)=\max_i\mu_i\le1/2\iff h_\infty(\mu)\ge1$ bit：有限空间天花板 $h_t=\log_2(N/s)$；选择偏倚崩溃律 $\mu_t=s/k+(k-s)/(kN)$（$2s<k$ 且 $N\ge\lceil2(k-s)/(k-2s)\rceil$ 才有有限 $N$，$k=3,s=2$ 时 $\beta=203/303$ 对任意有限 $N$ 击穿平衡）；前瞻独立三链代价 $3\log_2 101=19.97463445$ bit 可加、共享目标选择塌缩为 $0$ bit，数值接近度 $0.036$ 不能替代全空间高度。`framework/101` 五项声明全缺仍为 `BREAK(平衡条件未满足)`；`RESIDUE-BALANCE-01 → Reconciled(BALANCE-PROTO-10 链空间/先验/均摊与平衡判据已书面声明)`/L1，`eligible_to_promote=false`、`external_receipt_confirmed=false`；P0 外部收讫包扩为八条（新增 `REQ-BALANCE-01.md`，新回执 `c2df413c4217be4251809cf7b33c6fff997aa07120bf3296884922716b4e953e`）；5/5 探针、27/27 自测、`core_sha256 = 85c76336cb49e3531583eccb8fc9e6f41bf92979dbc67f7cd0dbff8c481b6718`；D-协议 §1.15 门禁 + CI `coincidence-balance` job（22 jobs；十三套探测器 190/190 自测全绿）。

**v3.4 ALPHA-PROTO-11（2026-12-24，固化 `RESIDUE-ALPHA-03` 硬前置，**不收口不升档**）**：`docs/24-ALPHA-PROTO-11与RESIDUE-ALPHA-03硬前置门禁.md` + `protocol/ALPHA_PROTO_11.md` + `protocol/alpha_derivation_gate_probe.py`（TOE-SYLVA `ed3bd620`）把 §5.1 写成 $\alpha^{-1}=(16/\pi^3)x^4N/(\delta_1^2m^2)$：弹性 $(+4,-2,+1,-2)$、精确反解 $x^*=(\pi^3\tau\delta_1^2m^2/(16N))^{1/4}$ 使水平集 3 维（固定 $\delta_1$ 后 2 自由度、18 组网格全命中）；`framework/03` §1.2.1 的 $\delta_1=1/2$ 属衰减核定义惯例而非排除竞争核的第一性导出（$\delta_1\times2$ 使 $\alpha_{em}\times4$）；诱饵目标 $100$ 使反解 $x$ 漂移 $0.92425399$ 倍，前瞻声明须不变。`RESIDUE-ALPHA-03` 维持 `Overclaim(TARGET_VALUE_BACK_SOLVE)`/L1、四项合取全假 ⇒ `BREAK`，不新增 `REQ-ALPHA-01.md`，P0 仍为八条；5/5 探针、24/24 自测、`core_sha256 = 94fca409e52c2ccef4a28e3a7d909da8e98ce1413f64c6976e3eea1cc968a726`；D-协议 §1.16 门禁 + CI `alpha-derivation-gate` job（23 jobs；十四套探测器 214/214 自测全绿）。

**v3.5 治理台账一致性门禁（2026-12-24，治理维护，不新增准入条款）**：`docs/25-v3.5治理台账一致性门禁与交接文件刷新.md` + `protocol/governance_consistency_probe.py`（TOE-SYLVA `5b21601b`）把文档与回执不许悄悄漂移变成 CI 可判定项：逐份重算十四份回执 `core_sha256`、自测 214/214、D-协议 §4 九条残余（8 `Reconciled` + 1 `Overclaim(ALPHA-03)`）、P0 八条全 `false` 且排除项仅 ALPHA-03、请求文件元数据全 `false`、回执 core 无 `true` 收讫/升档标记、文档版本头一致与过期表述清除、CI 24 jobs 覆盖（含 `governance-consistency`）；同时刷新 `protocol/WORK_STATUS_AND_HANDOVER.md` 至 v3.5 实际状态并修正 D-协议头部过期表述（P0 八条 + 回执 `c2df413c…953e`）；5/5 探针、24/24 自测、`core_sha256 = b09ec6a0624c57504bc2def91ee8504e59f6db243fcd090b942b850623d32cbd`；15 套探测器 238/238 自测全绿，全部残余裁决不变。

## 上下游

- **上游源文本**：`openai/math`（ATG / Adelic comparison / Absolute spectral height）
- **执行落库**：`YIMENGLAOSHI/TOE-SYLVA` `framework/INTERFACE_DECONSTRUCTION_CHECKLIST.md`、`interface_deconstruction.py`、`.github/workflows/ci.yml`（`6895d75d`）
- **元方法来源**：`CDSI`、`evidence-schema`、`scale-origination-killtest`、`seam-audit`、`research-os`、`garden-cases`、`garden-crosswalk`、`conformance-kit`
