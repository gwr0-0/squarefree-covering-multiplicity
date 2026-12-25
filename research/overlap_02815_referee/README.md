# .2815 固定版的独立会话审查

本目录保存针对[原稿](../overlap_02815/PROOF.md)的历史审查记录。请同时阅读[复核与勘误](../overlap_02815_followup/REVIEW.md)和[小修副本](../overlap_02815_followup/revision/README.md)。后续更强的常数和新增附注未在本次审查范围内。

- [主报告](REFEREE_REPORT.md) · [逐式审查](MATH_AUDIT.md) · [反例与更正](CORRECTIONS_AND_COUNTEREXAMPLES.md) · [二次核对](SUBAGENT_REVIEW.md)
- [计算复核](COMPUTATION_REPORT.md) · [审稿时的文献判断](LITERATURE_AND_PUBLICATION.md)。后者第 4 节的概率尺度比较已撤回，详见[更正](../literature_counts/BASELINES.md)第 3 节。新增公开材料见[扩展查新](../literature_github/REPORT.md)。

原审稿中的本机日志、解压副本和变异测试工作目录未归档。独立程序及固定证书保存在 [overlap_02815_followup](../overlap_02815_followup/)。在仓库根目录运行以下命令可复跑归档中的研究检查。

~~~sh
python3 -B scripts/verify_research.py --all
~~~

仅验证独立计数证书时，在 overlap_02815_followup 目录执行以下命令。务必使用验证参数，省略该参数的原程序会尝试在原审稿工作目录生成证书。

~~~sh
python3 -B independent_counting.py --verify independent_certificate.json
~~~
