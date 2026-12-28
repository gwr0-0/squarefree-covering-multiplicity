> **Archive note (2026-12-28).** This is a historical working report.
> Statements below that P(12,4) is open or untouched describe its state when
> the report was written. The final robust-only exclusion is recorded in
> [`STATUS.md`](../../../STATUS.md#s12) and
> [`research/rstar7_p12_exclusion/REPORT.md`](../../rstar7_p12_exclusion/REPORT.md).

# 一般最小维 4-覆盖的残余松弛计数：一条新的全 \(n\) 过载下界

*独立理论子代理 `theory-structure`，2026-12-28。所有新文件仅位于
`.work/theory_structure/`；没有修改 tracked 文件，没有 commit/push。研究的是
squarefree repeated-modulus box-cover checkpoint，不是官方 Erdős–Selfridge /
Erdős #7 问题。*

## 0. 摘要

本轮目标是**一般**（非条件于 \(P(12,4)\)）最小维 singleton-free 4-覆盖。
得到一个真正新的、对所有最小维候选成立的精确结构下界：把“非过载切片”
（所有方向盒数 \(\le4\)）删除 singleton 投影并把相应坐标值限制掉，所得
残余盒若要覆盖，就必须**不再坐标wise支配 \(Q_{n-1}\)**。由此得到每个坐标
的过载切片数下界
\[
\boxed{\displaystyle
 L_i\ \ge\ O_i(n):=\bigl(q_i-U_i(n)\bigr)_+,\qquad
 U_i(n)=4(i-1)+\sum_{j=i}^{n-1}\left\lfloor
 \frac{4}{q_{j+1}-q_j+1}\right\rfloor.}
 \tag{0.1}
\]
其中 \(L_i\) 是坐标 \(i\) 上实际被某一方向大小 \(\ge3\) 的盒子命中的值数
（等价于坐标 \(i\) 的过载切片数）。因为 \(q_{j+1}-q_j\) 是偶素数间隙，
上述和式等于第 \(i,\ldots,n-1\) 个间隙中 twin-prime gap 的个数
\(\tau_i(n)\)：
\[
 U_i(n)=4(i-1)+\tau_i(n),\qquad
 \tau_i(n):=\#\{j:i\le j\le n-1,\ q_{j+1}-q_j=2\}.
 \tag{0.2}
\]
这严格改进了已有的
\[
 L_i\ge q_i-4(n-1),
\tag{0.3}
\]
因为对 \(i<n\)
\[
 4(i-1)+\tau_i(n)
 \le4(i-1)+(n-i)
 <4(n-1)
\]
（每个间隙至多一个）。注意：改进的是**非过载切片的上界**，对
\((q_i-U_i(n))_+\) 才有数值效果。

**在 \(n=13\) 上这条界没有增加新排除：** 只有 \(i=13\) 的
\(O_{13}(13)=49-48=1\)，正是已有的最后坐标条件。从 \(n=14\) 起它开始给出
旧式计数没有的正下界，例如 \(O_{13}(14)=1,O_{14}(14)=3\)；\(n=14\) 时
坐标 13 的 \(L_{13}\ge1\) 是新的（旧式在坐标 13 为负）。所以这是一条真正的
全 \(n\) 结构定理，但**不解决第一个未决维数 \(n=13\)**，也不排除任何
一般覆盖。

本轮没有证明 \(Q_{13}\) 无覆盖，没有构造 \(Q_{13}\) 覆盖，也没有改变
\[
 r_7^*(n)=5\ (5\le n\le12),\qquad
 4\le r_\infty^*(7)\le5,\qquad
 r_\infty^*(7)\ \texttt{[open]}.
\]

## 1. 设置与已有输入

取 \(p_1=7\) 起的连续素数，\(q_i=p_i-4\)；\(Q_n=\prod_{i=1}^n[q_i]\)。设
\(\mathcal F\) 是 \(Q_n\) 的 singleton-free 4-admissible 覆盖，且 \(n\ge13\)
是**最小的**存在这样覆盖的维数。由 S6d，任何候选都满足 \(n\ge13\)。

沿用已接受的只读结构（不作为本轮新结果）：

* **过载切片等价（Lemma O）。** 对坐标 \(i\) 和值 \(a\)，令 \(a_{i,T}\) 是
  避开 \(i\)、投影方向为 \(T\) 的盒子数，\(p_{a,T}\) 是含 \(i\)、取 \(x_i=a\)、
  投影方向为 \(T\) 的盒子数。切片 \(a\) 过载指某个 \(T\) 有
  \(a_{i,T}+p_{a,T}\ge5\)。在压缩正规形中，这等价于存在一个方向大小
  \(\ge3\)、含 \(i\)、取 \(x_i=a\) 的盒子。因此坐标 \(i\) 的过载切片数就是
  \[
   L_i:=\#\{a\in[q_i]:a\text{ 被某个高元盒子在坐标 }i\text{ 命中}\}.
  \]
* **坐标出现（all-used）。** 每个坐标值必被某个含该坐标的盒子固定。
  参见 `.work/b13_normalform/REPORT.md`；这里只使用它的弱后果。
* **非过载切片的定义。** 对每个 \(T\ne\varnothing\)（在删除 \(i\) 后的
  坐标上），若 \(a_{i,T}+p_{a,T}\le4\) 对所有 \(T\) 成立，则称切片 \(a\)
  非过载。此时切片族
  \[
   \mathcal F_{i,a}=B_i\cup P_{i,a}
  \]
  是其余 \(n-1\) 个坐标的**一般** 4-admissible 覆盖；它可能含来自 pair
  方向 \(\{i,j\}\) 的 singleton 投影。

以下新证明不依赖 \(P(12,4)\) 的真假，也不依赖 SCAL、求解器或任何
containment-antichain 假设；只使用“\(n\) 最小”与 4-admissibility。

## 2. 关键引理：非过载切片的残余盒必须跌破 \(Q_{n-1}\)

对固定 \(i\)，把其余坐标按大小递增重排，记
\[
 \tilde q^{(i)}_j=
 \begin{cases}
 q_j,&j<i,\\
 q_{j+1},&j\ge i,
 \end{cases}
 \qquad 1\le j\le n-1.
\tag{2.1}
\]
因此 \(\tilde q^{(i)}\ge(q_1,\ldots,q_{n-1})\) 坐标wise；在位置 \(j<i\)
松弛量为 \(0\)，在 \(j\ge i\) 松弛量为
\[
 s_{i,j}=\tilde q^{(i)}_j-q_j=q_{j+1}-q_j.
\tag{2.2}
\]
对切片 \((i,a)\)，令
\[
 U_{i,j}(a)
 =\{b\in[q_{\text{coord}(j)}]:\exists\{i,\text{coord}(j)\}\text{ 的盒子在 }i
    \text{ 取 }a\text{、在该坐标取 }b\},
\]
并记 \(c_{i,j}(a)=|U_{i,j}(a)|\)。这正是该切片中投影 singleton 方向
\(\{j\}\) 所填补的坐标值个数。

**引理 1（`[proved]`，极小维数与切片残余）。** 设 \(n\) 是最小维数，
\(\mathcal F\) 是 \(Q_n\) 的 singleton-free 4-admissible 覆盖。若切片
\((i,a)\) 非过载，则
\[
 \exists j\in\{1,\ldots,n-1\}:\quad c_{i,j}(a)\ge s_{i,j}+1.
\tag{2.3}
\]
等价地，若 \(c_{i,j}(a)\le s_{i,j}\) 对所有 \(j\) 成立，则不存在这样的
非过载切片。

**证明。** 固定非过载切片 \((i,a)\)。把 \(\mathcal F_{i,a}\) 中所有
singleton 方向删去，并在每个坐标 \(j\) 上限制到
\([\tilde q^{(i)}_j]\setminus U_{i,j}(a)\)。设所得族为 \(\mathcal G\)。
它由非 singleton 方向组成，每个方向总盒数不超过4，故是 singleton-free
4-admissible。因为切片原本覆盖整个 \(\prod_j[\tilde q^{(i)}_j]\)，而任何
坐标落在某个 \(U_{i,j}(a)\) 中的点被 singleton 投影覆盖；删去 singleton
后，所有坐标都未被删值的点仍必须由 \(\mathcal G\) 覆盖。因此 \(\mathcal G\)
覆盖残余盒
\[
 R_{i,a}:=\prod_{j=1}^{n-1}\bigl[\tilde q^{(i)}_j-c_{i,j}(a)\bigr].
\tag{2.4}
\]
若 \(c_{i,j}(a)\le s_{i,j}\) 对所有 \(j\)，则
\[
 \tilde q^{(i)}_j-c_{i,j}(a)\ge
 \tilde q^{(i)}_j-s_{i,j}=q_j
 \quad(1\le j\le n-1).
\]
于是 \(R_{i,a}\) 坐标wise支配标准 \(Q_{n-1}=\prod_{j=1}^{n-1}[q_j]\)。
限制 \(\mathcal G\) 到任一大小 \(q_j\) 的坐标子盒会给出 \(Q_{n-1}\) 的
singleton-free 4-admissible 覆盖，与 \(n\) 的最小性矛盾。故 (2.3)。∎

**量词注意。** (2.1) 中的坐标重排只是把坐标按大小列出；\(U_{i,j}(a)\)
仍对应原坐标。\(c_{i,j}\) 是**每个切片内**不同 singleton 值的个数，不是
盒子数；这使下面的预算计数比单纯“每个 pair 方向至多4盒”更细。

## 3. 预算计数与主定理

对固定坐标 \(i\)，把一切 \(a\in[q_i]\) 汇总。坐标位置 \(j\) 上的 singleton
值来自唯一的 pair 方向 \(\{i,\text{coord}(j)\}\)，该方向至多4个盒子；
一个盒子在该坐标只贡献一个值，所以
\[
 \sum_{a=1}^{q_i}c_{i,j}(a)\le4
 \quad(1\le j\le n-1).
\tag{3.1}
\]
若 \(c_{i,j}(a)\ge s_{i,j}+1\)，则这个切片在该位置至少消耗
\(s_{i,j}+1\) 个不同的 singleton 值。由 (3.1)，这样的切片数至多
\[
 \left\lfloor\frac{4}{s_{i,j}+1}\right\rfloor.
\tag{3.2}
\]
每个非过载切片由引理 1 至少在一个 \(j\) 上被计入，故
\[
 \#\{\text{非过载切片}\}
 \le \sum_{j=1}^{n-1}
   \left\lfloor\frac{4}{s_{i,j}+1}\right\rfloor
 = U_i(n).
\tag{3.3}
\]
代回 (2.2)，并注意 \(q_{j+1}-q_j\) 是偶数（除 \(q_1\) 外素数均奇）；
对间隙 \(2\) 有 \(\lfloor4/3\rfloor=1\)，对间隙 \(\ge4\) 有
\(\lfloor4/5\rfloor=0\)。所以 (3.3) 即
\[
 \#\{\text{非过载切片}\}\le
 4(i-1)+\tau_i(n)=U_i(n).
\tag{3.4}
\]
因此过载切片数
\[
 L_i\ge q_i-U_i(n),
\tag{3.5}
\]
连同非负截断得到 (0.1)。由 Lemma O，\(L_i\) 正是被高元盒子在坐标 \(i\)
命中的不同值个数。∎

**定理（`[proved]`，全 \(n\)，一般最小维 singleton-free 4-覆盖）。**
在最小维 \(n\ge13\) 的任意 singleton-free 4-admissible 覆盖中，对每个
坐标 \(i\)，
\[
 L_i\ge (q_i-4(i-1)-\tau_i(n))_+,
\tag{3.6}
\]
且通过坐标 \(i\) 的高元盒子至少有 \((q_i-U_i(n))_+\) 个、含坐标 \(i\) 的
已用高元方向至少有
\[
 \left\lceil\frac{(q_i-U_i(n))_+}{4}\right\rceil
\tag{3.7}
\]
个。

**证明最后一句。** 每个高元盒子在坐标 \(i\) 至多固定一个值；不同过载值
需要不同盒子。每个高元方向至多4个盒子。∎

## 4. 与旧下界的比较及精确表

旧式计数用“非过载切片必须有 projected singleton”，然后由 pair 方向总数
\(n-1\)、每方向4盒得非过载切片 \(\le4(n-1)\)，即
\[
 L_i\ge (q_i-4(n-1))_+.
\tag{4.1}
\]
我们的 (3.4) 对 \(i<n\) 严格更强：
\[
 4(n-1)-\bigl(4(i-1)+\tau_i(n)\bigr)
 =4(n-i)-\tau_i(n)>0,
\tag{4.2}
\]
因为 \(\tau_i(n)\le n-i\)。在 \(i=n\) 时二者相同。因此这是实质性的全 \(n\)
计数强化，而不是对旧式取整或改写。

精确检查 `residual_slack.py` 输出（前 15 项）：

| \(n\) | \(U_i(n)\) 或关键新正下界 | 旧式正下界 | 结论 |
|---:|---|---|---|
| 13 | \(U=(4,8,11,15,18,22,26,29,33,37,40,44,48)\)，\(O_{13}=1\) | 仅 \(O_{13}=1\) | 与旧式相同，无新 \(n=13\) 排除 |
| 14 | \(O_{13}=1,\ O_{14}=3\) | 仅 \(O_{14}=3\) | 坐标 13 新增 \(L_{13}\ge1\) |
| 15 | \(O_{14}=2,\ O_{15}=1\) | 仅 \(O_{15}=1\) | 坐标 14 新增 \(L_{14}\ge2\) |
| 16 | \(O_{14}=2,O_{15}=1,O_{16}=3\) | 仅 \(O_{16}=3\) | 坐标 14,15 新增 |
| 20 | 正下界在 \(i=14,16,17,18,19,20\) | 仅 \(i=20\) | 多处新增强制 |

例如 \(n=14\)：
\[
 U_{13}(14)=4\cdot12+\tau_{13}(14)=48+0=48,\quad
 O_{13}(14)=49-48=1,
\]
而旧式 \(49-4\cdot13=-3\)。因此如果最小候选维数是 14，坐标 13 至少有一
个高元盒子，且因此至少有一个含坐标 13 的高元方向；这是在 \(n=13\) 的
旧最后坐标论证之外的新事实。

对 \(n=13\)，由 (4.1) 只有 \(i=13\) 给出正的 \(O_i\)：因为
\(q_{12}=43<U_{12}=44\)、\(q_{11}=39<40\) 等。脚本逐项验证
\[
 O_i(13)=0\ (i\le12),\qquad O_{13}(13)=1.
\]
所以这条新定理在**当前第一个未决维数**上只重现已知条件，不能声称排除了
任何 \(n=13\) 覆盖。

## 5. 求和形式与高元盒子/方向下界

由每个高元盒子在它含有的每个坐标至多贡献一个不同值，
\[
 \sum_{i=1}^n L_i
 \le\sum_{\substack{S:|S|\ge3\\S\ \text{used}}} b_S|S|
 \le n\sum_{S:|S|\ge3}b_S.
\tag{5.1}
\]
因此新下界给出
\[
 \sum_{i=1}^n (q_i-U_i(n))_+
 \le\sum_{i=1}^nL_i
 \le n\,\#\{\text{高元 boxes}\},
\tag{5.2}
\]
以及
\[
 \#\{\text{高元方向}\}\ge
 \left\lceil\frac{\sum_i(q_i-U_i(n))_+}{4n}\right\rceil.
\tag{5.3}
\]
这里 \(U_i(n)=4(i-1)+\tau_i(n)\)。这是旧 all-used 求和式 (O2) 的严格细化
（将其中每个 \(q_i-4(n-1)\) 换为较大的 \(q_i-U_i(n)\)，未截断项也许为正）。
在 \(n=13\) 两边只给出 \(\ge1\) 个高元盒子/方向，仍是已知的最后坐标结论。

**没有与容量或 SCAL 形成矛盾。** SCAL/容量不等式给的是覆盖的必要下界，
而 (5.2)–(5.3) 也是下界；高元盒数增加只会使容量更大。本轮没有从它们之间
推出任何不可能的“上界冲突”。在 \(n=13\) 所有新正下界仍与已知最小候选结构
一致（\(L_{13}\ge1\)）。

## 6. 另一条尝试：逐点方向反链的 LYM 不等式（无矛盾）

为检验“饱和+containment-antichain 是否可给出新的支撑/方向数矛盾”，考虑
压缩（minimum-box）覆盖。若两个匹配同一点 \(x\) 的盒子方向 \(T\subsetneq S\)，
较大盒在 \(T\) 上的投影就等于较小盒的 pattern，违反 containment avoidance。
因此每个点上的匹配方向是 Boolean 格中的反链。由 LYM（Lubell）不等式，
对每个 \(x\in Q_n\)，
\[
 \sum_{B\ni x}\frac1{\binom n{|\operatorname{dir}B|}}\le1.
\tag{6.1}
\]
对均匀随机 \(x\) 取期望，盒子 \(B\) 命中概率为 \(1/\prod_{i\in S}q_i\)，
故任何压缩覆盖满足
\[
 \sum_{S,|S|\ge2}
 \frac{b_S}{(\prod_{i\in S}q_i)\binom n{|S|}}
 \le1.
\tag{6.2}
\]
这是一个新的、精确可检验的逐点反链必要条件（区别于已有只按坐标或方向
出现计数的引理）。但它本身没有矛盾：即使把每个方向都放宽到饱和的
\(b_S=4\)，左边也远小于 1。`residual_slack.py` 精确计算：
\[
 \begin{aligned}
 n=8:&\ \frac{83598509}{1838143125}=0.045479869\ldots,\\
 n=13:&\ \frac{752716087548392848}{33908192318648773125}
       =0.022198649\ldots,\\
 n=14:&\ \frac{492319938716943604}{24866007700342433625}
       =0.019798913\ldots,\\
 n=20:&\ 0.011388851\ldots .
 \end{aligned}
\]
均小于1。所以该 LYM 路线不能与覆盖冲突，且越到高阶方向贡献越小；本轮
没有从 containment-antichain 得到新的排除。这也是一个“尝试过但无效”的
明确边界：需要在 LYM 之外加入模式位置、共享 \(A_i\) 或 SCAL 信息，单纯方向
反链不足以反常。

## 7. 结论、量词与证据标签

* **[proved] 新全 \(n\) 定理（3.6）–（3.7）：** 对每个最小维
  \(n\ge13\) 的 singleton-free 4-admissible \(Q_n\) 覆盖、每个坐标
  \(i\)，有 \(L_i\ge(q_i-4(i-1)-\tau_i(n))_+\)，并给出通过坐标 \(i\) 的
  高元盒子/方向同一下界。证明只使用最小性、4-admissibility、
  pair 方向至多4盒和残余盒支配 \(Q_{n-1}\)；**不依赖 \(P(12,4)\) 真假，
  不依赖 SCAL、求解器或额外猜测。** 量词是“若最小维覆盖存在，则……”。
* **[proved] 严格改进：** 对 \(i<n\)，新的非过载切片上界
  \(4(i-1)+\tau_i(n)\) 严格小于旧式 \(4(n-1)\)。但在 \(n=13\) 正截断后
  只重现 \(L_{13}\ge1\)，没有排除 \(n=13\)；不能声称解决主问题。
* **[proved] LYM 边界（6.2）：** 压缩覆盖的匹配方向逐点反链给出
  (6.2)，但在已知数值上全饱和上界远小于1，故不能产生矛盾。
* **[proved] 无 SCAL/容量冲突：** 上面下界与容量-SCAL 方向一致，没有推出
  不可能性；如果未来要配合 SCAL，需要上界或新的共享位置约束，而非继续
  数盒子。
* **[open]** \(P(12,4)\)；一般 \(Q_{13}\) 的 singleton-free 4-覆盖；
  最小维数究竟为 13 还是更大；以及 \(n=13\) 是否有新排除。
* **精确检查：** `.work/theory_structure/residual_slack.py` 生成前 45 个
  从 7 开始的素数，形成 \(q_i=p_i-4\)，逐项验证
  \(U_i(n)=4(i-1)+\tau_i(n)\)、\(O_i\ge O_i^{old}\)、\(n=13,14,20\) 的
  \(O\) 向量、高元计数总和，以及 (6.2) 的全饱和上界；输出保存在
  `.work/theory_structure/residual_slack.out`。

**没有新的 P12 依赖或归约结论。** 上一份
`REPORT.md` 的 P12 条件定理仍在；本轮 `REPORT_general.md` 的结果只针对
一般最小维覆盖，且不改变主状态或 P12 状态。
