---
description: 从机器人基础、概率与空间几何，到建图、图优化和完整 SLAM 系统。
icon: route
---

# SLAM 学习路线

SLAM 将定位与建图放进同一个估计问题。为了理解它，这条学习路线先建立机器人系统的共同语言，再逐步引入不确定性、空间几何与完整 SLAM 系统。

| 阶段 | 核心问题 | 当前状态 |
| --- | --- | --- |
| [Part I · 机器人基础](foundations/README.md) | 机器人怎样根据传感器、模型和历史信息认识世界？ | 完成：7 篇章节与 1 篇总结 |
| [Part II · 概率状态估计](probabilistic/README.md) | 怎样表示与传播不确定性，并计算预测与校正？ | 完成：11 篇章节与 1 篇总结 |
| [Part III · 空间状态估计](spatial/README.md) | 怎样描述位置、姿态、坐标变换与空间观测？ | 完成：8 篇章节与 1 篇总结（几何/模型/定位已合并） |
| [Part IV · 建图与 SLAM](mapping/README.md) | 怎样联合估计轨迹与地图，并组织优化、回环与多传感器系统？ | 完成：8 篇章节与 1 篇总结（前端/后端/回环已合并） |
| [Part V · 现代机器人智能](intelligence/README.md) | 怎样扩展地图表示、语义动态、神经场景与具身行动闭环？ | 完成：14 篇章节与 1 篇总结 |

这条路线采用“先解释为什么，再推导怎么算”的顺序。章节编号随重构合并调整；以各 Part 目录与 `SUMMARY.md` 为准。整套 SLAM 入门路线到 Part V 收束。

第一次阅读，从[机器人系统的信息流](foundations/robot-systems.md)开始；已有相关基础，可以先做[阶段自测](foundations/summary.md)。

## 读完 SLAM 第一部分，你应当能回答

* 感知、定位、建图、规划和控制分别解决什么问题？
* 为什么观测不等于真实状态，为什么估计需要表达不确定性？
* 状态、Belief、模型与预测校正之间怎样衔接？
* 贝叶斯更新和 Kalman Gain 分别在解决什么问题？

## 把估计结果用起来

读完一个主题即可转到[跨领域练习](../robotics/README.md)，不必等五部分全部读完。

| 已经会做 | 接下来试一试 |
| --- | --- |
| 用里程计预测车的位置 | 在[两米送物实验](../robotics/delivery.md)中区分轮速正常与车身到达 |
| 建立占据地图与距离场 | 用[车身轮廓](../robotics/planning/collision.md)检查窄门 |
| 区分世界模型与策略 | 设计[任务失败恢复](../robotics/planning/tasks.md)与[验收指标](../robotics/autonomy/evaluation.md) |

完整进度与选读顺序见[学习路线与进度](../roadmap.md)。
