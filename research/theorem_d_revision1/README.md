# Multiplicity in covering systems with large prime factors

**Revision 1 · 2026-12-24**　英文研究稿与中文审稿回复，供本地复核。

[论文 PDF](output/pdf/rough_coverings.pdf) · [LaTeX 源码](rough_coverings.tex) · [逐项回复及审稿勘误](RESPONSE.md) · [源文件差异](revision.patch)

研究有限整数覆盖，允许重叠，每个模数大于 1 且所有素因子至少为素数 \(p\)。\(R\) 是所需的最小统一模数重复上限。三种模型依次允许任意模数、平方自由模数，以及由 \([p,2p]\) 中一个或两个不同素数组成的模数。

**主结论。** 对三种模型，\(p-R(p)=(p/\log p)(\log\log p+O(1))\)。将节省量除以 \(p/\log p\) 再减去 \(\log\log p\) 后，下极限至少为 \(\gamma-1\)，上极限至多为 \(\gamma\)。单独的列表构造与其全排列优化都在此尺度达到 \(\gamma-1\)。三个模型各自最优值的归一化极限仍待确定。

第 2–3 页补入了对 Balister–Walker Mackay 参数的精确转换和变环时不一致的例子。这一段在旧版审稿后加入。投稿前仍需独立复核新段落并查新。本包不包含外部论文或原始审稿档案。

## 复现

在本文件所在目录执行以下命令。测试使用 Python 3.11 以上的标准库，本机复核版本为 3.15.3。保留断言，不使用优化模式。

```sh
shasum -a 256 -c SHA256SUMS
python3 -B checks/replay.py
```

- 前三个脚本及输出逐字节保留自被审研究稿。`checks.py --scan` 的小素数覆盖检查遍历整个周期，另有浮点表。`order_checks.py` 检查给定递推的排列及实数松弛。`rounding_checks.py` 检查截断、素数幂和权重代数，文件首行的公式号 (11) 应读作 (12)。
- [confirm.py](checks/confirm.py) 独立实现补充测试，说明见 [回复第 4 节](RESPONSE.md)。四个程序的预期输出各存于同名 `.txt`。`replay.py` 按字节比较输出，含浮点诊断。跨平台的浮点末位或随机流差异需结合打印的差异判断。
- 有限测试只覆盖程序列出的实例。主定理使用书面推导。项目根目录的 `python3 scripts/verify_core.py` 验证既有检查点，不验证本稿。

如需重排 PDF，可用 Tectonic 和已缓存的 TeX 资源在另一个输出目录运行。本机使用 Tectonic 0.17.0。重排时创建时间等元数据可能改变，清单记录的是所附 PDF。

```sh
mkdir -p build
tectonic --untrusted --only-cached --outdir build rough_coverings.tex
```

`revision.patch` 以旧稿 TeX 为基准。若需核对补丁，在另一个空目录放置名为 `rough_coverings.tex` 的旧稿副本，执行 `patch -p1 -o rebuilt.tex < /path/to/revision.patch`，将结果与本版源码比较。复核本版所有数学内容和四个程序无需旧稿。

本包未经过正式同行评审，未对外提交。它不决定 \(r^*_\infty(7)\)，也不处理官方 Erdős–Selfridge 问题的解答。
