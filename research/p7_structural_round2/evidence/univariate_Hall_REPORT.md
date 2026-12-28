> **Archive note (2026-12-28).** This is a historical working report.
> Statements below that P(12,4) is open or untouched describe its state when
> the report was written. The final robust-only exclusion is recorded in
> [`STATUS.md`](../../../STATUS.md#s12) and
> [`research/rstar7_p12_exclusion/REPORT.md`](../../rstar7_p12_exclusion/REPORT.md).

# 一元投影负载 / Hall 定理：严格复核、精确优化与结构标定

*独立理论子代理 `theory-univariate-hall`，2026-12-28。所有新文件只位于
`.work/theory_univariate_hall/`；没有修改 tracked 文件，没有 commit/push。
这是 squarefree box-cover checkpoint，不是官方 Erdős–Selfridge / Erdős #7
奇覆盖问题。*

## 0. 结论摘要

1. **候选的一元投影负载定理成立，未发现反例或证明漏洞。** 一般 cap-\(k\)
   形式为：若 \(\mathcal F\) 是 \(Q_n=\prod [q_i]\) 的 singleton-free
   \(k\)-admissible 覆盖，则对**每一个**选择 \(i(T)\in T\;(T\in\Delta)\)
   的映射，都存在坐标 \(i\) 使
   \[
   k\,m_i\ge q_i,\qquad m_i=\#\{T\in\Delta:i(T)=i\}.
   \]
   对 \(k=4\)，其等价 Hall 形式为
   \[
   \boxed{\ \text{cover}\ \Longrightarrow\ \exists X\subseteq\Delta:\quad
   |X|>\sum_{i\in N(X)}\left\lfloor\frac{q_i-1}{4}\right\rfloor\ }
   \tag{H4}
   \]
   其中 \(N(X)=\bigcup_{T\in X}T\)。这里 \(X\) 可以依赖覆盖，当然依赖
   support \(\Delta\)；关键词是 \(\forall i(\cdot)\,\exists i\)，不是
   “存在一个固定坐标在每个 assignment 中过载”。

2. **一个真正的加权加强。** 记 \(b_T=|A_T|\)，并记 \(r_T(i)\) 为方向 \(T\)
   的盒子在坐标 \(i\) 上投影的**不同值数**。对每个方向选 \(i(T)\in T\)，覆盖
   必推出存在 \(i\) 使
   \[
   \sum_{T:i(T)=i} r_T(i(T))\ge q_i. \tag{W}
   \]
   因为 \(r_T(i)\le b_T\le k\)，这同时加强了 cap-\(k\) 形式和“盒子数加权”
   形式 \(\exists i:\sum_{T:i(T)=i}b_T\ge q_i\)。注意 boxes 的加权版本不再
   只依赖 support，而依赖具体 patterns；但它仍是一个严格必要条件和强于
   (H4) 的陈述。其否定是“存在 assignment 使 \(\sum b_T\le q_i-1\)”，这个
   广义 assignment 可行性没有简单的 subset-only Hall 等价式；\((H4)\) 是
   取 uniform demand \(4\) 后的干净 Hall 推论。

3. **不是一阶容量蕴含，而且整数胜于连续松弛。** 在 \(n=13\)，令
   \[
   c_i=\left\lfloor\frac{q_i-1}{4}\right\rfloor
   =(0,1,2,3,3,4,6,6,8,9,9,10,12),\quad \sum_i c_i=73.
   \]
   精确整数最优（允许一个 assignment 且 \(m_i\le c_i\) 的 support）为
   \[
   W_I=\max\sum_{T\in\Delta}\frac1{Q_T}
   =\frac{232349258055163}{585482039517375}
   =0.396851213824925043\ldots,
   \]
   故 \(4W_I=1.58740485529970017\ldots>1\)。也就是说存在**整数 strictness
   support**：73 个方向、每方向 4 盒，assignment loads 恰为 \(c\)，容量
   \(\sum b_T/Q_T=4W_I>1\)，但定理说明它绝不可能覆盖。
   这独立复现了 lead 的贪心值（其十进制显示到约 \(10^{-16}\) 一致）。

   如果错误地使用连续容量 \(q_i/4\)（等价于顶点约束
   \(4\sum_{T\to i}y_{T,i}\le q_i\) 而不取整），LP 最优是
   \[
   W_R=\frac{975063299389447}{2341928158069500}
   =0.416350645099724972\ldots,
   \]
   正是 lead 初步 LP 的 \(\sim0.41635\)。它是正确的连续松弛值，**但不是
   整数方向问题的正确答案**；精确间隙为 \(0.01949943127\ldots\)。
   在 \(n=14,20,50\) 也有 \(W_I,W_R>1/4\)（见 §3）。因此在目标维数，
   一元定理的 negation 不被一阶容量排除。

4. **没有由此得到新的覆盖排除，主状态不变。** 我们构造了一个具体的
   292-box（73 方向 × 4 盒）family：
   - 满足 \(\sum b_T/Q_T=1.58351423789856228\ldots>1\)；
   - support 向下封闭（每个 used triple 的三个 pair 都 used，且所有方向
     都有 4 盒，即压缩饱和）；
   - 每个坐标的每个值都被某个含该坐标的盒子命中（all-used）；
   - 无包含关系（containment avoidance）；
   - 存在 assignment 使 loads \(=c\)，即一元 Hall 结论的 negation；
   - 在 \(n=13\) 还满足残余松弛定理的唯一正下界 \(L_{13}\ge1\)
     （实际上 \(L_{13}=4\)）；
   - 没有低负载 2-orientation，故也满足二元多项式 2-orientation 条件；
   - 但**不是覆盖**，我们给出了显式 hole。

   因而饱和、all-used、containment avoidance、容量 \(>1\)、残余 \(L_{13}\)
   下界以及两种多项式负载条件，全都不能单独或联合排除一元 Hall-negative
   的 support 区域。它们都是覆盖（或最小覆盖）的必要条件，不是覆盖的
   充分条件。
   此标定 family 恰好**不满足 roof 定理的全局覆盖结论**（见 §4.4）；所以
   roof 仍是一个未测试的、可能额外有效的约束，但我们没有从中得到排除。

5. **状态。** 没有证明 \(Q_{13}\) 无覆盖，没有构造 \(Q_{13}\) 覆盖，也没有
   改变
   \[
   r_7^*(n)=5\ (5\le n\le12),\qquad
   4\le r_\infty^*(7)\le5,\qquad r_\infty^*(7)\ \texttt{[open]}.
   \]
   同样没有改变 P(12,4) 或 \(r_\infty^*(11)\) 的任何状态。

---

## 1. 定理、证明与量词

### 1.1 记号

设 \(Q_n=\prod_{i=1}^n[q_i]\)，\([q]=\{0,\dots,q-1\}\)。一个方向是
\(T\subseteq[n]\)，\(|T|\ge2\)。方向 \(T\) 的盒子是
\[
B(T,a)=\{x\in Q_n:x_i=a_i\ \forall i\in T\},\qquad
a\in\prod_{i\in T}[q_i].
\]
一个 singleton-free \(k\)-admissible family 对每个方向有
\[
A_T\subseteq\prod_{i\in T}[q_i],\qquad b_T=|A_T|\le k,
\]
且允许 \(A_T=\varnothing\)。令
\[
\Delta=\{T:b_T>0\}.
\]
若 \(x\) 被方向 \(T\) 的盒子覆盖，记其 pattern 为 \(a\)，则对每个
\(i\in T\) 有 \(x_i=a_i\)。

对 \(T\in\Delta\) 和 \(i\in T\)，定义投影值集与不同值数
\[
V_T(i)=\{a_i:a\in A_T\},\qquad r_T(i)=|V_T(i)|\le b_T.
\]
显然 \(1\le r_T(i)\le\min(b_T,q_i)\)。

### 1.2 两个一元引理

**引理 1（一元插值）.** 对任意有限点集 \(V\subseteq\mathbb R\)，
\(|V|\le k\)，存在非零一元实系数多项式 \(g\)，使
\[
\deg g\le k,\qquad g(v)=0\ \forall v\in V.
\]
证明只需取 \(g(t)=\prod_{v\in V}(t-v)\)。若 \(V=\varnothing\)，取
\(g=1\)。这里不要求 \(V\) 与某个固定点集分离，也不要求多项式次数等于
\(|V|\)；重投影值只使次数更小。∎

**引理 2（逐变量 Grid Nullstellensatz）.** 设
\(0\ne P\in\mathbb R[x_1,\dots,x_n]\)，且 \(P\) 在 \(Q_n\) 的每个点都为零。
则存在 \(i\) 使
\[
\deg_{x_i}P\ge q_i. \tag{GN}
\]
等价地，若所有 \(\deg_{x_i}P<q_i\)，则 \(P=0\)。

证明：若所有逐变量次数低于 \(q_i\)，对 \(n\) 归纳。固定
\(x_1,\dots,x_{n-1}\in\prod_{j<n}[q_j]\)，一元多项式
\(x_n\mapsto P(x_1,\dots,x_{n-1},x_n)\) 次数 \(<q_n\) 且有 \(q_n\) 个根，
故为零多项式。于是 \(P\) 的每个 \(x_n\)-系数（一个关于
\(x_1,\dots,x_{n-1}\) 的多项式，逐变量次数仍低于 \(q_j\)）在
\(\prod_{j<n}[q_j]\) 上为零。归纳得所有系数为零，故 \(P=0\)，矛盾。∎

注意：这里必须是**逐变量次数**。总次数版本不成立（例如
\(q=(3,7)\) 时 \(\prod_{a=0}^2(x_1-a)\) 在全部 \(Q_2\) 上消失但总次数
\(3<8\)）。本报告的证明只使用 (GN)。

### 1.3 cap-\(k\) 一元投影负载定理

**定理 1（`[proved]`）.** 设 \(\mathcal F\) 是 \(Q_n\) 的 singleton-free
\(k\)-admissible 覆盖，\(k\ge1\)。对任意映射
\[
i(\cdot):\Delta\to[n],\qquad i(T)\in T,
\]
存在 \(i\in[n]\) 使
\[
k\,m_i\ge q_i,\qquad m_i=\#\{T\in\Delta:i(T)=i\}. \tag{1.1}
\]
更强地，存在 \(i\) 使
\[
\sum_{T\in\Delta:\,i(T)=i}r_T(i)\ge q_i. \tag{1.2}
\]
进而存在 \(i\) 使
\[
\sum_{T\in\Delta:\,i(T)=i}b_T\ge q_i. \tag{1.3}
\]
其中 (1.2) 蕴含 (1.3)，进而蕴含 (1.1)。

*证明.* 固定任意 \(i(\cdot)\)。对每个 \(T\in\Delta\)，由引理 1 取非零
一元多项式 \(g_T\)，使
\[
\deg g_T\le r_T(i(T))\le k,\qquad
g_T(v)=0\quad\forall v\in V_T(i(T)).
\]
令
\[
P(x_1,\dots,x_n)=\prod_{T\in\Delta}g_T(x_{i(T)}).
\]
每个 \(g_T(x_{i(T)})\) 非零，而多项式环是 integral domain，故 \(P\ne0\)。
若 \(x\in Q_n\) 被某个方向 \(T\in\Delta\) 的盒子覆盖，则
\(x_{i(T)}\in V_T(i(T))\)，故该因子为零，故 \(P(x)=0\)。由于
\(\mathcal F\) 覆盖 \(Q_n\)，\(P\) 在全部 \(Q_n\) 上为零。由引理 2，存在
坐标 \(i\) 使
\[
q_i\le\deg_{x_i}P
\le\sum_{T\in\Delta:i(T)=i}\deg g_T
\le\sum_{T\in\Delta:i(T)=i}r_T(i)
\le\sum_{T\in\Delta:i(T)=i}b_T
\le k\,m_i.
\]
这就同时证明 (1.2)、(1.3)、(1.1)。∎

### 1.4 Hall 形式

对 \(k\ge1\) 记
\[
c_i^{(k)}=\left\lfloor\frac{q_i-1}{k}\right\rfloor.
\]
则
\[
k\,m_i<q_i\iff m_i\le c_i^{(k)}\qquad(m_i\in\mathbb Z_{\ge0}).
\]
把每个坐标 \(i\) 拆成 \(c_i^{(k)}\) 个“槽”，一个方向 \(T\) 只能匹配到
\(T\) 中各坐标的槽。Hall 定理（带容量的 Hall / 二分图匹配）给出：
\[
\exists i(\cdot)\ \forall i:\ m_i\le c_i^{(k)}
\iff
\forall X\subseteq\Delta:\ |X|\le\sum_{i\in N(X)}c_i^{(k)},
\tag{1.4}
\]
其中 \(N(X)=\bigcup_{T\in X}T\)。因此定理 1 的逆否命题是
\[
\boxed{\ \mathcal F\text{ covers }Q_n\ \Longrightarrow\
\exists X\subseteq\Delta:\ |X|>
\sum_{i\in N(X)}\left\lfloor\frac{q_i-1}{k}\right\rfloor.\ } \tag{1.5}
\]
对 \(k=4\) 就是 (H4)。这里允许 \(c_i^{(k)}=0\)；若某个 \(X\) 只含
必须由容量 0 坐标承载的方向，则 (1.5) 自动成立。

**关于量词的四点提醒.**

1. 定理是 \(\forall i(\cdot)\,\exists i\)。\(i\) 可以依赖 \(i(\cdot)\)。
2. 它的 negation 是 \(\exists i(\cdot)\,\forall i:\ k m_i<q_i\)，不是
   \(\forall i(\cdot)\,\exists i\) 以外的某个较弱语句。要用逆否命题，
   必须真的 exhibit 一个 assignment 使所有坐标都 \(m_i\le c_i^{(k)}\)。
3. 等价 Hall 形式 (1.5) 中的 \(X\) 可以依赖覆盖；\(X=N^{-1}\) 不需要
   预先固定。它并不声称存在某个固定坐标在每个 assignment 中都重载。
4. 定理只给必要条件。它不给 \(|\Delta|\) 的上界，也不给 boxes 数的上界；
   满足 (1.1) 但远不覆盖的 family 大量存在（见 §4）。

### 1.5 与二元 2-orientation 定理的关系

已接受的 2-orientation 定理（`.work/theory_algebra/REPORT.md`，独立审计
通过）为：对每个方向选两个不同坐标 \(R(T)\subset T\)，令
\(\ell_i=\#\{T:i\in R(T)\}\)，则 cover 必满足
\[
\forall R\ \exists i:\quad 2\ell_i\ge q_i. \tag{PL}
\]
其 Hall 否定形式是用容量 \(u_i=\lfloor(q_i-1)/2\rfloor\) 给每个方向分配
两个不同坐标。它与 (H4) 是两个不同的必要条件；二者互不蕴含为 support
条件：

* §4 中整数 strictness support 满足 (PL)（没有低负载
  2-orientation），但存在 \(i(\cdot)\) 使 \(m_i\le c_i^{(4)}\)，故它
  violate 一元定理结论。因此 (PL) 不蕴含一元结论。
* 反过来，取一个 pair 方向 \(T=\{1,2\}\) 在
  \(Q=(3,3)\) 上：一元容量 \(c=(0,0)\)，不存在 assignment 到容量内
  （所以一元结论成立）；但 \(u=(1,1)\)，这个 pair 的 2-orientation 在
  两个坐标各 load 1，有 \(2\ell_i=2<3\)，故 (PL) 的否定成立。因此
  两个 support-level 条件互不蕴含。

在 \(n=13,14\)，已接受的 LP 计算（见 §5，`[numerical]`）给出：允许
低负载 2-orientation 的 support 的总权重上界分别约
\(0.15821258\) 和 \(0.16227747\)，均 \(<1/4\)。因此在这两个维数，
一阶容量 \(>1/4\) 已经自动推出 (PL)，(PL) 不再排除任何 capacity-feasible
support。一元定理 (H4) 则不同，见 §3。

---

## 2. 与已接受见证的一致性检查

脚本 `check_witnesses.py` 直接读取四个已接受 witness 文件，不依赖前一份
报告的数字。对 cap-\(k\) 家庭使用
\[
u_i^{(k)}=\left\lfloor\frac{q_i-1}{k}\right\rfloor,
\]
并检查两个充分条件
\[
|\Delta|>\sum_i u_i^{(k)}
\qquad\text{和}\qquad
\sum_{T\in\Delta} b_T>\sum_i(q_i-1).
\]
第二个条件正是盒子加权定理 (1.3) 的一个简单充分情形：若总盒数大于
\(\sum(q_i-1)\)，任何 assignment 都不可能让所有坐标 load 低于 \(q_i\)。

| witness | \(q\) | cap \(k\) | \(|\Delta|\) | \(\sum_i\lfloor(q_i-1)/k\rfloor\) | 非 singleton 盒数 | \(\sum_i(q_i-1)\) | 两个计数检验 |
|---|---|---:|---:|---:|---:|---:|---|
| \(p=5,r=3,n=8\) | \((2,4,8,10,14,16,20,26)\) | 3 | 247 | 29 | 741 | 92 | \(247>29,\ 741>92\) |
| \(p=7,r=5,n=5\) | \((2,6,8,12,14)\) | 5 | 17 | 6 | 84 | 37 | \(17>6,\ 84>37\) |
| \(p=11,r=7,n=9\) | \((4,6,10,12,16,22,24,30,34)\) | 7 | 340 | 18 | 1848 | 149 | \(340>18,\ 1848>149\) |
| \(p=11,r=8,n=4\) | \((3,5,9,11)\) | 8 | 11 | 2 | 61 | 24 | \(11>2,\ 61>24\) |

全部通过，`ALL WITNESS CONSISTENCY CHECKS PASS`。

几点说明：

* \(p=5,r=3\) 的见证有每方向 3 盒，因此它也是 4-admissible 的；直接套
  cap-4 形式得 \(|\Delta|=247>\sum_i\lfloor(q_i-1)/4\rfloor=19\)，亦通过。
* \(p=7,r=5\) 等见证不是 4-admissible（分别可出现 5、7、8 盒），所以
  cap-4 定理不能直接套用；必须使用 cap-\(k\) 的一般形式。即使误用 cap-4
  计数，也会得到“通过”的计数（如 \(17>7\)），但这不是定理的适用范围，
  不能作为 4-admissible 证据。
* 整盒计数检验的数值全部由文件精确统计（见 `check_witnesses.out`）。
* 小网格 \(q=(3,3,5)\) 的 4-admissible cover（`.work/theory_algebra/`
  scratch 构造）有 \(\Delta=\{12,13,23,123\}\)、每方向 4 盒；此处
  \(\sum_i\lfloor(q_i-1)/4\rfloor=0+0+1=1<4\)，故 Hall 自动过载。
  与定理一致，也说明小网格覆盖可靠地落在定理允许的一侧。

---

## 3. \(n=13,14,20,50\) 的精确整数/连续优化

### 3.1 两个不同的优化问题

令 \(w_T=1/Q_T\)，\(Q_T=\prod_{i\in T}q_i\)。

**(I) 整数容量问题（正确的 negation 优化）.**
\[
\begin{aligned}
W_I(n)=\max\ & \sum_{T\in\Delta}w_T x_T\\
\text{s.t.}\ & x_T\in\{0,1\},\quad
\sum_{i\in T}y_{T,i}=x_T,\quad
\sum_{T\ni i}y_{T,i}\le c_i,\quad y_{T,i}\in\{0,1\}.
\end{aligned}
\tag{I}
\]
这里 \(c_i=\lfloor(q_i-1)/4\rfloor\)。若 \(x_T=1\)，则 \(y_{T,i}\) 选择
一个端点；loads 就是 assignment 下的 \(m_i\)。不允许任何 fractional
使用；每个方向要么用 1 个盒子组的全部 4 盒容量权重，要么不用。
(I) 的可行 support 恰好是下面 transversal matroid 的独立集：

* 地面集为所有方向 \(T\)；
* 坐标 \(i\) 有 \(c_i\) 个槽；
* \(T\) 能与任意 \(i\in T\) 的槽匹配；
* 一个 support 可行 iff 它可以匹配到这些槽中。

因此 \(W_I\) 可用 **matroid greedy** 精确求：按 \(w_T\) 降序扫描方向，用
增广路判断加入后是否仍可匹配；全部权重为正，贪心一直取到 rank
\(C=\sum_i c_i\) 的 basis。交换性质保证所得 basis 是最大权 basis。这就
是 `exact_optima.py` 的做法，**不需要浮点 LP，也不需要 LP dual**；它是
一个精确的组合最优性证书。

**(R) 连续容量松弛（lead 的 \(\sim0.41635\)）.**
\[
\begin{aligned}
W_R(n)=\max\ & \sum_T w_T x_T\\
\text{s.t.}\ & 0\le x_T\le1,\quad
\sum_{i\in T}y_{T,i}=x_T,\quad
4\sum_{T\ni i}y_{T,i}\le q_i,\quad y_{T,i}\ge0.
\end{aligned}
\tag{R}
\]
把 \(x'=4x,\;y'=4y\) 后，(R) 变为一个 max-cost flow：源到 \(T\) 容量 4，
\(T\) 到 \(i\in T\) 容量 4，\(i\) 到汇容量 \(q_i\)，所有容量为整数。整数
容量网络流的最优解在积分点达到。等价地，取每个方向的 4 个副本、
坐标容量 \(q_i\)，做一次 transversal matroid greedy。于是
\[
W_R(n)=\frac14\,(\text{the maximum weight of a basis of the 4-copy matroid}).
\tag{3.1}
\]
这同样是一个精确的整数值计算，不是浮点 LP 的估计。

注意：(R) 把 \(x_T\) 允许为 \(1,1/2,1/4,\dots\)，并把顶点容量当作
\(q_i/4\)，因此它是整数问题 (I) 的松弛，可能有严格间隙。

### 3.2 精确结果

`exact_optima.py` 的输出（分数是精确的；十进制给到 17 位供阅读）：

| \(n\) | \(C=\sum_i c_i\) | \(W_I(n)\) | \(4W_I(n)\) | \(W_R(n)\) | \(4W_R(n)\) | \(W_R-W_I\) |
|---:|---:|---:|---:|---:|---:|---:|
| 13 | 73 | \(232349258055163/585482039517375\) = 0.396851213824925 | 1.587404855299700 | \(975063299389447/2341928158069500\) = 0.416350645099724 | 1.665402580398899 | 0.019499431274799 |
| 14 | 86 | \(2676238856367722/6440302434691125\) = 0.415545524997705 | 1.662182099990820 | \(2804072945080052/6440302434691125\) = 0.435394606622155 | 1.741578426488621 | 0.019849081624450 |
| 20 | 185 | \(14983139762788011751/29174860132864070625\) = 0.513563379380531 | 2.054253517522125 | \(2948524473940232525803/5517290216237183133750\) = 0.534415330421233 | 2.137661321684933 | 0.020851951040701 |
| 50 | 1379 | 0.790501107690416 | 3.162004430761666 | 0.812322484073698 | 3.249289936294795 | 0.021821376383282 |

\(n=50\) 的精确大分数保存在 `exact_optima_n50.json`；\(n=13,14\) 的精确
分数在 `exact_optima.json`，\(n=20\) 在 `exact_optima_n20.json`。所有表格
值与 `greedy.out` 的简单贪心值一致（在 \(n=13,14\) 的 simple greedy 与
matroid greedy 给出同一数值；integer optimum support 与
`strictness_support.json` 也逐项相同）。

**截断证书.** 为避免枚举全部 \(2^n\) 方向，代码只枚举大小 \(\le K\) 的
方向，并检查任何未枚举方向的最大权重
\[
w_{\text{tail}}=\frac1{q_1q_2\cdots q_{K+1}}
\]
严格小于所选 basis 的最小方向权重。各维数的证书：

| \(n\) | \(K\) | 所选 basis 最小权重 | 未枚举方向最大权重 | 证书 |
|---:|---:|---:|---:|---|
| 13 | 3 | \(1/1813\) | \(1/(3\cdot7\cdot9\cdot13)=1/2457\) | \(1/2457<1/1813\) |
| 14 | 3 | \(1/2145\) | \(1/2457\) | \(1/2457<1/2145\) |
| 20 | 4 | \(1/4503\) | \(1/(3\cdot7\cdot9\cdot13\cdot15)=1/36855\) | \(1/36855<1/4503\) |
| 50 | 5 | \(1/41475\) | \(1/700245\) | \(1/700245<1/41475\) |

因此在 \(n=13,14\) 枚举到 triple，\(n=20\) 到 4-set，\(n=50\) 到 5-set
即可；贪心在达到 basis 前不可能遇到未枚举方向的更高权重者。\(n=50\) 的
运行扫描了 2,369,885 个方向（5-set 共 2,118,760 个），耗时约 7 分钟；
结果已保存在文件中。

### 3.3 连续 assignment 为什么不可靠

lead 的 \(\sim0.41635\) 正是 \(W_R(13)\)。这个值作为连续松弛是正确的，
但不能被解释为“存在 assignment 使 \(4m_i<q_i\) 的整数 support 的最大
容量”。正确的整数值是 \(W_I(13)=0.396851213824925...\)。两者都有
\(>1/4\)，所以“不是一阶容量蕴含”这个定性结论不受影响；但若报告整数
strictness，必须用 \(W_I\)。

更强地，即使保留 \(x_T\in\{0,1\}\)，仅把 \(y\) 放松成连续、保留原始
顶点约束 \(4\sum y\le q_i\)，也会出错。取 73 方向整数 basis \(B\)，再加
未选方向 \((1,2,3)\)，得 74 方向 support。它满足
\[
W=\frac{235447046624038}{585482039517375}
=0.402142219115930334\ldots,\qquad 4W=1.60856887646372134\ldots>1.
\]
把流放大 4 倍后，整数最大流为 \(296=4\cdot74\)：源到每个方向容量4，
坐标容量 \(q_i\)，故存在连续的 \(y\) 使每个方向总 load 1 且
\(4\sum_{T\ni i}y_{T,i}\le q_i\)。但整数容量 \(c_i\) 的总和只有 73，
\(|\Delta|=74\)，所以**不存在**整数 assignment 到 \(c_i\)。这正是
`fractional_binary_support.py` 的 `[verified]` 证书。结论：必须用
floor capacities \(c_i\)，或等价地要求 \(y\) 为整数；不能直接用
\(q_i/4\) 的连续顶点 load。

---

## 4. 结构标定：与饱和、all-used、containment、残余松弛、PL 的组合

### 4.1 整数 strictness support \(B\)

`strictness_support.json`（由 `greedy.py` 取得，亦等于 `exact_optima`
的 \(n=13\) 整数最优 support）有：

* \(|\Delta|=73= C\)，大小分布为 66 个 pair、7 个 triple；
* assignment loads 恰为 \(c=(0,1,2,3,3,4,6,6,8,9,9,10,12)\)；
* \(W_I=0.396851213824925043...\)，\(4W_I=1.58740485529970017...>1\)；
* 它不是覆盖（定理本身说明任何覆盖都不能有这样的 low-load
  assignment；也可以直接找到 hole）。

这是**非容量蕴含的整数 strictness example**，不是覆盖；它不满足 all-used 的
度必要条件：在坐标 11,12,13 上，度数分别为 9,10,12，而
\(\lceil q_i/4\rceil\) 分别为 10,11,13。一次 basis exchange（加入
\((11,12,13)\)、删去 \((6,8)\)，`allused_support.json`）已可使所有
\(\lceil q_i/4\rceil\) 满足，且 loads 仍为 \(c\)，\(4W>1\)；但该 support
不是向下封闭的。下一步用 CP-SAT 同时施加向下封闭、all-used 度和
high-arity through 13。

### 4.2 向下封闭的 all-used support \(\Delta^\star\)

`cp_downset_opt.py --maxsize 3 --time 120 --threshold 0.2505` 找到一个
73 方向 support \(\Delta^\star\)（`downset_cpsat_support.json`）：

* 68 个 pair、5 个 triple；每个 used triple 的三个 pair 都 used
  （向下封闭；所有 used 方向都取 4 盒，故是去掉 singleton 方向后的
  singleton-free 压缩饱和形状）；
* assignment loads 恰为 \(c\)；
* 度向量 \(D=(17,17,12,11,10,11,11,9,9,10,10,11,13)\)，逐项满足
  \(D_i\ge\lceil q_i/4\rceil\)；
* 至少一个 high-arity 方向包含坐标 13；
* \(W=231779786402413/585482039517375=0.395878559474640571...\)，
  故 \(4W=1.58351423789856228...>1\)。

CP-SAT 是在约 10^9 缩放的整数目标下求值；我们**不**把其“最优”作为
新定理或严格最优证明，只使用它输出的显式 support，并用
`verify_support.py` 逐项精确验证了上述性质（`[computer-assisted]` 构造，
`[verified]` 精确检查）。该 support 的 Hall assignment 与 loads 都已在
文件中给出。

### 4.3 具体 boxes：all-used 与 containment avoidance

**引理 3（支持层面的 all-used 可实现性）.** 设 support \(\Delta\) 中每个
方向恰有 4 个盒子。则存在这些方向上的盒子族使每个坐标的每个值都被某个
含该坐标的盒子命中，当且仅当
\[
4D_i\ge q_i\quad\forall i,\qquad D_i=\#\{T\in\Delta:i\in T\}.
\]
必要性：含坐标 \(i\) 的盒子至多 \(4D_i\) 个，每个只固定一个 \(i\)-值。
充分性：对每个 \(i\)，从所有 \((T,k)\)（\(T\ni i\)，\(k=1,\dots,4\)）中
选 \(q_i\) 个不同 slots，把 \([q_i]\) 的值一一分配给这些 slots。对每个
\((T,k)\)，在第 \(i\in T\) 个坐标上写入该 slot 被分配的值（未分配则写0），
得到至多4个 patterns。每个 \(i\)-值由对应 slot 的盒子在该坐标上命中。
若不同 slot 产生相同 pattern，可去重并补足到4个不同 patterns（增加盒子
不破坏 all-used）。∎

按上述构造（`build_boxes.py`）可得到 all-used 的 292-box family。然后
`cp_boxes_avoidance.py` 用 CP-SAT 在同一个 support 上寻找同时满足
containment avoidance 的 4-box-per-direction 模式；它返回
`OPTIMAL`（搜索本身 `[computer-assisted]`），得到
`boxes_avoid_allused_n13.json`，292 个盒子（73 方向 × 4），由
`verify_boxes.py` 精确验证：

* 每个 used direction 恰有 4 个不同 patterns；
* 向下封闭；
* all-used：每个坐标的每个值被某盒子命中；
* containment avoidance：任何 used triple 的任一 pattern 投影到其任一
  used pair 子方向时，都不等于该 pair 的四个 patterns 中的任何一个；
  没有盒子包含于另一个盒子；
* 存在 assignment 使 loads \(=c\)，即 (H4) 的 negation；
* \(\sum b_T/Q_T=4W=1.58351423789856228...>1\)；
* high-arity 命中值数 \(L_{13}=4\)，故 \(n=13\) 的残余松弛正下界
  \(L_{13}\ge1\) 也满足；
* **不是覆盖**：显式 hole
  \[
  (x_1,\dots,x_{13})=(2,3,0,0,10,0,4,0,12,7,14,31,20)
  \]
  已用 `verify_boxes.py` 精确验证不在 292 个盒子中任何一个里。

这给出一个非常强的标定：一元 Hall 结论的 negation 可以与
\[
\text{饱和}+\text{all-used}+\text{containment avoidance}
+\text{容量}>1+\text{残余 }L_{13}\ge1+\text{无低负载 2-orientation}
\tag{4.1}
\]
同时成立。因此 (4.1) 中的任何条件或它们的合取（不含覆盖本身、不含 roof
定理的全局覆盖结论）都不能排除一元 Hall-negative 区域。注意这个 family
不是覆盖；它违反的是一元定理的前提，因此不构成反例。它只说明：若要从
这些结构条件推出矛盾，必须再使用**真正的覆盖信息**。

补充：该 family 的 2-orientation 的最大流为 103，小于所需
\(2|\Delta|=146\)（`two_orientation_check.py`），所以它确实满足已接受的
(PL) 条件。整数 strictness basis \(B\) 的最大流为 101，也满足 (PL)。这
直接验证了在 \(n=13\) 上 (PL) 与一元 Hall negation 可以共存；结合 §1.5
的 capacity-implied 数值，可得在 \(n=13,14\)，(PL) 在容量 \(>1/4\) 的
region 内是冗余的，而一元定理不是。

### 4.4 roof 条件：是唯一在标定上失败的局部/全局额外条件

已接受的 roof 定理（`research/p7_recent_structural/REPORT.md`，`[proved]`）
说：若 \(\mathcal F\) 是最小维 \(n\ge13\) 的 singleton-free 4-admissible
覆盖，\(A\) 是不含坐标 \(n\) 的方向的盒子，\(H\) 是 \(A\) 在 \(Q_{n-1}\)
中的 holes，\(G\) 是所有包含 \(n\) 且方向大小至少3的盒子在 \(Q_{n-1}\) 上
的投影，则 \(G\) 是 4-admissible，每个 \(x\in H\) 被至少
\[
d_n=p_n-4n\ge1
\]
个 \(G\) 的成员覆盖，且 \(A\cup G\) 是 \(Q_{n-1}\) 的 8-admissible 覆盖。

在我们的 \(n=13\) 标定 family 上（`roof_check.py`）：

* 坐标 13 对应的 \(A\) 有 240 个盒子；
* \(G\) 有 4 个投影盒子（方向是 pair，4-admissible）；
* \(A\cup G\) 每方向最多8盒，确实是 8-admissible；
* 但 \(A\cup G\) 不覆盖 \(Q_{12}\)：点
  \[
  y=(1,3,2,3,3,1,2,3,2,9,9,5)
  \]
  同时不被 \(A\) 和 \(G\) 覆盖（G 的重数为0）。
  因此 roof 定理的“\(A\cup G\) covers \(Q_{12}\)”结论对这个非覆盖
  family 失败。

这意味着 roof 定理确实加入了我们的标定 family 所没有的全局覆盖信息。
我们**没有**证明 roof 条件与一元 Hall negation 矛盾，也没有构造同时满足
roof 结论和 Hall negation 的非覆盖；因此 roof 仍然是一个可能的额外排除
方向。另一方面，任何不满足 roof 结论的非覆盖（例如本 family）不能反驳
roof 定理，也不构成“roof 无用”的证据。诚实的边界是：在 §4.3 的局部
结构条件集合上再加 roof 后，情况未知。

### 4.5 cap-\(k\) 与加权版本的组合说明

* 在完全压缩/饱和且每个 used 方向有 4 盒的情形（如 §4.3 的
  \(\Delta^\star\)），\(b_T=4\)，盒子加权形式 (1.3) 与 cap-4 形式 (1.1)
  相同（都给 \(4m_i\ge q_i\)）。加权定理的真正额外内容出现在顶层方向
  不足4盒时（例如 p=7,r=5 见证的一个方向只有4盒、其余5盒），此时
  \(\sum b_T\) 比 \(4m_i\) 更紧。
* 对原始 p=5,r=3 见证（每方向3盒），cap-3 形式给出 \(3m_i\ge q_i\)；
  加权形式同 cap-3。对 p=11,r=8 见证（每方向最多8盒，且实际有
  1..8 盒），加权形式比 cap-8 更强。
* 我们检查了所有已接受见证的**必要通量条件**（方向和/或总盒数过载），
  没有发现与加权形式矛盾之处。

---

## 5. 与容量、2-orientation、残余松弛和 all-used 的定量关系

1. **容量.** 一阶容量必要条件为
   \[
   \sum_{T\in\Delta}\frac{b_T}{Q_T}\ge1.
   \]
   对 \(b_T\le4\)，若 \(\sum1/Q_T\le1/4\) 则容量不过。§3 的 \(W_I>1/4\)
   说明：存在 integer support 满足 assignment 容量 \(c\) 且一阶容量
   \(4W_I>1\)。因此容量不足以推出 Hall 过载。事实上随 \(n\) 增长，
   \(W_I(n)\) 快速增大（\(n=13\):0.3969，\(n=50\):0.7905），容量只会
   更加不能排除这一 region。
2. **2-orientation.** 从 `.work/theory_algebra/REPORT.md` 与
   `.work/audit_structure_theorem/REPORT.md` 引入（本轮未重算其 LP）：
   * \(n=13\)：允许低负载 2-orientation 的 support 权重上界
     \[
     0.15672443020471152\ldots+
     \frac{7785342679}{5231554903575}
     =0.15821258101694516\ldots<\frac14,
     \]
     其中第一项是 LP `[numerical]`，第二项是精确 Fraction。
   * \(n=14\)：
     \[
     0.16051048960627046\ldots+
     \frac{124563982480549}{70495202325673125}
     =0.16227747485308328\ldots<\frac14.
     \]
   因此在这两个维数，任何一阶容量 \(>1/4\) 的 support 都自动满足
   (PL)（不存在低负载 2-orientation），所以 (PL) 对
   capacity-feasible support 不增加排除力。但一元定理不同：§4.3 的
   family 同时满足 \(4W>1\)、无低负载 2-orientation，却有 low-load
   一元 assignment。
3. **残余松弛.** 已接受的 all-\(n\) 最小维定理给出
   \[
   L_i\ge(q_i-4(i-1)-\tau_i(n))_+.
   \]
   在 \(n=13\)，只有 \(i=13\) 为正：\(L_{13}\ge1\)。§4.3 的 family 有
   \(L_{13}=4\)，故这个新增下界也不排除 Hall-negative region。对
   \(n\ge14\) 的更强残余下界，我们未构造相应标定；本轮只处理 \(n=13\)
   的组合问题。
4. **all-used / saturation / containment.** §4.3 的 family 同时满足三者，
   并且满足压缩正规形中“所有 used direction 的 proper subset 已饱和”
   的 support 层面条件。它不是 minimum-box cover，因此不声称满足
   irredundancy/private-point 条件；但它足以说明这些结构条件本身不能
   排除 Hall-negative support。
5. **结论.** 我们尝试了 (a) 2-orientation、(b) 残余松弛、(c) 压缩
   饱和/all-used/containment、容量界和 roof 条件。前三类都没有产生
   排除；roof 是唯一在显式标定上失败的额外条件。没有找到新的
   “不靠容量”的覆盖排除必要条件或子类排除，除了已经证明的一元 Hall
   定理本身；也没有证明 roof+Hall 矛盾。主问题状态不变。

---

## 6. 文件与复算

所有路径相对于仓库根目录，脚本在 `.work/theory_univariate_hall/` 内用
相对路径读写。核心依赖：Python 3.15（本机）与 OR-Tools CP-SAT（仅
`cp_*.py` 和 `build_boxes.py`/`verify_boxes.py` 的 hole 搜索）；精确
matroid/整数计算只用标准库 `fractions`、`itertools`、`math`。

**定理与 witness 检查**

* `REPORT.md` — 本报告。
* `common.py` — 共享的精确有理数工具（\(q\) 序列、权重、容量）。
* `check_witnesses.py`, `check_witnesses.out` — 四个已接受 witness 的
  方向/盒子计数与两个过载检验（精确，`[verified]`）。
* `greedy.py`, `greedy.out` — 简单贪心与 matroid greedy 的复算；
  包含 `strictness_support.json` 的生成。
* `exact_optima.py`, `exact_optima.out`, `exact_optima.json` —
  \(n=13,14\) 的精确 \(W_I,W_R\)。
* `exact_optima_n20.py` 无单独脚本；用
  `python3 exact_optima.py --ns 20 --maxK 6 --save exact_optima_n20.json`
  生成 `exact_optima_n20.out/json`。
* `exact_optima.py --ns 50 --maxK 5 --save exact_optima_n50.json` —
  \(n=50\) 精确结果（约 7 分钟，`exact_optima_n50.out/json`）。
* `fractional_binary_support.py`, `.out`, `.json` — §3.3 的 binary
  support 只对 fractional \(q_i/4\) 可行、对 integer \(c_i\) 不可行的
  精确 max-flow 证书。

**结构标定**

* `strictness_support.json` — §4.1 的 73 方向整数 basis。
* `analyze_support.py`, `analyze_support.out` — 对该 basis 的度、
  all-used 失败坐标和 forced pair load 的初始诊断。
* `find_allused_support.py`, `find_allused_support.out`,
  `allused_support.json` — 一次 exchange 后满足 all-used 度的 support。
* `construct_downset_support.py`, `.out`, `downset_support.json` — 一个
  简单向下封闭构造（W<1/4，说明需要搜索；保留作为失败尝试/对照）。
* `cp_downset_opt.py`, `cp_downset_opt_3.out`,
  `downset_cpsat_support.json` — CP-SAT 找到的向下封闭 all-used support
  \(\Delta^\star\)（`[computer-assisted]`）。
* `verify_support.py`, `verify_downset_support.out` — 对
  `downset_cpsat_support.json` 的精确向下封闭、度、assignment、W 检查
  （`[verified]`）。
* `build_boxes.py`, `build_boxes.out`, `allused_boxes_n13.json` — 先构造
  all-used 的 292 boxes（未加 containment），以及一个显式 hole。
* `cp_boxes_avoidance.py` — 在 \(\Delta^\star\) 上搜索同时满足
  all-used 与 containment avoidance 的 4 patterns/direction 盒子族
  （`[computer-assisted]`，约 79 秒）。
* `verify_boxes.py`, `verify_boxes_avoid.out`,
  `boxes_avoid_allused_n13.json` — 对上述盒子族的精确 cap、all-used、
  containment avoidance、capacity 和显式 hole 检查（`[verified]`）。
* `two_orientation_check.py`, `.out` — 对三个 support 的无低负载
  2-orientation 最大流检查。
* `roof_check.py`, `.out` — §4.4 的 roof 结论失败检查。

**复算命令（从 `.work/theory_univariate_hall/` 运行）**

```sh
python3 exact_optima.py --ns 13,14
python3 check_witnesses.py
python3 greedy.py --ns 13,14,20
python3 verify_support.py downset_cpsat_support.json
python3 two_orientation_check.py
python3 roof_check.py
python3 fractional_binary_support.py
python3 verify_boxes.py boxes_avoid_allused_n13.json
# 重新生成 CP-SAT 对象（较慢，可选）：
python3 cp_downset_opt.py --maxsize 3 --time 120 --threshold 0.2505
python3 cp_boxes_avoidance.py
```

OR-Tools 版本会有若干 deprecation warnings（`NewBoolVar`、`Add` 等），
不影响结果。所有 CP-SAT 结果只作为搜索/构造证据；最终数学性质均由
`verify_support.py`、`verify_boxes.py`、精确 Fraction 运算和显式 hole
独立验证。

---

## 7. 证据标签对照

| 断言 | 标签 |
|---|---|
| 引理 1、引理 2、定理 1（含加权版）、Hall 等价 (1.4)–(1.5) | `[proved]` |
| \(n=13,14,20,50\) 的 \(W_I,W_R\) 有理数值与截断证书 | `[proved]`（matroid greedy 交换论证）＋`[verified]`（精确脚本输出） |
| 四个已接受 witness 的两个过载计数检验 | `[verified]` |
| \(n=13\) support \(\Delta^\star\)、292-box containment-avoiding family 的存在性 | `[computer-assisted]`（CP-SAT 搜索） |
| 该 family 的 cap、all-used、containment、assignment、显式 hole、\(L_{13}\) | `[verified]`（精确检查脚本） |
| \(n=13,14\) 的 2-orientation LP 上界 \(0.15821,0.16228\) | `[numerical]`（导入 `theory_algebra` / audit；尾部为精确 Fraction） |
| roof 条件在标定 family 上失败 | `[verified]`（`roof_check.py`） |
| 主问题 \(r_\infty^*(7)\)、\(Q_{13}\) 覆盖存在性、P(12,4) | `[open]` |
| 官方 Erdős–Selfridge / Erdős #7 奇覆盖问题 | 与本 checkpoint 无关，仍开放 |

**最终判断.** 一元投影负载/Hall 定理是一个正确、非平凡、且不被一阶
容量或二元 2-orientation 条件蕴含的新必要条件；其 box-weighted 形式
更强。但是本轮没有把它变成任何新的覆盖排除：在 \(n=13\) 它留下一个
容量 \(>1\)、饱和、all-used、containment-avoiding、满足残余下界和
2-orientation 条件的 Hall-negative support region。要缩小距离，必须
使用真正的全局覆盖信息（例如 roof 的 \(A\cup G\) 覆盖性、SCAL、或
具体覆盖的逐点论证），而不能只用这里检验的局部结构/负载条件。主状态
不变。
