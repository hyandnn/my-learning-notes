# Part V · Modern Robot Intelligence — 现代机器人智能

本目录为「定位内容学习 / 入门指导3」的完整学习讲义，接续用户重构后的 Part I（机器人基础）、Part II（概率状态估计）、Part III（空间状态估计）、Part IV（建图与 SLAM）。前四部分的编号、合并与精简保持不变，不包含在此包中。

根据确定的 Part V 教学大纲，保留 Dynamic / Semantic SLAM、NeRF、3DGS、World Model、Embodied AI 六个方向。传统地图表示作为必要过渡，多传感器融合不再单独重复 Ch.47。

## Section 5.1 · 地图与环境表示（3章）

| 章 | 讲义 | 学习目标 |
|---|---|---|
| 49 | [地图表示与任务导向地图](Chapter_49_Map_Representation.md) | 表示、估计、查询的区别 |
| 50 | [概率占据与距离场](Chapter_50_Occupancy_and_Distance_Field.md) | Log Odds、TSDF 融合、ESDF |
| 51 | [稠密建图与三维重建](Chapter_51_Dense_Mapping_and_3D_Reconstruction.md) | 表面融合与地图维护 |

## Section 5.2 · 智能 SLAM（3章）

| 章 | 讲义 | 学习目标 |
|---|---|---|
| 52 | [Semantic SLAM](Chapter_52_Semantic_SLAM.md) | 跨帧语义、实例与空间约束 |
| 53 | [Dynamic SLAM](Chapter_53_Dynamic_SLAM.md) | 静动态状态、运动与时间模型 |
| 54 | [Learning-Based SLAM](Chapter_54_Learning_Based_SLAM.md) | 学习式观测与几何估计结合 |

## Section 5.3 · 现代场景表示（3章）

| 章 | 讲义 | 学习目标 |
|---|---|---|
| 55 | [Neural Implicit Representation & NeRF](Chapter_55_Neural_Implicit_Representation_and_NeRF.md) | 隐式表示、辐射场、体渲染 |
| 56 | [3D Gaussian Splatting](Chapter_56_3D_Gaussian_Splatting.md) | Gaussian 参数、投影、合成 |
| 57 | [Neural & Gaussian Splatting SLAM](Chapter_57_Neural_and_Gaussian_Splatting_SLAM.md) | 可微观测、跟踪、地图与回环 |

## Section 5.4 · World Model & Embodied AI（5章）

| 章 | 讲义 | 学习目标 |
|---|---|---|
| 58 | [World Model](Chapter_58_World_Model.md) | 状态、动作条件预测、潜在动力学 |
| 59 | [Spatial World Model](Chapter_59_Spatial_World_Model.md) | 空间记忆、对象持续性、预测 |
| 60 | [Embodied AI](Chapter_60_Embodied_AI.md) | POMDP、主动感知、行动闭环 |
| 61 | [Learning-Based Robot Intelligence](Chapter_61_Learning_Based_Robot_Intelligence.md) | 策略、VLA、跨本体动作接口 |
| 62 | [Unified Framework](Chapter_62_Unified_Framework.md) | 全课程知识统一、系统评价、自测 |

## 阅读说明

- 本包共 14 份章节讲义及本目录；Ch.49 保留之前生成的原始讲义，其余为本次编写。
- Markdown 使用 UTF-8，公式采用 LaTeX（`$...$` 与 `$$...$$`）；建议使用支持数学渲染的 Markdown 阅读器。
- 按章节顺序阅读即可。每章包含问题定义、理论或数学、工程联系、总结/思考题与延伸阅读；不要求提交作业。
- 论文以基础与代表性工作为主，不追求最新论文穷举。部分公式为教学抽象，不等价于论文的全部实现细节。
- 文件可复制到本地 `learning/draft/`；如已保存 Ch.49，可保留既有版本。本包不包含也不改动前四 Part。

## 建议的学习方式

先阅读一章，尝试用 State / Observation / Model / Update / Query 重新描述本章内容，再针对思考题展开讨论。学习完成状态由实际阅读和理解决定，不因讲义已生成而自动标记完成。
