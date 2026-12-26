# Prompt for a fresh session

Copy the following text into a session opened in this repository.

```text
请用中文协作。先运行 pwd、git remote -v、git status --short --branch，确认工作目录为 squarefree-covering-multiplicity。不要转入旧的 open-math-agents 仓库。

遵守 AGENTS.md，依次阅读 START_HERE.md、STATUS.md、OPEN_PROBLEMS.md、RETRACTIONS.md 和所选方向的证明或证书，再运行 python3 scripts/verify_core.py，确认末行 CHECKPOINT VERIFICATION: PASS。核心验证检查档案完整性及指定的平方自由覆盖计算。研究稿另有复现入口。

按用户当前指定的方向工作。未指定时优先研究 r*_infty(7) 等于 4 还是 5。一般 4-覆盖排除至维数 12，维数 13 起开放。forgoing-tree 的求解器结果仅限该子类。显式覆盖须逐点精确验证。这里没有解决官方 Erdős–Selfridge 或 Erdős #7 问题。

若研究独立横截集计数，先读 research/INDEX.md 和 research/strong_blockers_revision4/README.md，运行 python3 -B scripts/verify_research.py --counts。第三稿审查须与作者补查合读。区分论文的自足定理、依赖额外恢复比的推论和允许删部的结论。若研究大素因子覆盖，先看索引中的两份修订稿。全部登记程序用 python3 -B scripts/verify_research.py --all 重放。

先简报验证结果和第一步，再直接工作。按 README.md 使用证据标签。原始报告、证书及旧稿原样保留，新实验和大日志放入 .work/。修改受跟踪文件前后都运行核心验证，更新清单前先确认新增文件已被 Git 跟踪。未经本次任务明确授权，不提交、不推送、不公开未发布材料。
```
