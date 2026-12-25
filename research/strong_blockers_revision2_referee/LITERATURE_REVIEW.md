# 独立查新与优先权比较

查阅日期：2026-12-26（Asia/Shanghai）。使用公共名称、题名和通用数学词，没有上传未公开稿件或审稿记录。所有“未找到”均只记 `[searched]`，绝对优先权仍为 `[open]`。

## 1. 实际检索范围

### 1.1 预印本

- arXiv API 九组查询文件（返回 XML 保存在本目录 `arxiv_query_*.xml`；按主题合并为六类；其中若干只用于排除、可能零命中），按提交日期倒序，查询包括：
  `all:"independent transversals"` 与 count/counting/probability；density；forbidden；number of independent transversals；load；stability；matching polynomial。
  去重后逐一读题名，2026-12 的最新相关命中主要在下方。
- arXiv id 列表元数据（`arxiv_ids_relevant.xml`）核对了 2305.10595、2211.06722、2504.03950、2506.09515、2611.21966、1407.7873、2608.27145、1507.02674、0903.0544、2008.00775、1504.06238、2611.20504 等。
- arXiv 2612.23464（Wang）和 2612.38920 的摘要/全文定位，分别属于存在性密度阈值和“two-relation”不等式，不是本文的计数模型。

### 1.2 Hexagon、最新 AI 辅助稿与版本

下载并抽取了 Hexagon 当前 PDF，文件保存在 `external_sources/`：

- Sinity, *Avoiding conflicts up to load one half*, `https://hexagonmath.org/2612.06371v4`，页面标 Version 4 / 2026-12-23，历史表称 current 2026-12-25、正文 Version 7、19 页。读取当前 v4 PDF。
- Sinity, *Independent transversals with soft conflicts: the ring bound for weak conflicts*, `https://hexagonmath.org/2612.06847v2`，current 2026-12-24/25，11 页，读取 v2 PDF。
- Sinity, *Two inequalities for counting independent transversals*, `https://hexagonmath.org/2612.07419v1`，正文 Version 2 / 2026-12-24，17 页。
- Sinity, *Counting independent transversals at twice the maximum degree*, `https://hexagonmath.org/2612.05701v8`，current 2026-12-24，正文 Version 13，63 页。
- Sinity, *Clear rows: a counting conjecture for independent transversals*, `https://hexagonmath.org/2612.06839v2`，current 2026-12-24，正文 Version 6，50 页。
- 页面均标明 primarily AI-generated、未有人类理解/审稿；这不影响预印本优先时间，但只能按预印本证据级别引用，不能写成已同行评议结论。个别页显示的标题版本号与历史 current 表更新日不一致，记录时以“URL vN + 页面标题的正文版本/日期”分开。

### 1.3 已发表期刊论文

OpenAlex 查询记录在 `openalex_literature.json`。核对到：

- P. Csikvári, Z. L. Nagy, *The density Turán problem*, Combin. Probab. Comput. 21 (2012), 531–553, DOI `10.1017/S0963548312000016` / arXiv:1407.7873。
- Z. L. Nagy, *A multipartite version of the Turán problem — density conditions and eigenvalues*, Electron. J. Combin. 18 (2011), P46, DOI `10.37236/533`。
- J. Ruotolo, K. Wang, F. Wei, *An asymptotically sharp bound on the maximum number of independent transversals*, Electron. J. Combin. 31 (2024), P1.68, DOI `10.37236/11670` / arXiv:2211.06722。
- Y. Tang, Y. Zhao, *Number of independent transversals in multipartite graphs*, Forum Math. Sigma 14 (2026), e157, DOI `10.1017/fms.2026.10314` / arXiv:2504.03950。
- P. Haxell, R. Wdowinski, *Degree criteria and stability for independent transversals*, J. Graph Theory (2024), DOI `10.1002/jgt.23085` / arXiv:2305.10595。
- P. Csikvári 的相关 density Turán 已发表版本和 Nagy 主结果作为引用链回溯；Haxell–Mittal–Zhao 2506.09515、Cames van Batenburg etc. 2611.21966 是无 DOI 的近期预印本。

### 1.4 GitHub、Lean、引用链

