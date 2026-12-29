---
title: Part V · 现代机器人智能
description: 从任务导向地图走到语义动态 SLAM、神经场景表示、世界模型与具身智能。
icon: book-open
---

# Part V · 现代机器人智能

承接 [Part IV](../mapping/README.md) 的建图与系统设计。地图成为可选择的任务表示之后，继续扩展语义与动态、可微场景表示，以及面向行动的世界模型与具身智能。

## 学习主线

地图表示 → 占据与距离场 → 稠密重建 → 语义 / 动态 / 学习式 SLAM → NeRF / 3DGS / 神经 SLAM → World Model → Embodied AI → 统一框架。

## 章节目录

| 章节 | 阅读主题 | 本章解决的问题 |
| --- | --- | --- |
| Chapter 49 | [地图表示与任务导向地图](map-representation.md) | 表示、估计、查询怎样分开，任务怎样决定地图？ |
| Chapter 50 | [概率占据与距离场](occupancy-and-distance-field.md) | Occupancy、TSDF、ESDF 各服务什么？ |
| Chapter 51 | [稠密建图与三维重建](dense-mapping.md) | 深度怎样融成可维护表面？ |
| Chapter 52 | [Semantic SLAM](semantic-slam.md) | 跨帧语义与实例怎样进入持久状态？ |
| Chapter 53 | [Dynamic SLAM](dynamic-slam.md) | 静动态如何拆分，运动如何建模？ |
| Chapter 54 | [Learning-Based SLAM](learning-based-slam.md) | 网络输出怎样接回概率估计？ |
| Chapter 55 | [Neural Implicit 与 NeRF](neural-implicit-nerf.md) | 隐式场与体渲染解决什么？ |
| Chapter 56 | [3D Gaussian Splatting](gaussian-splatting.md) | Gaussian 原语如何投影与合成？ |
| Chapter 57 | [Neural 与 Gaussian Splatting SLAM](neural-gaussian-slam.md) | 可微观测怎样支持跟踪与建图？ |
| Chapter 58 | [World Model](world-model.md) | 行动条件下如何预测未来状态？ |
| Chapter 59 | [Spatial World Model](spatial-world-model.md) | 空间记忆与对象持续性如何维护？ |
| Chapter 60 | [Embodied AI](embodied-ai.md) | 估计与决策怎样形成闭环？ |
| Chapter 61 | [Learning-Based Robot Intelligence](learning-based-robot-intelligence.md) | 策略、VLA 与显式估计如何分工？ |
| Chapter 62 | [统一框架](unified-framework.md) | 怎样用同一问题语言串起全课程？ |
| 阶段总结 | [Part V 回顾与自测](summary.md) | 串起主线，并完成综合自测。 |

## 四个小节

- Chapter 49–51：地图与环境表示
- Chapter 52–54：智能 SLAM
- Chapter 55–57：现代场景表示
- Chapter 58–62：World Model、Embodied AI 与课程收束

## 阅读建议

先用 Representation / Estimation / Query 看地图，再用 State / Observation / Model / Update 看语义、动态与神经表示，最后把预测和行动接回闭环。公式连同假设一起读；论文以代表性工作为主，不追求穷举最新结果。

整套 SLAM 入门路线到此收束。继续深入可选[动态重规划](../../robotics/planning/replanning.md)、[用地图规划运动](../../robotics/planning/README.md)或[机器人学习](../../robotics/autonomy/README.md)。
