# 公开文献核查与发表成熟度评估

检索只使用公开作者名、公开文献编号和通用关键词（如 “independent transversals”, “density Turán”, “critical edge density”, “count independent transversals”），没有把未发表稿、代码或内部文本发送到任何服务。下面把已核对的原文命题与“仅检索到摘要/题名”的内容分开。

## 1. Nagy 2011：完全图 \(K_r\) 的密度 Turán

文献：Zoltán Lóránt Nagy, *A Multipartite Version of the Turán Problem – Density Conditions and Eigenvalues*, Electronic Journal of Combinatorics 18(1) (2011), #P46, DOI [10.37236/533](https://doi.org/10.37236/533). 公开原文页：[EJC article](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v18i1p46).

已核对的结构：

- **Construction 5.1** 给出 \(K_r^*\) 的递归无 \(K_r\)-transversal 构造；
- **Conjecture 5.2** 猜测其临界密度由
  \[
  d_r^2(1-d_{r-1})+d_r-1=0,\qquad d_2=0
  \]
  决定；
- **Theorem 3.9** 对树 \(T\) 给出 \(d_{\rm crit}(T)=1-1/\lambda_{\max}(T)^2\)，其中 \(d_{\rm crit}\) 是**允许边密度**的门槛。

**参数翻译。** 设允许边密度为 \(1-r_{ij}\)，禁配质量为 \(r_{ij}\)。本稿假设 \(r_{ij}\le c/n\)，即允许密度至少 \(1-c/n\)，因此直接对应 Nagy 的“允许边密度”语言；本文定理 1 给出
\[
d_{\rm crit}(K_n)\le1-\frac{.2815}{n}.
\]
Nagy Construction 5.1 给出相反方向的下界：存在无横截集、各允许密度为 \(d_r\) 的构造，所以 \(d_{\rm crit}\ge d_r\)。把递归式作小量展开，\(\varepsilon_r=1-d_r\) 满足
\[
\varepsilon_r=(1-\varepsilon_r)^2\varepsilon_{r-1},
\]
从而 \(\varepsilon_r\approx1/(2r)\)。因此在渐近层面 Nagy 构造只给
\[
d_{\rm crit}(K_n)\gtrsim1-\frac1{2n},
\]
与本文上界 \(1-.2815/n\) 一致；两者把临界允许密度夹在 \(1-.5/n\) 与 \(1-.2815/n\) 之间。Conjecture 5.2 若成立会给出更精确的 \(d_{\rm crit}(K_n)\)，本文**没有**证明该猜想，也没有证明 \(.2815\) 最优。

## 2. Csikvári–Nagy 2012：局部引理与一般图界

