# 第二稿到第三稿的逐项修订审计

## 1. 输入、生成方式与结构核验

固定提交内两版源码：

- `research/strong_blockers_revision2/transversals.tex`：1,149 行，SHA-256 `e6d9927f59e1cc0fde825d4508064e7bc5c20fc18202390644d68ceda646f957`；16 页 PDF，SHA-256 `e2f86798788ff1f1ebd5e50f9e26b6e3f6385f1b1b43aabfbacb822caf96ad74`。
- `research/strong_blockers_revision3/transversals.tex`：1,214 行，SHA-256 `7c65a17ee50edff3fed26b9599895241089d3b104d04dfe4234f15faa16a2bda`；17 页 PDF，SHA-256 `c11b761d2ea7c85b93950756dceca5f097ecfe5d36f8117b46b0c53e15276add`。

用
```
git diff --no-index -- research/strong_blockers_revision2/transversals.tex research/strong_blockers_revision3/transversals.tex
```
生成 `revision2_to_3.diff`（358 行，退出码 1 表示有差异）。另外 `VERSION_STRUCTURE_CHECK.txt` 机械核对了：

- theorem 环境 3 个（Theorem 1–3）、proposition 环境 2 个（Prop4, Prop11）、lemma 环境 7 个（Lemma 5–10, Lemma 12）、remark 环境 1 个，**逐字/顺序全同**。
- 17 个带标签的 display equation/align 块逐块相同；原有 36 个 `\label` 全部保留，多出的唯一标签是为 §8 加的 `\label{boundary}`。
- §6.1 的 `quote`（\(\mathcal R(c)\) 的完整量词与同一 \(\alpha\)）逐字相同；10 个 section 数量相同。
- 检查程序 `checks/*.py`, `checks/*.txt`, `verify.py` 与第二稿逐字节相同；README、RESPONSE、SHA256SUMS 及排版文件改变。这与 `RESPONSE.md` 的“程序和预期输出沿用”一致。

因此，第三稿的 12 条定理/命题/引理陈述、§6.1 恢复假设、§8 Remark 没有改变；没有通过修改陈述或隐藏假设来躲开旧问题。

## 2. 旧审稿意见逐项处理

以下旧意见指固定第二稿审阅记录；对每条我重新以第三稿 TeX/PDF 独立复核，而非只读 `RESPONSE.md`。

