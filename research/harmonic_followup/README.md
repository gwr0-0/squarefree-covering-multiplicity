# 调和归纳审稿复核及后续研究

- PROOF.md 给出新结果的完整数学证明，独立于审稿程序。
- check_constants.py 为代数端点和对数区间提供精确分数检查，输出见 constants.txt。
- check_finite.py 使用 designs.json 中的九组权重和原审稿人核对的合规系统数，独立枚举合规二元系统、子集与赋值。另有九组 9 至 11 部的指定图。程序核对避让概率、调和和、适用的逐部延拓比及空值插值导数，输出见 finite.txt。
- 后两项只核对有限计算。通用证明不使用浮点数、数值优化或求解器。主结论是新研究稿，待另一独立会话审查。
- 作者稿在 ../transversal_revision1/，原审稿在 ../harmonic_referee/。二者均保持原状。本文件夹中 REVIEW.md、replay.py、check_mutations.py 与 referee_fix.patch 用于本地审稿复核，未放入独立数学研究包。

## 复现数学核对

解压后从本目录运行。使用 Python 3.11 或更高版本的标准库，保留断言。

~~~sh
shasum -a 256 -c SHA256SUMS
python3 -B check_constants.py
python3 -B check_finite.py
~~~

本稿讨论完全图的逐对密度和独立横截集。没有改变素数盒覆盖的有限或无限维结论。
