---
description: 通过 SLAM 理解机器人如何定位和建图，通过送物与抓取学习规划、控制和任务验证。
icon: house
layout:
  width: default
  title:
    visible: true
  description:
    visible: true
  tableOfContents:
    visible: false
  outline:
    visible: false
  pagination:
    visible: false
  metadata:
    visible: true
  tags:
    visible: true
  actions:
    visible: true
  anchors:
    visible: false
---

# 机器人学习笔记

![Robotics Notes：感知、状态与几何](.gitbook/assets/robotics-cover.svg)

## 五个学习方向

<table data-view="cards"><thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead><tbody><tr><td><strong>定位与建图 · SLAM</strong></td><td>从传感器读数估计位姿与地图。</td><td><a href="slam/README.md">定位与建图 · SLAM</a></td></tr><tr><td><strong>导航</strong></td><td>从最短路到扫地机器人的全屋覆盖。</td><td><a href="robotics/planning/README.md">导航</a></td></tr><tr><td><strong>机器人操作</strong></td><td>从抓取规划到指间操作与移动取放。</td><td><a href="robotics/applications/README.md">机器人操作</a></td></tr><tr><td><strong>运动控制</strong></td><td>从路径跟踪到最优控制与 MPC。</td><td><a href="robotics/control/README.md">运动控制</a></td></tr><tr><td><strong>机器人学习</strong></td><td>从示范、奖励和世界模型学习动作。</td><td><a href="robotics/autonomy/README.md">机器人学习</a></td></tr></tbody></table>

已有定位经验，可以直接看[导航](robotics/planning/README.md)。先比较几种经典搜索算法，再看扫地机如何安排清扫、绕障和断点续扫。

[阅读指南](getting-started.md) · [按目标选读](roadmap.md) · [跨领域练习](robotics/README.md) · [术语与公式](reference/README.md)

## 关于这份笔记

这是持续修订的个人学习笔记。直觉解释会明确与公式推导区分；发现错误后会记录修订。使用公式时，请一并阅读其假设和适用条件。

[关于作者与笔记](about.md) · [更新记录](changelog.md) · [GitHub 源码](https://github.com/hyandnn/my-learning-notes) · [个人网站](https://hyandnn.github.io/)
