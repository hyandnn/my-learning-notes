---
title: 课程计划与学习轨迹
course: Robot Perception & SLAM
status: completed
---

# 课程计划与学习轨迹

本时间表记录实际学习轨迹与重构后的章节结构。Part I–V 已完成，以当前 `docs/slam/` 目录为准；历史 Chapter 编号保留在「实际调整记录」中便于对照。

## 课程设计

```mermaid
flowchart TD
    A["Part I: Robot Foundations"] --> B["Part II: Probabilistic State Estimation"]
    B --> C["Part III: Spatial State Estimation"]
    C --> D["Part IV: Mapping and SLAM"]
    D --> E["Part V: Modern Robot Intelligence"]
```

Part I 建立 State、Belief、Model 与融合直觉；Part II 量化 Information、Uncertainty 与滤波；Part III 进入空间几何与定位；Part IV 联合估计轨迹与地图；Part V 扩展到现代表示、世界模型与具身智能。

## 重构后目录（2026-12-15）

### Part I · 机器人基础

| 现章节 | 主题 | 说明 |
| --- | --- | --- |
| 1 | 机器人系统与信息流 | 保留 |
| 2 | 里程计与定位漂移 | 保留 |
| 3 | 观测、Belief 与位置分布 | 原 Ch3+Ch4 合并 |
| 4 | 贝叶斯更新的直觉 | 原 Ch5 |
| 5 | 状态与时间连续性 | 原 Ch5.5 |
| 6 | 从状态到模型 | 原 Ch6 |
| 7 | 预测、校正与融合权重 | 原 Ch7+Ch8 合并 |
| 总结 | Part I 回顾与自测 | 保留 |

### Part II · 概率状态估计

| 现章节 | 主题 | 说明 |
| --- | --- | --- |
| 8 | 信息与不确定性 | 原 Ch9+Ch10 |
| 9 | 观测可信度与残差 | 原 Ch11 |
| 10 | 从 Data 到 Constraint | 原 Ch11.5+Ch12 |
| 11 | 从最佳估计到 Gaussian Belief | 原 Ch13+Ch14 |
| 12 | Bayes Filter | 原 Ch15 |
| 13 | Kalman Filter（含位置-速度例） | 原 Ch16+Ch17 |
| 14 | 可观测性与信息强度 | 原 Ch18–19 |
| 15 | Jacobian 与线性化 | 原 Ch20 |
| 16–18 | EKF / UKF / 非 Gaussian 选型 | 原 Ch21–23 |
| 总结 | Part II 回顾与自测 | 保留 |

### Part III · 空间状态估计

| 现章节 | 主题 | 说明 |
| --- | --- | --- |
| 24 | 坐标系与坐标变换 | 大幅精简 |
| 25–26 | 二维旋转与 SE(2) | 原 SO(2)+SE(2) |
| 27–29 | 三维旋转、四元数与 SE(3) | 原 SO(3)+四元数+SE(3) |
| 30 | 坐标系约定与变换调试 | 大幅精简 |
| 31 | SE(3) 上位姿不确定性 | 大幅精简 |
| 32–33 | 运动模型与传感器观测模型 | 合并 |
| 34–35 | 已知地图定位与数据关联 | 合并 |
| 36 | 扫描匹配与 ICP | 精简 |
| 总结 | Part III 回顾与自测 | 链接已更新 |

### Part IV · 建图与 SLAM

| 现章节 | 主题 | 说明 |
| --- | --- | --- |
| 37 | SLAM 问题定义 | 精简 |
| 38 | Landmark SLAM 与 EKF-SLAM | 精简 |
| 39 | 可观测性与 Gauge Freedom | 精简 |
| 40–41 | Visual SLAM 前端与关键帧 | 合并 |
| 42–44 | 非线性最小二乘、BA 与 Factor Graph | 三章并一 |
| 45–46 | Pose Graph 与回环校正 | 合并 |
| 47 | 视觉／激光惯性状态估计 | 精简 |
| 48 | 现代 SLAM 流程 | 改为系统设计总结章 |
| 总结 | Part IV 回顾与自测 | 链接已更新 |

## 实际调整记录

- 原计划把 Coordinate Frames 放在 Week 2，实际延后到 Part III。
- 根据课堂互动曾新增 Chapter 5.5 与 Chapter 11.5；重构后分别并入状态章与 Constraint 章叙事。
- Observability 与 Information Strength 早已合并记录为 Chapter 18–19。
- VIO/LIO 原属 Part V 方向，已提前到 Part IV；后续课程方向移除已完成的 Part IV 主题。
- 2026-12-15 全书重构：压缩 ChatGPT 课堂实录式冗长表述，合并相邻重复章，统一章节骨架。

### Part V · 现代机器人智能（2026-12-16 入库）

| 现章节 | 主题 | 说明 |
| --- | --- | --- |
| 49 | 地图表示与任务导向地图 | 表示 / 估计 / 查询 |
| 50 | 概率占据与距离场 | Occupancy、TSDF、ESDF |
| 51 | 稠密建图与三维重建 | 表面融合与地图维护 |
| 52–54 | Semantic / Dynamic / Learning-Based SLAM | 智能 SLAM 三章 |
| 55–57 | NeRF / 3DGS / Neural SLAM | 现代场景表示 |
| 58–61 | World Model / Spatial WM / Embodied AI / Robot Intelligence | 预测与行动 |
| 62 | 统一框架 | 全课程收束 |
| 总结 | Part V 回顾与自测 | 独立总结页 |

## 课程收束与后续独立方向

SLAM 入门五部分已完成。若继续深入，可按兴趣分开：

| 方向 | 可延伸主题 | 接入机器人课程 |
| --- | --- | --- |
| 几何 SLAM 工程 | 标定、鲁棒前端、大规模地图、产品化系统 | [路径跟踪](../robotics/control/tracking.md) |
| 空间感知与地图 | Occupancy / ESDF、语义地图、动态环境维护 | [通行判断与导航](../robotics/planning/README.md) |
| 具身智能 / 机器人学习 | World Model、VLA、仿真到现实、任务评价 | [机器人学习](../robotics/autonomy/README.md) |

[跨领域练习](../robotics/README.md)把这些问题串到具体任务中。上表为选读建议，原课时和实际学习轨迹保持不变。

## 每阶段固定产出

- 整理后的 Chapter 笔记
- 阶段 Summary 与知识地图
- 实际时间表更新
- 可进一步沉淀的 Concept 标记
- 思考题与可折叠参考答案
