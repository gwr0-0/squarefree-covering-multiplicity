# 独立数学审稿报告

## 稿件与版本

- 题目：**Multiplicity in covering systems with large prime factors**
- 主文件：`.work/theorem_d/rough_coverings.tex`，源文件 SHA-256 `c4dccf31d22f7402c74db9ed8adaed67a35681626219302aaccd8eef9d7630b5`
- PDF：`.work/theorem_d/output/pdf/rough_coverings.pdf`，SHA-256 `a7cb49952f878088fb499d8bd3a24ff8d19c5d7f12db8beca6c67062883e4eed`
- 作者侧说明：`README.md` SHA-256 `6d3063d08e4e801fc52f4dc7beb4dbe9df7412a4838ea4684e873299b5434ff8`；`AUDIT.md` `fb0c03f8b2006089bff1d322d8197857b9d6098656ad40ed99e5be661099d18d`；`LITERATURE.md` `3deddee35a14bc098d07c9c99d2ff87778d0b6e7f0618cca46d9e5f01314519f`
- 版本确认：`.work/theorem_d/SHA256SUMS` 全部 OK；`python3 checks.py --scan`、`order_checks.py`、`rounding_checks.py` 全部退出 0，输出与存档一致；仓库 `python3 scripts/verify_core.py` 返回 `CHECKPOINT VERIFICATION: PASS`。上述验证只确认检查点/作者有限检查，不替代本报告证明审查。
- 独立性：本轮先通读论文并形成第一轮判断，之后才阅读作者 `README.md`、`AUDIT.md`、`LITERATURE.md`；独立程序的实现、运行和结论不依赖作者脚本。

## 总评

**数学正确性：高。** 对 Theorem 1、Proposition 2、Lemma 3、Lemma 4、Proposition 5 逐项核查后，未发现 A 级（致命）或 B 级（重大缺口）错误，也未发现必须靠新实质性论证才能修复的 C 级问题。发现若干 D 级表述/说明不充分处，已列入 `PROOF_AUDIT.md` 第 8 节和第 `COUNTEREXAMPLES.md`。所有主结论可由经典带余项素数定理、初等计数/概率式引理和实数分析推出；证明自足，不依赖仓库 SCAL、求解器或小素数有限值。Theorem 1 的 exact principal term 和 centered second-order window 均可保留。

**原创性：在检索引擎可访问范围内较高，但不可宣称世界首次。** 未发现已有论文给出同一三模型精确主项或 γ−1 到 γ 的窗口。最接近的 KKL 只由最小模数控制重复次数，反推只给指数弱下界；BWM 是固定环上“最大点覆盖重数”的相反 max-min 参数，且允许小素数，不能简单互推；Hough–Nielsen、Wanless–Wood、Csikvári–Nagy、Wang 等提供局部计数/星形分解工具或反例背景，但未覆盖本文的整数取整、候选列表和唯象常数计算。详细证据与限定见 `ORIGINALITY_AUDIT.md`（[searched]）。

**发表价值：值得进入正式投稿准备，建议 Minor revision。** 问题自然，二阶常数匹配非平凡，三模型同主项/同窗口有结构性意义；Proposition 2 的全顺序分析有独立技术价值；Proposition 5 作为严格的“当前判据的方法障碍”有价值但范围很窄。主要修改是文献定位、量词/表述说明，不是补数学漏洞。由于这是尚未公开的研究草稿且存在 D 级修正，不建议直接写成 Accept；未达到 Major revision 或 Reject 的门槛。

## 主要结论逐项判断

