# CUT-PROTO-07 — GL-不变任意 d 三公理定价与三点载荷条款

> **性质**：方法协议条款（非物理理论主张；不认领 ATG 应用结论）。
> **日期**：2026-12-24 · **对应残余**：`RESIDUE-CUT-01` · **D-协议**：v3.0 §1.12。

## 1. 目标与三元组报告

按 C-009/C-011 强制三元组声明：

- **泛函**：向量价格 $W_\mu(T)=(\log_2 r_1(T),\dots,\log_2 r_d(T))$（$r_i$ = 第 $i$ 腿展平秩）＋三点奇异载荷 $\Lambda_3(T)=\deg\gcd(\Delta_T,\partial_{x_0}\Delta_T,\dots,\partial_{x_{d-1}}\Delta_T)$；
- **规范化协议**：`CUT-PROTO-07` + `NORM-PROTO-03`（$\delta_1=1/2$，口径 Q/W）+ `LOCAL-PROTO-04`（节点 = 点；同点收缩/异点外积；一阶 $C(v)$ 与二阶 $\chi$ 分离）；
- **误差模型**：`ERR-PROTO-05` 双误差三元组 $(\epsilon,b,q)$ 与 $b/q\to0$ 链稳定性条款（D-协议 §1.10）。

对象为有理数域 $\mathbb Q$ 上 $d\times d\times d$ 三点张量 $T$（任意 $d\ge2$，精确整数/Fraction 算术）。张量积、态射限制、直和均按 `ATG_AXIOM_CHECK.md` §2.2 与 `LOCAL-PROTO-04` 口径。

## 2. GL-不变性与任意 d 可算性

把 $T$ 写为多项式矩阵 $M_T(x)=\sum_{k=0}^{d-1}x_k M_k$，$M_k[i,j]=T[i,j,k]$，$\Delta_T(x)=\det M_T(x)\in\mathbb Q[x_0,\dots,x_{d-1}]$（齐次 $d$ 次；$\Delta_T\equiv0$ 时约定 $\Lambda_3=0$）。

| 量 | 变换行为 | 不变量 |
|---|---|---|
| $r_i(T)$ | $T\mapsto (A_1\otimes A_2\otimes A_3)T$，$A_i\in\mathrm{GL}(d)$ ⇒ $M_{(i)}\mapsto A_i M_{(i)} (\cdots)$ | $\mathrm{GL}(d)^3$ 不变 |
| $\rho(T)=\mathrm{rank}_{\mathbb Q(x)}M_T(x)$ | 左/右乘可逆矩阵与 $x\mapsto Bx$ 不改秩 | $\mathrm{GL}(d)^3$ 不变 |
| $\Lambda_3(T)$ | $\Delta'=\det(A_1)\det(A_2)\Delta(A_3 x)$；偏导理想在线性可逆代换下不变 ⇒ gcd 次数不变 | $\mathrm{GL}(d)^3$ 不变 |

**两条闭式**（`cut_pricing_probe.py` C4 在 $d=2..6$ 各 3 个确定性有理点用精确 Fraction 行列式逐点认证，30/30）：

$$\Delta_Y(x)=\prod_{j=0}^{d-1}x_j,\qquad \Delta_U(x)=-\,x_0^{\,d-2}\sum_{k=1}^{d-1}x_k^2 .$$

由此（$Y=\sum_j e_j^{\otimes3}$，$U=$ 三 wire 直和，定义见 `interface_deconstruction.py`）：

$$\Lambda_3(Y)=0\quad(d\ge2),\qquad \Lambda_3(U)=\begin{cases}1,&d=2\\0,&d=3\\d-3,&d\ge4.\end{cases}$$

## 3. Strassen 三公理逐条审计（$W_\mu$）

| 公理 | 裁决 | 精确依据 |
|---|---|---|
| **A1 积可加** | `OK`（精确向量加） | 展平 $(T\otimes S)_{(i)}=T_{(i)}\otimes S_{(i)}$（至多置换）⇒ $r_i(T\otimes S)=r_i(T)r_i(S)$ ⇒ $W_\mu(T\otimes S)=W_\mu(T)+W_\mu(S)$；12 对实测全过 |
| **A2 态射不增** | `OK`（强语义） | $S=T\circ(A_1\otimes A_2\otimes A_3)$ 或投影限制 ⇒ $r_i(S)\le r_i(T)$；GL 变换下等号成立。8 例实测全过，优于 $C(v)$ 的 `UNTESTED` |
| **A3 直和 soft-max** | `OK`（宽 $W=1$） | 不交并直和 $r_i(T\oplus S)=r_i(T)+r_i(S)$ ⇒ $\max(W_i(T),W_i(S))\le W_i(T\oplus S)\le\max+1=\operatorname{soft}_1$；6 例实测全过 |

