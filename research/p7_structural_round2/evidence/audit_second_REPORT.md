> **Archive note (2026-12-28).** This is a historical working report.
> Statements below that P(12,4) is open or untouched describe its state when
> the report was written. The final robust-only exclusion is recorded in
> [`STATUS.md`](../../../STATUS.md#s12) and
> [`research/rstar7_p12_exclusion/REPORT.md`](../../rstar7_p12_exclusion/REPORT.md).

# 敌意审计：跨 pair 矩阵耦合 / 高元支撑传播 / 残余并集容量，及一元投影 Hall 定理

*独立审计子代理 `audit-theory-round2`，2026-12-28。只读 tracked / 被测 scratch 文件；
所有笔记与新脚本只写 `.work/audit_theory_round2/`。未修改任何被测文件，未 commit/push。
工作目录 `.`。*

审计对象：

- `.work/theory_residual_coupling/REPORT.md` + `coupling_checks.py/.out`；
- `.work/theory_univariate_hall/REPORT.md` + 全部相关脚本/JSON。

## 0. 结论摘要

**没有发现两条理论的数学错误或数值错误；没有新的覆盖排除；主状态不变。**
两项报告的主要定理、精确优化、292-box 标定都可复算通过。需要修的是若干文字、记号与
证据描述，详见 §4。判定如下：

| 项目 | 判定 | 核心依据 |
|---|---|---|
| (A) Theorem M（pair 二部图耦合不改进 \(U_i\)） | **PASS** | 二部图引理正确；2517 张 \(\le4\) 边图复算通过；\(n=13,14,15,20,30\) 的显式 pair 图构造复算通过。 |
| (A) Theorem S（\(\sum H_i\) 下界） | **PASS** | 证明对任意最小维 singleton-free 覆盖成立，不需压缩/饱和/all-used；\(\delta(1)=2,\delta(2)=1\) 正确；\(n=13,14,15\) 紧性向量复算通过。 |
| (A) Theorem C（残余并集容量） | **PASS**（压缩假设必须保留） | 压缩覆盖下 \(A_i\) 覆盖每个残余盒的证明正确；\(C_i\) 精确值、局部配置并集体积、pair-only 容量全部复算通过。 |
| (A) 校准/紧性 | **PASS，需修文字** | 两个已接受见证的 \(L/O\) 向量独立解码一致；见 §4 的记号与证据小问题。 |
| (B) 一元投影负载定理（一般 cap-\(k\)、加权、Hall） | **PASS** | 引理 1/2、逐变量次数界、积分域论证、Hall 取整均正确。 |
| (B) \(n=13,14,20,50\) 精确最优 | **PASS** | \(n=13,14,20\) 用独立 min-cost-flow 精确复算；\(n=13\) 全 8178 方向也一致；\(n=50\) 完整重跑与记录逐行一致。是精确最优，不是启发式。 |
| (B) strictness support / 292-box / roof / PL / residual | **PASS** | 292 boxes、支持、all-used、containment、loads、容量、\(L_{13}=4\)、hole、roof 失败点、低负载 2-orientation 不存在，全部精确复核。 |

**主状态不变：** \(r_7^*(n)=5\ (5\le n\le12)\)、\(4\le r_\infty^*(7)\le5\)、\(r_\infty^*(7)\) `[open]`；
没有证明 \(Q_{13}\) 无覆盖，也没有构造 \(Q_{13}\) 覆盖。本报告不影响 \(P(12,4)\) 或任何进行中的浅表计算。

## 1. 实际运行与独立复算

所有复算输出都在本目录。关键命令：

```sh
python3 .work/theory_residual_coupling/coupling_checks.py
python3 .work/theory_univariate_hall/check_witnesses.py
python3 <audit_dir>/independent_flow.py
python3 <audit_dir>/independent_flow_more.py
python3 <audit_dir>/independent_checks.py
python3 <audit_dir>/h_profile_support_verify.py
python3 .work/theory_univariate_hall/exact_optima.py --ns 50 --maxK 5 \
        --save <audit_dir>/audit_exact_optima_n50.json
```

- `coupling_checks.rerun.out` 与报告脚本输出一致；末尾 `ALL CHECKS PASS`。
- `check_witnesses.rerun.out`：四个已接受见证全部通过两个计数检验。
- `exact_optima.rerun.out`：\(n=13,14\) 的 \(W_I,W_R\) 与记录完全一致。
- `exact_optima_n50.rerun.out`：\(n=50\) 重跑完成，关键行与 `exact_optima_n50.out` **逐行相同**。
- `independent_flow.py/.out`：自写整数 min-cost-flow，先在 \(n=4\) 上对 2048 个方向和暴力枚举校准
  （值 358 相等），再对 \(n=13\) 全 8178 个方向（不只是截断）求两个最优。
- `independent_flow_more.py/.out`：\(n=14\)（\(K=3\)）、\(n=20\)（\(K=4\)）独立复算，与报告一致。
- `independent_checks.py/.out`：独立复算 \(O\)、\(H\)-紧性向量、\(C_i\)、并集体积、292-box、
  roof、支持、精确最优的支撑权重、见证 \(L/O\)。
- `h_profile_support_verify.py/.out`：额外的 \(n=13\) \(H=(1,1,0,\dots,1)\) 支持级相容性见证。

被测目录在审计期间没有被写入（`find -newermt` 检查为空；`git status` 与开始时相同，
只有审计开始前就存在的四个根目录 `.log/.exit` 未跟踪文件）。本审计没有运行
`verify_boxes.py` 的写 hole 分支；所有被测 JSON 均按只读处理。

---

## 2. 报告 (A) 的审计细节

### 2.1 Theorem M：二部图耦合不改进 \(U_i\)

**证明本身正确。** 固定 pair \(\{i,j\}\)（\(i<j\)），四个盒子给出简单二部图（同一 pattern
不会重复；最小覆盖可删重复盒，故可假设简单）。残余引理的两端阈值为

\[
t_{ij}=q_j-q_{j-1}+1,\qquad t_{ji}=1.
\]

每行度数 \(\le4\)，所以较早端点只有 twin gap（\(q_j-q_{j-1}=2\)）时阈值 3 才可能达到；
较晚端点阈值 1，所有非空列都强。记 \(r_3\) 为度数 \(\ge3\) 的行数、\(s\) 为非空列数，
则 \(r_3+s\le1+4=5\) 是平凡且紧的。报告和脚本的 2517 张 \(\le4\) 边图枚举（我们重跑）
确认 \(\max(r_3+s)=5\)、\(\max r_3=1\)、\(\max s=4\)、\((1,4)\) 可达。

**关键的“同时可达”是非平凡部分，检查通过。** `build_pair_realization` 给每个坐标准备
\(4(i-1)+\tau_i(n)\) 个 slot（每个较早 pair 四个、每个较晚 twin 一个），循环赋值使
每个四元组内值互异、并集大小正好为 \(\min(q_i,U_i)\)；再对每个 pair 组装四条边：
较晚端点四个列互异；twin pair 在较早端点用一行三边 + 另一行一边，得到
\((r_3,s)=(1,4)\)；非 twin pair 四行不产生度数 \(\ge3\) 的行。脚本逐项断言每个坐标的
强值并集大小等于 \(\min(q_i,U_i)\)。我们重跑 \(n=13,14,15,20,30\)，全部 `PASS`，并且
代码里的每 pair 四边、四列互异、twin 行度数 3 的断言都过。

**结论文字：** “图约束不能降低逐坐标 \(U_i\)，且最大向量可在 pair-slot 松弛内同时达到”
成立。需要注意 \(r_3+s\le5\) 本身只是两端分开预算 \(1+4\) 的同一个数；报告没有把它误称为
更强的不等式，并明确把“同时可达”作为实质内容，表述是准确的。该构造**不是覆盖**，报告
也反复声明。无 FAIL。

### 2.2 Theorem S：\(\sum H_i\) 下界的量词、计数与压缩问题

**证明正确，且确实对“任意最小维 singleton-free 4-admissible 覆盖”成立，不需压缩、
向下饱和或 all-used。** 证明只用了审计后的 (1.2)
\[
H_i\ge L_i\ge O_i=(q_i-U_i(n))_+ ,
\]
而 (1.2) 的证明（`.work/audit_structure_theorem/REPORT.md` §1.5）只用最小性、
4-admissibility、pair 预算和“过载 \(\Rightarrow\) 高元命中”，不需要 Lemma O 的反向或压缩。
因此 Theorem S 的量词是安全的：对每个最小维覆盖，先得 \(H_i\ge O_i\)；对 \(i\in P\)
取一个高元盒子；再做 \(p=1,2\) 的分类。

**计数没有重复/同坐标重复的漏洞。** \(H_i\) 是“不同 \(i\)-值”数；一个高元盒子在方向
\(S\) 的每个坐标上只命中一个值，所以对每个 \(i\in S\) 有 \(H_i\ge1\)。证明只在下列位置把
额外坐标计入：

- \(p=1\)，\(P=\{i\}\)：所取高元方向含 \(i\) 和至少两个别的坐标，这两个坐标都不在 \(P\)，
  故 \(\sum H\ge H_i+2\ge O_i+2\)。
- \(p=2\)，\(P=\{i,j\}\)，有盒子同时含 \(i,j\)：第三坐标 \(k\notin P\)，得
  \(\sum H\ge O_i+O_j+1\)。
- \(p=2\)，没有盒子同时含 \(i,j\)：含 \(i\) 的高元盒避开 \(j\)，方向至少再含两个坐标，
  都不在 \(P\)，得 \(\sum H\ge O_i+O_j+2\)。
- \(p=0\) 或 \(p\ge3\)：逐坐标。

所有“额外”坐标都在 \(P\) 外，那里基线 \(O_k=0\)；即使同一个高元盒子的多个值相同、或
不同盒子在同一坐标重复命中，也只是让 \(H\) 更大，不会破坏下界。证明没有把一个盒子的
多个坐标值误算成多个同坐标值。\(\delta(1)=2,\delta(2)=1\) 正确；\(p=2\) 时这里只证明
下界 1（有同时含两点的盒子时），\(\delta(2)=2\) 一般不对；报告没有声称更大。

**紧性向量：** 我们独立验证了三个向量
\[
(13):\ H_1=H_2=H_{13}=1;\quad
(14):\ H_1=H_{13}=1,\ H_{14}=3;\quad
(15):\ H_1=1,\ H_{14}=2,\ H_{15}=1
\]
都满足 \(H_i\ge O_i\)、\(\sum H=\sum O+\delta\)、以及
\(N_i=q_i-H_i\le\min(q_i,U_i(n))\)。这些是**逐坐标松弛**的紧性例子，不是覆盖；报告在
§3.4 的标题和末句把它限定为“至少不能仅靠覆盖条件 + 逐坐标松弛提高”，这一限定是必要
且基本准确的。

**额外的协调检查（本审计新增，不是原报告声称）：** 对 \(n=13\) 的
\(H=(1,1,0,\dots,0,1)\)，我们进一步用 CP-SAT 做 support-level 可行性搜索（辅助，
`h_profile_compatibility.py`），找到一个 **47 方向** support：46 个 pair 方向 +
三元方向 \(\{1,2,13\}\)；三元方向只取 1 个盒子，pair 方向各 4 个盒子。独立精确检查
（`h_profile_support_verify.py`）确认：

- 三元方向的三个 pair 子集 \(\{1,2\},\{1,13\},\{2,13\}\) 都在 support 内（向下饱和）；
- 所有坐标的 all-used 盒计数 \(4D_i^{\mathrm{pair}}+\mathbf1_{i\in T}\ge q_i\) 成立；
- 存在整数 assignment 把全部 47 个方向匹配到容量 \(c_i=\lfloor(q_i-1)/4\rfloor\)
  内（maxflow 47/47；一组 loads 为 \((0,1,2,3,3,4,6,5,4,3,4,5,7)\le c\)）。

这比原报告只检查 \(N_i\le U_i\) 更强：它说明该 \(H\)-向量甚至在 support-level 的
all-used 盒计数和 Hall-negation 下也没有立即矛盾。**它不是覆盖，未构造具体 patterns，
也未检查 containment / roof / 2-orientation**；所以它只支持“该向量不排除”的结论，
不改变主状态。该 support 与脚本在审计目录中，可复核。

**两点必要的限定（不是错误，但建议在文字中写清）：**

1. 若额外采用 `.work/b13_normalform` 的**完整饱和**（每个已用方向都恰好 4 个不同盒），
   则一个三元方向的 4 个不同 pattern 至少给出 \(H_1+H_2+H_{13}\ge5\)
   （四元组模式数 \(\prod d_i\ge4\) 迫使 \(\sum d_i\ge5\)），所以
   \(H=(1,1,0,\dots,1)\) 在该更强正规形下不可实现。但 `alln_compression` 的最小盒压缩
   正规形 Lemma NF 只要求每个已用方向 \(S\) 的**非空真子集** \(T\subset S\) 有四盒，
   不要求 \(S\) 自己有四盒；最大值方向可以只有 1/3/2 个盒子。因此该 profile 与报告实际
   使用的“向下饱和”压缩正规形在 support-level 仍相容。建议 §3.4 明确：“紧性只相对于 (1.2) 的逐坐标
   松弛（以及最大方向可少于 4 盒的向下饱和正规形）；在完整 4 盒/方向饱和下不可实现。”
2. §3.2 说脚本核对了 \(n=16,\dots,120\) 的 \(P\) 都至少有三个坐标；`coupling_checks.py`
   实际只断言 `support_delta(O)==0`，而 `support_delta` 对 \(P=\varnothing\) 也返回 0，
   并没有区分 \(|P|=0\) 与 \(|P|\ge3\)。**数学断言本身是对的**：我们独立算了
   \(n=16,\dots,120\)，实际最小 \(|P|=3\)（在 \(n=16\)，\(P=\{14,15,16\}\)），之后都
   \(\ge3\)；脚本的断言应补成 `sum(v>0 for v in O) >= 3`，或至少报告文字改成“脚本核对
   \(\delta=0\)，另独立核对 \(|P|\ge3\)”。这是一个证据描述小问题，不是数值错误。

**\(\delta(p)\) 对压缩/饱和/all-used 的依赖：** 定理证明不依赖三者中的任何一个；
(1.2) 对任意最小维覆盖成立。唯一需要注意的是上述“更强完整饱和下不可实现”的紧性
限定，而那不是定理成立条件，也不影响排除性结论。

### 2.3 Theorem C：残余并集容量

**证明正确，但必须保留“压缩最小覆盖”的假设。** 对非过载切片 \(a\)，Lemma O 的
“高元命中 \(\Rightarrow\) 过载”只用压缩（向下饱和）正规形；因此非过载切片没有含 \(i\)
的高元盒。切片族 4-admissible；删去 pair 盒产生的 singleton 投影（及其命中的
\(U_{i,j}(a)\)）后，剩下的正好是避开 \(i\) 的盒子 \(A_i\)，它覆盖残余盒
\[
R_{i,a}=\prod_{j=1}^{n-1}\bigl([\tilde q^{(i)}_j]\setminus U_{i,j}(a)\bigr)
\]
（逐坐标保序重标号后是边长为 \(\tilde q^{(i)}_j-c_{i,j}(a)\) 的盒）。于是
\[
\mu\!\left(\bigcup_{a\ \mathrm{nonover}}R_{i,a}\right)
\le \mu\!\left(\bigcup_{B\in A_i}B\right)
\le \sum_{B\in A_i}\mu(B)\le C_i.
\]
这里“并集”只用一次 \(A_i\) 的容量界，是正确的；不需要对每个切片分别乘切片数。\(A_i\)
是 singleton-free、每方向至多 4 盒的 tail family。若没有压缩，\(A_i\) 不一定覆盖残余盒，
定理的结论可以失败；报告明确把 Theorem C 限于压缩覆盖，这是对的。

**精确数值复核：**

- \(C_1(13)=\frac{30951598436548}{34742890257075}=0.8908757506219579\ldots\)；
- \(C_1(14)=\frac{33166503453488}{34742890257075}=0.9546270678137958\ldots\)；
- 我们的独立计算确认 \(n=13,14\) 只有 \(i=1\) 有 \(C_i<1\)，\(n=15\) 没有 \(C_i<1\)。
  \(n\ge15\) 后所有 \(C_i>1\) 的单调性论证正确：对固定 \(i\le15\) 添加 tail 坐标只增加
  \(C_i(n)\)；对 \(i>15\)，tail 包含 \(q_1,\dots,q_{15}\) 中的足够坐标（例如包含
  \(i=1,n=15\) 的 tail \(q_2,\dots,q_{15}\)），故 \(C_i(n)\ge C_1(15)>1\)。

**局部 \(L_1=0\) 配置复核通过。** 表中每个 pair 的四行度数之和为 4，四列互异；
\(n=13\) 三个切片的 twin 见证分别存在（行 0 用 \(j=11\)；行 1 用 \(j=5\) 或 \(j=8\)；
行 2 用 \(j=3\)），都满足阈值 3。三个残余盒的并集体积按二维容斥计算：

\[
n=13:\ \frac{88527211}{123787755}=0.715153215276\ldots<C_1(13),
\]
\[
n=14:\ \frac{959374553}{1361665305}=0.704559739811\ldots<C_1(14).
\]

我们独立算得相同的精确分数；pair-only 容量也分别为
\[
\frac{39963332161112}{53225639956125}=0.750828589267\ldots,\quad
\frac{5141822604533768}{6440302434691125}=0.798382165539\ldots,
\]
均大于并集体积。并集体积的容斥计算用到了三个切片在每个坐标上的 \(U_{i,j}(a)\) 两两不交；
在该行度数集中配置中确实成立（每个 pair 的四个盒子全落在同一个 \(a\)-切片，其他切片为
空），因此容斥公式 \(1-(c_a+c_b)/q_j\) 等是正确的。

**结论边界：** 该局部配置不是覆盖；报告把它明确称为“pair-slot 局部数据”，并只说
Theorem C 的容量条件“在这个松弛层面完全相容”，措辞是诚实的。它不能推出
\(L_1\ge1\) 或强片损失；也没有排除任何一般覆盖。此处无 FAIL。报告文字列出的 twin 见证
不是穷尽的（行 1 还有 \(j=8\)），但只列出一个有效见证并不构成错误。

### 2.4 SCAL / 原始容量 / 校准

**Proposition K 的单调性方向正确。** 若 \(s\le\tilde q\) 逐坐标，同一 schedule \(c\le s\)
下 \(c_i/s_i\ge c_i/\tilde q_i\)，\(K_{j-1}\) 随机支配；且
\((4(2^x-1)/s_j-(1-1/c_j))_+\) 对 \(x\) 非减、对 \(s_j\) 非增，所以
\(U(s,c)\ge U(\tilde q,c)\)。因此残余盒上若某个 schedule 给出 \(U(s,c)<1\)，则同一
schedule 已排除原 tail box。原始容量和对称分数 LP 负载的单调性同理。未见漏洞。

**与两个已接受见证的校准独立复核通过：**

- \(p=5,r=3,n=8\)：用 artifact 中的 CRT 剩余（mod \(P_i\)）独立解码，高元命中向量
  \[
  L=(2,4,8,10,14,16,20,23),\quad \sum L=97;
  \]
  广义残余
  \[
  O^{(3)}=(0,0,0,0,1,1,2,5),\quad \sum O=9,\ |P|=4,\ \delta=0.
  \]
- \(p=7,r=5,n=5\)：用混合进制自由盒编码独立解码，
  \[
  L=(2,5,8,7,12),\quad \sum L=34,\qquad O^{(5)}=(0,0,0,0,0).
  \]

两条都与报告一致。注意报告 §6 把高元命中向量记作 \(L\)，而 §1.2 已把 \(L_i\) 定义为
“过载切片数”、把高元命中值数记为 \(H_i\)。在压缩覆盖中两者相等，数值没有错（且
`alln_compression` 原来也用 \(L\) 表示高元命中），但在同一篇报告里复用 \(L\) 容易混淆；
建议 §6 改用 \(H\)，或显式说明“此段的 \(L\) 是见证审计中的高元命中向量，即在压缩情形
与 \(L_i\)（过载切片数）一致”。同一跨报告记号问题也出现在 (B) 的 §5.3（那里用 \(L_i\)
表示高元命中值数，而 (A) 用 \(H_i\)）。这是**文字/记号问题，不是数值错误**。

另外，`coupling_checks.py` 末尾对 `n=13,14,15` 的 \(O\)-向量、\(n=16,\dots,120\) 的
\(\delta=0\) 以及两个见证的断言都真实通过；只是上面 §2.2 指出的 \(|P|\ge3\) 断言强度
问题，以及 §6 的 \(L/H\) 记号问题。未见其他数值错误。

---

## 3. 报告 (B) 的审计细节

### 3.1 一元投影定理、加权形式、Hall 形式、一般 cap-\(k\)

**定理 1 的证明正确，未发现反例。**

- 引理 1：\(g_T(t)=\prod_{v\in V_T(i(T))}(t-v)\) 非零、次数 \(\le r_T(i(T))\)；若
  \(V=\varnothing\) 取 1。注意 \(T\in\Delta\) 时 \(V\) 非空，但取 1 也不影响论证。
- 引理 2（逐变量 Grid Nullstellensatz）：若 \(P\ne0\) 且逐变量次数都低于 \(q_i\)，
  先固定 \(x_1,\dots,x_{n-1}\)，对 \(x_n\) 用 \(q_n\) 个根，再对系数归纳，得 \(P=0\)，
  矛盾。这里必须是**逐变量**次数，报告正确指出总次数版本不成立。
- 对任意映射 \(i(\cdot)\)，\(P=\prod_{T\in\Delta}g_T(x_{i(T)})\) 非零（多项式环是整环），
  且覆盖使每个 \(Q_n\) 点在某个 \(T\) 的投影值上，故 \(P\) 在该因子为零，从而在全网格为零。
  由引理 2，
  \[
  q_i\le\deg_{x_i}P\le\sum_{T:i(T)=i}\deg g_T\le\sum_{T:i(T)=i}r_T(i(T))
   \le\sum_{T:i(T)=i}b_T\le k m_i.
  \]
  量词是 \(\forall i(\cdot)\,\exists i\)，\(i\) 可以依赖 assignment；报告反复强调，
  没有把它写成“存在固定坐标在每个 assignment 中都过载”。正确。
- 加权形式 (W) 比 box-count 加权形式 (1.3) 强，因为 \(r_T(i)\le b_T\)；它也不只是
  support-level 条件。报告对“加权否定没有简单 subset-only Hall 等价”的说明正确。
- Hall 取整：\(k m_i<q_i\iff m_i\le\lfloor(q_i-1)/k\rfloor=:c_i^{(k)}\) 对整数
  \(m_i\) 成立。把每个坐标拆成 \(c_i^{(k)}\) 个 slot，方向 \(T\) 可匹配到任一 \(i\in T\)
  的 slot；Hall 条件为
  \[
  \forall X\subseteq\Delta:\ |X|\le\sum_{i\in N(X)}c_i^{(k)},
  \quad N(X)=\bigcup_{T\in X}T.
  \]
  故 cover 的逆否命题是存在 \(X\) 违反该不等式，即报告的 (H4)/(1.5)。这里 \(c_i\)
  用的是 \(\lfloor(q_i-1)/4\rfloor\)，**不是** \(q_i/4\)；若用 \(q_i/4\) 会丢掉整数取整
  （例如 \(q_i\equiv1\pmod4\) 时），报告在 §3 明确区分了整数/连续优化，是正确的。
- 一般 cap-\(k\)：证明对任意 \(k\ge1\) 成立；\(k=4\) 只是特例。加权形式也自动对一般
  \(k\) 成立。Hall 形式中的 \(c_i^{(k)}\) 取整正确。

**1.5 中 (PL) 与 (H4) 互不蕴含的例子逻辑正确：**
单 pair \(T=\{1,2\}\) 在 \(Q=(3,3)\) 上一元容量 \(c=(0,0)\)，不存在低负载 assignment
（(H4) 成立），但 2-orientation 取 \(R(T)=\{1,2\}\) 得 loads \((1,1)\)，\(2<3\)，故
(PL) 的否定成立。反向，整数 strictness support \(B\) 满足 (PL)（我们重跑
`two_orientation_check.py`：maxflow 101<146），但存在 loads \(=c\) 的一元 assignment
（(H4) 的否定），故 (H4) 不蕴含 (PL)。正确。

### 3.2 精确最优：matroid greedy 的完备性、截断与独立复核

**结论：\(W_I\) 和 \(W_R\) 都是精确最优，不是启发式。**

**(I) 整数容量问题。** 对方向 \(T\) 取 \(x_T\in\{0,1\}\)、并把每个选中的方向恰好分给
一个端点 \(i\in T\)；容量 \(c_i=\lfloor(q_i-1)/4\rfloor\)。可行 support 是
“把方向匹配到坐标 slot”的 transversal matroid 的独立集。正权整数的最大权独立集在
matroid 上由按权降序的贪心 + 增广路独立性判定给出最大权 basis；`exact_optima.py`
的实现正是这个，并用 `Fraction` 比较权重。我们逐行检查了 `MultiMatcher.try_add` 的
增广路逻辑：失败时不改匹配、成功后维护每个 slot 一个元素，未发现实现错误。
`exact_optima.py` 同时用整数网络（源 \(\to T\) cap 1，\(T\to i\) cap 1，\(i\to t\)
cap \(c_i\)）的积分性说明 LP 最优可取整数；报告把 (I) 称为“整数容量 LP”并称网络矩阵
整数，是正确的。

**截断证书。** 代码只枚举大小 \(\le K\) 的方向，检查两件事：(a) 已达到
`copies == target = sum c_i`；(b) 未枚举方向的最大可能权重
\[
w_{\rm tail}=\frac1{q_1q_2\cdots q_{K+1}} < \min\{\text{已选方向的权重}\}.
\]
若这两条成立，则贪心在到达满秩时所有已选方向的权重都 \(>w_{\rm tail}\)，而未枚举的
更大方向权重 \(\le w_{\rm tail}\)，故完整的 ground set 上贪心在此之前已经结束，截断
不改变最优值。对 \(n=13,14,20,50\)，报告表中的 \(K=3,3,4,5\) 与 `tail<min_selected`
均成立；代码的 `find_truncation` 对每个问题实际检查这两个条件，而不是只硬编码。
**有一个小文字问题：** \(n=13\) 表中“所选 basis 最小权重 \(=1/1813\)”是整数
\(W_I\) 的 basis 最小值；\(W_R\) 的 rational-capacity basis 最小权重是 \(1/1911\)
（方向 \((11,13)\)）。二者都大于 tail \(1/2457\)，所以两个截断证书都有效；但表中只列
一个数，准确说法应为“整数 basis \(1/1813\)；rational multiset basis \(1/1911\)；
两者都 \(>1/2457\)”。\(n=14,20,50\) 两种最优的最小权重恰好分别为
\(1/2145,1/4503,1/41475\)，表值无此歧义。**这是表格措辞问题，不是计算错误。**

**(R) 连续容量松弛。** 原 LP
\[
0\le x_T\le1,\quad \sum_{i\in T}y_{T,i}=x_T,\quad
4\sum_{T\ni i}y_{T,i}\le q_i,\quad y_{T,i}\ge0
\]
缩放 \(x'=4x,y'=4y\) 后是源 \(\to T\) cap 4、\(T\to i\) cap 4、\(i\to t\) cap \(q_i\)
的 max-cost flow；整数容量流的最优解可取整数，等价于每个方向四份副本的 transversal
matroid basis；故 \(W_R=\frac14\) 最大权 basis。代码的 `mult=4` matroid greedy 正确。
报告把它与整数问题区分开，没有把连续值冒充整数值，正确。

**独立复算证据（本审计）：**

- 自写整数 min-cost flow（Python 整数、`Fraction` 权重），以
  \(M-\frac L{Q_T}\) 为非负费用（\(L=\prod q_i\)），先对 \(n=4\) 暴力校准，再对
  \(n=13\) **全部 8178 个方向**求解。结果：
  \[
  W_I(13)=\frac{232349258055163}{585482039517375}=0.396851213824925\ldots,\quad
  W_R(13)=\frac{975063299389447}{2341928158069500}=0.416350645099725\ldots.
  \]
  全方向与 \(K=3\) 截断结果相同。
- \(n=14\)：独立 flow（\(K=3\)）得
  \[
  W_I=\frac{2676238856367722}{6440302434691125},\quad
  W_R=\frac{2804072945080052}{6440302434691125},
  \]
  与报告一致。
- \(n=20\)：独立 flow（\(K=4\)）得
  \[
  W_I=\frac{14983139762788011751}{29174860132864070625},\quad
  W_R=\frac{2948524473940232525803}{5517290216237183133750},
  \]
  与报告一致。
- \(n=50\)：完整重跑 `exact_optima.py --ns 50 --maxK 5`，两个最优、C、copies、gap
  均与记录逐行一致；截断证书 tail \(1/700245<\min 1/41475\) 成立。

因此“\(W_I(13)=0.396851\ldots\) 是精确整数最优”与“连续值 \(0.41635\ldots\) 是正确
连续松弛但非整数问题答案”均成立。报告 §3.3 的“binary support 只对连续 \(q_i/4\)
可行、对整数 \(c_i\) 不可行”的 74 方向例子（加入 \((1,2,3)\)，maxflow \(296=4\cdot74\)，
但 \(\sum c=73\)）也是正确的；该例子只用来说明不能省掉 floor/整数 y，不是覆盖。

### 3.3 strictness support、\(\Delta^\star\)、292-box、roof、PL、residual

**整数 strictness support \(B\):** 73 方向 \(=C\)，66 pairs + 7 triples；assignment
loads 恰为 \(c=(0,1,2,3,3,4,6,6,8,9,9,10,12)\)；\(W=W_I\)；\(4W>1\)。它还满足
向下封闭（B 实际是 downset；这一点报告未强调，但为真；`allused_support.json` 才是
非 downset）。它在坐标 11,12,13 的度数 9,10,12 低于 \(\lceil q_i/4\rceil=10,11,13\)，
故不满足 all-used 必要度数；报告 §4.1 的描述正确。交换
加入 \((11,12,13)\)、删去 \((6,8)\) 得到 `allused_support.json`（65 pairs + 8 triples，
loads 仍为 \(c\)，度数满足 all-used，但非 downset）；我们逐项核对了交换、度数、
loads、W。

**\(\Delta^\star\):** 73 方向，68 pairs + 5 triples；向下封闭；loads \(=c\)；
度数 \((17,17,12,11,10,11,11,9,9,10,10,11,13)\ge\lceil q_i/4\rceil\)；
\(W=231779786402413/585482039517375=0.39587855947464\ldots\)，
\(4W=1.583514237898562\ldots>1\)；至少一个高元方向含 13。全部通过
`verify_support.py` 和我们的独立检查。

**292-box family:** `boxes_avoid_allused_n13.json`：

- 292 boxes = 73 方向 \(\times\) 4；每方向恰有 4 个**不同** patterns；support 正是
  \(\Delta^\star\)（68 pairs + 5 triples），向下封闭；
- all-used：每个坐标的每个值至少被一个含该坐标的盒子命中（逐坐标独立检查通过）；
- containment avoidance：任何 used triple 的 pattern 投影到任一 used pair 子方向，
  都不等于该 pair 的四个 patterns 之一；由于 support 只有 pairs/triples，且同向
  patterns 互异、pair 之间/ triple 之间同大小，覆盖了全部可能的包含关系；
- assignment loads \(=c\)，即 Hall-negation；其具体 boxes 当然只在 support 内；
- \(W=231779786402413/585482039517375\)，\(4W>1\)；
- 高元命中值数 \(L=(2,4,0,0,0,0,0,0,4,4,4,4,4)\)，尤其 \(L_{13}=4\ge1\)；
- 显式 hole \((2,3,0,0,10,0,4,0,12,7,14,31,20)\) 与 JSON 中存的一致，且对全部
  292 个盒子逐点检查未被覆盖；
- 低负载 2-orientation 不存在：`two_orientation_check.py` 对 \(\Delta^\star\)
  maxflow 103<146（对 \(B\) 101，对 `allused_support` 102，均 146 需求）；
- roof：分离坐标 13 后 \(A=240\) boxes、\(G=4\) 个投影（方向 \((1,2)\)），
  \(A\cup G\) 每方向最多 8 盒（方向 \((1,2)\) 取满 8），但点
  \(y=(1,3,2,3,3,1,2,3,2,9,9,5)\in Q_{12}\) 在 \(A\)、\(G\)、\(A\cup G\) 中重数均为 0；
  即 roof 的“\(A\cup G\) covers \(Q_{12}\)”结论对该**非覆盖**标定失败。

**这说明什么：** 该 family 是一个非覆盖，且同时满足容量 \(>1\)、向下饱和（在其 73
方向 downset 上每个已用方向 4 盒，比最小盒压缩正规形更强）、all-used、containment
avoidance、残余 \(L_{13}\ge1\)、Hall-negation、无低负载 2-orientation；它只违反真正的
覆盖性（有 hole）和 roof 的全局覆盖结论。因此这些局部/结构条件单独或联合都不能推出
覆盖矛盾；报告 §4 的边界陈述是诚实且正确的。

**文字限定：** §4.3 把该 family 的性质称为“压缩饱和”。准确的区分是：最小盒压缩正规形
（alln_compression Lemma NF）只强制每个已用方向的**真子集**饱和，最大值方向可有不足
4 盒；这个 292-box family 在每个已用方向都放了 4 盒，是**在所用 downset 上的完整饱和**，
是比最小盒压缩更强的条件。它作为标定完全有效（更强的条件仍相容，更有说服力），但建议
不要把它等同于“任意最小覆盖的压缩正规形”，以免读者误以为每个最小覆盖都有 4 盒/最大
方向。

### 3.4 已接受见证的一致性

`check_witnesses.py` 重跑通过。四个见证的计数检验（括号内为报告表中通过的值）：

| witness | cap | 方向数 | \(\sum\lfloor(q_i-1)/k\rfloor\) | 非 singleton 盒数 | \(\sum(q_i-1)\) |
|---|---:|---:|---:|---:|---:|
| \(p=5,r=3,n=8\) | 3 | 247 | 29 | 741 | 92 |
| \(p=7,r=5,n=5\) | 5 | 17 | 6 | 84 | 37 |
| \(p=11,r=7,n=9\) | 7 | 340 | 18 | 1848 | 149 |
| \(p=11,r=8,n=4\) | 8 | 11 | 2 | 61 | 24 |

方向数 \(>\sum c\) 或总盒数 \(>\sum(q_i-1)\) 都是加权/平坦一元定理的充分过载条件；
全部通过。我们独立解码了两个关键见证的高元 \(L\) 和广义 \(O\)（见 §2.4），与报告一致。
**注意：** \(p=7,r=5\) 等见证不是 4-admissible，报告明确使用一般 cap-\(k\)，没有把
cap-4 计数的“通过”当作 4-admissible 证据；这一点处理正确。\(p=5,r=3\) 见证确实也是
4-admissible，报告套 cap-4 得到 \(247>19\)，也正确。

### 3.5 导入的 2-orientation LP 数值

报告 §1.5/§5.1 使用的
\[
0.158212581016945\ldots,\qquad 0.162277474853083\ldots
\]
来自 `.work/theory_algebra/REPORT.md` 和 `.work/audit_structure_theorem/REPORT.md`，
是已接受的 `[numerical]` LP 上界加精确尾项；本审计**没有重新运行 HiGHS** 去求解它们。
我们核对了引用的后项算术和“容量 \(>1/4\) 的 support 自动满足 (PL)”的逻辑：若
\(\sum b_T/Q_T>1\)、\(b_T\le4\)，则 \(\sum1/Q_T>1/4\)，而允许低负载 2-orientation 的
support 总权重上界小于 \(1/4\)，故 (PL) 成立。这个逻辑正确；新报告的 292-box family
也直接通过 `two_orientation_check.py` 验证了 (PL)，与导入结论一致。此项目属于**导入
数值，非本轮独立重算**，仅作范围说明。

---

## 4. 需要修的文字/证据（均为非致命）

按优先级排列：

1. **`theory_residual_coupling/REPORT.md` §6 的 \(L/H\) 记号冲突。** §1.2 定义
   \(L_i=\) 过载切片数、\(H_i=\) 高元命中值数；§6 又把高元命中向量写成 \(L\)。
   在压缩覆盖中 \(L_i=H_i\)，所以数值无错，但建议 §6 改用 \(H\)，或显式注明
   “此段 \(L\) 沿用 `alln_compression` 的高元命中记号”。同时与 (B) §5.3 的 \(L_i\)
   记号统一：建议所有地方用 \(H_i\) 表示高元命中值数，用 \(L_i\) 表示过载切片数。
2. **`theory_residual_coupling` §3.2 对 \(n=16,\dots,120\) 的证据描述。**
   `coupling_checks.py` 只断言 `support_delta(O)==0`；它不能区分 \(|P|=0\) 与
   \(|P|\ge3\)。数学断言已独立核实为真（实际最小 \(|P|=3\)，\(n=16\)）。建议脚本改为
   显式断言 `sum(v>0 for v in O) >= 3`，或报告文字改为“脚本核对 \(\delta=0\)；
   另行独立核对 \(|P|\ge3\)”。
3. **`theory_univariate_hall` §3.2 表的 \(n=13\) 最小权重。** 表列 \(1/1813\) 是整数
   \(W_I\) basis 的最小权重；\(W_R\) 的 rational multiset basis 最小权重为 \(1/1911\)。
   两者都大于 tail \(1/2457\)，两个截断证书都成立，但建议表加一列或注释区分，避免
   读者把它当成两个最优共同的最小值。
4. **`theory_univariate_hall` §4.3 的“压缩饱和”用词。** 该 292-box family 是在其
   73 方向 downset 上每方向 4 盒的**完整饱和**，比最小盒压缩正规形（只强制真子集
   饱和）更强。建议改成“在所用 downset 上完全饱和（比最小盒压缩正规形更强）”，并
   说明这仍是合法标定。
5. **`theory_residual_coupling` §3.4 的紧性限定。** 建议补一句：该 \(H\)-向量与
   (1.2) 的逐坐标松弛及“最大方向可少于 4 盒”的向下饱和压缩相容（support-level
   已有一个 47 方向见证，box patterns 未构造）；若额外
   要求每个已用方向 4 个**不同**盒，则 \(n=13\) 的 \(H_1=H_2=H_{13}=1\) 不可实现
   （单个三元方向 4 个不同 pattern 迫使 \(H_1+H_2+H_{13}\ge5\)）。这是紧性范围的
   明确化，不改变 Theorem S 的成立，也不构成新的排除。
6. **小项：** §4.3 的 twin 见证列举行 1 只写了 \(j=5\)，实际 \(j=8\) 也满足；不影响
   结论。建议写成“例如 \(j=5\)（另有 \(j=8\)）”。
7. **（可选）** `theory_univariate_hall` §5.3 使用 \(L_i\) 表示高元命中值数，和 (A)
   的 \(H_i\) 不一致；若报告要保持跨报告一致，建议统一命名的脚注。

以上均不影响任何定理、数值、排除性结论或主状态。

## 5. 本审计没有独立重算/没有验证的部分

- (B) §1.5/§5.1 的 2-orientation LP 上界 \(0.15821258,0.16227747\)：未重跑 HiGHS；
  只检查了引用值、尾项算术与逻辑，并直接验证了 292-box family 的 (PL)。
- 292-box family 的 CP-SAT **最优性**没有用于任何数学断言；我们只验证了显式 JSON
  的全部性质。CP-SAT 搜索本身的完备性不在本审计范围。
- \(H=(1,1,0,\dots,1)\) 的辅助 47 方向 support 只做到 support-level 的向下饱和、
  all-used 盒计数和 Hall assignment；**没有构造具体 box patterns**，没有检查
  containment / 2-orientation / roof。它不是覆盖，也不声称能成为覆盖。
- 任何 \(n\ge13\) 的覆盖存在性、\(P(12,4)\)、\(r_\infty^*(7)\) 均未触及；主状态不变。

## 6. 最终判定

- `.work/theory_residual_coupling/REPORT.md`：**PASS**（Theorem M/S/C、数值与局部配置
  正确；只需 §4 所列文字/证据小修）。
- `.work/theory_univariate_hall/REPORT.md`：**PASS**（定理、Hall、一般 cap-\(k\)、精确
  最优、292-box、roof/PL 标定均正确；只需 §4 所列文字/表格小修）。
- **未发现 FAIL，未发现反例；没有新的覆盖排除或构造。**