文献：Péter Csikvári, Zoltán Lóránt Nagy, *The density Turán problem*, Combinatorics, Probability and Computing 21 (2012), 531–553；公开版 arXiv:1407.7873，[ar5iv 全文](https://ar5iv.labs.arxiv.org/html/1407.7873).

已核对：

- **Theorem 4.2**（对称局部引理）：
  \[
  d_{\rm crit}(H)\le1-\frac1{e(2\Delta(H)-1)}.
  \]
- **Corollary 4.5**：若 \(t(H)\) 是匹配多项式最大根，则
  \[
  d_{\rm crit}(H)\le1-\frac1{t(H)^2};
  \]
  特别地
  \[
  d_{\rm crit}(H)<1-\frac1{4(\Delta(H)-1)}.
  \]

**对 \(K_n\) 的翻译。** \(\Delta(K_n)=n-1\)，因此
\[
d_{\rm crit}(K_n)<1-\frac1{4(n-2)},
\]
即其允许密度门槛离 1 的距离约为 \(1/[4(n-2)]\)。换到禁配质量，存在横截集的保证阈值约为
\[
r<\frac1{4(n-2)}\approx\frac{.25}{n}.
\]
本文在该基准上把常数从 \(.25\) 提高到 \(.2815\)（从 \(n\ge18\) 起严格优于上式的 \(n-2\) 版本）。这是本文与 Csikvári–Nagy 的定量改进点，而不是推翻其命题。

**重叠修正的关系。** Csikvári–Nagy 使用 Lovász 局部引理/Scott–Sokal 型匹配多项式界；本文式 (2) 不对每个禁配事件直接取局部引理常数，而是把“参与阻挡”和“唯一阻挡”拆开，并在同一旧赋值分布上保留交概率 \(\rho\)。因此本文的改进是概率重叠的二阶修正，属于对局部引理第一矩常数的细化。公开检索没有找到已发表的相同 \(\rho\)-交项公式或 \(.2815\) 常数；但检索并不穷尽，不能作绝对优先权声明。

## 3. Wanless–Wood 2022：平均块度数与独立横截集计数

文献：Ian M. Wanless, David R. Wood, *A general framework for hypergraph colouring*, SIAM J. Discrete Math. 36(3) (2022), 1663–1677, DOI [10.1137/21M1421015](https://doi.org/10.1137/21M1421015)；公开版 arXiv:2008.00775，[ar5iv 全文](https://ar5iv.labs.arxiv.org/html/2008.00775).

已核对：

- **Theorem 9** 是 \(r\)-一致超图的 stretched-edge 版本；
- **Corollary 10**（图）：若 \(n\) 部 \(V_i\) 满足 \(|V_i|\ge t\)，且对每个 \(i\) 恰有一个端点落在 \(V_i\) 的禁边总数至多 \((t/4)|V_i|\)，则至少有
  \[
  \left(\frac t2\right)^n
  \]
  个独立横截集；
- **Corollary 11** 把其转化为最大度 \(\Delta\) 版本（\(|V_i|\ge4\Delta\)）。

**与本稿的差别。** 本文控制的是每一对的概率质量 \(\pi_{ij}(E_{ij})\le c/n\)，不是总度／块平均度。即使所有部都有等大 \(q=t\)，由 \(c/n\) 预算推出的每部总平均度约为 \(cq\)，不是 \(t/4\)。当 \(c>.25\) 时 Wanless–Wood 的 Corollary 10 不适用；这正是本稿把常数越过 \(1/4\) 的意义。另一方面，WW 的计数结论是在适用的度数范围内给出 \((t/2)^n\)；本文定理 2 给出的是不同假设下的 \((bq)^n\)，三行 \(b=.827,.818,.816\) 不能直接与 \(.5\) 比大小而不说明假设差异。

## 4. Ruotolo–Wang–Wei 2024：给定边密度时最大独立横截集数的上界

文献：Jake Ruotolo, Kevin Wang, Fan Wei, *An Asymptotically Sharp Bound on the Maximum Number of Independent Transversals*, Electronic J. Combinatorics 31(1) (2024), #P1.68, DOI [10.37236/11670](https://doi.org/10.37236/11670)；公开版 arXiv:2211.06722，[ar5iv 全文](https://ar5iv.labs.arxiv.org/html/2211.06722).

**Theorem 1.2** 给出：在给定每对禁边密度 \(d_{ij}\) 下，独立横截集数目至多为
\[
\min_{H\in\mathcal H}\left\{\prod_{F\in H}\prod_{ij\in E(F)}
\sqrt{1-d_{ij}}\right\}\prod_{i=1}^k n_i,
\]
其中 \(\mathcal H\) 是所有 odd-cycle decomposition（允许双边、奇圈、孤立点）。该上界渐近尖锐。

**均匀参数翻译。** 取 \(d_{ij}=c/n\)，用完全匹配的双边分解可得上界
\[
\frac{\#\text{IT}}{\prod |V_i|}
\le\left(1-\frac cn\right)^{n/2}
\longrightarrow e^{-c/2}.
\]
对 \(c=.272\) 得 \(e^{-.136}\approx.873\)，对 \(c=.2815\) 得 \(e^{-.14075}\approx.869\)。本稿定理 2 给出的是相反方向的**对所有系统的下界**（均匀等部时底数分别为 \(.827,.818,.816\)）。所以目前统一底数被夹在约 \(.816\)（保证下界）与 \(e^{-c/2}\approx.87\)（渐近最大上界）之间；本稿没有给出最优底数。注意两者的对象相同（完全图 \(K_n\) 上的逐对密度），但方向分别是“最大值上界”和“每个系统的下界”。

## 5. Wang 2026：完全二部图是不同对象

文献：Yufeng Wang, *The density Turán problem for complete bipartite graphs and a counterexample to uniform star decomposition*, arXiv:2612.23464v1 (14 Dec 2026), [公开页面](https://arxiv.org/html/2612.23464).

已核对：

- **Theorem 1**：对 \(K_{m,n}\)，
  \[
  d_{\rm crit}(K_{m,n})=1-\frac1{m+n-1}
  \]
  （允许密度语言）；若所有密度达到阈值而仍无横截集，则每个密度都等于阈值。
- **Theorem 2** 及文内结论给出 uniform star decomposition 的反例和双边长圈反例。

**不能直接套到本稿。** 本稿的底图是完全图 \(K_n\)，不是完全二部图 \(K_{m,n}\)。若形式代入 \(K_{n,n}\)，Wang 的禁配阈值为 \(1/(2n-1)\approx.5/n\)，对象有两部各 \(n\)、共 \(2n\) 个类；它与单部数 \(n\) 的 \(K_n\) 阈值 \(.2815/n\) 不是同一问题，也没有矛盾。Wang 的定理是精确临界值但针对另一底图；其 Theorem 2 是结构反例，不是横截集计数下界。

## 6. 其他公开邻近工作（检索级）

- Carla Groenland, Tomáš Kaiser, Oscar Treffers, Matthew Wales, *Graphs of low average degree without independent transversals*, 公开版 arXiv:2106.15175；其摘要指出 Wanless–Wood 的 \(t/4\) 平均块度界是紧的。它给出的是无横截集的反例，不是逐对概率密度；不能直接反驳或推出本稿 \(.2815/n\)。
- Stefan Glock, Benny Sudakov, *An average degree condition for independent transversals*, arXiv:2003.01683，**Theorem 1.2** 是局部度与块平均度的存在性定理，**Theorem 1.5** 解决 Erdős–Gyárfás–Łuczak 的 \(f(k)=(1+o(1))k^2\)。条件仍然是平均度/局部度，不是每对的加权概率质量，也没有给出本稿的指数计数底数。
- 检索到 Tang–Zhao 等关于最大度阈值附近独立横截集数目的工作；本报告只使用其题名/摘要作背景，未把它当作本稿定理的证明或精确比较对象。

## 7. 已知性与原创性判断

1. **基本整数恒等式不新。** \(\mathbf1_{N>0}\le(N+\mathbf1_{N=1})/2\) 是显然的逐点不等式；不能把它本身说成原创贡献。
2. **可能的贡献是组合使用方式。** 在 \(P_{S-i-j}\) 的同一份乘积旧分布上，把“参与”与“唯一阻挡”分别对应到 \(v,u\) 和同一个交事件 \(\rho\)，再与加权和结合。该组合使式 (2) 出现 \(\rho\) 而非 \(uv\)，并在 (5) 中体现为 \(3/k\) 的二阶项。
3. **最终常数 \(.2815\) 的优先权未核实。** 公开检索没有发现相同的 \(563/2000\) 或同式，但这不能证明首次；只能写 `[searched]` + “在本次检索范围内未找到先例/未核实”。同理，计数底数 \(.827/.818/.816\) 的优先权未核实。
4. **强度对照。** 相对 Csikvári–Nagy 的渐近 \(.25/n\)，\(.2815/n\) 是定量改进；相对 Nagy 构造的下界 \(.5/n\) 仍有明显差距；相对 Ruotolo–Wang–Wei 的渐近最大计数上界，定理 2 的下界仍留有约 \(.04\)–\(.05\) 的底数间隙。故这是有意义但非精确最优的结果。
5. **对象边界。** 本文没有、也不能推出固定素数 7 的平方自由覆盖或 Erdős–Selfridge 官方问题的任何新结论；研究对象仅是有限独立概率空间的逐对禁配与完全图密度 Turán。

## 8. 发表成熟度

**数学正确性：** 主定理 1 的骨架在修正 §3 的凸性措辞后成立；定理 2 的连续归约成立，有限 4096 段由独立 Fraction 证书复核。没有发现主定理反例。可标为定理 1 `[proved]`，定理 2 连续部分 `[proved]`、有限求和与独立证书 `[verified]`；浮点只用于 `[computer-assisted]` 候选生成。

**发表成熟度：** 当前稿**不宜原样投稿**，需要至少以下非致命修改：

1. 修正 §3 关于 \(h\) 全段凸性的错误句子，并把矩形截断正式写入 (5) 的证明。
2. 在 `OLD_LIMIT.md` §3 明确写出“把 \(t=Bc\) 的区间 \([.275,1]\) 分段”。原 725 段区间公式和 `old_limit.py` 实际有效，不应再保留“区间错误”的说法；二维盒仅是冗余复核。
3. 增加公开文献定位：至少说明 Nagy 2011、Csikvári–Nagy 2012、Wanless–Wood 2022、Ruotolo–Wang–Wei 2024，并明确 \(K_n\) 与 \(K_{n,n}\)、逐对概率质量与最大度、最大值上界与最小值保证的差别。
4. 把计数代码的证据范围说清楚：当前 `counting.py` 与 `crosscheck.py` 共用候选生成函数，且变异测试显示若干“放松模型”的改动会存活；应把独立证书（本审查目录中的 `independent_certificate.json` + `independent_counting.py --verify`）作为可移交的精确证书，或至少公开所有候选记录与校验代码。
5. 若目标期刊要求可形式化证明，当前仍是 `[computer-assisted]` 的有限求和和 `[proved]` 的解析部分的组合；有限计数不是不可替代（可用更高精度/更少段优化），但应在稿件中明确证据等级。

**总体判断：** 数学上主证明成立且有实质增量；发表上属于“需小修”的稿件，不是致命性否定，也不是无须修改即可接收的成熟度。`OLD_LIMIT` 的 725 段证明本身有效，只需补明分段变量是 \(t=Bc\)；主证明中 \(h\) 的凸性措辞是唯一必须纠正的数学文字。此前审稿初轮对 `OLD_LIMIT` 的“区间错误”指控已经撤回。
