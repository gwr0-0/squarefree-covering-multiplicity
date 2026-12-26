# 逐命题数学证明审计（固定第三稿）

**范围与记号。** 固定版本 `d1f7b07f90f513255df9ceabbd6a877dff6077e9bfa0700fbc8b8c96a4938fde` 的 `research/strong_blockers_revision3/transversals.tex`（1,214 行）和 17 页 PDF。除非另写，\(0<c<1/2\)，\(h=(1+\sqrt{1-2c})/2\)，\(s=\sqrt{1-2c}=2h-1\)，\(b=h(1-h)=c/2\)；\(h_n=h(c(1-1/n))\)，\(b_n=h_n(1-h_n)\)。\(Z(S)\) 是子集 \(S\) 内避让的概率，\(Z=Z([n])\)，\(z=n^{-1}\log Z\)。以下 `[proved]` 指本文对固定稿的逐步解析证明（不是形式化证明）；`[verified]` 只指有限精确检查；`[open]` 只指正文明确未决的推广。

## 0. 全局量词核对

1. 对所有有限 \((V_i,\mu_i)\)、所有 \(|V_i|<\infty\)、所有可测/任意禁配关系 \(E_{ij}\subseteq V_i\times V_j\)，只要 \(\pi_{ij}(E_{ij})\le c/n\)，就获结论。部分大小没有等长/等权/整数原子数限制；零质量原子已删。
2. \(F_n(c)=\inf Z^{1/n}\)：先对**同一 \(n\)** 的全体系统取下确界，再令 \(n\to\infty\)；不是先固定一串系统再取极限，也不假设下确界达到。\(h(c)\) 是 \(n\)-无关常数。
3. \(d_n(E)\) 先允许对每部做任意有限原子分裂（同值副本仍带原质量分配），再用**原**乘积测度计对称差；\(d_n=\inf\) 到所有平衡矩阵（\(w_{ij}+w_{ji}=c/n\)，行列和 \(b_n\)，非负、对角零）。不求达到。
4. \(\mathcal R(c)\) 量化的是 \(n\) 足够大以后**每个**预算内系统、**每个**非空 \(S\)、**每个** \(i\in S\)：存在同一个 \(\alpha>0\)，\(Z(S)\ge\alpha Z(S-i)\)。删边得到的系统也要满足预算，故同一假设适用于这些系统。
5. 正文自足 Theorem 1–3 仅用 \(c\le1/4\)（部分定理到 \(c\le1/2\)）；§8 的 \(c>1/4\) 明确另加 \(\mathcal R(c)\)。\(c_*\) 的相变只是**平衡矩阵族**的率；不能当成所有系统的无条件率。
6. \(\mathrm{proof}\) 不使用作者有限程序。Appendix A 的 Scott–Sokal/Csikvári–Nagy 正性判据是外部已发表输入；Appendix B 的 .2815/.2835 笔记不进入主证明。三次幂最优性、\(r_n\) 的有效速度、\(c>1/4\) 的 \(\mathcal R(c)\)、\(c=1/2\) 的完整横截集存在性均为 `[open]`。

## 1. 逐命题表

