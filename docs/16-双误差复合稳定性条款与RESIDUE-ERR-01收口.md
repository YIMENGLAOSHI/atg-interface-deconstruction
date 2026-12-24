# 双误差复合稳定性条款（ERR-PROTO-05）与 `RESIDUE-ERR-01` 内部收口

> **编号**：framework 方法论条目（D-协议 v2.8；与 `UNIFIED_MATH_TOOLKIT.md` §4 候选 2 配套）
> **版本**：v1.0 · **日期**：2026-12-23 · **状态**：ACTIVE（纯数学内部方法论；非物理主张）
> **归档镜像**：`YIMENGLAOSHI/atg-interface-deconstruction/docs/16-双误差复合稳定性条款与RESIDUE-ERR-01收口.md`
> **可复跑工件**：`framework/two_error_composition_probe.py` → `framework/two_error_composition_results.json`（5/5 探针、18/18 自测、确定性 `core_sha256 = 28a5d152f783e780bdb23b7c881a088d542004bbf866f1be6309ff8852d6c20d`）
> **边界**：不认领 ATG 定理、不把 ATG 结论写成 TOE 成果；本条目只覆盖算术面（$b/q$），分析面误差随链长累积是预算不等式而非消失定理。

---

## 1. 总裁决

`UNIFIED_MATH_TOOLKIT.md` §4 候选 2：把 $R_{t\to u}\circ R_{s\to t}\simeq_\varepsilon R_{s\to u}$ 的单一 $\varepsilon$ 升为双参数相容条款（一般赋值与理想，不绑定 $2^q$）。核心结论：

| # | 结论 | 依据 |
|---|---|---|
| 1 | **复合预算律**：嵌套分解链的复合分解本身是合法单步分解，$(b_c,q_c)=(b_k,\min_i q_i)$，Theorem 2.1 一次性应用 | 赋值可加性 $v(\sum G_i)\ge\min_i v(G_i)$；恒等式 $Y=Z_k+\Sigma G_i+\Sigma L_i$ 精确实测（多实例 + 8×8 仿真） |
| 2 | **每步相容 ⇏ 链相容**：见证 $[(1,10),(100,1000)]$ 每步比值 $0.1$、链比值 $10$；三步见证 $125$ vs $10$；非单调网格多处违例 | C2 精确算术 |
| 3 | **单调地板充分条件**：$q_1\ge\cdots\ge q_k\Rightarrow\delta_{\rm chain}=b_k/q_k\le\max_i(b_i/q_i)$（参数网格全过） | 命题 3.3 |
| 4 | **$b/q\to0$ 链稳定性**：每步 $b_i/q_i\to0$ ∧ 单调地板 ⇒ 链 $b/q\to0$；两条件缺一不可 | 命题 3.4，`RESIDUE-ERR-01` 要求的算术稳定性条款 |
| 5 | **混赋值复合崩溃**：$4\cdot(-2)+9\cdot1=1$、$8\cdot17+27\cdot(-5)=1$，复合残差可取 $\pm1$（地板 0）；同赋值对照 $68$ 仍在 $2^2$ 内。`valuation_coherence` 是链级全称要求 | C4 精确算术 |
| 6 | **逐步比值外推复合下界必然高估**：见证链上天真外推值 > 真复合下界；D-C 回归锚 $b=0\to7.910$、$b=24\to1.977$ 复现 | C3 |

## 2. 条款 ERR-PROTO-05（D-协议 v2.8 §1.10 `COMPOSITION-STABILITY-ADMISSIBILITY`）

四字段：`floor_law`（声明复合 $(b_c,q_c)$，禁逐步外推）/ `monotone_floors`（或显式报 $\delta_{\rm chain}$）/ `norm_control`（$\Gamma$，缺记 `UNTESTED`）/ `total_budget`（复合一次性下界）。裁决三态 `OK/UNTESTED/BREAK`；机器门禁 `composition_gate()`（S15/S16/S17 已知答案）。

**TOE 仿真裁决**（8×8、$r=3$、$m=2$、Fraction 全程）：

| 链 | $(b)$ | $(q)$ | $\delta_{\rm chain}$ | $\max\delta_i$ | 判定 |
|---|---|---|---|---|---|
| C5-A 可容许 | $1,2,3$ | $6,5,4$ | $3/4$ | $3/4$ | `OK` |
| C5-B 不可容许 | $1,1,100$ | $10,20,30$ | $10$ | $10/3$ | `BREAK`（早期粗步 $q_1=10$ 锁死复合地板，末步 $b_3=100$ 打穿预算） |

## 3. `RESIDUE-ERR-01` 收口

- `verdict`：`Overclaim` → **`Reconciled(ERR-PROTO-05 算术稳定性条款已书面声明)`**；
- 必败句更新：「固定 $\varepsilon$ 且每步 $b/q\le\delta$ 即可保证 $k$ 步链复合秩下界不塌缩」→ 现假（链级见证 + C3 高估实测）；
- 维持 `level=L1`、`receiptConfirmed=false`、`eligible_to_promote=false`（解锁仅余外部收讫）；
- `UNIFIED_MATH_TOOLKIT.md` §4 候选 3（$\lambda_2$/谱三元组 soft-max 拼接预算）仍未执行。

## 4. 自测与回执

18/18 已知答案（赋值律 ×2、复合恒等式、链比值见证 ×2、单调网格、非单调违例存在性、天真高估、D-C 回归锚、混赋值见证 ×2、同赋值对照、仿真恒等式、仿真判定一致、门禁三态 ×3、篡改检出）；5/5 探针（C1 复合预算律 / C2 链比值律 / C3 复合下界 vs 天真外推 / C4 混赋值崩溃 / C5 链仿真）；`core_sha256 = 28a5d152f783e780bdb23b7c881a088d542004bbf866f1be6309ff8852d6c20d`，篡改 exit=1，逐字节确定；既有六套探测器 9/9、11/11、8/8、10/10、9/9、12/12 与 `hollow_guard` 0/0、`cnf_countermodels` ok 无回归。

## 5. 落库

- **TOE-SYLVA**：`framework/ERR_PROTO_05.md`、`framework/two_error_composition_probe.py`、`framework/two_error_composition_results.json`、`INTERFACE_DECONSTRUCTION_CHECKLIST.md` v2.8（§1.10 + §2.1/2.2/4.3 更新）、`.github/workflows/ci.yml` 新增 `two-error-composition` job；
- **归档库**：`docs/16` + `protocol/` 同源副本。
