---
title: Part V · 现代机器人智能
description: 从任务出发，选读地图表示、动态环境、神经场景或行动决策。
icon: layer-group
---

# Part V · 现代机器人智能

[Part IV](../mapping/README.md) 讨论怎样估计一张地图。现在换个问法，机器人下一步要从地图里查什么？下面四组可以分别选读。组内按顺序看，沿用原课堂的讲次。

## 49–51 · 车能穿过这扇门吗？

先用[任务导向地图](map-representation.md)分清表示、估计与查询，再读[概率占据与距离场](occupancy-and-distance-field.md)，区分占据判断、表面融合和距离查询。[稠密建图与三维重建](dense-mapping.md)继续追踪多帧深度怎样融成一张可维护的表面地图。

想做导航，读完距离场就能试算[窄门净空](../../robotics/planning/collision.md)。

## 52–54 · 椅子搬走后，旧位置还算障碍吗？

[Semantic SLAM](semantic-slam.md)把类别和实例跨帧关联起来。[Dynamic SLAM](dynamic-slam.md)区分物体运动与机器人运动。[Learning-Based SLAM](learning-based-slam.md)再讨论网络输出怎样接入几何估计，哪些结果需要验证。

## 55–57 · 能渲染新视角，就能用来定位吗？

比较 [NeRF 的隐式场与体渲染](neural-implicit-nerf.md)和 [3D Gaussian Splatting 的投影与合成](gaussian-splatting.md)，再读[神经与高斯 SLAM](neural-gaussian-slam.md)，看渲染误差怎样参与跟踪和建图。

## 58–61 · 如果换一个动作，接下来会怎样？

[世界模型](world-model.md)预测执行动作后的变化，[空间世界模型](spatial-world-model.md)维护暂时看不见的物体。[具身智能](embodied-ai.md)把估计与行动连成闭环，[学习式机器人智能](learning-based-robot-intelligence.md)比较显式估计、策略和 VLA 的分工。

想继续看动作怎样学出来，转到[机器人学习](../../robotics/autonomy/README.md)。想看路径被挡住后如何调整，转到[动态重规划](../../robotics/planning/replanning.md)。

## 62 · 回到同一组问题

选一个刚读过的方法，用[统一框架](unified-framework.md)说明它维护什么状态、接收哪些观测、怎样更新、能回答什么问题。再用 [Part V 回顾与自测](summary.md)检查能否说清它的适用条件。