| 陈述 | 位置（TeX / PDF） | 必要前提 | 证明结论与关键核对 | 审计状态 |
|---|---|---|---|---:|
| Theorem 1 | 78--86 / 1、9 | \(0<c\le1/4\) | Thm3 + Lem9 给 \(F_n\ge h(1-o(1))\)；平衡 \(w_{ij}=c/(2n)\) + Prop4 给 \(F_n\le h+o(1)\)。上下界方向一致。 | `[proved]` |
| Theorem 2 | 115--123 / 2、15 | \(0<c\le1/4\) | \(k_cd_n^3-r_n\le z-\log h\le4d_n+r_n\)。下界来自 Prop11（\(\alpha=1/2\)）；上界来自 Lem10 + Prop4 的有限 \(Z_w\le(n+1)h_n^n\)，再对平衡下确界。小 \(n\) 用 Lem9 的 \(Z\ge2^{-n}\)。 | `[proved]` |
| Theorem 3 | 127--136 / 2、8--9 | \(0<c\le1/2\)，任意 \(\varepsilon>0\) | \(c<1/2\) 的 (5.3) + Jensen/参数选择；\(c=1/2\) 先留 \(m=\lfloor(1-\varepsilon/4)n\rfloor\) 部并重标 \(c'=(1-\varepsilon/4)/2<1/2\)。只删整部，不保证全填。 | `[proved]` |
| Proposition 4 | 232--293 / 3--4 | \(0<c<1/2\)，任意平衡 \(w\) | 集合 \(A\) 公式 (2.1)，\(F(i)\) 随机函数器；AM-GM 上界和辅助 Bernoulli 集下界夹出 \(h e^{f_t}\)；临界 \(c_*\)。有限界只在 \(c\le c_*\)。 | `[proved]` |
| Lemma 5 | 336--370 / 5 | 固定 \(K,M,\tau\) 及 (3.1)；固定长度 \(a\) | 强箭头→候选表 \(KM/\eta\)；路径条件概率 \(K\sum f\le K^2M\)，短圈期望 \(o(n)\)；两路径并的树对可达数二阶矩。二环/根重抽/叶积分均属有限类型，常数均匀。 | `[proved]` |
| Lemma 6 | 372--396 / 5--6 | \(0<c<1/2\)，\(p_{ij}\le c/n\) 且 \(\sum p\le c\) | 固定点 \(g_i=1-\sum pp_{ji}/g_j\)，\(g_i\ge s\)；倒数的二次不等式 \(A'-1\le uc(A')^2/2\) 取连续小根 \(1/h(uc)\)；几何平均≥调和平均给 \(\prod g_i\ge h^n\)。 | `[proved]` |
| Lemma 7 | 412--483 / 6--7 | 固定 \(M,K,T\)，\(K\ge2\)，\(T\ge1\)；从属 \(g_i\) | Efron–Stein 重抽得 (4.1)；事件 \(N_j^t\ge k\) 不读 \(X_{j,k}\)，得 (4.3)→(4.2)；删栈后前缀不增，例外由 \(\le t+1\) 简单圈控制，\(P_i\) 先行付费再使用独立性。 | `[proved]`（含可补的短环说明） |
| Lemma 8 | 491--531 / 7--8 | 任意箭头、固定 \(\kappa_i\le K\)、正值终值、阈值 \(0\le u_i\le1\) | 固定扫描、首次成功时抽新值、独立 \(U\in(0,1)\) 的阈值转换；完成时每条非终端 \(U\le u_i\)，故在固定终值条件下两条件同时成立的概率≤\(\prod u_i^{\kappa_i-1}\)。含 \(\kappa=1,u=0,1\)。 | `[proved]` |
| Lemma 9 | 643--658 / 9 | \(0<c\le1/4\)，所有子集 | 归纳 \(|S|\)，失败只并合到移除 \(i,j\) 后的外部避开事件；\(Z(S-i-j)\le2Z(S-i)\)，\(|S-i|\le n-1\)；\(1-2c\ge1/2\)。 | `[proved]` |
| Lemma 10 | 684--700 / 10 | \(\mathcal R(c)\)，同空间两系统均预算 | 一次删原子对 \(p\) 使 \(Z\) 增≤\(p\alpha^{-2}Z\)；\(\log(1+x)\le x\)；各删到交集 \(E\cap E'\)，两侧质量和为 \(n d(E,E')\)。 | `[proved]` |
| Proposition 11 | 704--1021 / 10--14 | \(0<c<1/2\) 且 \(\mathcal R(c)\) | 七步：统一参数/\(\Delta,\ R\)；\((g_i),\lambda\) 的 (7.2)；\(J,I,q\) 与 (7.3)；单源/阈值删边得 (7.4)；普通/空位换测度与 KL/Taylor 得 (7.5)；\(m_i\) 与矩形差；Lemma12 调行和类别搬运得 \(d_n\le CR\)；取 \(k=\min\{c^{-3},C^{-3}\}\) 覆盖 \(\Delta>1\)。 | `[proved]`（conditional） |
| Lemma 12 | 974--996 / 14 | 非负、零对角、\(w_{ij}+w_{ji}=c/n\) | 直接/二步路径总容量 \(\ge D_i-D_j+w_{ji}\)；同高点到低点转 \(x\) 保持中间行，至少端点平衡，不重复平衡点；总流量为初始 \(\frac12\|D-b_n\|_1\)，每单位 L1 代价≤4，故 \(\ell_1(w'-w)\le2\sum|D_i-b_n|\)；两边和强制列和。 | `[proved]` |
| §8 Remark | 1039--1058 / 15 | \(1/4<c<1/2\) 且额外 \(\mathcal R(c)\)；端点只读条件 | \(c\le c_*\)：恢复+Prop4 给精确极限，稳定性同 Thm2；\(c_*<c<1/2\)：只给 \(\liminf F_n>h\)，用反证 \(z\to\log h\to d\to0\to\) 与平衡率矛盾。 | `[proved]`（conditional） |
| Appendix A | 1067--1102 / 15--16 | Scott–Sokal/Csikvári–Nagy 正性判据 | 匹配递推 \(M_j=M_{j-1}-(j-1)pM_{j-2}\)；\(R_j\ge r((j-1)/n)\ge1/2\)；独立随机币放大到等质量 \(p\)，依赖图 \(L(K_n)\)；\(B(c)\) 积分与 \(B<h\)。 | `[proved]`（引用外部判据） |
| Appendix B | 1104--1141 / 16 | 外部笔记只作定位；有限检查 | 主证明不用外部恢复；有限检查的数字与作者程序一致；不能把外部笔记并入本稿自足结果。 | `[searched]`/`[verified]` 边界 |

## 2. 关键推导的独立复核摘要

### Proposition 4：平衡族

\[
Z_w/h_n^n=\sum_{A\subseteq[n]}\prod_{i\in A}S_i(A)/h_n^2,
\qquad S_i(A)=\sum_{j\in A}w_{ji}.
\]
若 \(F(i)\) 以 \(w_{ji}/b_n\) 选目标，则右边为
\(\mathbb E\sum_{A:F(A)\subseteq A}t_n^{|A|}\)，\(t_n=b_n/h_n^2\)。对
\(k=|A|\)，\(\sum_{i\in A}S_i(A)=ck(k-1)/(2n)\)。AM-GM 得
\(\prod_iS_i(A)/h_n^2\le[t_n(k-1)/(n-1)]^k\le(t_nk/n)^k\)。下界独立
Bernoulli(\(x\)) 集合加 Hoeffding，不要求 \(S_i(A)\) 相互独立。临界式
\(f_t(x)=-(1-x)\log(1-x)+x\log t\)，\(f_t'(x)=1+\log(t(1-x))\)；
\(et>1\) 时 \(x_*=1-1/(et)\)，最大值 \(\log t+1/(et)\)；否则为 0 于
\(x=0\)。这两个分支给出 \(h\) 与 \((1-h)e^{h/(e(1-h))}\)。在
\(c\le c_*\) 且 \(et\le1\) 时，因 \(et_n<1\) 还有 \(h_n^n\le Z_w\le(n+1)h_n^n\)。

### Lemma 6 的小根

令 \(u\) 把 \(p_{ij}\) 缩小，前一迭代的 \(A=\frac1n\sum1/g_j\le1/h(uc)\)。新迭代
\(g_i^{\rm new}=1-u\sum_jp_{ji}/g_j^{\rm old}\)。由于
\(p_{ji}\le c/n\)，新坐标至少 \(1-uc/h(uc)=\sqrt{1-2uc}\)。若 \(v_i=1/g_i^{\rm new}\)、\(A'=\frac1n\sum v_i\)，则
\[
A'-1\le\frac{u}{n}\sum_{i<j}(p_{ij}+p_{ji})v_iv_j
\le\frac{uc}{2}(A')^2.
\]
\(A'=2\) 不在可行区间（\(uc<1\)），\(u=0\) 时 \(A'=1\)，连续性选较小根
\(A'\le1/h(uc)\)。\(u=1\) 时取极限；单调迭代从 1 递减并保持在
\(\ge s\)。于是 \(A\le1/h\)，\(\prod g_i\ge\) 调和平均\(\ge h^n\)。

### Lemma 7 的 (4.2) 归纳

重抽根 \(a\) 后，受影响的部形成从 \(a\) 出发、在两套候选图中长度≤t 的可达集
\(R\)。对 \(Q=D,Y\)，\(|Q_i-\tilde Q_i|\le2K\tau R\) 且
\(\sum_i|Q_i-\tilde Q_i|\le2KMR\)，所以
\(\sum_i(Q_i-\tilde Q_i)^2\le4K^2M\tau R^2\)，二阶矩由 Lem5 有界，Efron–Stein
给 (4.1)。又 \(N_j^t\ge k\) 不读候选 \(k\)：
\[
\mathbb E D_i^t=\sum_jp_{ji}\sum_{k=1}^K\Prob(N_j^t\ge k)
\le\sum_jp_{ji}/g_j+o(1)=b_i+o(1).
\]
均值单侧上界加中心化绝对值（只正部）给
\(\sum_i\mathbb E(D_i^t-b_i)_+\le\sqrt{n\sum_i\Var D_i^t}+o(n)=o(n)\)。
删栈后前缀单调不长，且无短圈时 \(B_i^{t,-i}\) 与 \(B_i^t\) 在 \(i\) 的 \(K\) 个候选上一致；坏事件由简单圈控制，\(\sum_iP_i=o(n)\)。故
\[
\Prob(N_i^{t+1}\ge k)\le P_i+b_i^{k-1}+(k-1)\mathbb E(D_i^t-b_i)_+,
\]
\(t=0\) 开始时 \(N_i^0=1\)，(4.2) 完成。

### Lemma 8 的阈值转换

在固定终值、固定扫描顺序下，对一个尚未揭示位置，最近拒绝的禁集质量 \(a\)、当前禁集质量 \(b'\ge a\) 时，给该位置独立 \(U\sim\mathrm{Unif}(0,1)\)。已知 \(U>a\) 时，
\(\Pr(U\le b'\mid U>a)=(b'-a)/(1-a)\)。正值在 \(b'\setminus a\) 上按
\(\mu_i\) 条件抽值，复原了原分布及后续禁集；负值只把法则限制到之前拒绝集之外。
完成时每个非终端的初始 \(U\le u_i\)，故
\(\Pr(\text{两条件}\mid y)\le\prod_i u_i^{\kappa_i-1}\)。扫描失败而
存在合法序的反证：合法序首个未暴露者必有已暴露见证，矛盾。

### Proposition 11 的核心不等式

取 \(\omega=n^{-1/3}\), \(\epsilon_n=e_n+\omega\), \(\Delta=z-\log h+\epsilon_n\), \(R=\Delta^{1/3}\)。
由 Lemma6/6.1，\(\Delta\ge\omega\)。\(\Delta>1\) 使用
\(d_n\le c\)；以下 \(\Delta\le1\)，\(R\ge n^{-1/9}\)，故所有固定参数下的
\(o(1)\) 可用 \(O(R)\) 吸收。

在 \(u=1/g\in[1,1/s]\) 上 \(-\log u\) 的二阶导≥\(s^2\)，得
\[
\frac1n\sum_i\log g_i\ge-\log A+\frac{s^2}{2n}\sum_i(g_i^{-1}-A)^2,\quad
0\le-\log A-\log h\le\Delta.
\]
所以 \(A=1/h+O(\Delta)\)、\(\frac1n\sum\lambda_i=O(\Delta)\) 且
\(\frac1n\sum(|g_i-h|+|g_i^{-1}-1/h|)=O(\sqrt\Delta)\)。由
\(1-g_i=h^{-1}\sum_jp_{ji}+O(\sqrt\Delta)\) 得所有保留/丢弃质量的
总亏空 \(O(n\sqrt\Delta)=O(nR)\)。

令 \(q_{ji}(x)=\mu_j\{y:y\to x\}\), \(I_i(x)=\sum_jq_{ji}(x)\),
\(J_i(x)=I_i(x)-\max_jq_{ji}(x)\)。对固定 \(x\)：

- 若 \(I\le2\)，将独立 Bernoulli 参数分成和≥\(J/2\) 的两组，双命中概率≥
  \((1-e^{-J/2})^2\ge J^2/16\)；否则 \((N-1)_+\) 期望≥\(I-1\ge I/2\)。
- 同一部的两个候选先后命中 \(x\) 的概率为
  \(q_{ji}(x)\int_{y:y\to x}(1-\prod_{a\ne j}(1-q_{aj}(y)))\,d\mu_j(y)\)；
  至少 \(m\) 个部各命中两次时 \((N-1)_+\ge2m-1\ge m\)。

即
\[
\mathcal A\!\left[\frac{J^2}{16}1_{I\le2}+\frac I2 1_{I>2}\right]=O(\Delta),\quad
\mathcal A[J]=O(\sqrt\Delta),
\]
以及 (7.3) 的积分≤\(\mathcal A L^1=O(\Delta)\)。先保留最大源（费用
\(\mathcal A J\)），再删保留源 \(q<R\) 的箭头（费用≤\(R\)）；
剩余箭头原 \(q\ge R\)，删原 \(I_j(y)\ge R\) 的源箭头时被积函数≥
\(R(1-e^{-R})\)，费用 \(O(\Delta)/(R(1-e^{-R}))=O(R)\)。得到
\(E^*\) 的 \(z^*\le z+O(R)\le\log h+O(R)\)（因 \(\Delta\le1\) 时
\(z-\log h\le R^3\le R\)）。

在普通值/空位换测度中，令 \(t_i=(g_i-a_i)_+\), \(\delta=b/2\),
\(v_i=1-\delta t_i\), \(G_i=\max\{a_i,g_i+\delta\sum_jt_jP_{ji}/g_j\}\)。
\(g_i\le G_i\le1\)，\(t_i>0\Rightarrow G_i>a_i\)；若 \(t_i=0\) 则 \(v_i=1\)。
由独立选择，
\[
\mathbb E T_i=1-a_i-\sum_j\frac{v_jP_{ji}}{G_j}
\ge g_i-a_i+\delta\sum_j\frac{t_jP_{ji}}{g_j},
\quad
\Var T_i\le\frac{c}{ns}.
\]
\(Z_\omega^*=\sum_S\omega^{|S|}Z^*([n]\setminus S)\) 给上下
\(Z^*(1+\omega/\alpha)^n\) 与 \(Z^*(1+O(\omega))\)。对数一阶 Taylor
在 \(X=T_i+\omega\ge\omega\) 的凸下界给
\(\mathbb E\log(T_i+\omega)\ge\log(G_i-a_i)-\Var T_i/(2\omega^2)\)。
平均误差≤\(c/(2ns\omega^2)=O(\omega)\)。令 \(Q=a/G\), \(vQ=1-\zeta\)；Jensen
主项减 Taylor 项为 \(\log G-D_{\rm KL}(\Ber(vQ)\|\Ber(Q))\)，而
\(1-Q\ge t_i\) 与
\(D_{\rm KL}\le\delta^2t_i^2Q/(1-Q)\le\delta^2t_i\)。两项合并给
\[
\sum_i(\log G_i-\log g_i)
\ge\delta b\sum_i t_i-O(nR),\qquad
\sum_i(\log G_i-\log g_i)
\le\delta^2\sum_i t_i+O(nR).
\]
因 \(\delta b-\delta^2=b^2/4>0\)，得 \(\sum t_i=O(nR)\)；
用 \(G_i\ge\max\{a_i,g_i\}\)、\(\log(G_i/g_i)\ge G_i-g_i\) 得反向正部
\(\sum(a_i-g_i)_+=O(nR)\)，故 (7.5)。

再令 \(m_i=\sum_j\ell_{ji}\)。由
\(D_i^*\le a_im_i\) 及 \(D_i^*\) 在 \(h m_i\) 的插值，分
\(m_i<1-h\) 与 \(m_i\ge1-h\) 得
\[
h(1-h-m_i)_+\le|b-D_i^*|+(1-h)|a_i-h|.
\]
结合 \(\sum m_i=\sum(1-a_i)\) 得
\(\sum|m_i-(1-h)|=O(nR)\)。因 \(|a_i-h_n|\le1\)，
\[
\sum m_i|a_i-h_n|\le(1-h)\sum|a_i-h_n|+\sum|m_i-(1-h)|=O(nR),
\]
并用 \(P\) 恰好补齐矩形得
\(\sum_{i\ne j}|h_n\ell_{ji}-P_{ij}|=O(nR)\)。

从 \(P\) 的未用预算均分得 \(D_i'=D_i^*+r_i\)，\(r_i\ge0\),
\(\sum r_i=b(n-1)-\sum D_i^*=O(nR)\)；Lem12 调行给平衡 \(w\)，且
\(\sum_{i\ne j}|P_{ij}-w_{ij}|=O(nR)\)。标签类别质量差和普通质量差均
\(O(nR)\)；标签集比较的矩形差≤标签类别总对称差，更新普通集每单位
成本≤新入标签质量 \(b_n/h_n=1-h_n\)。故 \(d_n\le CR\)，得
\(k d_n^3\le z-\log h+\epsilon_n\)，\(k=\min\{c^{-3},C^{-3}\}\)。

### Lemma 12

对高行 \(i\)、低行 \(j\)，直接路容量 \(w_{ij}\)，经 \(k\ne i,j\) 的二步
容量 \(\min(w_{ik},w_{kj})\)；利用 \(w_{kj}=c/n-w_{jk}\) 和
\(w_{ik}\le c/n\)，有
\(\min(w_{ik},w_{kj})\ge w_{ik}-w_{jk}\)。总容量
\(\ge D_i-D_j+w_{ji}\ge D_i-D_j\)，足以传
\(x=\min(D_i-b_n,b_n-D_j)\)。直连改两格、二步改四格，总流量为初始
\(\frac12\sum|D_i-b_n|\)，故 L1 改变≤
\(2\sum|D_i-b_n|\)；传递后至少端点平衡且不用已平衡行作端点；行和全为
\(b_n\) 后由逐对和 \(w_{ij}+w_{ji}=c/n\) 自动得列和 \(b_n\)。

## 3. 最薄弱步骤与审计结论

1. **Prop 11 §7.2--7.3**：删除/换测度/恢复普通质量是最长且最依赖符号顺序的链。第三稿补出了正确的
   “先留最大源且清 \(q<R\)，再删高 \(I\) 源”次序；按上式逐步重推可以闭合。
2. **Lemma 7**：短环异常与删栈包含关系写得最紧。补写“删栈后 \(B^{t,-i}\subseteq B^t\)，无短圈时在候选上相等”后闭合。
3. **Lemma 8**：固定扫描阈值化要对每个动过的位置使用一次独立 \(U\)；Lemma 的证明有该工作，但建议把“只条件于固定终值，不条件于顺序”再单独写出。

**没有**发现满足题设而推翻 Theorem 1–3、Prop4、Lem5–10、Prop11（在其明示条件下）或 Lem12 的反例；没有证明未闭合或隐藏假设的实质缺口。唯一确认的文字错误是 §7.3 第 929 行把 Lemma6/(3.2) 的 \(\sum\log g_i\ge n\log h\) 误引为 (7.4)。这是局部引用修正，不影响定理。对研究价值的讨论及查新另见 `REFEREE_REPORT.md` 和 `PUBLIC_LITERATURE_REVIEW.md`。
