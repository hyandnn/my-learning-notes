# Robotics Learning Notes

## 五个学习方向

- [定位与建图 · SLAM](docs/slam/README.md)　从传感器读数估计位姿与地图。
- [导航](docs/robotics/planning/README.md)　从最短路到扫地机器人的全屋覆盖。
- [机器人操作](docs/robotics/applications/README.md)　从抓取规划到指间操作与移动取放。
- [运动控制](docs/robotics/control/README.md)　从路径跟踪到最优控制与 MPC。
- [机器人学习](docs/robotics/autonomy/README.md)　从示范、奖励和世界模型学习动作。

[本地首页](docs/README.md) · [学习路线](docs/roadmap.md) · [术语与公式](docs/reference/README.md) · [本地实验](experiments/README.md) · [在线阅读已发布版本](https://roborock-1.gitbook.io/merci-robotics-notes/)

## 仓库结构

| 路径 | 用途 |
| --- | --- |
| `docs/` | 网站内容的唯一正文来源，首页与导航也在这里维护 |
| `drafts/` | 新增草稿与待整理内容 |
| `experiments/` | 与章节对应的实验代码、Notebook 与结果 |
| `.regulation/` | 公开内容与发布规则 |
| `templates/` | 新章节模板 |
| `scripts/` | 文档检查工具 |

GitBook 映射 `docs/`，目录由 `docs/SUMMARY.md` 控制。仓库独立维护，通过外部链接与私有知识库关联。

## 编辑与维护

日常流程：草稿 → 整理正文 → 分支 / PR → 文档检查与 GitBook 预览 → 合并 `main`。

```bash
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/check_docs.py
python3 -m unittest discover -s experiments -p 'test_*.py'
```

具体步骤见 [CONTRIBUTING.md](CONTRIBUTING.md)、[发布规则](.regulation/Publishing.md)和 [GitBook 接入说明](GITBOOK_SETUP.md)。

原 SLAM Part I–IV 于 2026-12-15 重构，Part V 于 2026-12-16 整理入库。阶段回顾、自测、[状态思维](docs/reference/state-thinking.md)和课程计划保留在原路径。变更见[更新记录](docs/changelog.md)。
