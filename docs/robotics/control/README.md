---
title: 运动控制
description: 从编码器读数一路算到转弯、限速和停车。
icon: sliders
course: Robotics
part: 运动控制
chapter: 概览
chapter_type: overview
status: organized
---

# 运动控制

送物车沿[规划路线](../planning/trajectory.md)左转。右轮先碰到转速上限，只给右轮减速，车还会沿原来的弧线走吗？

## 两个反馈回路

[差速运动模型](../../slam/spatial/robot-motion-models.md)用轮速预测位姿。跟踪路径时要反过来，从目标转弯半径推算左右轮速。熟悉电机和 PID 可以直接读第 3 课。

- [第 1 课 · 电机、减速器与编码器](actuators.md)　从车速算到电机转速，再用编码器计数反查轮速。
- [第 2 课 · 轮速反馈与离散 PID](feedback.md)　内环用轮速误差调节驱动，看看读数晚一拍为什么会振荡。
- [第 3 课 · 路径跟踪与限速](tracking.md)　外环用估计位姿修正转弯幅度。手算差速车的 Pure Pursuit，再对照汽车的 Stanley 转向。

<details>
<summary>前三课共用的底盘参数和坐标约定</summary>

轮半径 r 为 0.05 m，轮距 b 为 0.30 m。车体坐标原点在轮轴中点，x 轴指向车头，y 轴指向左侧，左转角速度为正。两轮均以使车前进的方向为正转方向。参数只用于纸笔计算和仿真。

</details>

## 什么时候需要换控制方法

- [第 4 课 · 从 LQR 到 LQG](optimal.md)　衡量纠偏和动作的代价，再接入[卡尔曼滤波](../../slam/probabilistic/kalman-filter.md)估计的状态。
- [第 5 课 · MPC 与非线性预测控制](mpc.md)　距停车线只剩 20 cm，能再巡航一个周期吗？
- [第 6 课 · 鲁棒控制与自适应控制](uncertainty.md)　换了负载，怎样检查原来的反馈增益还能不能用？

## 阶段练习

命令两轮都以 8 rad/s 转动。回放中两个编码器换算出的轮速都是 8 rad/s，持续 2 秒。外部相机却报告小车只直行了 0.64 m。先算差距，再决定看哪份日志。

<details>
<summary>参考答案</summary>

纯滚动模型推得每秒 0.40 m，2 秒应走 0.80 m，实际观测少了 0.16 m。先核对相机与编码器的起止时刻、距离尺度和每圈计数。若均可信，再比较不同地面上的独立位移测量，检查打滑和有效轮径。此时轮速误差已经为零，只调轮速增益无法纠正车身位移的偏差。

</details>

如果编码器和相机对不上，回查[里程计的假设](../../slam/foundations/odometry-and-drift.md)和[时间同步](../../slam/spatial/transform-debugging.md)。换成接触任务，见[机器人操作](../applications/README.md)。

**从故事切入**　[N01 · 同一杯水，拿远一点怎么更费劲？](../../journey/motion/dynamics/torque.md) · [O01 · 把油门固定住，车速为什么还在变？](../../journey/motion/feedback/load.md)