- 用 `site:github.com`、题名和通用词检索，核对 Sinity 公共仓库 `https://github.com/Sinity/independent-transversals`（README/最近 push；页内指出 Lean 4 目录和文件）。未找到本稿 Theorem 1–3 或 Proposition 11 的 Lean 版本。
- GitHub 公共搜索结果中，`cslib-community/cslib-frontier` PR 13125 只形式化跨部度总和的存在性独立横截集；Google DeepMind formal-papers、Omega/trureturing 的 Haxell 形式化也仅是存在性/局部度判据，不是本稿概率计数。
- 当前稿的固定 SHA（`e6d992...`）不是仓库 HEAD 的 tracked 文件。`git grep` 当前全题名无命中；`git ls-files` 只看到作者较早的 `research/transversal_revision1/`（其结论是另一条恢复比 \(c=0.2718445\ldots\) 的路径）和若干重叠研究笔记，不含这 16 页英文稿。未发现该唯一版本的公开副本；这不能证明不存在别的公开副本。
- 没有运行或重新编译 Sinity 的 Lean；只核对其 README 声称和文件路径。Sinity 论文的定理有些只有 written proof，Lean 标记不统一，本报告不把“在 Lean 中”扩大为所有定理均已外部独立形式化核验。

## 2. 最接近的先例及逐条“能否推出”

### 2.1 Sinity, *Avoiding conflicts up to load one half*, 2612.06371v4

**Theorem 1（当前 v4）：** 如果对每个 \(i\)，几乎每个值 \(x\) 的 load
\(\ell_i(x)=\sum_{j\ne i}\Pr(x\text{ conflicts with }X_j)\) 都至多 \(1/2\)，则 \(P(\text{no conflict})\ge18^{-n}\)。

- 它不推出本稿 Theorem 1：本稿只控制每对质量 \(c/n\)，所以 \(\mathbf E\ell_i(X_i)\le c\)，不控制**每个** \(x\) 的 load。反例化地，在一个部中取质量 \(\varepsilon\le c/n\) 的值 \(x\)，令它和 n−1 个部所有值冲突，则每对质量 \(\le c/n\)，但 \(\ell_i(x)\approx1>1/2\)。
- 即使在 c≤1/4 且满足逐值 load，该定理只给常数底 \(1/18\)，远弱于 \(h(1/4)=0.8535\ldots\)。
- **Proposition 2′（current v4）** 只假设 \(\mathbf E\ell_i(X_i)\le c\)，给 \(P\ge B(c)^n\)，其中
  \[
  B(c)=r\exp((1/r-1)/2),\quad r=(1+\sqrt{1-4c})/2.
  \]
  这个假设可被本稿的每对预算蕴含，但本稿 Appendix A 证 \(B(c)<h(c)\) 对所有 \(0<c\le1/4\)，故它只是较弱基线，不推出 Theorem 1 的精确率或 Theorem 2 的等号刻画。
- `[average]` 的 Theorem 7.2 处理**等行长的无权图**；它还要求每行平均度≤d，且每个 label 进入任一其他行的邻居数≤δd，其中 δ>0 依赖该定理的 c>1 与 ε，但与 n,r,d 无关。本稿允许任意实数权重和不同原子数，不能直接作为该无权定理的输入。即使把平衡构造拆成等原子，标签与目标部全部普通原子相邻，局部门数约为 \(h_nq\)，而平均度约为 \(cq\)，比值是正常数，不能取任意小的 δ。故不能归约。

### 2.2 Sinity, *Independent transversals with soft conflicts* 2612.06847v2

**Theorem 1.1/1.2** 对每 label 度≤d、每行 2d 的图给 soft 配分 \(\sum_{\sigma}(1-u)^{e(\sigma)}\) 的环形下界，范围 \(0\le u\le1/220\)。取 \(u=2c\)，底数确为 \(h(c)=(1+\sqrt{1-2c})/2\)。

- 假设是逐值/最大度型，比本稿逐对平均预算强得多；且 \(u\le1/220\) 对应 \(c\le1/440\)，仅覆盖本稿很小一部分。
- 最关键，soft 配分对所有存在冲突的配置仍有正权重 \((1-u)^e>0\)；硬避让是 \(e=0\) 的单独项。对总和的下界不控制零冲突项的下界，不能把“同根式”当成推出关系。
- 本文 §1.2 已明确这些限制；无直接归约。