| 审查对象 | 正确性 | 证据等级 | 原创性判断 | 主要风险/备注 |
|---|---|---|---|---|
| Theorem 1 精确主项 | 成立；证明依赖经典带余项 PNT，得到 R(p)=p−p loglog p/log p+O(p/log p) | [proved]（基于标准 PNT） | 未发现已发表同一结果；较 KKL 指数下界大幅推进 | 引言应明确与 KKL/BWM 的定量区别；不能援引 SCAL 代替本证明 |
| Theorem 1 二阶上下界 | 成立；γ−1≤liminf D≤limsup D≤γ，差 1 的窗口严格 | [proved] | 二阶窗口与两端口径未见先例；需注意极限存在未证，不是错误 | 量词顺序固定 m,k 后 p→∞ 必须写清；Proposition 5 只支撑上端方法障碍，不证明 γ 是最优 |
| 三种模型渐近等价 | 成立到精确主项与同一二阶窗口；R_all≤R_sf≤R_pair 与 two-sided bounds 夹住 | [proved] | 结构性贡献：允许任意素数幂/任意多素因子不改变主项与窗口 | 论文没有证明三个 D_R(p) 极限存在或相等；应避免过度宣传 |
| Proposition 2 降序构造 | 成立；列表不变量、类的预算、R_pair≤R_gr，D_Rgr→γ−1 | [proved] + 独立小素数逐点 [verified] | star decomposition 的整数取整与 γ−1 常数计算可能为新；图论有思想前身 | 需引用 Csikvári–Nagy；不能把整数取整直接当作可交换；边界 XY≤r、X/Y≤0 已核查 |
| Proposition 2 任意顺序最优性 | 成立；far/near 松弛 + 交换不等式证明 D_Rord→γ−1 | [proved]；25,230 有理数步交换/168 实例 [verified] | 未在检索文献中发现同一全顺序定理；技术上有新意 | 不要声称所有覆盖构造或所有图都 star 最优；只针对本列表递推和 pair 构造 |
| Lemma 3 延拓计数 | 成立；任意有限非均匀域、子集禁盒、正实权重、重复盒 | [proved]；400 随机小实例 [verified]（仅辅助） | 删除变量归纳有 Wanless–Wood/Hough–Nielsen 前身；Lemma 3 本身新颖性有限 | 是充分非必要条件，不能写成 iff；归纳中每个禁盒按支撑删除，不可漏项 |
| Lemma 4 负载估计 | 成立；三项负载界、c_j、P_v、全一次幂扣除与一元禁盒合并 | [proved]；截断不等式 454,112 组精确有理数 [verified]；指数和 36 组 [verified] | 一元截断/合并是本文核心新组合，未见现成定理直接替代 | b_j≤√r 的说明略跳；全一次项与 (r/s_v)^k 扣除的表述应写清；P_v 增长与 k=2 尾和一致 |
| Proposition 5 方法障碍 | 成立；构造非覆盖 pair 族且任意正权不满足当前 count 条件 | [proved]；代数 299 组 [verified] | 严格的当前判据 barrier；不是覆盖下界，价值范围窄 | 不能扩大为所有局部引理/所有权重/所有位置分配均失败；应显式写固定规则限制 |

## 主要问题

未发现 A/B/C 类数学错误。以下是需修改但可局部处理的 D 类问题（详情见 `PROOF_AUDIT.md`）：

1. **Lemma 4(3) 全一次项扣除说明**（tex 516–526）：应写清 `T_v c_k(u)−(r/s_v)^k` 中全指数 1 系数在 u,v 两处的含义；现有公式结果正确但读者容易误以为只扣 u 的指数。
2. **`b_j≤√r` 的依据**（tex 253–254）：需补出 `a_j=a_{j-1}+Δ_j+b_j>b_j`，由此 `b_j a_j≤r` 才推出 `b_j<√r`；当前行文略跳。
3. **见证盒在 v 处测试的坐标**（tex 380–386）：建议明确盒在每个 v 位置包含该位置的 v-剩余测试；否则“并集恰为同时失败事件”看似少了一个条件。
4. **早期负载指数展开**（tex 436）：二次项 `O(L²/ℓ)=o(1)` 应明写；结论正确。
5. **`f_k(z)≤z` 推出 `≤z^k`**（tex 555）：需补 `z≤z^k`（z≥1）或直接写 `f_k(z)≤z^k` 对所有 z≥0。
6. **量词与取整**：在 §2–§4 总结处统一提醒“先固定 m=m(ε)，再固定 k=k(ε)，最后 p→∞；r 的 O(1) 取整只影响 o(1)”。正文已有多处正确，但精炼表达更好。
7. **Proposition 5 限定语**：摘要/引言/结尾应一致说明它只对固定候选位置和固定一元禁盒规则、当前 Lemma 3 判据；不是 q 覆盖问题本身的下界。

