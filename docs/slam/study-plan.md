---
title: 课程计划与学习轨迹
description: 按原课堂讲次查找合并后的笔记，保留加课、调整和整理记录。
icon: clock-rotate-left
course: Robot Perception & SLAM
status: organized
---

# 课程计划与学习轨迹

[SLAM 学习路线](README.md)按问题组织阅读。这里保留课堂讲次和笔记的对应关系。Part I–IV 有 34 篇正文，Part V 有 14 篇专题，另有五份回顾与自测。篇数记录整理情况，个人复习进度另计。

## 为什么以前会从第 18 章跳到第 24 章？

前两部分把相邻讲次整理成了 18 篇笔记，第三部分却沿用原课堂的第 24 讲。原第 19 讲与第 18 讲一起讨论[可观测性与信息强度](probabilistic/observability.md)，第 20–23 讲分别是线性化、EKF、UKF 和非高斯滤波。中间没有漏课。

下表和正文的 `chapter` 字段统一用**原课堂讲次**。如果手上是旧目录，Part I 的第 1–7 篇、Part II 的第 8–18 篇，按下方各组从上往下读即可。

## 课堂讲次对照

### Part I · 机器人基础

| 原讲次 | 整理后的笔记 |
| --- | --- |
| 1 | [机器人系统的信息流](foundations/robot-systems.md) |
| 2 | [里程计与定位漂移](foundations/odometry-and-drift.md) |
| 3–4 | [观测、Belief 与位置分布](foundations/observation-and-belief.md) |
| 5 | [贝叶斯更新的直觉](foundations/bayesian-thinking.md) |
| 5.5 | [状态与时间连续性](foundations/state-and-time.md) |
| 6 | [从状态到模型](foundations/modeling.md) |
| 7–8 | [预测、校正与融合权重](foundations/prediction-and-correction.md) |
| 回顾 | [Part I 回顾与自测](foundations/summary.md) |

### Part II · 概率状态估计

| 原讲次 | 整理后的笔记 |
| --- | --- |
| 9–10 | [信息与不确定性](probabilistic/information.md) |
| 11 | [观测可信度与残差](probabilistic/observation-validation.md) |
| 11.5–12 | [从 Data 到 Constraint](probabilistic/constraints.md) |
| 13–14 | [从最佳估计到 Gaussian Belief](probabilistic/gaussian.md) |
| 15 | [Bayes Filter](probabilistic/bayes-filter.md) |
| 16–17 | [Kalman Filter 与位置速度模型](probabilistic/kalman-filter.md) |
| 18–19 | [可观测性与信息强度](probabilistic/observability.md) |
| 20 | [Jacobian 与线性化](probabilistic/jacobian.md) |
| 21 | [Extended Kalman Filter](probabilistic/ekf.md) |
| 22 | [Unscented Kalman Filter](probabilistic/ukf.md) |
| 23 | [非 Gaussian 滤波与方法选择](probabilistic/non-gaussian-filters.md) |
| 回顾 | [Part II 回顾与自测](probabilistic/summary.md) |

### Part III · 空间状态估计

| 原讲次 | 整理后的笔记 |
| --- | --- |
| 24 | [坐标系与坐标变换](spatial/coordinate-frames.md) |
| 25–26 | [二维旋转与 SE(2)](spatial/se2.md) |
| 27–29 | [三维旋转、四元数与 SE(3)](spatial/se3.md) |
| 30 | [坐标系约定与变换调试](spatial/transform-debugging.md) |
| 31 | [SE(3) 上的位姿不确定性](spatial/pose-uncertainty.md) |
| 32–33 | [运动模型与传感器观测模型](spatial/robot-motion-models.md) |
| 34–35 | [已知地图定位与数据关联](spatial/localization.md) |
| 36 | [扫描匹配与 ICP](spatial/scan-matching-icp.md) |
| 回顾 | [Part III 回顾与自测](spatial/summary.md) |

### Part IV · 建图与 SLAM

| 原讲次 | 整理后的笔记 |
| --- | --- |
| 37 | [SLAM 问题定义](mapping/slam-formulation.md) |
| 38 | [Landmark SLAM 与 EKF-SLAM](mapping/ekf-slam.md) |
| 39 | [可观测性与 Gauge Freedom](mapping/gauge-freedom.md) |
| 40–41 | [Visual SLAM 前端与关键帧](mapping/visual-frontend.md) |
| 42–44 | [非线性最小二乘、BA 与因子图](mapping/factor-graphs.md) |
| 45–46 | [位姿图与回环校正](mapping/loop-closure.md) |
| 47 | [视觉／激光惯性状态估计](mapping/visual-lidar-inertial.md) |
| 48 | [现代 SLAM 流程与系统设计](mapping/modern-slam-pipeline.md) |
| 回顾 | [Part IV 回顾与自测](mapping/summary.md) |

### Part V · 现代机器人智能

| 原讲次 | 选读专题 |
| --- | --- |
| 49 | [地图表示与任务导向地图](intelligence/map-representation.md) |
| 50 | [概率占据与距离场](intelligence/occupancy-and-distance-field.md) |
| 51 | [稠密建图与三维重建](intelligence/dense-mapping.md) |
| 52 | [Semantic SLAM](intelligence/semantic-slam.md) |
| 53 | [Dynamic SLAM](intelligence/dynamic-slam.md) |
| 54 | [Learning-Based SLAM](intelligence/learning-based-slam.md) |
| 55 | [Neural Implicit 与 NeRF](intelligence/neural-implicit-nerf.md) |
| 56 | [3D Gaussian Splatting](intelligence/gaussian-splatting.md) |
| 57 | [神经与高斯 SLAM](intelligence/neural-gaussian-slam.md) |
| 58 | [World Model](intelligence/world-model.md) |
| 59 | [Spatial World Model](intelligence/spatial-world-model.md) |
| 60 | [Embodied AI](intelligence/embodied-ai.md) |
| 61 | [Learning-Based Robot Intelligence](intelligence/learning-based-robot-intelligence.md) |
| 62 | [统一框架](intelligence/unified-framework.md) |
| 回顾 | [Part V 回顾与自测](intelligence/summary.md) |

## 实际调整记录

- 课堂问答引出了第 5.5 讲和第 11.5 讲，分别补充时间连续性和数据怎样变成约束。第 18–19 讲合在一起讨论可观测性和信息强度。
- 坐标系原计划放在第二周，实际延后到 Part III。视觉与激光惯性里程计（VIO/LIO）从 Part V 提前到 Part IV 第 47 讲。
- 2026-12-15 整理 Part I–IV 的课堂实录，合并相邻重复章，精简坐标变换与定位的叙述，把第 48 讲整理为系统设计总结。
- 2026-12-16 收录 Part V。地图、语义与动态、场景表示、预测与行动可以按兴趣分组阅读。

## 后续选题

- **几何 SLAM 工程**。从标定、鲁棒前端和大规模地图选一个问题，追踪其误差如何影响[路径跟踪](../robotics/control/tracking.md)。
- **空间感知与地图**。用占据、ESDF 和语义地图研究动态环境中的[通行判断与导航](../robotics/planning/README.md)。
- **具身智能与机器人学习**。从世界模型、VLA、仿真迁移到[任务评价](../robotics/autonomy/README.md)。

[跨领域练习](../robotics/README.md)提供串联上述问题的具体任务。每阶段沿用原来的整理方式，保留章节笔记、回顾、知识地图、课表调整、可独立整理的概念标记，以及带折叠答案的思考题。