### 2.3 Sinity, *Clear rows* 2612.06839v2（本稿未引用）

- **Theorem 1.2：** 全体逐值 load≤1/2 时，对 \(n\ge3000m\)，\(\mathbf E\binom{u}{m}\ge\binom{n}{m}2^{-m}\)，其中 \(u\) 是所选 label 的 clear rows 数。**Theorem 1.3** 给 \(E u=n/2+X\) 时、总冲突权≤160X 的近稳定性。
- 需要逐值 load≤1/2，本稿的逐对预算不蕴含；即使强加，Theorem 1.2 的条件 \(n\ge3000m\) 根本不含关键 \(m=n-1\)，该情形一般仍 open。**若**补证 \(m=n-1\) 的 \((C_{n-1})\)，才可得 \(P(\text{no conflict})\ge2^{1-n}\)，仍远弱于 \(h(1/4)^n\)。
- 其稳定性参数是冲突权重/Clear rows 的期望，不是本稿的原始关系对称差 \(d_n\)，也没有三次幂定量界。故不能推出 Theorem 2/Prop11。它是最新相邻工作，本稿最好在 §1.2 加一条收尾性引用，不能不当地声称没有相关计数稳定化工作。

### 2.4 Sinity, *Two inequalities* 2612.07419v1

Theorem 1.1 的条件仍是“两个不等式都满足”，自己把它们作为假设；对每行 2d、每 label load≤1/2 的系统，两个基本不等式在一般情形仍 open。其 Theorem 1.2 只给部分低行数/forest/局部类。它不给出任意逐对预算的 \(h(c)\) 率，也不处理非均匀 pair budgets。不同对象，不直接用。

### 2.5 Sinity, *Counting independent transversals at twice the maximum degree* 2612.05701v8

Theorem 7.2 处理等行长无权图：平均度 \(d\)、每 label 在每个别的行至多 δd 个邻居（δ 依赖该定理的 c>1 与 ε，独立于 n,r,d）时给 \(d\exp(I(c)-\epsilon)\) 的准确指数；它不包含本稿任意实数权重、不同原子数和逐对质量 \(c/n\) 的模型。即使把对称平衡构造拆成等原子，局部门数与平均度的比值仍约为 \(h_n/c\) 这一正常数，不是任意小 δ。因此不能把平均度环界当主定理更一般版本。

### 2.6 Csikvári–Nagy / Scott–Sokal 匹配多项式

本稿 Appendix A 已给出 \(Z\ge M_n\to B(c)^n\) 的推导；在 \(c=1/4\) 是 \((\sqrt e/2)^n\approx0.82436^n\)，本稿 \(h(1/4)\approx0.85355\)。本稿还给出 \(B<h\) 的全区间严格比较。匹配多项式仅给较弱基线，不推出精确定理；Scott–Sokal 是判据输入，未隐藏成本稿主证明的额外假设。

### 2.7 Ruotolo–Wang–Wei; Tang–Zhao; Cames etc.; Haxell 等

- RWW 2024 **给最大数量的上界**（固定 pair densities），不给我们对全体系统的下确界。最大化与最小化不能互换；其结论也不给近极值结构。
- Tang–Zhao、Cames van Batenburg–Haxell–Kang–Wdowinski 是最大度、部大小或均匀 \(r\)-partite 条件；本稿逐对质量预算不控制最大度（可以有一个极小质量的值连接所有其他部）。
- Haxell–Wdowinski Theorem 11 是“无横截集时”的近门槛稳定性；本稿的 near minimizers 有正避让概率，而且比较对象是平衡标签族。对象不同。
- Haxell–Mittal–Zhao 2506.09515 是部分横截集的存在性，给最大度条件，非计数下界。Nagy 2011 是存在性密度阈值；Wang 2612.23464 也是如此。
- Harris–Srinivasan、Moser–Tardos、Kempe–Kleinberg–Tardos 分别是算法/输出分布/阈值转换的技术先例；不能推出本文的定量逆暴露不等式的完整条件。本文新的是将它们组合成一棵带实际取值的逆向见证界，并用于全类结构，而非“熵计数/阈值化”本身。

### 2.8 后继闭集/随机映射

