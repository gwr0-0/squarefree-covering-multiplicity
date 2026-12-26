# 英文表述、公式引用与可替换句子

**范围。** 对照固定第三稿 17 页 PDF 的渲染与 `transversals.tex`；PDF 通过 `pdftoppm -r 90` 全部 17 页渲染并抽查联系页，TeX 逐行阅读。TeX/PDF 的标题、编号、引文和公式未发现矛盾；没有 TeX 编译器（`tectonic`, `pdflatex`, `latexmk` 均不在环境），所以没有重编 PDF，亦未把时间戳差别当作版本差别。本文件只列可局部替换的英文/引用，不改动原稿。

## 1. 必须做的一处引用修正

**位置：** §7.3，TeX 929 行，PDF 13 页，句子

> `By \eqref{trim}, $\sum_i\log g_i\ge n\log h$ and $\omega\le R$, ...`

**事实：** \(\sum_i\log g_i\ge n\log h\) 是 Lemma 6 的几何平均结论，来自 (3.2)/(g)，不是 (7.4)/(trim)。可替换为：

> Since \(\sum_i\log g_i\ge n\log h\) by Lemma 6 (equivalently, by \eqref{g}), and \(\omega\le R\), ...

这同时对 `proof` 的交叉引用做正确指向；无需改其他式子。

## 2. 建议的精确化/可读性替换

以下不改数学内容；每项给出原文意义和建议英文。

1. **§3 开头的例外值处理（TeX 299--303，PDF 4）**
   - 原句：`Keep their sampling probabilities and temporarily remove their incident conflicts.`
   - 建议：`Keep the exceptional values with their original sampling probabilities, but temporarily delete every forbidden pair incident with an exceptional value.`
   - 原因：区分“删值”与“删该值关联的冲突”，避免读者以为把例外值的概率删掉。

2. **§4 前缀规则（TeX 407--410，PDF 6）**
   - 原句：`A candidate continues to forbid values after its replacement.`
   - 建议：`A candidate remains in the retained prefix after the prefix is extended, so it continues to contribute its prohibitions.`
   - 原因：`after its replacement` 易被误读为该候选被换掉/从栈中移走；“continues to forbid”实际指前驱集合累积。

3. **§5.1 第二过程（TeX 535--540，PDF 8）**
   - 原句：`All removed parts advance together by one position at the end of the round.`
   - 建议：`At the end of the round, every part whose current candidate was removed advances to its next position.`
   - 原因：`removed parts` 易被误认为从系统中删去整部；这里只删当前候选。

4. **§7.2 最大来源（TeX 819--824，PDF 11--12）**
   - 原句：`At each receiving value keep incoming arrows from only one largest source, breaking ties arbitrarily.`
   - 建议：`For each receiving value x, retain the incoming arrows from one source j maximising q_{ji}(x), breaking ties arbitrarily.`
   - 原因：将 `largest source` 的量词明确到该 x 的 \(q_{ji}(x)\)，也可避免“source”是部还是值。

5. **§7.3 退化 KL（TeX 915--917，PDF 13）**
   - 原句：`Use zero divergence for identical degenerate distributions.`
   - 建议：`Take the relative entropy to be zero when the two Bernoulli laws are the same point mass.`
   - 原因：`identical degenerate distributions` 小有歧义；明确是 Bernoulli 退化分布。

6. **§6 恢复假设解释（TeX 637--641，PDF 9）**
   - 原句：`This assertion alone concerns only that sequence.`
   - 建议：`This implication is for one fixed sequence with its own uniform alpha; it is not the global hypothesis R(c) used below.`
   - 原因：原文下面马上引入 \(\mathcal R(c)\)；明确“序列”与“全类系统”的差别，防止把定性恢复误读为全局输入。

7. **Proposition 11 末端的误差界定（TeX 1019--1020，PDF 14）**
   - 原句：`The other case was handled at the start.`
   - 建议：`The case Δ>1 is handled by d_n≤c and d_n^3≤c^3Δ; in the remaining case Δ≤1 we have d_n≤CR, hence d_n^3≤C^3Δ.`
   - 原因：最终常数 \(k=\min\{c^{-3},C^{-3}\}\) 的二分说明当前略缩写；补全后读者免于回查。

8. **§7.3 取回上界（TeX 928--933，PDF 13）**
   - 可在 `By \eqref{trim}, ...` 修正后加：`Also z*≤log h+O(R) implies z−log h≤R^3≤R in the present Δ≤1 case.`
   - 原因：原文前面写 \(\Delta=R^3\)，但最后一步“上界→O(R)”省略了这一比较。

9. **A. 匹配积分（TeX 1084--1093，PDF 16）**
   - 原句：`The map y↦1−cx/y has derivative at most (1−r(x))/r(x)<1 on y≥r(x).`
   - 建议：`For y≥r(x), the derivative of y↦1−cx/y is at most (1−r(x))/r(x)<1.`
   - 原因：把“has derivative at most”的主语/区间说明完整；不改数学。

10. **Appendix B 外部 note 的措辞（TeX 1106--1109，PDF 16）**
    - 原句：`two earlier project notes state bounds that would extend the range ... if used as additional inputs.`
    - 建议：`two earlier project notes state uniform recovery bounds which, if independently verified, would extend the range ...`
    - 原因：明确这些是额外输入且非本文自足证明；作者原句后面已说 separate drafts，但建议前置以避免“已经被本文验证”的误读。

11. **§7.1 的 \(b\)/\(b_n\) 记号（TeX 764--772，PDF 11）**
    - 原句用 `b` 描述 incoming/outgoing masses 的目标，而逐对预算的精确目标是 \(b_n=b(1-1/n)\)。
    - 建议：`The incoming masses have mean absolute deviation O(√Δ) from b_n; since |b_n−b|=b/n=O(1/n)=o(√Δ), all following O(√Δ) statements are unchanged if the displayed target is read as b.` 或直接把两句里的 \(b\) 换成 \(b_n\)，并在下一句保留 `b` 与 \(b_n\) 的等价比较。数值结论不变。

## 3. 术语与符号建议

- `ordinary values` 首次出现在第 95--100 行前可定义为 “values with no label role”; 标签 target/source 的 \(w_{ij}\) 方向已经在 §1.1 说清，但 §7.2 的 \(q_{ji}(x)\) 与 \(P_{ij}\) 方向跳转较快；在 §7.2 开头加一句 `Here the first index is the source part` 会降低误读。
- \(\mathcal A f\) 在 TeX 782 处定义，之前无下标；排版本身清楚。`m_i=\sum_j\ell_{ji}` 在第 950 行再次定义时，第二指标由 context 确定；可写 `m_i:=\sum_j\ell_{ji}` 并在前面同时说“labels in other parts targeting i”。
- `A := n^{-1}\sum_i g_i^{-1}`（TeX 376）与 `A'` 的 prime 不要与矩阵 \(A\) 混淆；可改为 \(\bar A\) 或 \(M_g\)，纯风格建议。
- 原 PDF 的 `Research draft` 页眉与 `REVISION 3` 版次可保留；正规投稿时可换成 article/journal 页眉。并不影响正文。

## 4. 结论

英文全文整体清楚，量词与条件段（尤其 §6.1、§8、Appendix B）在第三稿已避免上一稿的若干歧义；不存在需要重写全文的语言问题。唯一应作为校样必修的是第 1 节的交叉引用；其余为精确性和可读性建议。全部公式/编号在 PDF 中存在且编号与 TeX 的引用一致；没有发现虚构的式号。重编限制见开头。