| 旧问题（第二稿） | 第三稿实际修改（TeX 行 / PDF 页） | 证据与独立判断 | 是否解决 |
|---|---|---|---|
| §7.2 把高 \(I\) 源出边费用直接说成“by (7.3)”，但 (7.3) 被积函数含原 \(q_{ji}(x)\)，无法支付 \(q<R\) 的源。 | 第 821--827 行（第 12 页）先对每个受点保留最大来源，再删保留源 \(q<R\) 的入边；明确此后每个尚存箭头原 \(q_{ji}(x)\ge R\)，故删高 \(I\) 源时被积函数至少 \(R(1-e^{-R})\)。 | 重推：删小源正花费只与接收点原边际相关，平均至多 \(R\)；高 \(I\) 删除仍由 (7.3) 的总质量 \(O(n\Delta)\) 支付。正确。 | **已解决**（改成了正确的删边次序，并补出下界）。 |
| §7.3 由 \(\sum(g_i-a_i)_+\) 直接跳回 \((a_i-g_i)_+\)，方向不成立。 | 第 925--947 行（第 13--14 页）先由特殊标签上界和 Jensen 下界并列得到 \(\sum\log(G_i/g_i)\le\delta^2\sum t_i+O(nR)\)，再与下界比较得 \(\sum t_i\)；回代上界并用 \(G_i\ge\max\{a_i,g_i\}\) 得反向正部。 | 重算：特殊标签界确为 \(Z_\omega^*\le Z^*(1+\omega/\alpha)^n\)；上下界之差系数 \(\delta b-\delta^2=b^2/4>0\)。两支都成立。 | **已解决**（补上了缺失的方向链）。 |
| §7.3 Taylor 余项的 \(n\) 归一化未写清，可能误读为 \(O(n^{2/3})\)。 | 第 898--903 行（第 13 页）明写 \(\sum\Var T_i/(2n\omega^2)\le c/(2ns\omega^2)=O(\omega)\)，并写特殊标签的 O(ω)。 | \(n\omega^2=n^{1/3}\)，确为 \(O(n^{-1/3})=O(\omega)\)。 | **已解决**。 |
| Lemma 7 的 Cauchy--Schwarz 需要先说明只有均值单侧上界，且短环追踪句过短。 | 第 446--453、461--469 行（第 6--7 页）加入 \((D_i^t-b_i)_+\) 拆分、中心化 L2 界和“首次差异→路径→回边成圈”的说明。 | 公式正确；\(\sum_i\E|D_i-\E D_i|\le\sqrt{n\sum_i\Var D_i}=o(n)\)。删栈比较 \(B^{t,-i}\subseteq B^t\) 后对无短环事件使用独立性，次序正确。 | **已解决**（仍是一个需要读者补两行包含式的压缩处，不构成新缺口）。 |
| Lemma 8/(5.2)：读者可能怀疑对停止规则或 \(U\) 条件化。 | 第 591--615 行（第 8--9 页）固定 \(U_0\) 与 \(\kappa\)，先界定事件包含于固定阈值事件，只条件于固定位置值，不条件于 \(U=U_0\) 或选轮。 | 事件 \(U=U_0,\ \kappa\) 蕴含两个固定阈值条件和外部避开性；逐位置求和给出 \(K^{|U_0|}\) 与非 \(U_0\) 的几何和。无选择偏差。 | **已解决**。 |
| §7.4 用 \(m_i\le1-h+\dots\) 可能默认小 \(m_i\)，且调行段没有写出新行和的非负增量。 | 第 954--962 行（第 14 页）改用 \(|a_i-h_n|\le1\) 的显式上界；第 999--1006 行（第 14--15 页）写 \(D_i'=D_i^*+r_i\), \(r_i\ge0\), \(\sum r_i=O(nR)\)。 | 重算：因为 \(\sum m_i=\sum(1-a_i)\)，\(\sum|m_i-(1-h)|=O(nR)\)；首项用 \(|a_i-h_n|\le1\) 控住。新行和差的三角不等式正确。 | **已解决**；不要求旧审稿人误加的记 \(m_i\le1\) 假设。 |
| §1.2/最新相邻 Sinity *Clear rows* 未引；版本信息含混。 | 第 158--188 行（第 2--3 页）加入 Clear rows Theorem 1.2/1.3 的正确条件、\(\E\binom{u}{n-1}=nZ\)、\(m=n-1\) 仍 open 及 \(h_n\) 超出逐值 load≤1/2 的说明；第 1192--1207 行（第 17 页）统一写 Hexagon URL 版次、PDF 内部 Version/日期/访问日。 | 我下载固定 v2/v4/v8 PDF 核对：Theorem 1.2 的 \(n\ge3000m\) 条件、Theorem 1.3 的 \(E u\) 稳定表述和 load 假设均准确；版本写法不混用 Hexagon URL 版号和论文内部版号。 | **已解决**。 |
| 英文局部措辞/引用版本/§8 条件范围 | 多处缩改：摘要/§8 明示 \(\mathcal R(c)\) 与 c 区间；加强 `we need only positive`、`one arriving at equality`、`taking infimum` 等；重编后 17 页含新文献。 | 重读全文 17 页并核对 PDF/TeX；未发现重写引入新的量词/符号错误。 | **已解决**；余下 1 个交叉引用笔误见 §3。 |

## 3. 第三稿仍有的轻微问题

### R1（唯一明确文本错误；不是新引入）— 交叉引用

- 位置：TeX 第 929 行，PDF 第 13 页，§7.3。
- 原文：`By \eqref{trim}, $\sum_i\log g_i\ge n\log h$ and $\omega\le R$, ...`
- 事实：\(\sum_i\log g_i\ge n\log h\) 来自 Lemma 6 的几何平均结论，即 \eqref{g}/(3.2)，不是 \eqref{trim}/(7.4)。(7.4) 只给 \(Z^*\) 与 \(Z\) 的比较；不能独立推出左式。
- 影响：仅引用错误，该不等式仍是正确的（Lemma 6 已在第 5 页证明）；证明链不受影响。
- 最小修复：把 `By \eqref{trim},` 替换为 `By Lemma~\ref{fixed} (equivalently \eqref{g}),`；或直接写 `Since $\sum_i\log g_i\ge n\log h$ by \eqref{g},`。建议英文：
  > Since \(\sum_i\log g_i\ge n\log h\) by Lemma 6 (equivalently, \eqref{g}), and \(\omega\le R\), ...

### R2（建议补写，不是错误）— 几处读者需补推

1. Lemma 7 比较删栈：在 `Hence μ_i(B_i^{t,-i})≤D_i^t` 之前补 `B_i^{t,-i}⊆B_i^t` 和 `μ_i(B_i^{t,-i})≤Y_i^t`。这需要先说明删栈后前缀长度逐时≤原前缀；可在第 455--460 行写。
2. 删栈后的第一次差异追踪：明确所构造的短圈是**原候选图**中的简单圈（沿路径可删重复点），保证长度≤t+1。第三稿已有方向，但没有写“取最短路径后得到简单圈”。这是严谨化，不是新引理。
3. §7.3 中 `By \eqref{trim}, \sum ...` 的引用修正（R1）；另外 `By (7.4)` 推出的 `z^*≤log h+O(R)` 可补一句 `z−log h≤Δ=R^3≤R` 的解释（已能由第 748--752 行得到）。
4. Theorem 2 的有限 \(n<n_1\) 常数界使用 \(2^{-n}\le Z\le1\)；可注明来自 Lemma 9 的反复恢复，而非平凡概率下界（因为 \(Z\) 可为 0，但 c≤1/4 时 Lemma 9 给正性）。
5. §7.4 最后的类别搬运只需写明确：保留公共质量、拆原子；标签类别按目标变化的总对称差至多差和，普通集变化的单位成本至多 \(1-h_n\)，最后用三角形不等式。第三稿在第 1009--1020 行已有正确句子，但较压缩。

上述均不要求新假设、修改定理或重做证明。

## 4. 对 `RESPONSE.md` 的逐句核实

- “第三稿保留全部 12 条陈述，保留 §6.1 假设与 §8 条件推论”：`VERSION_STRUCTURE_CHECK.txt` 支持。
- 六项数学修改：第三稿 diffs 一一对应，均已通过独立推导/检查；不是仅回复声称。
- §1.2 中 0.2815/0.2835 两个外部笔记：我读固定快照的原文件，分别确有 Theorem 1（\(c\le563/2000\), \(R_i(S)\ge1-2(|S|-1)\delta\)）和 Theorem 3（\(c=567/2000\), \(n\ge23000\)）；在 \(n\ge2\) 或 \(n\ge23000\) 上分别给 \(\alpha=0.437/0.433\)，故在各自范围确实可作为 \(\mathcal R(c)\) 的一个统一输入。它们不属于本文自足 Theorem 1–3，未被用来代替现有证明。
- “有限检查数字/运行”：实际 `verify.py` 返回 0 并逐字节匹配，附录 B 数字与四个输出一致；这不否定 `RESPONSE.md` 对有限证据边界的声明。
- “第 17 页的文献版本说明”：核对 Hexagon URL 版号/内部正文版本/日期，第三稿的改法准确；版本差异不是数学错误。

结论：旧审稿意见中的实质数学问题（删除次序、恢复双向、Taylor、短环、固定条件化、\(m_i\) 权、文献版本）在第三稿中均已经有正确的书面修复。仍有 R1 一个局部引用错误和 R2 的若干补写建议；没有发现新引入的足以改变定理状态或适用范围的错误。