Marty 2608.27145v2 提供 functional digraph 的 successor-closed set polynomial 的定义和固定图极值。其 Theorem 5.1 假设边数少于顶点；这里每个顶点恰有一条出边，且随机目标不同，因此只能作术语/方法背景，不能直接引用为 Proposition 4 的一般非对称矩阵率。Cai–Devroye 1504.06238 Lemma A3 是固定集合的随机 \(k\)-out 图闭集概率，只对均匀/特殊对称图；本稿需对任意非对称平衡 \(w\)、全 \(0<c<1/2\) 给一致率。二者均不推出。

## 3. 哪些内容是真正新增

按可核到的最近先例，**不是新的**：

- 根式 \(h(c)\) 本身不是新函数：它在 Sinity soft-conflict 的 \(u=2c\) 区间的环界已出现（小参数、逐值度/软冲突假设）；匹配多项式率 \(B(c)\) 更早。
- 反向暴露的阈值转换、Moser–Tardos 见证树、Harris–Srinivasan 的熵计数、后继闭集多项式、随机映射闭集概率、匹配多项式判据均有先例。
- Lemma 9 的 \(Z(S)\ge(1-2c)Z(S-i)\) 是平均度删除论证的初等变体；Lemma 10 的删除比较也是常规 Lipschitz 技巧；Lemma 12 是二步流/运输小引理。
- 两个外部恢复笔记（.2815/.2835）不在本文自足结果内，也不是新证明的一部分。

**仍是实质新增（在本次可核范围内）**：

1. 对任意有限非均匀空间、任意逐对硬禁配预算且取全体系统下确界的精确指数极限 \(F_n(c)\to h(c)\) 至 \(c\le1/4\)。关键不仅是函数值，而是把一般非平衡/非标签系统压到平衡标签族的一次必要结构证明。
2. 以外加全类恢复比 \(\alpha\) 为条件的全 \(0<c<1/2\) 结构近极值定理（Proposition 11）及其定量 \(k_cd_n^3\) 下界；特别是允许非对称 \(w\)、拆原子和任意原子质量，缺少公开同类距离陈述。
3. \(d_n\) 的双侧定量控制（立方下界/线性上界）与定性“率 \(h\) iff \(d_n\to0\)”。\(r_n\) 无有效速率和三次幂最优性都被诚实地留为 open，不能算已证。
4. 平衡标签族在完整 \(c<1/2\) 的任意非对称矩阵共同指数率及 \(c_*\) 相变。随机闭集多项式的工具背景已有，但对非对称随机-map期望一致得到该相变是本文可保留的贡献；不应宣称发明闭集多项式。
5. Theorem 3 的部分横截集 \(h(c)^n e^{-\varepsilon n}\) 下界（\(c<1/2\)，含端点重标定）；是将“留空部”从存在论提高到精确指数率的工作，方法受到既有 Moser–Tardos/熵计数启发。

## 4. 与作者查新报告及先前报告的差距

- 作者 `.work/strong_blockers_literature/REPORT.md`（2026-12-25）和早先 `research/literature_github/REPORT.md` 已覆盖大概相同主体；我的独立检索确认其没有能直接推出 Theorem 1–3 / Prop11 的来源。
- 我额外核到了它在 cutoff 附近未列出的 Sinity **Clear rows** 2612.06839v2（2026-12-24）以及其 Theorem 1.2/1.3 的精确负荷条件。它不是反例或先例，但应补充为相邻工作；尤其不要把它和各向同性平均 load 结果混为一谈。
- 本稿参考文献仍只列旧 Sinity 四件和旧备注；阅读日期、Hexagon vN、正文 Version、是否 Lean 未统一给出。这是定位/成稿问题，非定理漏洞。
- 早期报告对“Major revision”主要基于中文稿与文献不全；当前已英文成稿并补了大部分引用，本审独立结论为 **Minor revision**（数学核心通过；补最新相邻文献和若干压缩推导即可）。

## 5. 检索限制

未穷尽未索引手稿、付费数据库、全部 GitHub 代码、作者私有仓库、所有新平台；没有人类数学审阅或外部期刊审稿记录可查。未核验 Sinity Lean 项目的完整编译或 axioms；只按其公开页面和 README 说明记载其已声明的形式化范围。绝对优先权保持 `[open]`；所有“首次/最新”均受此限。未查看或纳入双随机矩阵推广 `MAPPING.md` 作为评审对象。
