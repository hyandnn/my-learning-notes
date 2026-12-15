---
title: Part IV · 建图与 SLAM
description: 从轨迹与地图的联合估计走到图优化、回环、惯性融合和现代 SLAM 系统设计。
icon: book-open
---

# Part IV · 建图与 SLAM

承接 [Part III](../spatial/README.md) 的几何与定位。地图成为未知量之后，从联合状态和 EKF 的相关性走到稀疏优化与分层实时系统。原 Chapter 40–41、42–44、45–46 已分别合并为三章。

## 学习主线

联合状态 → 可观测性与基准 → 视觉前端与关键帧 → 非线性最小二乘、BA 与 Factor Graph → 位姿图与回环 → 惯性融合 → 系统设计。

## 章节目录

| 章节 | 阅读主题 | 本章解决的问题 |
| --- | --- | --- |
| Chapter 37 | [SLAM 问题定义](slam-formulation.md) | 怎样把轨迹与地图写成相互依赖的联合估计？ |
| Chapter 38 | [Landmark SLAM 与 EKF-SLAM](ekf-slam.md) | 联合协方差怎样把一次观测分给机器人和地图？ |
| Chapter 39 | [可观测性与 Gauge Freedom](gauge-freedom.md) | 哪些方向没有绝对信息，基准固定了什么？ |
| Chapter 40–41 | [Visual SLAM 前端与关键帧](visual-frontend.md) | 图像怎样变成几何约束，关键帧怎样控制规模？ |
| Chapter 42–44 | [非线性最小二乘、BA 与 Factor Graph](factor-graphs.md) | 残差怎样变成高斯–牛顿、Schur 消元和因子分解？ |
| Chapter 45–46 | [Pose Graph 与回环校正](loop-closure.md) | 相对位姿图怎样吸收经过验证的长程约束？ |
| Chapter 47 | [视觉／激光惯性状态估计](visual-lidar-inertial.md) | IMU 预积分怎样约束位姿、速度与 bias？ |
| Chapter 48 | [现代 SLAM 流程](modern-slam-pipeline.md) | 各模块怎样按时间尺度组成实时系统？ |
| 阶段总结 | [Part IV 回顾与自测](summary.md) | 串起主线，并完成综合自测。 |

## 阅读建议

先看状态里有什么、哪条测量提供哪个方向的信息，再看矩阵怎么解。Chapter 42–44 是后端的一条推导；Chapter 47 把可观测性、线性化和边缘化用到惯性因子上。公式连同假设和修订说明一起读。读完本部分后继续 [Part V · 现代机器人智能](../intelligence/README.md)。