这些修改均不改变 Theorem 1 的主项、二阶常数或证明是否成立。

## 独立复核结果

- 版本/检查点：`shasum -a 256 -c SHA256SUMS` 全 OK；`verify_core.py` PASS；作者三个脚本退出 0 且与存档一致。
- 独立有限审计：`indep_finite_audit.py` 通过。包括 p=5,7,11,13,17 完整周期逐点覆盖、p≤23 的排列预算穷举、25,230 有理数交换不等式、454,112 截断不等式、400 个 Lemma 3 随机实例、36 组混合指数精确和、299 组 Prop. 5 权重代数。
- 独立诊断：部分和 `∫_0^1{1/x}` 与 1−γ 差 2.5e−6（N=200000）；p=101…1,000,003 的降序贪心 D 值从 −0.524 到 −0.584，缓慢朝 γ−1=−0.422784 靠近；仅作诊断，不作为定理证明。
- 未发现反例。未发现 A/B/C 类错误。详细输出见 `COMPUTATIONAL_AUDIT.md` 与 `independent_checks/`。

## 必须明确回答的七个问题

1. **论文当前版本的核心数学证明是否成立？** 是（在标准带余项 PNT 下，Theorem 1、Proposition 2、Lemma 3、Lemma 4、Proposition 5 均成立）。所有关键依赖和量词都经过独立检查；未发现致命错误或重大缺口。
2. **是否存在致命错误或重大缺口？** 未发现 A 或 B 类错误。存在 D 类表述/论证跳步（见上），以及文献定量比较不足，但不影响证明成立。
3. **是否需要削弱任何定理？** 不需要削弱 Theorem 1 的主项或二阶窗口。Proposition 5 必须保留“固定当前规则/当前判据”的严格限定，不能解释成一般覆盖下界或所有证明方法的极限；论文原文大多数地方已如此，但应更明确。
4. **哪些结论经审查后可可靠保留？**
   - R_pair(p)≤R_sf? 更正顺序：R_all(p)≤R_sf(p)≤R_pair(p)≤R_gr(p)≤R_ord(p)≤p；
   - D_Rgr,D_Rord→γ−1；
   - Theorem 1 的三模型主项与 γ−1/γ 窗口；
   - Lemma 3、Lemma 4、截断不等式、Proposition 5 的原限定结论；
   - `0≤R_pair−R_all≤(1+o(1))p/log p`（由主定理推出）。
5. **是否发现已有文献直接覆盖核心结果？** 没有。KKL、Hough 系列、Hopper、Dai 等只处理 distinct 或只给最小模数指数界；BWM 为固定环、最大 M-cover，参数方向不同；没有找到可直接推出本文结果的定理（[searched]）。不能据此证明绝对首次，投稿前应再做 MathSciNet/zbMATH 引文回溯。
6. **哪些内容最可能构成原创数学贡献？**
   - rough moduli（所有素因子至少 p）与统一 modulus multiplicity 的精确 trade-off；
   - 构造侧势函数+整数取整导致 γ−1，排除侧候选列表+一元截断导致 γ，两端在 O(p/log p) 内匹配；
   - 三模型同主项/同二阶窗口的结构性结论；
   - Proposition 2 全顺序分析（在已检索图论文献中未见）；
   - Proposition 5 的精确局部判据 barrier（次要但严格）。
7. **当前版本是否值得进入正式投稿准备阶段？** 是。建议先做 Minor revision：补齐与 KKL/BWM 的定量比较、修正 D 类表述、明确 Proposition 5 限定和极限存在性未定；之后可进入正式投稿准备。若按当前稿直接投，数学内容应能承受严格审稿，但 exposition/定位若不修改可能招致不必要的 major revision。

## 最终建议

**Minor revision**。

数学正确性、原创性和发表价值分别评价：正确性成立（[proved]）；原创性在公开检索范围内未发现先例且相对最近工作有实质推进（[searched]）；发表价值足够（自然问题、精确二阶匹配、结构性模型结论），但需局部说明与文献定位。未达到直接 Accept 的定稿状态；无需 Major revision/Reject，除非把 Proposition 5 扩大解释或不能补足与已有工作的区别。
