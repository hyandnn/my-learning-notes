---
description: 按移动导航、机械臂取放或任务学习选读，核对五个方向的覆盖范围与待验证项。
icon: list-check
---

# 学习路线与进度

## 按目标选一条短路线

| 目标 | 建议顺序 | 学到哪一步算过关 |
| --- | --- | --- |
| 第一次学机器人 | [系统信息流](slam/foundations/robot-systems.md) → [里程计漂移](slam/foundations/odometry-and-drift.md) → [运动控制](robotics/control/README.md) → [两米实验](robotics/delivery.md) | 解释为什么车轮转对了，车身仍少走 20 cm |
| 已学 SLAM，想做导航 | [已知地图定位](slam/spatial/localization.md) → [距离场](slam/intelligence/occupancy-and-distance-field.md) → [规划](robotics/planning/README.md) → [路径跟踪](robotics/control/tracking.md) → [回环校正](slam/mapping/loop-closure.md) | 既能判断能否通过窄门，也能定位回环后路径突变的原因 |
| 抓取与接触 | [夹持力](robotics/applications/grasp.md) → [柔顺放置](robotics/applications/compliance.md) → [指间重抓](robotics/applications/dexterity.md) | 判断接触能否产生所需的力与力矩 |
| 深入运动控制 | [几何跟踪](robotics/control/tracking.md) → [LQR 与 LQG](robotics/control/optimal.md) → [MPC](robotics/control/mpc.md) → [模型失配](robotics/control/uncertainty.md) | 判断何时需要显式约束，解释模型偏差怎样影响反馈 |
| 比较学习策略 | [具身智能](slam/intelligence/embodied-ai.md) → [任务恢复](robotics/planning/tasks.md) → [强化学习](robotics/autonomy/rl.md) → [动作序列策略](robotics/autonomy/policies.md) → [闭环评价](robotics/autonomy/evaluation.md) | 用相同场景和成功标准比较两套策略，解释一次失败 |

## 扫地机器人专项

[经典搜索](robotics/planning/search.md) → [动态重规划](robotics/planning/replanning.md) → [覆盖规划](robotics/planning/coverage.md) → [断点续扫](robotics/planning/vacuum.md)。读完后，试着解释同一台机器为什么会重复经过门口，却漏扫椅脚背面。

[两米停车实验](robotics/delivery.md)可独立复习打滑和反馈校正。

## SLAM · 从观测到地图

正文只在 `docs/` 维护。2026-12-15 已按学习笔记规则完成 Part I–IV 重构，2026-12-16 整理入库 Part V，SLAM 入门主线收束。

| 阶段 | 重构后内容 | 入口 |
| --- | --- | --- |
| Part I | 7 篇章节与 1 篇总结 | [机器人基础](slam/foundations/README.md) |
| Part II | 11 篇章节与 1 篇总结 | [概率状态估计](slam/probabilistic/README.md) |
| Part III | 8 篇章节与 1 篇总结 | [空间状态估计](slam/spatial/README.md) |
| Part IV | 8 篇章节与 1 篇总结 | [建图与 SLAM](slam/mapping/README.md) |
| Part V | 14 篇章节与 1 篇总结 | [现代机器人智能](slam/intelligence/README.md) |
| 专题 | 状态、观测、预测与校正的任务拆解方法 | [状态思维](reference/state-thinking.md) |

### 复习与进阶

Part I–V 入门课程已完成。[Part V 回顾与自测](slam/intelligence/summary.md)可用于检查现代方向的整体理解；统一问题语言见 [统一框架](slam/intelligence/unified-framework.md)。VIO/LIO 基础见 [视觉／激光惯性状态估计](slam/mapping/visual-lidar-inertial.md)。

几何 SLAM 工程、空间感知与地图、具身智能与机器人学习的原始学习轨迹及后续选题见[课程计划](slam/study-plan.md)。

## 仍待补充或验证

- 原 Part III 的 [SE(2) 伴随矩阵约定](slam/spatial/se2.md)、[三维角速度的左乘形式](slam/spatial/se3.md)和[位姿误差重置雅可比](slam/spatial/pose-uncertainty.md)仍保留待核验标记。
- 机器人路线覆盖入门原理和简化算例。相机实测标定、带噪声的二维闭环导航、接触仿真和实机日志仍待补充。控制参数、误差预算与验收阈值只用于本课程的算例。
