# 机器人学习笔记 · Robotics Notes

[在线阅读](https://oreo-family.gitbook.io/merci-robotics-notes/) · [按问题选读](docs/roadmap.md) · [查原课号](docs/slam/study-plan.md) · [术语与公式](docs/reference/README.md)

![双目小车沿轨迹观测地标](docs/.gitbook/assets/field-notes.webp)

## 一杯水的旅程

送水车终于停下。两只轮子都走了两米，车头离胶带却还有一个手掌那么远。谁算错了？

[从第一道停车题读起](docs/journey/start/system/drift.md)　·　[八卷导览](docs/journey/README.md)　·　[随手挑一篇](docs/journey/short.md)

- [卷一 · 小车醒了](docs/journey/start/README.md)　轮子转了两米，车还差一截
- [卷二 · 从像素到物体](docs/journey/perception/README.md)　看清了杯子，怎么还会抓空
- [卷三 · 我在哪里](docs/journey/location/README.md)　一条走廊，两个可能的自己
- [卷四 · 把世界画下来](docs/journey/mapping/README.md)　没有地图，第一面墙画在哪儿
- [卷五 · 让身体听话](docs/journey/motion/README.md)　碰得到杯子，为什么提不起来
- [卷六 · 从这里到那里](docs/journey/action/README.md)　穿过窄门，把杯子稳稳放下
- [卷七 · 让经验改变动作](docs/journey/learning/README.md)　示范都没撞，学出来却撞了
- [卷八 · 换一副身体，回到真实世界](docs/journey/field/README.md)　同一杯水，换一台机器来送

## 主线从 SLAM 开始

这份笔记记录我怎样从里程计和传感器读数，一步步学到定位、建图与回环校正。初读可以先猜猜[车轮转了两米，车到了吗？](docs/getting-started.md)

1. [机器人基础](docs/slam/foundations/README.md) → [概率状态估计](docs/slam/probabilistic/README.md)
2. [空间状态估计](docs/slam/spatial/README.md) → [建图与 SLAM](docs/slam/mapping/README.md)
3. [Part V 选读](docs/slam/intelligence/README.md)涵盖地图表示、动态场景、神经重建和世界模型，按需进入。

## 四个选读专题

| 想解决的问题 | 去哪里读 |
| --- | --- |
| 小车能否过门，扫地机怎样减少漏扫 | [导航](docs/robotics/planning/README.md) |
| 路径如何变成两侧车轮的指令 | [运动控制](docs/robotics/control/README.md) |
| 夹爪怎样接近杯子、抓稳再放下 | [机器人操作](docs/robotics/applications/README.md) |
| 怎样比较示范学习和强化学习的效果 | [机器人学习](docs/robotics/autonomy/README.md) |

专题是借助 AI 整理的扩展资料。收录情况和个人学习进度分开记录。

## 实验与查阅

- [跨领域练习](docs/robotics/README.md)把停车、漏扫和交付失败放回整个系统中排查。
- [两米停车实验](docs/robotics/delivery.md)可配合[本地脚本](experiments/README.md)复算。运行 `python3 experiments/delivery.py` 即可比较三种停车结果。
- [机器人技术简报](docs/briefings/README.md)可以按月回看。GitBook 提供站内阅读，GitHub 保留[逐日原稿](briefings/)。

## 维护笔记

`docs/` 是 GitBook 的正文来源，[目录](docs/SUMMARY.md)决定阅读顺序。原始材料放在 `drafts/`，已验证的实验与复现命令放在 `experiments/`。个人学习记录见 [SLAM 课程对照](docs/slam/study-plan.md)，网站变更见[更新记录](docs/changelog.md)。

新增章节从[模板](templates/README.md)开始，通过分支与 PR 合并。提交前运行以下检查。

```bash
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/check_docs.py
python3 -m unittest discover -s experiments -p 'test_*.py'
```

[维护步骤](CONTRIBUTING.md) · [发布规则](.regulation/Publishing.md) · [GitBook 接入说明](GITBOOK_SETUP.md)
