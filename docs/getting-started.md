---
description: 按主题查阅 Merci 的机器人自学笔记，或沿着已有课程顺序阅读。
icon: compass
---

# 阅读指南

这里是 Merci 的机器人自学记录。公开它，是为了督促自己持续学习，也方便有相同问题的人查阅。内容会随学习进度扩展，长期围绕机器人工程的完整技术栈展开。

从[首页](README.md)选择五个独立方向。已有机器人系统基础，可以跳过入门部分，直接看[经典搜索与清扫导航](robotics/planning/README.md)。

## 选择你的入口

| 你现在的情况 | 建议入口 |
| --- | --- |
| 对机器人各模块的关系还不熟悉 | [机器人系统的信息流](slam/foundations/robot-systems.md) |
| 想看懂机械臂或夹爪 | [抓取与摩擦](robotics/applications/grasp.md) |
| 想让小车走起来 | [运动控制](robotics/control/README.md) → [导航](robotics/planning/README.md) |
| 已有 SLAM 基础，想把定位结果用起来 | [全屋覆盖](robotics/planning/coverage.md) → [两米实验](robotics/delivery.md) |
| 想学任务决策、模仿学习或强化学习 | [机器人学习](robotics/autonomy/README.md) |
| 已做感知或图像处理，想理解定位与估计 | [观测、真实世界与 Belief](slam/foundations/observation-and-belief.md) |
| 对概率术语不熟悉 | [贝叶斯更新的直觉](slam/foundations/bayesian-thinking.md)，再读[例题](reference/bayes-worked-example.md) |
| 想回顾机器人基础与估计主线 | [Part I 回顾与自测](slam/foundations/summary.md) |
| 想学习概率滤波与非线性估计 | [Part II · 概率状态估计](slam/probabilistic/README.md) |
| 想理解坐标系、旋转和位姿 | [Part III · 空间状态估计](slam/spatial/README.md) |
| 想理解前端、建图、BA、图优化、回环与惯性融合 | [Part IV · 建图与 SLAM](slam/mapping/README.md) |
| 想理解语义／动态 SLAM、NeRF／3DGS、世界模型与具身智能 | [Part V · 现代机器人智能](slam/intelligence/README.md) |
| 想检查完整 SLAM 入门主线 | [Part V 回顾与自测](slam/intelligence/summary.md) |
| 正在查一个英文术语 | [术语表](reference/glossary.md) |

## 需要哪些基础

导航的图搜索只用加法与比较，轨迹部分用到速度积分。机器人操作默认熟悉静力学。运动控制可按需复习。

**SLAM**　Part I 主要建立直觉，理解坐标、速度、传感器和基础概率即可开始。贝叶斯例题会逐步定义符号，计算只需要乘除法。

Part II 的概率滤波、Part III 的空间几何与 Part IV 的优化会用到向量、矩阵、协方差、条件概率和导数。Part V 更多依赖表示选择与系统设计直觉，数学强度因章而异。需要时再补对应前置知识，并在[学习路线](roadmap.md)中查看进度。

## 每章怎么读

1. 先看本章目标与核心问题，明确它要解释什么。
2. 顺着正文理解关键关系，不必一开始就记住所有英文名称。
3. 回答章末任务，尽量写出自己的理由与适用条件。
4. 对照学习问答或展开参考答案，检查自己的解释。
5. 用本章小结检查概念，再进入下一章。

## 怎样判断自己理解了

能够复述定义只是第一步。更有用的检查是：换一个机器人或传感器，仍能说明状态是什么、观测是什么、模型假设是什么，以及信息不足时会发生什么。

遇到公式时，先解释每个符号，再代入数字。遇到流程图时，说明每条连线传递什么信息。

## 阅读约定

- **State**（状态）是模型中描述系统的变量；**Belief** 是我们对这些变量的概率描述。
- **Observation**（观测）是证据，其可信程度取决于传感器与观测模型。
- 直觉类章节里的“相信”“世界模型”等说法是教学表达，使用时应还原到具体数学对象。
- SLAM 保留原始课时编号。其余方向的编号只表示各自内部的推荐顺序。

[按目标选读](roadmap.md)
