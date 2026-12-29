---
title: Part IV · 建图与 SLAM
description: 从一条回到起点的轨迹，理解联合估计、回环校正和实时系统设计。
icon: map
---

# Part IV · 建图与 SLAM

[Part III](../spatial/README.md) 里，柱子在地图上的位置已知。现在这根柱子也是机器人刚刚画进去的。再次看见它时，怎么判断是车走偏了，还是柱子画偏了？

## 哪些量需要一起估计？

- [SLAM 问题定义](slam-formulation.md)把轨迹和地图写成联合估计问题。
- [Landmark SLAM 与 EKF-SLAM](ekf-slam.md)用联合协方差解释一次观测怎样同时修正车和地标。
- [可观测性与 Gauge Freedom](gauge-freedom.md)追问把整张图连同轨迹一起平移后，哪些测量会变化。

## 重回起点，一条观测能改变多长的轨迹？

- [视觉前端与关键帧](visual-frontend.md)从图像中建立几何约束。
- [非线性最小二乘、BA 与因子图](factor-graphs.md)把残差写成优化问题，沿着高斯–牛顿与 Schur 消元推到求解。
- [位姿图与回环校正](loop-closure.md)检查一对看起来相似的地点，何时能成为图里的一条边。

## 哪些计算需要跟上每一帧？

[视觉／激光惯性状态估计](visual-lidar-inertial.md)把高频 IMU 读数压缩成因子。[现代 SLAM 流程与系统设计](modern-slam-pipeline.md)再把局部跟踪与全局优化放到不同的时间尺度上。

[Part IV 回顾与自测](summary.md)收束基础主线。接下来可以从 [Part V](../intelligence/README.md) 选一个地图专题，或直接看[导航怎样使用地图](../../robotics/planning/README.md)。
