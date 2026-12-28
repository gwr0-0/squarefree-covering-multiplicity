# p7-highh-round4：G1 分支为空、general-cover 的平凡性，以及高元-only reload 不等式

*独立研究子代理 `p7-highh-r4b`，2026-12-28。所有新文件仅位于
`.work/p7_highh_round4/`。没有修改、stage、commit 或 push 任何 Git-tracked
文件。这里研究的是 squarefree repeated-modulus box-cover checkpoint，不是
官方 Erdős–Selfridge / Erdős #7 问题。*

## 0. 结论摘要

**本任务原本要攻击的“G1 成立、h≥13”分支是空的：G1 不是开放问题，而是被
初等反例否定的假命题。** 因此由 G1 推出的 h≥13、某个洞被至少 49 个高元盒子
覆盖等结论全部是空真（vacuous），不能作为任何 Q13 覆盖的必要条件。没有新的
Q13 排除，也没有构造；接受状态不变：
\[
r_7^*(n)=5\ (5\le n\le12),\qquad 4\le r^*_\infty(7)\le5,\qquad
r^*_\infty(7)\ \texttt{[open]}.
\]

新的确定性内容：

1. **G1 为假，且失败得非常彻底（`[proved]`，小网格 `[verified]`）。**
   一般 4-可容许覆盖允许 singleton 方向。对 Q12，
   - 方向 `{1}` 的三个盒子（固定 \(x_1=0,1,2\)）已经覆盖整个 Q12；
   - 更强地，存在一个 9 盒一般 4-覆盖，singleton 计数为
     \(c_1=2,\ c_2=4,\ c_j=0\ (j\ge3)\)，**没有任何坐标被 singleton 盒子
     完全清空**：2 个 `{1}` 盒、4 个 `{2}` 盒、3 个 `{1,2}` 盒。
   所以不仅“任意 general 4-cover Q12”平凡存在，连“每个坐标都还留下至少一个
   值的 general 4-cover”也存在。此前把“无 general Q12 覆盖”称为 G1/待定
   缺口是概念错误。

2. **任意 singleton-free 4-族 A on Q12 都只差三个 `{1}`-盒就可扩成一般
   4-覆盖。** 这对任意 A 成立，因此“存在 general Q12 覆盖”不含任何关于 A
   或 Q13 覆盖的信息。S6d（无 singleton-free Q12 覆盖）与“general 覆盖”
   之间的全部差别就是这三个 singleton 盒子。

3. **把定理 D 改成非空真的形式（`[proved]`）。** 令 \(A\) 为 Q13 覆盖中
   避开坐标 13 的子族，令 \(H_0\) 为既能避开 \(A\)、又不被任何 `{j,13}` 投影
   单点盒覆盖的点集（“pair-free holes”，即 \(A\)-洞中不被任何配对投影
   覆盖者）。则
   \[
     H_0\ne\varnothing
     \ \Longrightarrow\
     h\ge \Bigl\lceil\frac{49}{4}\Bigr\rceil=13,
   \]
   因为每个 \(x\in H_0\) 的 49 个末坐标值全部必须由含 13 的高元盒子覆盖。
   反过来，\(h\le12\Rightarrow H_0=\varnothing\)，即
   \(A\cup\{\{j,13\}\text{ 的投影}\}\) 本身是一个 general 4-覆盖 Q12。
   **正确前提是 \(H_0\ne\varnothing\)，不是 G1。** \(H_0\) 完全可能为空；两个
   已知校准见证上它恰好为空。

