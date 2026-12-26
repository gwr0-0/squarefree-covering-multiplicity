# 平方自由盒覆盖查新报告

2026-12-26。检索范围是平方自由盒覆盖、覆盖系统的模数重数以及相邻的覆盖系统文献。本报告使用仓库证据标签：本次检索本身结论为 `[searched]`，绝对优先权仍为 `[open]`。本报告不改变 `STATUS.md`、`OPEN_PROBLEMS.md` 或任何历史原件，也不把检索到的未评审材料升格为证明。

## 摘要

- **在本次可查的公开来源中，没有找到与仓库下列核心主张完全相同或直接推出它们的先例：** \(r^*_\infty(5)=3\) 及 765 盒显式 3-覆盖；\(r_7^*(n)=5\)（\(5\le n\le12\)）与 \(4\le r^*_\infty(7)\le5\)；\(r^*_\infty(11)\in[5,7]\)、\(n=4\) 的 8-覆盖、\(n=9\) 的 7-覆盖及 \(n\le34\) 的 6 阶下界；以及 \(p\ge167\) 时 \(r^*_\infty(p)\ge46\) 的证书阶梯。优先权仍需在订阅数据库和全文层面复核。
- **最接近的先行工作是 Harrington–Sun–Wong（2022，以下简称 HSW）的 Question 1.5。** 该文允许**单个**素模数 \(p\) 重复，其他模数互异、奇数、平方自由，定义并研究 \(\tau_p\)；证明 \(\tau_7\le6\)、\(\tau_p\le p-1\)（\(p\ge7\)）。它不是本仓库“每个方向或模数统一至多出现 \(r\) 次”的 \(r^*_\infty(p)\) 问题，也没有给出我们这些精确值或区间。
- **Bispels 等（2026）**把 HSW 的“一个重复模数”推广到一个任意奇整数 \(k\)（不要求平方自由），研究 \(t_k\)。它仍然不是统一重数上限模型。
- **Stroud（2026，GitHub 草稿，未评审、计算机辅助）**声称 \(\tau_7=6\)。这里的 \(\tau_7\) 是 HSW 的单素数重复参数，**不是** \(r^*_\infty(7)\)，不能与本仓库的 \(4\le r^*_\infty(7)\le5\) 混同，也不能据其判定 \(r^*_\infty(7)\)。
- **重数方向的最近邻**是 Klein–Koukoulopoulos–Lemieux（2024，Theorem 3，下文 KKL）：它确实使用了与这里相同的“模数重数” \(m(\mathcal A)=\max_d\#\{j:d_j=d\}\)，并给出重数为 \(s\) 的覆盖系统的最小模数界，但允许任意模数、任意重叠，不限制素因子，也不固定 \(s\) 去判定覆盖是否存在。Balister–Walker Mackay（2026）研究的是相反量词：每个模数至多出现 \(s\) 次时最多能覆盖每个整数多少次（\(M_\mathbb Z(s)\) 的渐近），不是“给定 \(r\) 是否存在覆盖”。
- **SCAL 的归属明确。** 仓库所有以 SCAL 为条件的全维下界依赖 Dai–Li–Li–Yi（2026，arXiv:2611.15110）的扭曲测度加联合凸比较；该文处理的是**互异模数**覆盖系统，本身不证明本仓库的重复模数盒覆盖结论。引用本仓库全维结果时必须继续写明这一外部输入。
- **本仓库的局部研究稿**（尚未并入核心 `STATUS.md`）给出 \(\tau_5=R(7)=r^*_\infty(7)\) 的归约；若该归约经审稿接受，则本仓库区间直接给出 HSW Question 1.5 在 \(p=5\) 的 \(\tau_5\in\{4,5\}\)。本次公开检索没有找到别人已给出这一 \(\tau_5\) 区间。该归约目前只能按研究稿引用。
- **大量 2026 年新文献**集中在**互异模数**覆盖系统（minimum modulus、reciprocal sum、odd covering 等），以及精确/不交覆盖系统中的重复模数。它们改变背景和术语，但不自动推出任意重叠、统一重数上限的平方自由盒覆盖结果。不要把“互异”“不交/精确”或“最大 \(M\)-覆盖”的结果误引为 \(r^*_\infty\)。

## 1. 本仓库对象与相邻模型的区别

本仓库的核心对象是

\[
B_n(p)=\prod_{i=1}^n\mathbf Z/p_i\mathbf Z,\qquad p_1=p<p_2<\cdots<p_n,
\]

盒固定若干坐标；方向的盒数即对应模数的使用次数。等价地，令所有模数平方自由、素因子取自某个从 \(p\) 起的有限素数集合，且**每个模数最多使用 \(r\) 次**，问能否覆盖所有整数。\(r^*_\infty(p)\) 是使这种统一重数上限覆盖存在的最小 \(r\)。这一等价见 [STATUS.md](../../STATUS.md#L20-L31) 与 [theorem_d 修订稿说明](../theorem_d_revision1/rough_coverings.tex)。

查新时必须区分以下对象：

| 模型 | 模数是否互异 | 哪个模数可重复 | 覆盖是否要求不交/精确 | 最近代表 |
|---|---|---|---|---|
| 本仓库盒覆盖 \(r_p^*(n)\) / \(r^*_\infty(p)\) | 否，统一每模数至多 \(r\) 次 | 所有模数都可重复 | 否，任意重叠 | 本仓库；KKL Theorem 3 的重数框架相邻 |
| HSW 的 \(\tau_p\)（Question 1.5） | 除 \(p\) 外互异 | 仅素数模数 \(p\) | 否 | Harrington–Sun–Wong 2022 |
| Bispels 等的 \(t_k\) | 除一个奇数 \(k\) 外互异 | 仅一个奇数 \(k\)，可不平方自由 | 否 | Bispels 等 2026 |
| 互异模数覆盖 | 是 | 无 | 否 | Hough；Balister 等；Dai 等；KKL 的 Theorem 1/2 |
| 精确/不交覆盖的重复模数 | 通常除一个外互异 | 一个或有限类 | 是，整除/恰好覆盖 | Burshtein–Schönheim；Porubský；Zeleke–Simpson 等 |
| \(M\)-覆盖 \(M_\mathbb Z(s)\) | 每个模数至多 \(s\) 次 | 所有模数都可重复 | 否，但要求每点至少 \(M\) 次 | Balister–Walker Mackay 2026 |

## 2. 检索方法与规模

检索于 2026-12-26 执行，API 时间戳在 `QUERIES.tsv` 的原始日志中（UTC）。主要来源和规模：

| 来源 | 查询组数 | 返回记录/结果 | 去重后 | 说明 |
|---|---:|---:|---:|---|
| arXiv API（`export.arxiv.org/api/query`） | 79 | 696 条 | 337 个不同 arXiv 基号 | `search_query` 组合；`sortBy=submittedDate`；每组最多 100 条；3 秒限速 |
| Crossref API | 40 | 800 条 | 492 个 DOI、450 个不同题名 | `works?query=`；字段含标题、作者、年份、期刊、摘要 |
| zbMATH Open API | 22 | 254 条 | 164 个不同 Zbl 号 | 标题/关键词/评论检索；部分评论因许可不可读 |
| OpenAlex API | 3 | 101 条 | — | 仅有限探测；匿名共享额度，不作全量统计 |
| GitHub API | 5 组仓库检索 | 25 个仓库条目（含重复） | — | 只查仓库元数据，不查代码；发现 Stroud 仓库及若干 2026 Lean/计算项目 |
| `web_search` 网络检索 | 62 组 | 返回来源摘要（非数据库计数） | — | 用于发现预印本、GitHub、Zenodo、AIRR 等灰色材料及确认题名 |
| 直接抓取/核对 | — | HSW、Bispels、Dai、KKL 等全文；关键候选摘要 | — | 用于核对定理编号、模型和结论边界 |

合计 **211 组查询式**。逐条查询、状态、返回数和 URL 在 [QUERIES.tsv](QUERIES.tsv)。经过人工去重并筛掉与覆盖系统无关的噪声（工程中的 “covering system”、其他学科的同名词等）后，关键外部来源和关系列在 [SOURCES.tsv](SOURCES.tsv)。

**检索边界。** arXiv 和 Crossref 的检索主要命中标题/摘要/元数据，不等于全库全文检索；zbMATH 有评论许可限制；MathSciNet、Scopus、Google Scholar 等需要订阅的数据库未在本次自动化中查询；OpenAlex 匿名额度有限；Zenodo API 的宽泛检索噪声很大且有一次超时。因此本报告只能标记为 `[searched]`，不能断言某条结果在世界上第一次出现。要改变 `[open]` 的优先权标签，还需要人工全文核查、订阅数据库检索和引用追踪。

## 3. 最近邻文献逐项核对

### 3.1 HSW：单素数重复的平方自由奇数覆盖

Harrington–Sun–Wong, *Covering systems with odd moduli*, Discrete Mathematics 345 (2022) 112936, arXiv:2104.00602（S04）。该文：

- 在第 1–2 页定义 Question 1.4 的非平方自由参数 \(t_p\)、Question 1.5 的平方自由参数 \(\tau_p\)：允许 \(p\) 作为模数出现 \(\tau_p\) 次，其余模数互异、奇数、平方自由且大于 1；
- Theorem 3.2 说明若某个奇素数满足 \(\tau_p\le2\)，则存在奇数覆盖系统；
- Theorem 3.4 给出 \(\tau_7\le6\)；
- Corollary 5.2 给出对所有素数 \(p\ge7\)，\(\tau_p\le p-1\)；
- 第 4 节还给出非平方自由的 \(t_7\le4\)、\(t_{11}\le7\)、\(p\ge23\) 时 \(t_p\le p-5\)。

**与本仓库的关系。** HSW 只让一个素模数重复，且其余模数互异；本仓库允许**每个模数**统一至多 \(r\) 次。因此 \(\tau_p\) 和 \(r^*_\infty(p)\) 不是同一列数。本次检索没有找到 HSW 或后续文献给出 \(r^*_\infty(5)=3\)、\(r^*_\infty(7)\) 的当前区间、\(r^*_\infty(11)\) 的区间或本仓库的证书阶梯。

**一个局部连接。** [horizon 研究稿](../horizon/review/REPORT.md) Proposition 1 声称 \(\tau_5\le4\iff R(7)\le4\)，并进一步得到 \(\tau_5=R(7)\)，其中 \(R(7)\) 是该稿中与 \(r^*_\infty(7)\) 对应的平方自由统一重数参数。该稿是研究笔记，尚未进入核心 `STATUS.md` 的 S1–S10；如果该归约经独立审稿接受，则本仓库已证明的 \(4\le r^*_\infty(7)\le5\) 就直接给出 HSW Question 1.5 在 \(p=5\) 的 \(\tau_5\in\{4,5\}\)。检索中未发现公开文献已给出这个 \(\tau_5\) 区间。

### 3.2 Bispels 等：一个任意奇整数的重复

Bispels–Cohen–Harrington–Lowrance–Pontes–Schaumann–Wong, *A further investigation on covering systems with odd moduli*, Discrete Mathematics 349 (2026) 115013, arXiv:2507.16135（S05）。它把“一个保留模数可重复”从素素数推广到任意奇整数 \(k\)，定义 \(t_k\)，给出 \(t_k\le\cdots\) 的表格式上界（如 \(t_9\le3,t_{15}\le4,t_{49}\le22\)，以及素数 \(p\ge17\) 时 \(t_p\le p-5\) 等），并把这些覆盖用于若干整数子集。

**关系。** 该文不要求所有保留模数统一重数上限，也不处理平方自由模数的 \(r^*_\infty(p)\)。它的 \(t_k\) 不是本仓库的 \(r^*_\infty(p)\)；其 2026 年发表只说明 HSW 方向仍在活跃，不构成对本仓库结果的覆盖。

### 3.3 Stroud：\(\tau_7=6\) 的未评审计算稿

Stroud, *Lower bounds for exceptional prime multiplicity in squarefree odd coverings*（GitHub 草稿 v1，2026-12-13，S06）。仓库说明声称给出 \(\tau_7\ge6\) 的计算机辅助论证，结合 HSW 的 \(\tau_7\le6\) 得 \(\tau_7=6\)；还声称对所有奇素数 \(p\) 有 \(\tau_p\ge p-4\)，并给出 \(\tau_5\ge4\)、\(\tau_{11}\ge9\) 及 \(13\le p\le23\) 时 \(\tau_p\ge p-3\) 等精化下界。该仓库不是同行评审期刊，也没有 arXiv 论文；本仓库的 [Stroud 审计](../stroud_audit/STROUD_AUDIT_REPORT.md)、[复算说明](../stroud_implications/FINDINGS.md) 只对其文件摘要和列出的有限计算做过核查，整体仍应标为 `[computer-assisted]` 或更弱的未评审材料。

**关系与误引风险。** Stroud 的 \(\tau_7\) 是“只有模数 7 可以重复，其余模数互异、奇数、平方自由”的参数，**不是**本仓库的 \(r^*_\infty(7)\)。本仓库的 \(4\le r^*_\infty(7)\le5\) 与 Stroud 的 \(\tau_7=6\) 并行不矛盾；检索中没有发现有人把两者混同，但摘要撰写时必须区分。

### 3.4 Dai–Li–Li–Yi：SCAL 的来源，但对象是互异模数

Dai–Li–Li–Yi, *On the moduli of distinct covering systems*, arXiv:2611.15110（2026-11-11，S08）。该文：

- 证明奇互异覆盖的最小公倍数条件加强为 \(45\mid Q\)，最小模数上界改进到 9；
- 一般互异覆盖的最小模数上界从 \(616000\) 降到 \(14000\)（Remark 1.4 还给出计算机辅助的 \(13278\)）；
- 对互异平方自由模数，把最小模数上界从 Cummings–Filaseta–Trifonov 的 118 降到 7；
- 方法是扭曲测度加基于方向凸性的联合比较。

**关系。** 本仓库 `STATUS.md` 的 standing external input 明确把该文的独立指数比较定理作为 SCAL 外部输入。本仓库的全维下界（如 S1、S4、S7、S8）因此是**条件于 SCAL** 的；S2、S5 的显式覆盖、S6a–S6d 的有限障碍、S7 的 \(p=11\) 显式 \(r=8,n=4\) 与 \(r=7,n=9\) 覆盖以及 \(n\le34\) 的无 5-覆盖证书则是独立的 `[verified]` 或基于有限比较的 `[proved]`。Dai 等的互异模数结论不能替代重复重数盒覆盖的有限证书，也不包含 \(r^*_\infty(p)\) 的数值。

### 3.5 KKL：同一重数定义，但更大的模型

Klein–Koukoulopoulos–Lemieux, *On the j-th smallest modulus of a covering system with distinct moduli*, International Journal of Number Theory (2024), arXiv:2212.01299（S09）。其 Definition 2.2 定义覆盖系统 \(\mathcal A\) 的重数

\[
m(\mathcal A)=\max_d\#\{j:d_j=d\},
\]

并在 §3 的标题明确写 “Covering systems of bounded multiplicity”。Theorem 3：若覆盖系统的重数为 \(s\)，则存在绝对常数 \(c>0\) 使其最小模数至多

\[
\exp\!\left(c\frac{\log^2(s+1)}{\log\log(s+2)}\right).
\]

这是与我们的统一重数上限最接近的外部定理之一。区别是：KKL 允许任意模数、只给最小模数的存在性上界，不要求模数平方自由、素因子落在从 \(p\) 起的集合，也不问给定小 \(s\) 时最小覆盖系统的精确结构。我们的 \(r^*_\infty(p)\) 问题固定 \(s=r\)，并允许所有模数在固定素数前缀内；两者不能互相推出。不过，引用本仓库的“统一重数”概念时，应当引用 KKL Definition 2.2 / Theorem 3，而不能把“bounded multiplicity covering system”说成我们首创的术语。

### 3.6 其他模数重数/平方自由近邻

- **Balister–Walker Mackay**, *Multiple coverings of the integers by arithmetic progressions*, arXiv:2611.36338（2026-11-26，S07）：定义 \(M_\mathbb Z(s)\) 为每个模数至多出现 \(s\) 次时最大的 \(M\)，使每个整数至少被 \(M\) 个等差数列覆盖；证明
  \[
  M_\mathbb Z(s)=e^\gamma s\bigl(\log s+(2\log2+o(1))\log\log s\bigr).
  \]
  这是最大值 \(M\) 关于 \(s\) 的渐近，不是本仓库对固定 \(r\) 的“是否存在覆盖”的阈值；它的模数也不限制素因子。局部 `theorem_d` 研究稿在同一定义语言下讨论大素因子限制的 \(R_{\rm sf}(p)\)，应视为相关研究稿，而非已并入 S1–S10 的权威结论。
- **Cummings–Filaseta–Trifonov**（Acta Math. Hungar. 2025，arXiv:2211.08548，S10）：互异平方自由模数的最小模数至多 118，已被 Dai 等的 7 改进；它不涉及重复模数。
- **Balister–Bollobás–Morris–Sahasrabudhe–Tiba**（Algebra Number Theory 2021，S03）及 **Guo–Sun**（2005，S15）、**Simpson–Zeilberger**（1991，S16）：互异平方自由/奇数覆盖的必要条件（如无奇数平方自由互异覆盖；最小公倍数至少若干素因子）；只给背景。
- **Filaseta–Ford–Konyagin–Pomerance–Yu**（J. Amer. Math. Soc. 2007，arXiv:math/0507374，S14）：构造模数大于 \(N\)、重数不超过 \(\exp(\sqrt{\log N\log\log N})\) 的平方自由精确覆盖。它说明大模数精确覆盖需要非平凡的重数增长，但不是任意重叠的固定 \(r\) 盒覆盖，也不给出 \(r^*_\infty(p)\)。
- **Balister 2024 综述**（S17）覆盖互异最小模数、奇数覆盖和 Schinzel 猜想的历史与当时进展，是背景入口；没有给出本仓库的重复重数盒覆盖数值。
- **旧精确/不交覆盖重数文献**：Burshtein–Schönheim 1974（S19）、Porubský 1976（S20）、Berger–Felzenbaum–Fraenkel 1988（S21）、Zeleke–Simpson 1999（S22）、Ekhad–Fraenkel–Zeilberger 2015（S23）、Hashimoto 2026（S24）。它们研究的“每个模数出现至多两次”“m 次覆盖（每点恰覆盖 m 次）”“只有一个重复模数的不交覆盖”与本仓库的**任意重叠**盒覆盖不同；只能作为“模数出现次数受限”这一想法的历史来源，不能当作 \(r^*_\infty(p)\) 的上下界。
- **灰色材料**：本次检索看到若干 2026 年 AIRR、Zenodo、Palomar/Hexagon 等来源的覆盖系统工作（例如 S27、S28 的互异/分离平方自由覆盖结构结果），以及若干 Lean 形式化仓库。它们多数处理互异模数、奇数覆盖或特定子类，且未经同行评审；本次只做筛选，不把它们作为本仓库主张的新颖性证据，也不据其宣称覆盖本仓库结论。

## 4. 按仓库主要主张逐项核对

下表把 [STATUS.md](../../STATUS.md) 的已接受主张与本次检索结果对照。检索结论只表示“在本次范围内未发现先例”，不是不存在证明。

| 仓库主张（证据标签） | 本次检索到的最近邻 | 查新判断 |
|---|---|---|
| \(r^*_\infty(5)=3\)；\(n=8\) 的 765 盒 3-覆盖，全部 \(1{,}078{,}282{,}205\) 点精确枚举（S2 `[verified]`；S3 `[proved]` 于 SCAL + S2） | HSW 的 \(\tau_p\) 允许单个素数重复；KKL 的 bounded multiplicity 是通用渐近上界；未发现统一重数 \(r=3\) 的 \(p=5\) 精确值或该显式见证 | 未发现先例；显式覆盖与精确枚举可独立核验；全维等式依赖 SCAL |
| \(4\le r^*_\infty(7)\le5\)；\(r_7^*(n)=5\)（\(5\le n\le12\)）；\(n=13\) 是 4-覆盖第一个未定维数（S4 `[proved]` 于 SCAL；S5 `[verified]`；S6a–S6d `[proved]`） | HSW 的 \(\tau_7\le6\) 是单素数参数；Stroud 的 \(\tau_7=6\) 也不是统一重数；旧精确覆盖重数文献是不交模型；未发现 \(n=12\) 的一般重叠覆盖排除或该区间 | 未发现先例；须始终区分 \(r^*_\infty(7)\) 与 \(\tau_7\)；局部 \(\tau_5=R(7)\) 归约尚待审 |
| \(r^*_\infty(11)\in[5,7]\)；\(n=4\) 显式 8-覆盖；\(n=9\) 显式 7-覆盖；\(n\le34\) 无 5-覆盖从而 \(r_{11}^*(n)\ge6\)；\(r_{11}^*(5)\in\{7,8\}\)（S7；显式见证 `[verified]`；有限结论 `[proved]`） | HSW 的 \(\tau_p\le p-1\) 和 Bispels 的 \(t_k\) 都是单模数重复；Dai 等的 7 是互异平方自由最小模数上界；未发现这些 \(p=11\) 数值或证书 | 未发现先例；有限核验和修正后的六元/certificate 论证须按 S7 原文引用 |
| \(p\ge167\) 时 \(r^*_\infty(p)\ge46\) 的 35 行证书阶梯（S8，条件于 SCAL） | Balister–Walker Mackay 给 \(M_\mathbb Z(s)\) 的渐近但无素因子限制；局部 `theorem_d` 的大素因子渐近为相关但不同目标；未发现相同阶梯 | 未发现先例；明确条件于 Dai–Li–Li–Yi 比较定理 |
| 加权前缀、联合前缀、切片证明与 S6c/S6e 的极限定理（S6a–S6e） | 一般扭曲测度/联合凸比较来自 Balister 等、KKL、Dai 等；未发现对本仓库具体前缀、整数表和“固定三坐标/仅切片计数”局限的相同陈述 | 方法背景有先例，具体证书和新否定性结论未发现先例 |
| forgoing-tree MILP 排除（S9，`[computer-assisted]`） | 未发现同一树的同类排除；其他 2026 Lean/计算项目大多处理互异/奇数覆盖 | 即使有先例也必须保留 `[computer-assisted]` 和“只覆盖 forgoing 子类”的限制；本次未发现直接替代 |
| 局部研究稿：\(\tau_5=R(7)\)、大素因子 \(R(p)\) 渐近（非核心 STATUS 条目） | HSW 只给出 \(\tau_p\) 的有限上界；未发现 \(\tau_5=R(7)\) 或 \(R_{\rm sf}(p)\) 的公开先例 | 只能按研究稿标签引用，须先独立审稿；不要混入 S1–S10 的已接受结论 |

## 5. 可安全使用的表述

建议在论文、报告或 README 的文献综述中使用类似措辞：

> 截至 2026-12-26，据对 arXiv、Crossref、zbMATH Open、OpenAlex、GitHub 及公开网页的检索（见 `QUERIES.tsv`），我们未发现已有文献给出本仓库的 \(r^*_\infty(5)=3\)、\(5\le n\le12\) 的 \(r_7^*(n)=5\)、\(4\le r^*_\infty(7)\le5\)、\(5\le r^*_\infty(11)\le7\) 或 \(p\ge167\) 的 46 阶下界阶梯。最接近的是 Harrington–Sun–Wong 的单素数重复平方自由模型 \(\tau_p\)，以及 Klein–Koukoulopoulos–Lemieux 的一般有界重数框架。绝对优先权仍为 [open]。

同时必须写明：

- 所有全维下界是在 SCAL（Dai–Li–Li–Yi 2026 的比较定理）外部输入下证明的；
- 显式覆盖和有限核验是无条件 `[verified]`，但不能替代全维证明；
- 本仓库研究与官方 Erdős–Selfridge / Erdős #7 问题不同，未解决该问题；
- Stroud 的 \(\tau_7=6\) 是单素数重复参数，不是 \(r^*_\infty(7)\)；
- 不要使用“首次提出有界重数覆盖系统”之类措辞：模数出现次数受限的精确覆盖研究至少可追溯到 1974–1976 年，KKL 已明确使用 bounded multiplicity；
- 不要把本节检索结果表述为“证明不存在先例”；应保留 `[searched]` 和 `[open]`。

## 6. 局限与下一步查新

1. **全文与引用追踪。** 本次以 API 元数据和摘要为主；应根据 SOURCES.tsv 的 S04、S05、S07、S08、S09 做前向引文追踪，尤其核查 HSW Question 1.5 的 \(\tau_5\) 是否已有他人计算，以及 2026 年新预印本是否引用或改进了这些结果。
2. **订阅数据库。** MathSciNet、zbMATH 完整评论、Scopus/Web of Science 全文检索未全部覆盖；需要时由有权限的账户补查。
3. **灰色材料跟踪。** AIRR/Zenodo/Palomar/Hexagon/GitHub 上 2026 年出现大量覆盖系统预印本和 Lean 仓库；它们大多未评审、对象不同（互异、奇数、精确覆盖）。应继续跟踪但不要计入已建立证据；对 Stroud 草稿和局部 horizon 稿应安排独立人工审稿/复算。
4. **更新维护。** 下次检索时可新增 arXiv 日期过滤 `submittedDate:[202612260000 TO ...]`，复用 [QUERIES.tsv](QUERIES.tsv) 的查询式并只记录新增和变化；新的外部结论应写入 `STATUS.md`，被否定的推测写入 `RETRACTIONS.md`，不修改本报告所引的历史原件。