**这就是 `gl_invariant_any_d_pricing_declared` 的书面声明**：$W_\mu$ 是 GL-不变、任意 $d$ 精确可算且满足三公理的定价泛函。但它是**向量值**价格，且**割盲**（见 §5）——不得把它写成「已解决 CUT-01 的二体切片盲区」。

## 4. LOCAL-PROTO-04 三点载荷兼容性与双误差显式下界

- **三点载荷**：按 `LOCAL-PROTO-04`（节点 = 点），三点 $p,q,r$ 各持一条腿；同点收缩 $\chi_{\rm node}$ 与异点外积分开计。一阶 $C(v)$ 对应割秩 $r_i$，三点载荷 $\Lambda_3$ 对应奇异因子次数，二者**分列而非混算**：$Y/U$ 在 $d=2,4,5,6,7,8$ 一阶割秩恒 $[d,d,d]$ 而 $\Lambda_3$ 相异（6/6）。此即 `three_body_load_compatible_with_LOCAL_PROTO_04`。
- **双误差显式下界**：对粗粒化误差三元组 $(\epsilon,b,q)$，直接套用 `ERR_PROTO_05.md` 推论（D-协议 §1.10 `total_budget`）：

$$R\ \ge\ (1-\epsilon^2)\,r\,\frac{q-\log_2\!\bigl(1+\epsilon/\sqrt{1-\epsilon^2}\bigr)}{q+b}.$$

取 $\epsilon=0.05$、$r=q=8$：$b=0/2/4/8$ 对应下界 $7.90970083/6.32776066/5.27313388/3.95485041$（与 `cut_pricing_results.json` 一致，单调下降，$b/q\to0$ 稳定）。此即 `two_error_triple_with_explicit_bound`，且满足 §1.10 四字段门禁（不宣称逐步不塌缩 ⇒ 链不塌缩）。

## 5. 必败见证与越级防线（不可删除）

1. **`BREAK(割分离)`**：$W_\mu(Y)=W_\mu(U)=(\log_2 d,\log_2 d,\log_2 d)$ 对 $d=2..8$ 全部成立——三公理价格本身**看不见**三点共享索引，D-A 割秩盲区在三公理层复现。
2. **`BREAK(Λ₃ 通用分离)`**：$d=3$ 时 $\Lambda_3(Y)=\Lambda_3(U)=0$（$\Delta_U=-x_0(x_1^2+x_2^2)$ 无重因子）——任何「$\Lambda_3$ 对任意 $d$ 分离 $Y/U$」的全称宣称必败。
3. **协议依赖对照**：ATG 主文价格差 $w(Y)-P(U)$ 在 $d=2$ 为 $-0.87744375$（$Y$ 更便宜）、$d=128$ 为 $+1.13387156$（$Y$ 更贵，方向翻转）；$\Lambda_3$ 在 $d=2$ 给 $Y<U$ 而在 $d\ge4$ 给 $Y>U$。故**单标量排序不是不变量本身的性质**，必须与（泛函, 规范化协议, 误差模型）三元组一并引用。
4. **不认领 ATG**：本条款声明的是我方 GL-不变任意 d 定价与三点载荷，**不宣称** $\Lambda_3$ 或 $W_\mu$ 等于 ATG 的 $w/P$，也不据此推导任何物理结论；`Ψ-hd`/`Ψ-3` 仍是 `STRUCTURAL_ANALOGY`，不得升格。

## 6. 裁决与残余更新

`cut_pricing_gate()` 三态：内部三项（GL-不变任意 d 定价 / LOCAL-PROTO-04 兼容三点载荷 / 双误差显式下界）齐备但缺外部收讫时返回 `UNTESTED`；缺任一内部项 `BREAK`；四项全真才 `OK`。

`RESIDUE-CUT-01` 由 `Overclaim`/L1 更新为 **`Reconciled(CUT-PROTO-07 内部三项已书面声明)` / L1**：`receiptConfirmed=false`、`eligible_to_promote=false`（仅余 `external_receipt_confirmed`），且 §5 三条必败见证随探测器入库，禁止把「已声明三公理定价」误读为「已用单标量解决割盲区」。

## 7. 复跑与回执

```bash
python framework/cut_pricing_probe.py --selftest
python framework/cut_pricing_probe.py --generated-at "1970-01-01T00:00:00Z" --json framework/cut_pricing_results.json
python framework/cut_pricing_probe.py --verify-receipt framework/cut_pricing_results.json
```

当前回执：`core_sha256 = e474e698a87edc5e30048f7e00950c44e935fc91bcabf4e68d275c63e9cffe4d`，`5/5 探针`、`14/14 自测`、篡改 exit=1。