4. **新高元-only reload 二矩不等式（`[proved]`；精确常数 `[verified]`）。**
   若 \(H_0\ne\varnothing\)，把 \(V\) 限制到高元盒子的投影（方向大小至少 2）。
   对 Q13 得
   \[
     \frac{|H_0|}{|Q_{12}|}\le
       \frac{r\,S_{\ge2}}{49}
       =\frac{28902818172092}{729600695398575}
       =0.039614570482697\ldots, \tag{HM1}
   \]
   \[
     \frac{|H_0|}{|Q_{12}|}\le
       \frac{r^2 A_{22}-rS_{\ge2}}{49\cdot48}
       =\frac{6702762978479}{401049008041500}
       =0.016713077065597\ldots, \tag{HM2}
   \]
   其中
   \[
     S_{\ge2}=\sum_{\varnothing\ne R\subseteq[12],\,|R|\ge2}
       \frac1{\prod_{i\in R}q_i}
       =\frac{7225704543023}{14889810110175}
       =0.485278488413\ldots,
   \]
   \[
     A_{22}=\sum_{\substack{|R|\ge2,\,|R'|\ge2\\ R,R'\subseteq[12]}}
       \frac1{\prod_{i\in R\cup R'}q_i}
       =\frac{356460409348507}{138262522451625}
       =2.578141950746\ldots.
   \]
   HM2 严格强于 HM1 和原 M2（0.0459054093069…）。它对任意 Q13 覆盖的
   pair-free 洞集成立，不需要 G1，也不与“G1 为空”冲突：若 \(H_0=\varnothing\)
   它只是说 \(0\le0.0167\)。

5. **混合版本（`[proved]`）。** 设 \(m(x)\) 为与 \(x\) 匹配的 `{j,13}` 配对盒
   数，令 \(H_{\le k}=\{x\in H:m(x)\le k\}\)。则当 \(49-k\ge2\) 时
   \[
     \frac{|H_{\le k}|}{|Q_{12}|}\le
       \frac{r^2A_{22}-rS_{\ge2}}{(49-k)(48-k)}. \tag{HM2-k}
   \]
   同样有第一矩版本
   \[
     \frac{|H_{\le k}|}{|Q_{12}|}\le
       \frac{rS_{\ge2}}{49-k}. \tag{HM1-k}
   \]
   这把“一个洞需要多少配对匹配”和“多少高元重数”做成了可检验的定量权衡。

6. **高元-only 界在每个坐标都成立（`[proved]`）。** 对任意坐标
   \(i\in[13]\)，令 \(H_0^{(i)}\) 为避开 \(i\) 的子族在
   \(Q_{13}\setminus\{i\}\) 上的洞中不被任何 `{j,i}` 投影单点盒覆盖者。
   若 \(H_0^{(i)}\ne\varnothing\)，则 \(|H_0^{(i)}|/|Q_{13}\setminus\{i\}|\)
   满足把 \(q_{13}\) 换成 \(q_i\)、把 tail 换成其余 12 个坐标的 HM1/HM2。
   数值上坐标 13 给出最强上界；\(H_0^{(i)}\ne\varnothing\) 还推出至少有
   \(\lceil q_i/4\rceil\) 个含 \(i\) 的高元方向。

7. **旧材料的必要修正。** `.work/alln_compression/REPORT.md` §5.3 的
   “G1: 证明无 general 4-cover of free q-box”目标不可能成立；
   `.work/AUDIT_NOTICES.md` item 3 中“not a free-box cover with projected
   singletons”也把一般自由盒覆盖当成了非平凡缺口。两者应改为：一般自由盒
   覆盖平凡存在；真正的缺口是排除**特定切片族**
   \(A_i\cup P_{i,v}\)（或 \(A\cup\{pair projections\}\)）直接覆盖，即
   \(H_0^{(i)}=\varnothing\) 这种更强的、针对具体族的陈述。该修正不改变任何
   已接受的 S6d/S7/主状态结论，只删除一个空洞的分支。

## 1. 设置与 G1 的否定

采用接受的 free-box 规范化。对 \(r=4\)
\[
q_i=p_i-4=(3,7,9,13,15,19,25,27,33,37,39,43,49,\ldots),
\]
\(Q_n=\prod_{i=1}^n[q_i]\)，且
\[
|Q_{12}|=967\,837\,657\,161\,375.
\]
方向是非空子集；盒子固定方向上每个坐标的一个值。4-可容许族每个方向至多
4 个盒子。**General** 允许 singleton 方向；**singleton-free** 不允许。接受
S6d 为“无 singleton-free 4-可容许覆盖 Q12”，但 S6d 不涉及 general 覆盖。

### 1.1 三个盒子否定 G1（`[proved]`）

取方向 `{1}` 的三个盒子，分别固定 \(x_1=0,1,2\)。Q12 的每一点都有
\(x_1\in\{0,1,2\}\)，故三个盒子已经覆盖 Q12；方向 `{1}` 只用了
\(3\le4\) 个盒子。因此 Q12 存在 general 4-可容许覆盖，**G1（“Q12 无
general 4-覆盖”）为假**。这是逐坐标投影的完整覆盖证明，不是抽样或数值
优化。

更一般地，只要某个坐标满足 \(q_i\le r\)，该坐标的 \(q_i\) 个 singleton 盒子
就覆盖整个自由盒。目标中 \(q_1=3\le4\)；因此在 Q12 上 general 覆盖的存在性
是平凡事实，与 S6d 不矛盾。

### 1.2 更强的 9 盒反例（`[proved]`，Q2 枚举 `[verified]`）

为了排除“也许应该要求不能把某个坐标完全 singleton 清空”的修补，取
\[
\begin{aligned}
&\text{2 个方向 }\{1\}\text{ 的盒子： }x_1=0,1,\\
&\text{4 个方向 }\{2\}\text{ 的盒子： }x_2=0,1,2,3,\\
&\text{3 个方向 }\{1,2\}\text{ 的盒子： }(x_1,x_2)=(2,4),(2,5),(2,6).
\end{aligned}
\]
坐标 \(3,\ldots,12\) 自由。每个方向最多 4 个盒子；singleton 计数为
\[
c_1=2<q_1=3,\qquad c_2=4<q_2=7,\qquad c_j=0\ (j\ge3),
\]
所以没有任何坐标被 singleton 方向完全清空。覆盖性：
- 若 \(x_1\in\{0,1\}\)，由 `{1}` 盒覆盖；
- 否则 \(x_1=2\)。若 \(x_2\in\{0,1,2,3\}\)，由 `{2}` 盒覆盖；
- 否则 \(x_2\in\{4,5,6\}\)，由相应的 `{1,2}` 盒覆盖。

因为所有盒子都不约束 \(3,\ldots,12\)，Q2 的 21 个点被完全覆盖就等价于整个
Q12 被覆盖。`general_cover_gadget.py` 精确枚举这 21 个点，返回 0 洞，并同时
验证三个 `{1}` 盒的平凡覆盖（`PASS`）。

**结论：任何“Q12 不存在 general 4-覆盖”或“不存在每个坐标都未被 singleton
清空的 general 覆盖”的命题都是假的，不是 open。**

### 1.3 对任意 singleton-free A 的延伸（`[proved]`）

设 \(A\) 是 Q12 上任意 singleton-free 4-可容许族（不必覆盖）。加入三个方向
`{1}` 的盒子（固定全部 \(q_1=3\) 个值）后，\(A\) 留下的每个洞都因 \(x_1\)
取三个值之一而被某个新 singleton 盒覆盖；方向 `{1}` 在 A 中未使用（A 无
singleton），故总数恰为 3。所得族是 general 4-覆盖 Q12。

因此 S6d 与“general 覆盖存在”之间的距离恰好是三个单点盒；general 覆盖的
存在性不能给出任何关于 A 的洞、或关于 Q13 覆盖的信息。先前把
“general free-q-box 覆盖”当作桥接缺口的提法是逻辑上不可用的。

### 1.4 对旧的 G1 条件句的影响

所有以 G1 为前提的结论，包括
\[
\text{“G1}\Rightarrow h\ge13”,\quad
\text{“G1}\Rightarrow\exists x\in H\text{ 匹配零个 pair 盒且被 }\ge49
\text{ 个高元盒覆盖”}
\]
作为形式条件句仍是真的（假命题蕴含一切），但没有任何判别力，不应引用为
必要结构。特别地，**不能**从“G1 是开放的”推出任何 Q13 覆盖必须落入
high-h 分支；\(h=1\) 的极端分支仍然真实存在（见 `.work/p7_alln_round3`）。

## 2. 正确的分支变量：pair-free 洞集 \(H_0\)

设 \(\mathcal F\) 是 singleton-free 4-覆盖 Q13。记

- \(A=\{B\in\mathcal F:13\notin\operatorname{dir}B\}\subset Q_{12}\)；
- \(H=Q_{12}\setminus\bigcup A\)，即 A 的洞集；
- \(V_{\rm pair}\) 为所有方向恰为 `{j,13}` 的盒子的投影到 `{j}` 得到的
  singleton 盒集合（重数按族计；同方向最多 4 个）；
- \[
    H_0:=H\setminus\bigcup V_{\rm pair}
    =\{x\in H:\ x_j\notin U_j\ \text{对所有 }j=1,\ldots,12\},
  \]
  其中
  \[
    U_j:=\{a\in[q_j]:\exists\{j,13\}\text{-box 在坐标 }j\text{ 取值 }a\}.
  \]
  等价地，\(H_0=\{x\in Q_{12}:x\text{ 不被 }A\text{ 或任何 }V_{\rm pair}
  \text{覆盖}\}\)。

注意一般 Q12 覆盖存在并不使 \(H_0\) 必为空；反之，\(H_0=\varnothing\) 意味着
**这个具体的** \(A\cup V_{\rm pair}\) 已覆盖 Q12（它是 general 4-覆盖，singleton
计数为 \(c_j=|U_j|\le4\)）。这是一个比“某处存在 general 覆盖”强得多的、
依赖位置与具体族的性质。

### 2.1 基本重载引理（`[proved]`）

对任意 \(x\in H_0\)，固定 \(t\in[49]\)。点 \((x,t)\in Q_{13}\) 必须由含
坐标 13 的某个盒子覆盖。因为 x 不匹配任何 `{j,13}` 配对盒，所以这个盒子
的方向大小至少为 3；其投影到 Q12 是方向大小至少 2 的高元盒，且包含 x。
不同的 \(t\) 给出不同的原盒子，故
\[
\nu_{\ge2}(x):=\#\{C\in V_{\ge2}:x\in C\}\ge49. \tag{1}
\]
这里 \(V_{\ge2}\) 是所有含 13 且方向大小至少 3 的盒子投影到 Q12 得到的
多重集；每方向至多 4 个（来自唯一原方向 \(R\cup\{13\}\)），且无 singleton
方向。

记 \(h\) 为含 13 的已用高元方向数。每个方向至多 4 个盒子，故 (1) 给出
\[
h\ge\Bigl\lceil\frac{49}{4}\Bigr\rceil=13. \tag{2}
\]
更准确地说，在固定 \(x\in H_0\) 处，包含 x 的高元盒子的末坐标值集合必须是
整个 [49]；至少 13 个不同的高元方向都必须在 x 的投影 pattern 处出现。
这是“49 重覆盖”的正确局部版本。

### 2.2 与定理 D 的关系（`[proved]`）

`p7_alln_round3` 的定理 D 证明给出：若
\(h<\lceil49/4\rceil=13\)，则每个 A-洞都至少匹配一个 pair 盒；把全部 pair
投影加到 A 就覆盖 Q12。因此
\[
h\le12\ \Longrightarrow\ H_0=\varnothing
\quad\text{且}\quad A\cup V_{\rm pair}\text{ 是 general 4-覆盖 Q12}. \tag{3}
\]
反过来，由 (2)，\(H_0\ne\varnothing\Rightarrow h\ge13\)。所以精确的、无条件
的择一是
\[
\boxed{\ H_0\ne\varnothing\ \Longrightarrow\ h\ge13;\qquad
       h\le12\ \Longrightarrow\ H_0=\varnothing\ }
\]
而不是 G1 版本。两个方向都可能有非空分支；没有 G1 就没有理由只研究
\(h\ge13\)。

## 3. 高元-only reload 不等式

本节只使用 (1) 和 \(V_{\ge2}\) 的 4-可容许性。它对任意所有 \(x\in H_0\) 的
集合 \(H_0\) 成立，不需要 \(H_0\) 是全部洞，也不需要 G1。

### 3.1 一矩界

对 \(x\in H_0\)，重数 \(\nu_{\ge2}(x)\ge49\)。于是
\[
49|H_0|
 \le\sum_{x\in H_0}\nu_{\ge2}(x)
 \le\sum_{C\in V_{\ge2}}|C|
 \le r\,|Q_{12}|\,S_{\ge2},
\]
其中每个方向至多 \(r=4\) 个投影盒，而方向 \(R\)（\(|R|\ge2\)）的盒子大小是
\(|Q_{12}|/\prod_{i\in R}q_i\)。这给出 (HM1)：
\[
\frac{|H_0|}{|Q_{12}|}\le\frac{4S_{\ge2}}{49}
=\frac{28902818172092}{729600695398575}
=0.039614570482697\ldots.
\]
整数形式上
\[
|H_0|\le38\,340\,473\,085\,428
\quad\text{（取整上界；精确乘积的 floor）}.
\]

### 3.2 二矩界

计算 \(V_{\ge2}\) 中有序不同盒子的交叠。所有方向 \(R\subseteq[12]\) 满足
\(|R|\ge2\)。

- 对两个不同方向 \(R\ne R'\)，有序方向对有至多 \(r^2\) 对盒子，交集大小至多
  \(|Q_{12}|/\prod_{i\in R\cup R'}q_i\)。
- 对 \(R=R'\)，至多 \(r(r-1)\) 对有序不同盒子；交集大小至多
  \(|Q_{12}|/\prod_{i\in R}q_i\)。

因此
\[
\sum_{x\in Q_{12}}\nu_{\ge2}(x)(\nu_{\ge2}(x)-1)
 \le |Q_{12}|\bigl[r^2A_{22}-rS_{\ge2}\bigr],
\]
其中 \(A_{22}\) 定义如摘要。由 \(\nu_{\ge2}(x)\ge49\) 得
\[
49\cdot48\,|H_0|
 \le |Q_{12}|\bigl[16A_{22}-4S_{\ge2}\bigr],
\]
即 (HM2)：
\[
\frac{|H_0|}{|Q_{12}|}
\le\frac{6702762978479}{401049008041500}
=0.016713077065597\ldots,
\]
整数形式上
\[
|H_0|\le16\,175\,545\,351\,125.
\]
这与原 M2 的 \(0.0459054093069\ldots\) 相比严格更小（比值全 M2/HM2
\(=2.746676098410\ldots\)），因为 pair 投影的 singleton 方向不再进入高元
重数。

**为什么二矩界成立而不会把已知见证误杀：** 已知见证的 \(H_0\) 可以为零
（见 §3.4），此时界显然成立。证明本身只用到 (1)，与 \(H_0\) 为空的兼容性
没有问题。

### 3.3 混合重数界

对 \(k\ge0\)，令
\[
H_{\le k}:=\{x\in H:m(x)\le k\},
\]
其中 \(m(x)=|\{B\in V_{\rm pair}:x\in B\}|\)（重数计；等价于匹配的配对
盒数）。若 \(x\in H_{\le k}\)，则除至多 \(k\) 个由 pair 盒覆盖的末坐标值
外，其余至少 \(49-k\) 个值必须由高元盒覆盖，故
\[
\nu_{\ge2}(x)\ge49-k.
\]
只要 \(49-k\ge2\)，同样的二矩计算给出
\[
\frac{|H_{\le k}|}{|Q_{12}|}
 \le \frac{16A_{22}-4S_{\ge2}}{(49-k)(48-k)}. \tag{4}
\]
一矩版本为
\[
\frac{|H_{\le k}|}{|Q_{12}|}
 \le \frac{4S_{\ge2}}{49-k}. \tag{5}
\]
数值（精确整数取整见 `high_only_bounds.out`）：

| \(k\) | HM2-\(k\) 密度上界 | floor on \(|Q_{12}|\) |
|---:|---:|---:|
| 0 | 0.016713077066 | 16,175,545,351,125 |
| 4 | 0.019853109726 | 19,214,587,204,973 |
| 8 | 0.023968998328 | 23,198,099,186,491 |
| 12 | 0.029511379323 | 28,562,224,223,608 |
| 16 | 0.037224580737 | 36,027,351,009,324 |
| 20 | 0.048410292190 | 46,853,303,775,673 |
| 24 | 0.065515262097 | 63,408,137,776,411 |
| 28 | 0.093593231567 | 90,583,053,966,301 |
| 32 | 0.144518960508 | 139,870,892,153,702 |
| 36 | 0.251981777297 | 243,877,452,986,197 |
| 40 | 0.545960517476 | 528,401,148,136,761 |

这些是**上界**，不是 \(H_0,H_{\le k}\) 存在性的下界。它们可用于：若某个
覆盖的 \(H_{\le k}\) 被其他论证证明有更大的密度，就得到矛盾；目前没有这样的
下界。特别地，\(H_0\) 非空只给出 \(1\le|H_0|\le1.6\times10^{13}\)，远不足以
排除。

### 3.4 全坐标版本与校准

对任意坐标 \(i\)，把 §2 的构造换成“避开 \(i\) 的盒子 \(A_i\) + 含 \(i\) 的
高元盒子投影”，把 Q12 换成 \(Q_{13}\setminus\{i\}\)。定义 \(H_0^{(i)}\) 为
\(A_i\) 的洞中不被任何 `{j,i}` 投影 singleton 覆盖者。若
\(H_0^{(i)}\ne\varnothing\)，则同样的 HM1/HM2 成立，只需把 \(49=q_{13}\)
换成 \(q_i\)，把 tail 乘积换成其余 12 个 \(q_j\)。精确数值（`[verified]`）：

| \(i\) | \(q_i\) | HM1-\(i\) 密度 | HM2-\(i\) 密度 |
|---:|---:|---:|---:|
| 1 | 3 | 0.296958583541 | 2.186537668627 |
| 2 | 7 | 0.197146389949 | 0.538807104738 |
| 3 | 9 | 0.167027927871 | 0.355467193423 |
| 4 | 13 | 0.127111873452 | 0.190075714232 |
| 5 | 15 | 0.113385979690 | 0.148054020433 |
| 6 | 19 | 0.093144985187 | 0.097256316830 |
| 7 | 25 | 0.073388411462 | 0.059065189824 |
| 8 | 27 | 0.068531634123 | 0.051259055502 |
| 9 | 33 | 0.057166558614 | 0.035297127523 |
| 10 | 37 | 0.051469683036 | 0.028474880136 |
| 11 | 39 | 0.049025724449 | 0.025783500529 |
| 12 | 43 | 0.044772298568 | 0.021431600469 |
| 13 | 49 | 0.039614570483 | 0.016713077066 |

坐标 13 的 HM2 最强。由 \(H_0^{(i)}\ne\varnothing\) 还得到至少
\(\lceil q_i/4\rceil\) 个含 \(i\) 的高元方向，数值为
\[
(1,2,3,4,4,5,7,7,9,10,10,11,13)\quad(i=1,\ldots,13).
\]

**校准 1（p=5,r=3,n=8）。** \(q=(2,4,8,10,14,16,20,26)\)，\(q_1=2\le3\)。
对已知 3-覆盖，A8+pair projections 已知覆盖 Q7（`.work/p7_roof_audit`
独立复核），所以 \(H_0=0\)；高元-only 界平凡成立。一般 3-覆盖 Q7 也由两个
`{1}` singleton 盒平凡存在，与 §1 一致。

**校准 2（p=7,r=5,n=5）。** 自由盒 \(q=(2,6,8,12,14)\)。对已验证见证精确
解码并枚举 Q4（`calibrate_p7r5.py`）：
\[
A\text{-洞 }|H|=56,\quad |H_0|=0,\quad
\frac{|H|}{|Q_4|}=\frac{56}{1152}=\frac7{144}=0.048611\ldots.
\]
配对方向 `{1,5}`,`{2,5}`,`{3,5}`,`{4,5}` 的投影值集合分别为
\(\{0\},\{0\},\{3\},\varnothing\)，它们的并已经覆盖全部 56 个 A-洞。
高元-only 界为 \(HM1=165/1792=0.0920759\ldots\)，
\(HM2=1135/14976=0.0757879\ldots\)，都 \(\ge0\)，成立。该见证同时满足
原 M2 的 \(0.405649\ldots\)，但不把非零 \(H_0\) 用作校准。注意这与
`.work/p7_roof_audit` 的 p=5 校准一起说明两个已知非目标见证都落在
\(H_0=\varnothing\) 分支；仅凭已知见证无法非平凡地检验 HM2，但 HM1/HM2
的证明是初等的且不依赖见证。

## 4. \(H_0\ne\varnothing\) 时的压缩结构（`[proved]`）

以下都以 \(H_0\ne\varnothing\) 为**显式前提**，不假设 G1。取压缩的
（最小盒数、再最小方向大小和）最小维数覆盖；若 Q13 有覆盖则最小维数为
13。设 \(x\in H_0\)。

### 4.1 匹配高元方向与末坐标值集

对每个遵守压缩的已用高元方向 \(S=R\cup\{13\}\)（\(R\subseteq[12]\)，
\(|R|\ge2\)），定义
\[
T_S(x):=\{t\in[49]:\text{存在方向 }S\text{ 的盒子固定 }x|_R\text{ 和末坐标 }t\}.
\]
则
\[
|T_S(x)|\le4,\qquad \bigcup_{S} T_S(x)=[49],\qquad \sum_S|T_S(x)|\ge49,
\]
且若 \(S\subset S'\) 都是已用高元方向，则
\[
T_S(x)\cap T_{S'}(x)=\varnothing. \tag{6}
\]
最后一条来自 irredundancy/containment avoidance：若同一 \(t\) 同时属于
\(T_S,T_{S'}\)，方向 \(S'\) 的盒子在 \(S\) 上的 pattern 与方向 \(S\) 的盒子
相同，从而前者包含于后者，违反最小盒数。至少 13 个不同方向在 x 的 prefix
pattern 上出现；若 \(h=13\)，它们必须是全部 13 个含 13 的高元方向，且
\(\sum_S|T_S(x)|\ge49\) 意味着至多 3 个盒子的“缺额”（相对每个方向至多 4
个盒子的总容量 \(4\cdot13=52\)）。

### 4.2 饱和与 A 中的强制方向

压缩 normal form 给出：对每个已用 \(S=R\cup\{13\}\)，其每个非空 proper 子集
\(T\subset S\) 满足 \(b_T=4\)。因此若 \(x\in H_0\) 与方向 \(S\) 匹配，则：

- 对每个 \(j\in R\)，原覆盖中方向 \(\{j,13\}\) 有 4 个盒子（已饱和）；
- A 中方向 \(R\) 恰有 4 个盒子（因为 \(R\subset S\) 且 \(R\) 不含 13）；
- 对每个 \(\{i,j\}\subset R\)，A 中方向 \(\{i,j\}\) 恰有 4 个盒子。

这些事实由 `.work/alln_compression` 的 NF 与 Lemma O/I 的证明直接得到；它们
限制覆盖的 support，但不产生盒数矛盾：可用的 pair 方向最多
\(\binom{13}{2}=78\)，每个 4 盒，总 pair 容量 312；高元方向总数也可很大。
因此这只是结构必要条件，不是排除。

### 4.3 配对投影的值集与 \(H_0\) 的乘积约束

对 \(j=1,\ldots,12\)，令 \(U_j\subseteq[q_j]\) 为方向 `{j,13}` 的盒子在
坐标 j 上出现的值集；\(|U_j|\le4\)。对 \(x\in H_0\)，有
\[
x_j\notin U_j\quad\text{对所有 }j,
\qquad\text{即}\qquad
H_0\subseteq\prod_{j=1}^{12}\bigl([q_j]\setminus U_j\bigr). \tag{7}
\]
特别地，若 \(H_0\ne\varnothing\)，则每个 \(U_j\ne[q_j]\)。因为 \(q_1=3\)，
必有
\[
|U_1|\le2. \tag{8}
\]
反之若 \(|U_1|=3\)，方向 `{1}` 的 pair 投影已经覆盖全部 Q12，故
\(H_0=\varnothing\)。

由 (7) 可得到平凡的乘积下界：\(H_0\ne\varnothing\) 时
\[
\prod_{j=1}^{12}\left(1-\frac{|U_j|}{q_j}\right)
 \ge\prod_{j=1}^{12}\frac{|[q_j]\setminus U_j|}{q_j}
 \ge \frac{1\cdot3\cdot5\cdot9\cdot11\cdot15\cdot21\cdot23\cdot29\cdot33\cdot35\cdot39}
 {|Q_{12}|}
 =\frac{51359}{3536793}
 =0.0145213474\ldots. \tag{9}
\]
但 (9) 是乘积盒 \(\prod([q_j]\setminus U_j)\) 的密度下界，不是 \(H_0\) 的
下界；\(H_0\) 只是它的未被 A 覆盖部分。HM2 给 \(H_0\) 的密度上界
\(0.016713\ldots\)，两者**不构成数值矛盾**，因为被 A 覆盖的那部分可以很大。
不要把 (9) 误读成“\(H_0\) 至少有 0.0145 密度”。

## 5. \(\neg G1\) 的分析：为什么它既不推出也不阻碍 Q13 覆盖

因为 G1 为假，\(\neg G1\) 是恒真命题。具体地：

- **Q13 覆盖 ⇒ \(\neg G1\)**：由 §1.1 已经无条件成立（甚至 Q12 上有三个
  盒子的一般覆盖），所以这个蕴含没有任何信息含量。
- **\(\neg G1\) ⇒ Q13 覆盖**：没有证明，也没有理由成立。一个 general Q12
  覆盖可以含 singleton 方向 `{j}`；若直接把它提升到 Q13，方向 `{j}` 的
  每个盒子只固定一个末坐标值，要覆盖 \(q_{13}=49\) 个末坐标值需要 49 个
  方向 `{j}` 的盒子，超过每方向 4 个的容量。用高元方向 `{j}\cup R\cup
  \{13\}` 分担末坐标值会同时固定更多坐标，不能直接保留原覆盖；没有任何
  已接受的 lifting 定理保证可以完成。反之，§1.2 的 9 盒 general 覆盖也
  不能直接变成 Q13 的 singleton-free 覆盖：它只固定前两个坐标，方向
  `{1}`、`{2}` 在 Q13 中仍 prohibited；要补足末坐标全部值需要额外的
  高元盒，容量/位置问题未解决。
- **是否可以从某个特定的 general Q12 覆盖的 singleton counts \(c_j\) 推出
  Q13 不可能？** 目前没有这样的定理。S6d 只排除 \(c=0\) 的 singleton-free
  情形；\(c_j\ne0\) 时去掉 singleton 后只剩 \(\prod(q_j-c_j)\) 上的
  singleton-free 覆盖问题（`.work/alln_compression` Lemma S），而对
  \(q-c<q\) 的盒没有已知的 4-覆盖不存在定理。事实上 \(c_1=q_1=3\) 时残余
  坐标 1 消失，退化为 11 坐标问题，不能套 S6d/原 prime S6d。
- **结论：** \(\neg G1\) 既不能作为 Q13 覆盖的充分条件，也不能作为障碍；
  它只是恒真背景。R* 的开放问题仍应围绕具体的 \(H_0^{(i)}\) 是否为空、
  特定切片族是否覆盖、或构造高元核心来推进。

## 6. 证据标签、未决问题与下一步

### 6.1 证据标签

- `[proved]`：
  - G1 为假：三个 `{1}` singleton 盒覆盖 Q12；
  - 9 盒 general 4-覆盖及其“没有坐标被 singleton 清空”性质（Q2 覆盖
    直接逐点论证；枚举为 `[verified]`）；
  - 任意 singleton-free A 加三个 `{1}` 盒成为 general 覆盖；
  - \(H_0\ne\varnothing\Rightarrow h\ge13\)；\(h\le12\Rightarrow
    H_0=\varnothing\) 与 \(A\cup V_{\rm pair}\) 覆盖；
  - 高元-only 一矩/二矩 (HM1)/(HM2)、混合 (HM2-k)/(HM1-k)、全坐标版本；
  - 压缩下 \(T_S(x)\) 的覆盖与嵌套不交 (6)、饱和强制方向（用接受的 NF）。
- `[verified]`：Q2 的 21 点枚举（9 盒 gadget）；所有精确分数、整数 floor、
  mixed 表和全坐标表的计算；p=7,r=5,n=5 见证的 Q5 覆盖和 \(H=56,H_0=0\)
  精确枚举。
- `[verified]`（引用已有审计，未重算）：p=5,r=3,n=8 见证的
  \(A_8\cup\)pair projections 覆盖 Q7，故 \(H_0=0\)；
  p5/p7 原有 M1/M2 校准。
- `[open]`：Q13（或任意 \(n\ge13\)）是否存在 singleton-free 4-覆盖；
  \(H_0\ne\varnothing\) 的任一坐标版本是否可发生于 Q13 覆盖；
  \(r^*_\infty(7)\in\{4,5\}\)；是否存在从 general Q12 覆盖到 Q13 覆盖的
  构造/障碍（没有已知定理）。
- `[numerical]`：本报告中无新数值优化；所有分数为精确有理数，显示为小数仅
  为可读性。
- 本报告没有把任何数值上界当作存在性下界，也没有把仅必要条件当作排除。

### 6.2 需要修改的旧 scratch 文字（不改 tracked）

1. `.work/alln_compression/REPORT.md` §5.3 的 G1 目标（“证明无 general
   4-cover of the free q-box”）应删除或改写；它是假的，不是缺口。
   §5.2 中把 gap 写成“rule out general 4-admissible Q_{n-1} with
   singleton directions”也应改为针对具体切片族 \(A_i\cup P_{i,v}\)。
2. `.work/AUDIT_NOTICES.md` item 3 中说“not a free-box cover with projected
   singletons”是未决缺口的措辞应修正：free-box general 4-cover 平凡存在
   （3 个 `{1}` 盒；甚至 9 盒 gadget 在每个坐标留下值），所以 bridge 不能
   通过证明“无 general 覆盖”来补救；只能直接排除特定 \(A_i\cup P_{i,v}\)
   或找到新的不依赖 global general-cover nonexistence 的不等式。
3. `.work/p7_alln_round3/REPORT.md` 中 Theorem D 的条件句数学上仍真，但
   G1/n=13 的讨论应注明 G1 为假；把“if G1 holds ...”改为
   “if \(H_0\ne\varnothing\)”（或“if the specific pair-projection family
   fails to cover”）才有非空内容。
4. `.work/p7_n13_higharity/REPORT.md` 的“存在含 13 的高元方向”定理仍
   `[proved]`（来自 S6d 与 singleton-overload 计数），但不要把它读成
   h≥13；本报告 §1.1 表明 general-cover 的全局排除不能给出任何高元数
   下界。

### 6.3 下一步（按价值）

1. **不再把 G1 当目标。** 任何要求“证明 Q12 无 general 4-覆盖”的
   CEGIS/搜索/加权论证都将失败（已有反例）。把计算预算转向：
   - 对 Q13 覆盖的特定 slice \(A_{13}\cup P_{13,v}\) 的覆盖性；
   - \(H_0\) 或 \(H_0^{(i)}\) 非空的结构性结果；
   - 用 (HM2-k) 与其它已知约束组合寻找真正的下界。
2. **尝试证明 \(H_0\ne\varnothing\) 的 Q13 覆盖不可能，或构造 \(H_0\ne\varnothing\) 的覆盖。**
   前者需要把 HM2 的上界与高元方向饱和/局部位置约束结合；当前仅有上界，
   尚无正下界。后者是新的构造约束：至少 13 个含 13 的高元方向在某个
   pair-free 洞处重叠，且末坐标值集覆盖 [49]；这是压缩/saturation 的具体
   目标。
3. **修正 bridge 的精确目标。** 对每个坐标 \(i\) 和每个切片 \(a\)，直接研究
   \(A_i\cup P_{i,a}\) 是否覆盖 \(Q_{13}\setminus\{i\}\)；若要有全局
   不可能性，应证明的是这个特定族不可能，而不是 general 覆盖不存在。
   这也可作为有限搜索的精确约束（singleton counts \(c_j\) 必须保持）。
4. **校准非平凡 \(H_0\) 分支。** 现有两个已知见证都 \(H_0=0\)；需要构造或
   找到一个小型（非 target）覆盖使 \(H_0\ne\varnothing\)，以检验 HM1/HM2
   和嵌套不交条件，并避免再次把空分支误当障碍。

## 7. 文件与复现

所有路径相对仓库根目录。新文件均在本目录：

- `REPORT.md` — 本报告。
- `NOTES.md` — 初始阶段笔记（含本报告的早期假设与修正）。
- `general_cover_gadget.py` — 精确验证三 `{1}` 盒和 9 盒 general 4-覆盖
  Q2（即 Q12 的投影覆盖）；只依赖标准库。
- `high_only_bounds.py` — 精确计算 HM1/HM2、\(S_{\ge2},A_{22}\)、mixed
  \(H_{\le k}\) 表、全坐标高元-only 界；依赖标准库，含小规模暴力核对
  \(A_{22}\) 的公式。
- `high_only_bounds.out` — 上述脚本输出。
- `calibrate_p7r5.py` — 读取已验证的 `artifacts/p7r5n5/best_p7r5_n5_84.init`
  （只读），精确枚举 Q5/Q4，核对 \(H=56,H_0=0\) 与 HM1/HM2；标准库。
- `calibrate_p7r5.out` — 上述输出。

复现命令（从仓库根目录）：

```sh
python3 .work/p7_highh_round4/general_cover_gadget.py
python3 .work/p7_highh_round4/high_only_bounds.py
python3 .work/p7_highh_round4/calibrate_p7r5.py
```

`general_cover_gadget.py` 输出 9 个盒子、预算 `{1:2, 2:4,(1,2):3}`、0 洞，
并验证 3 个 `{1}` 盒覆盖全部 Q2；`high_only_bounds.py` 输出摘要中的全部
精确分数；`calibrate_p7r5.py` 输出 `Q5 holes 0`、`H= 56 H0= 0` 和
`PASS H0 density <= high-only M2`。

## 8. Round-5 追加：\(H_0=\varnothing\) / \(h\le12\) 分支

本节的结论是：**\(H_0=\varnothing\) 分支不能由 A 的 singleton-free 条件、
pair 投影的受限性、S6d、压缩饱和或包含避免排除。** 我们给出多个精确的
局部配置，其中甚至有一个同时满足压缩 normal form、包含避免、\(h=12\)
（故 \(h\le12\)）和 \(U_1\ne[q_1]\)。它们都不是 Q13 覆盖；剩余障碍正是
覆盖所有末坐标值这个全局问题。

同时，任何想从“A 在 pair-free 乘积盒上的第一个矩容量”推出
\(H_0\ne\varnothing\) 的论证都不可能成立：该容量在目标参数下恒
\(>1\)，下界恒为零。

### 8.1 受限族覆盖 Q12 的精确局部配置

仍设 \(q=(3,7,9,\ldots,49)\)，\(r=4\)。以下都只固定坐标 1、2（其余坐标
自由），所以验证 Q2 的 21 个点即验证整个 Q12 的覆盖。

#### 8.1.1 两坐标残余盒构造（`[proved]`，有限枚举 `[verified]`）

取
\[
U_1=\{0,1\},\qquad |U_1|=2<q_1=3,
\]
并取 \(U_2=\{0,\ldots,c_2-1\}\)，其中 \(c_2\in\{3,4\}\)。令
\(a=2\)（唯一的坐标 1 缺值），\(B=[q_2]\setminus U_2\)，于是
\(|B|=7-c_2\in\{3,4\}\)。取 A 为方向 `{1,2}` 的 \(|B|\) 个盒子
\[
(x_1,x_2)=(2,b),\qquad b\in B.
\]
则 \(|B|\le4\)，且：
- 若 \(x_1\in\{0,1\}\)，pair 投影 `{1}` 覆盖；
- 若 \(x_1=2\) 且 \(x_2\in U_2\)，pair 投影 `{2}` 覆盖；
- 若 \(x_1=2\) 且 \(x_2=b\in B\)，A 盒覆盖。

所以 A 与 pair 投影的并覆盖全部 Q12，即 \(H_0=\varnothing\)。这个构造
只用 2 个 `{1}` singleton、\(c_2\) 个 `{2}` singleton 和至多 4 个
`{1,2}` 盒；每个方向的预算都不超过 4。`round5/residual_cover_cases.py`
分别对 \(c_2=3,4\) 精确枚举 21 点并返回 0 洞。

这不是 Q13 覆盖：A 盒和 pair 投影只覆盖 Q12 的 prefix；对任一 A-洞 x，
末坐标 49 个值中除至多若干 pair 盒实际固定的值外，还需要高元盒承担。
局部覆盖 Q12 不提供这些高元盒。

#### 8.1.2 简单 9 盒配置与压缩 \(h=1\) 配置

\(c_2=4\) 的上例正是 Round-4 的 9 盒 gadget。为了检验压缩饱和是否
可能阻止 \(H_0=\varnothing\)，进一步取以下局部族（坐标 1、2、13）：

- A 方向 `{1,2}` 的四个盒子：\((2,4),(2,5),(2,6),(0,1)\)；
- 方向 `{1,13}` 四个盒子：\((1,0,13)=(0,1),(0,2),(1,0),(1,1)\)；
- 方向 `{2,13}` 四个盒子：\((0,1),(1,0),(2,0),(3,0)\)；
- 高元方向 `{1,2,13}` 四个盒子：\((0,0,13)=(0,0,3),(0,0,4),
  (0,0,5),(0,0,6)\)（末坐标值 3,4,5,6）。

这个族满足：

- 每个已用方向恰有 4 个盒子，故每个方向的预算都不超过 4；
- 对已用方向 \(S\) 的每个非空 proper 子集 \(T\)（\(|T|\ge2\)）都有
  \(b_T=4\)（可见方向 `{1,2}`,`{1,13}`,`{2,13}` 的 4 盒；其余 proper
  子集是 singleton，不在 free family 中）；
- 没有盒子包含于另一已用方向的盒子：脚本逐对比较所有可比较 direction
  的 pattern，全部不相等（输出 `containment avoidance: PASS`）；
- \(h=1\le12\)，\(U_1=\{0,1\}\ne[3]\)，且 A 与 pair 投影覆盖 Q12，
  故 \(H_0=\varnothing\)。

`round5/local_h0_empty_compressed.py` 精确验证全部声明。这个配置只用了
坐标 1,2,13，不是 Q13 覆盖，也不是一个完整的最小覆盖；它是“局部结构、
饱和、包含避免均满足而 \(H_0=\varnothing\)”的精确反例。

#### 8.1.3 压缩 \(h=12\) 配置（`[verified]`）

把上述 simplex 扩大，取前缀坐标集合 \(\{1,2,3,4\}\) 的所有大小至少 2 的
子集，再加上 `{1,5}`：
\[
\mathcal D=\binom{\{1,2,3,4\}}{\ge2}\cup\{\{1,5\}\},
\qquad |\mathcal D|=6+4+1+1=12.
\]
对每个 \(R\in\mathcal D\) 使用：
- A 中方向 \(R\) 的 4 个盒子（避开 13）；
- 高元方向 \(R\cup\{13\}\) 的 4 个盒子（共 \(h=12\) 个含 13 的高元方向）；
并对每个 \(j\in\{1,2,3,4,5\}\) 使用方向 `{j,13}` 的 4 个盒子。
共 \(12+12+5=29\) 个已用方向、每个 4 个盒子（116 个盒子）。`{1,2}`、
`{1,2,13}` 等 seed 方向保留 8.1.1 的覆盖模式，使 \(H_0=\varnothing\)。

`round5/compressed_h12_local.py` 用固定的 greedy 规则为这 29 个方向选取
4 个互异 pattern，保证每个新方向的 pattern 不等于任何已用 proper
子方向的任一 pattern；运行结果为
`used directions: 29 each with 4 boxes`、
`h (through-13 high directions): 12 = 12`、`H0 on first two coords: []`、
`face saturation: PASS`、`containment avoidance: PASS`。选出的 pattern
保存于 `round5/compressed_h12_local.json`，并由独立的
`round5/verify_h12_json.py` 重读后检查：

```
PASS: 29 directions x4 boxes; h=12; saturation; containment; H0 empty on seed coordinates
```

还可直接检查：
\[
B_H=4h=48,\qquad U_1=\{0,1\}\subsetneq[3],\quad
U_2=\{0,1,2,3\}\subsetneq[7],
\]
而 \(U_3,U_4,U_5\) 各自至多 4 个值，\(U_6=\cdots=U_{12}=\varnothing\)，
所以每个坐标都不被 pair 投影完全覆盖。由于 \(H_0=\varnothing\) 意味着
每个 A-洞都至少匹配一个 pair 投影，这个局部配置也满足 \(h=12\) 时由
\(B_H\le48<49\) 得到的弱条件 \(m(x)\ge49-B_H=1\)。**它仍然不是 Q13
覆盖**：高元盒和 pair 盒只有 48 个高元盒、20 个 pair 盒，且 pattern
没有覆盖所有 prefix×末坐标值。

结论：局部结构、NF 饱和、包含避免、\(h=12\)、\(H_0=\varnothing\) 和
必要的弱计数可以同时成立。任何 \(h\le12\) 的排除都必须使用“末坐标 49
个值在每一个 A-洞处都被实际覆盖”这一全局条件，而不能只靠这些局部性质。

### 8.2 为什么 product-box 容量不能给 \(H_0\) 正下界

令
\[
U_j=\{x_j:\exists\{j,13\}\text{-box}\},\qquad
M=\prod_{j=1}^{12}\bigl([q_j]\setminus U_j\bigr),
\qquad m_j=q_j-|U_j|.
\]
则 \(H_0=M\setminus\bigcup A\)。A 的每个盒子方向 \(R\) 满足 \(|R|\ge2\)，
且每个方向至多 4 个盒子。限制到 M 后，方向 \(R\) 的盒子在 M 中至多覆盖
比例 \(1/\prod_{i\in R}m_i\)（若其 pattern 不在对应补集中则为 0）。因此
\[
|A\cap M|\le |M|\,C_2(m),
\qquad
C_2(m):=4\sum_{\substack{\varnothing\ne R\subseteq[12]\\ |R|\ge2}}
\frac1{\prod_{i\in R}m_i}.
\]
于是
\[
|H_0|=|M|-|A\cap M|
\ \ge\ |M|\bigl(1-C_2(m)\bigr)_+, \tag{10}
\]
其中 \((z)_+=\max(z,0)\)。

看似这能给正下界，但在目标参数下
\(m_i\le q_i\)，而 \(C_2\) 随每个 \(m_i\) 单调递减，所以
\[
C_2(m)\ge C_2(q)
=\frac{28902818172092}{14889810110175}
=1.941113953652\ldots>1. \tag{11}
\]
因此 \((1-C_2(m))_+=0\) 对**所有** pair 值集 \(U\) 都成立，(10) 永远只给
平凡下界 \(0\)。这不是估计粗糙，而是 Q12 的自由盒上 singleton-free
方向本身的分数容量已经超过 1（与 `.work/alln_independence` 的
LP barrier 一致）。所以任何只用第一矩/union bound 的“乘积盒下界”都
不可能证明 \(H_0\ne\varnothing\)；需要真正的整数/位置信息。

注意：Round-4 公式 (9) 的 \(0.014521\ldots\) 是乘积盒 \(M\) 的密度下界，
不是 \(H_0\) 的下界；(11) 进一步说明在 M 内对 A 做第一矩也无法把
\(|H_0|/|M|\) 从 0 拉起。把 (9) 当作 \(H_0\) 的下界是错误的。

### 8.3 \(H_0=\varnothing\) 的有检验意义的残余覆盖必要条件

**命题 R（`[proved]`）。** 设 \(\mathcal F\) 是 singleton-free \(r\)-覆盖
Q_n，令 \(A\) 为避开 \(n\) 的子族，\(U_j\) 为方向 `{j,n}` 的盒子在
坐标 j 上的值集，\(c_j=|U_j|\le r\)。若 \(H_0=\varnothing\)，则把
\(V_{\rm pair}\) 的 singleton 方向从 \(A\cup V_{\rm pair}\) 中删去，
并在每个坐标 j 上限制到 \([q_j]\setminus U_j\)，所得族是
\[
\prod_{j=1}^{n-1}[q_j-c_j]
\]
上的 singleton-free \(r\)-可容许覆盖（若某个 \(q_j-c_j=0\)，该乘积为空，
结论平凡）。

*证明。* 由一般覆盖 \(A\cup V_{\rm pair}\) 删去 singleton 方向，并把每个
仍含该 singleton 值的坐标限制掉；这是 Lemma S 的直接应用。所有剩余方向
在 A 中原来大小至少为 2，删去 singleton 方向不会增加任何方向盒数；限制
坐标也不增加盒数。∎

在目标 \(n=13,r=4\) 中：
- 若 \(c_1=3=q_1\)，坐标 1 被完全删除，结论平凡；这一退缩分支正是
  “三个 `{1}` singleton 覆盖 Q12”的来源，不能由 S6d 排除。
- 若 \(c_1\le2\)，则所有 \(q_j-c_j>0\)。又因 \(c=0\) 会给出
  singleton-free 4-覆盖 Q12，和 S6d 矛盾；所以必有某个 \(c_j>0\)。
  于是 \(H_0=\varnothing\) 蕴含存在
  \(c_1\le2,\ c_j\le4\)、至少一个 \(c_j>0\)，使
  \(\prod_j[q_j-c_j]\) 有 singleton-free 4-覆盖。

这只是必要条件，不是 Q13 覆盖的充分条件。特别地 §8.1.1 已经对
\((c_1,c_2)=(2,3)\) 和 \((2,4)\) 给出残余盒的真实 singleton-free
4-覆盖（方向 `{1,2}` 的 4 或 3 个盒子），所以仅凭残余覆盖不能排除
这两组 \(c\)；对其它 \(c\) 需要新的有限计算，不能把“残余盒小于 Q12”
误当成“由 S6d 排除”。

### 8.4 配对匹配剖面：一个无条件的全 \(n\) 必要条件

对 general \(n\)，仍设 A 为避开 n 的子族，\(H=Q_{n-1}\setminus\cup A\)，
\(d_j(a)\) 为方向 `{j,n}` 的盒子在坐标 j 取值为 \(a\) 的盒数，\(B_H\)
为含 n 的高元盒总数，\(b_S(x)\) 为方向 \(S\ni n\) 的盒子中在
\(S\setminus\{n\}\) 上与 x 匹配的个数。对每个 \(x\in H\)，
\(q_n\) 个末坐标值必须分别由匹配 x 的含 n 盒子覆盖，故
\[
\sum_{j<n}d_j(x_j)+\sum_{S\ni n,\ |S|\ge3} b_S(x)\ge q_n. \tag{12}
\]
由于 \(\sum_S b_S(x)\le B_H\le rh\)，得到
\[
m_{\rm pair}(x):=\sum_{j<n}d_j(x_j)\ge q_n-B_H\ge q_n-rh. \tag{13}
\]
特别地，对任何覆盖和每个 A-洞都成立；取 \(x\) 使左边最大，得到
\[
\sum_{j<n}\max_a d_j(a)\ge q_n-B_H,\qquad
q_n\le r h+r(n-1). \tag{14}
\]
最后的不等式给出无条件的全 \(n\) 下界
\[
h\ge\Bigl\lceil\frac{q_n-r(n-1)}r\Bigr\rceil
=\Bigl\lceil\frac{p_n-rn}{r}\Bigr\rceil. \tag{15}
\]
在 \(n=13,r=4\) 它只给 \(h\ge\lceil1/4\rceil=1\)（正是已接受的
“存在含 13 的高元方向”），并不给 \(h\ge13\)；后者需要
\(H_0\ne\varnothing\) 的额外条件。对更大的 n，(15) 随
\(p_n\gg4n\) 增长，是一个新的、无条件的显式下界。

此外，对最小维数 \(n\) 的覆盖，\(H_i\ne\varnothing\) 对每个坐标 i 成立
（否则避开 i 的子族给出更小维数的 singleton-free 4-覆盖）。令
\(B_i^{\rm high}\) 为含 i 的高元盒数，则同理有
\[
B_i^{\rm high}\ge (q_i-r(n-1))_+,
\quad
\#\{\text{高元方向含 }i\}\ge
\Bigl\lceil\frac{(q_i-r(n-1))_+}{r}\Bigr\rceil. \tag{16}
\]
把 (16) 对 i 求和得到高元方向-坐标关联数的下界。它只依赖最小性与
S6d/单调性，不依赖 G1，也不依赖 \(H_0\) 分支。在 \(n=13\) 只有 i=13
给出非平凡下界 1；因此这些无条件计数仍不能排除 \(H_0=\varnothing\) 或
\(h\le12\)。

### 8.5 校准与数值一致性

- p=7,r=5,n=5 的已验证见证：自由盒
  \(q=(2,6,8,12,14)\)，含末坐标的高元方向数
  \(h=11\)，高元盒总数 \(B_H=14=q_5\)，且 Round-4 已精确验证
  \(H_0=0\)。所以“存在完整已验证覆盖且 \(H_0=\varnothing\)”在更小参数
  下确实发生；在该见证中 \(q_5-rh=14-55<0\)，故 (13) 无额外约束。
- p=5,r=3,n=8 的已验证见证：A8 与 pair 投影的并已覆盖 Q7
  （Round-4 引用 `.work/p7_roof_audit` 的精确检查），故 \(H_0=0\)。
  该见证的全 simplex 使 \(h=\binom72+\binom73+\binom74+\binom75+
  \binom76+\binom77=120\)；它同样说明 \(H_0=\varnothing\) 不是目标参数
  独有的异常。
- 局部 \(h=12\) 配置（8.1.3）给出 \(H_0=\varnothing\)、\(U_1,U_2\)
  都不满、\(B_H=48\)、所有局部结构约束满足；它不是 Q13 覆盖，恰好说明
  剩下的难点是实际覆盖 Q13 的末坐标层。

### 8.6 Round-5 的证据标签与文件

- `[proved]`：
  - 两坐标残余盒构造（任意 \(c_2\in\{3,4\}\)）给出 \(H_0=\varnothing\)；
  - 命题 R（残余盒 singleton-free 覆盖的必要性）；
  - (10) 的容量下界及 (11) 的恒零结论；
  - 配对匹配剖面 (12)--(15)，以及最小维数的全坐标关联下界 (16)；
  - \(H_0=\varnothing\) 的存在不能由局部结构/压缩排除（由显式配置见证）。
- `[verified]`：
  - `round5/residual_cover_cases.py`：两种 \(c_2\) 的 21 点精确枚举；
  - `round5/local_h0_empty_compressed.py`：压缩 \(h=1\) 配置的预算、
    饱和、包含避免与 \(H_0\) 空性；
  - `round5/compressed_h12_local.py` 与 `round5/verify_h12_json.py`：
    29 方向各 4 盒、\(h=12\)、饱和、包含避免、\(H_0\) 空性的独立重读；
  - `round5/compressed_h12_local.json`：保存的精确 pattern 数据。
- `[open]`：
  - \(H_0=\varnothing\) 的完整 Q13 覆盖是否存在；
  - \(h\le12\) 的 Q13 覆盖是否存在；
  - 任何 Q13 覆盖是否存在；\(r^*_\infty(7)\in\{4,5\}\)。
- `[numerical]`：本节无新数值优化；全部为精确整数/有理计算。

Round-5 新增文件（均在 `.work/p7_highh_round4/round5/`）：

- `residual_cover_cases.py` / `.out`；
- `local_h0_empty_compressed.py` / `.out`；
- `compressed_h12_local.py` / `.out` / `.json`；
- `verify_h12_json.py` / `.out`。

复现命令（从仓库根目录）：

```sh
python3 .work/p7_highh_round4/round5/residual_cover_cases.py
python3 .work/p7_highh_round4/round5/local_h0_empty_compressed.py
python3 .work/p7_highh_round4/round5/compressed_h12_local.py
python3 .work/p7_highh_round4/round5/verify_h12_json.py
```

（Round-5 报告结束。）
