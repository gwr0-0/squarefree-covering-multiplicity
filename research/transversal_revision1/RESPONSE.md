# 对独立审稿的复核与修订记录

2026-12-24。仅在新目录写入，原证明、审稿、作者程序及仓库检查点均未改动。

## 版本与证据

核对了原审稿的 39 项交付清单、原研究目录和第二篇修订稿的清单、审稿日志中列出的所有输入。四个独立核查程序均基于存档版本重跑，标准输出与原日志逐字节一致。仓库核心检查通过，仅覆盖既有仓库检查点。

| 被审文件 | SHA-256 |
|---|---|
| TRANSVERSAL.md | eb055aa4fd14eab2cfd3ddac736218ad156172ed180eea937a7faeb16fd9d980 |
| two_sided.tex | 79beabf57fb6ab8f08f5a4e61c24dceb9c2b483956d10f8d3a432fd3129b1443 |
| RATIO_LIMIT.md | bd96621896ce4c0326f241d49aed6e65e04b789d716cb78491c7b5dcd583722f |
| rough_coverings.tex | b4055a9954a3672022a9795efed1238b81f4b7f08dc4dcb6d75d44f111b10725 |

## 保留的结论与修订

1. [有向分割证明](notes/ORIENTED.md) 保留 $13/(50n)$、$n\ge60000$ 和原有论证。显式写出 $L_{i\to j}\dot\cup L_{j\to i}^{\mathsf T}=E_{ij}$。反向求和交换哑指标，使两笔 $D$ 支出恰好拼成 $w_iw_jD_{ij}(E_{ij})/n$，由 $w_i/n$ 的预算控制。$O_i$ 只在截断使用。按临界密度的上确界定义，等号处存在性蕴涵临界密度上界，反向需要额外理由。“等价”已改成单向推论。末段阈值 55912 的复核通过，保留原稿的整阈值以便逐项对照。
2. [加权禁盒引理](notes/WEIGHTED.md) 单列定义与完整证明，保留 $-\Delta$，注明其渐近消去方式。$a_z\ge1$ 只在 $G$ 中要求。正文算术结论不依赖原附录。新增第 4 节为本次推导，未经过该轮独立审查。
3. [固定延拓比障碍](notes/RATIO_LIMIT.md) 单列算术输入、未覆盖构造、误差的统一性与候选位置的解码要求。每个 $u$ 可用不同系统。降序构造未成功意味着每步保留列表均非空。$d>\log 2$ 排除固定 $a_p=1$ 的这一策略，端点未定。它不限制实际极值。
4. [旧证明检查](checks/oriented.py) 加入断言保护，明确报告用实际最大禁配质量检查的 622 个 good 实例。没有把任何小样本当作一般引理证明。

## 对审稿报告的三处更正

### 1. Nagy 构造的误差阶

用审稿存档中的 Nagy 构造 5.1、Csikvári–Nagy 推论 4.5、Wang 定理 1 和 2、Wanless–Wood 推论 10、Groenland 等定理 3 对照了定理范围。没有重做外部全网查新，未确认绝对优先权。Wang 的完全二部图结果不能直接用于完全图。

Nagy 构造的禁配密度满足 $\eta_2=1$ 和 $\eta_n=\eta_{n-1}(1-\eta_n)^2$。取倒数相减给
\[
 \eta_n^{-1}=2n-3-\sum_{j=3}^n\eta_j
 =2n-\tfrac12\log n+O(1).
\]
第二步先用增量大于 1 得 $\eta_n=O(1/n)$，再代回得 $\eta_n=1/(2n)+O(\log n/n^2)$，该误差可求和。于是
\[
 C_n\le n\eta_n=\tfrac12+\tfrac{\log n}{8n}+O(1/n).
\]
该递推本身不足以给出报告中 $C_n\le1/2+O(1/n)$ 的断言。真实 $C_n$ 是否满足更强上界，不能由这一计算否定。极限上界 $1/2$ 保留。

### 2. 加权引理的松弛量

审稿推导的 $c\le\alpha(1-\alpha)$ 要求零松弛或可忽略的松弛。原引理允许 $\varepsilon>0$。[正松弛推论](notes/WEIGHTED.md#4-正松弛下的直接应用) 用原概率测度乘以 2、$a_z=1$、$t=4c/n$、$\varepsilon=4c-1$、$C=2,b=0,\kappa=1$，推出 $c=0.253$、$n\ge10000$ 时所有延拓比至少为 $1/2$。同一代入在 $c=0.26$ 时无法产生矛盾。故“最多恢复 $1/4$”的范围必须收窄。并未证明所有可能的引理应用均达不到 $0.26$。[常数复算](checks/scale.py) 使用精确有理数。

### 3. 非平凡换测度的样本计数

独立审稿的加权程序在事后统计 $A_y$ 是否随底层赋值变化时，要求通过每个禁盒的成员测试，实际应对每个盒排除全部坐标同时命中的情形。原循环还可能检查与 $y$ 无关的盒。修正副本按完整可行性重新插入，并逐行核对
\[
 P_{S-z}|_K(\omega)\, Z(S-z)=P_K(\omega) A_y(\omega) Z(K).
\]
640 个完整实例中非平凡换测度的数量从 411 更正为 **590**。原有 61,887 次计数断言不变。额外核对 $B_*$ 自身的上界也全部通过。原来的断言计数器不包含新增的原生断言。

完全图审稿程序中统计的边际变化也用恢复质量重算，2,679 次检查中 2,556 次非平凡，样本中两种统计无差异。全部 241,524 次原计数断言通过。2,679 次包含 1,646 次穷举得到的 good 检查、611 次固定密度复查、1 次专项星形检查和 421 次较大随机检查，含重复输入。

[加权补丁](checks/weighted_deletion_verify.patch) 与 [完全图补丁](checks/transversal_verify.patch) 不覆盖原文件。以下复现需要同一仓库的原审稿目录，在本修订目录运行。独立主稿包不需要这些补丁。

~~~sh
mkdir -p tmp/replay
for p in weighted_deletion_verify transversal_verify
do
  patch -s -o "tmp/replay/$p.py" "../transversal_referee/independent_checks/$p.py" < "checks/$p.patch"
  python3 -B "tmp/replay/$p.py" > "tmp/replay/$p.txt"
  cmp "tmp/replay/$p.txt" "checks/$p.txt"
done
python3 -B checks/oriented.py
python3 -B checks/scale.py
~~~

## 审查后另立的新稿

独立主稿包中的 *Pair densities and independent transversals of complete graphs* 给出 $x/2=0.2718445063\ldots$ 的全 $n\ge2$ 计数定理。其归纳量是单删除概率之和，使用两个端点的联合标量不等式。原审稿的 $0.26031$ 仅为对原粗估计的 [numerical] 参数搜索，对这里的新归纳量没有约束。新稿不调用旧证明、加权引理或算术障碍。三者已分开保存。本次没有新增对 $r^*_\infty(7)$ 的数值结论。
