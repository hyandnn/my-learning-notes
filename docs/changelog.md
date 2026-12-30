---
description: 记录学习内容与阅读结构的重要变化。
icon: clock-rotate-left
---

# 更新记录

## 2026-12-30

- [机器人技术简报](briefings/README.md)上线。首页可直达最新一期，也能按月回看并跳转到相关章节。
- 新增[一杯水的旅程](journey/README.md)，八卷合计 162 个故事，附 24 篇随手读和数学工具。保留原讲次和文件路径，故事与对应的旧笔记双向链接。
- 修订完美编码器的假设、厨房例题的先验和后验、两点差分的误差范围。按共轭定义将[二维伴随](slam/spatial/se2.md)的右上角改为负号，补算[四元数角速度](slam/spatial/se3.md)的左右乘关系。给九个故事补上几何与数值示意图，新增[机械臂两把尺子实验](journey/motion/kinematics/reach.md)。按文中约定补算[位姿误差重置](slam/spatial/pose-uncertainty.md)、[可观测性约束示例](slam/mapping/gauge-freedom.md)及[回环测量的残差协方差](slam/mapping/loop-closure.md)。更正[地图基准](slam/mapping/gauge-freedom.md)中相对边连通后的自由度、正规矩阵零空间及单目视差条件。

- 首页回到 [SLAM 主线](slam/README.md)。Part I–IV 顺读，Part V 按任务选读。保留原课号与[合并对照](slam/study-plan.md)，修复前两部分混用课号和篇序造成的跳号与重复。
- 将导航、运动控制、机器人操作和机器人学习放入选读区。新增[窄门通行路线](roadmap.md)，整理[故障练习](robotics/README.md)和专题内的上一层目录、下一课链接。
- 修订 [MPC 停车算例](robotics/control/mpc.md)。初速 0.40 m/s，每步最多减速 0.10 m/s，四步停车的约束已唯一确定首轮制动序列。原文关于权重的说明只适用于存在多个可行选择的情况。

## 2026-12-27

- 首页改为 SLAM、导航、机器人操作、运动控制、机器人学习五个并列方向。新增抓取选位、最优与预测控制、强化学习、生成式策略和迁移评价课程。导航从经典搜索扩展到动态重规划、全屋覆盖、补扫和回充。
- 新增[两米送物实验](robotics/delivery.md)，用三组一维仿真比较轮程、位置估计与实际停车误差。
- 整理首页、目录、阅读指南、按目标选读的路线和术语索引。保留 SLAM 原路径、课程编号和原始草稿，补充双向链接。将《Probabilistic Robotics》失去响应的书目入口改为作者所在高校的教材页。

## 2026-12-16

- 整理并入库 Part V · 现代机器人智能（Chapter 49–62）：地图表示、占据与距离场、稠密重建、Semantic / Dynamic / Learning-Based SLAM、NeRF、3DGS、Neural SLAM、World Model、Spatial World Model、Embodied AI、学习式机器人智能与统一框架。
- 新增 `docs/slam/intelligence/` 目录与阶段总结；同步 `SUMMARY.md`、阅读指南、关于页、学习路线、课程计划与首页入口，将进度状态从「下一阶段 Part V」改为 Part I–V 已完成。
- 原始 Part V 讲义草稿保留在 `drafts/part-v-raw/`；整套 SLAM 入门路线到此收束。

## 2026-12-15

- 启动全书重构：按 `.regulation/LearningNoteRules.md` 去口语铺垫、合并重复章节、统一「目标 / 位置 / 核心问题 / 正文 / 直觉 / 总结」骨架。
- Part I：合并「观测与 Belief」与「用分布表达位置」；合并「预测与校正」与「Kalman Gain 直觉」为「预测、校正与融合权重」。
- Part II：合并信息与不确定性、Data→Constraint 与约束语言、分布表示与 Gaussian、一维 KF 与位置-速度 KF。
- Part III：合并 SO(2)/SE(2)、SO(3)/四元数/SE(3)、运动+传感器、定位+关联；长文压缩至约 1.9k 行（原约 15k）。
- Part IV：合并前端+关键帧、NLS+BA+Factor Graph、Pose Graph+回环；`modern-slam-pipeline` 改为系统设计总结章；目录约 2.0k 行（原约 25k）。

## 2026-10-05

- 整理 Part IV Chapter 37–48：SLAM 问题定义、EKF-SLAM、Gauge Freedom、视觉前端、关键帧与局部建图、非线性最小二乘、BA、Factor Graph、Pose Graph、回环、VIO/LIO 与现代系统设计；独立整理阶段回顾和八道综合自测。
- 统一章节元数据、标题层级、GitBook 公式与折叠答案；保留课程推理与例子，补充地标增广协方差、例题条件、残差 Jacobian 与方法边界，修正惯性指数映射和鲁棒损失记号等问题。
- 同步首页、阅读指南、学习路线、课程计划与术语入口；已完成状态统一为“完成”，后续方向只保留 Part V，VIO/LIO 基础记录为已提前完成。
- 已迁入正文的 Part III、Part IV 原始课堂草稿在核对后清理，drafts 保留目录说明。

- 上线核验发现 GitBook Git Sync 丢失折叠答案中的数学公式；新增 Part III／IV 中含公式的参考答案改为正文显示，纯文字答案保留折叠，保证推导完整。

## 2026-10-04

- 建立个人机器人学习站，整理并发布 Part I、Part II 和 Part III Chapter 24–30，补充术语、例题与学习计划；统一课程图标和页面格式。
- 接通 GitHub 与 GitBook 自动同步，完善章节模板与维护流程；明确网站的个人自学定位和机器人全栈学习目标。

- 整理新增 Part III Chapter 31–36：位姿不确定性、运动模型、传感器模型、定位、数据关联、扫描匹配与 ICP；综合草稿按原编号拆分，并新增 Part III 回顾与六道折叠自测。
- 修正左右不变误差命名、运动噪声协方差符号和走廊退化示例，补充组合／求逆、运动与观测 Jacobian、ICP 正规方程的条件和推导；同步课程计划、学习路线与目录，下一阶段调整为 Part IV。
