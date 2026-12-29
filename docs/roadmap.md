---
description: 从一张地图出发，沿窄门通行、清扫漏区、机械臂取放或策略评价选读。
icon: map
---

# 学习路线

## 一杯水的旅程

送水车终于停下。两只轮子都走了两米，车头离胶带却还有一个手掌那么远。谁算错了？

[从第一道停车题读起](journey/start/system/drift.md)　·　[八卷导览](journey/README.md)　·　[随手挑一篇](journey/short.md)

## 继续原来的课

[SLAM](slam/README.md) 是这份笔记的主线。第一次读，从 Part I 到 IV 顺读。Part V 按需查阅，学导航时先取其中两篇就够了。旧课号与合并后的章节见[课程对照](slam/study-plan.md)。

## 学过 SLAM，下一步读什么？

**先试着让小车通过一扇门。** 地图上两面墙相距 56 厘米。车宽 40 厘米，每侧再预留 5 厘米。车心偏离中线 4 厘米，还能按计划通过吗？

1. [地图表示](slam/intelligence/map-representation.md) → [占据与距离场](slam/intelligence/occupancy-and-distance-field.md)　定位用的稀疏地标，够不够判断门边有没有障碍？
2. [构型空间与碰撞检测](robotics/planning/collision.md)　把车身尺寸和误差余量放进地图，算出车心可走的范围。
3. [搜索与采样](robotics/planning/search.md) → [轨迹生成](robotics/planning/trajectory.md)　在可通行的路线中选一条，再决定何时减速。
4. [路径跟踪与限速](robotics/control/tracking.md)　把计划转成两侧轮速。如果还不熟悉执行器，先补[编码器](robotics/control/actuators.md)和[轮速反馈](robotics/control/feedback.md)。

<details>
<summary>核对这扇门的计算</summary>

门的一半是 28 厘米。车身向一侧占 20 厘米，再留 5 厘米，车心偏离中线的幅度必须小于 3 厘米才能保证最坏情况下也不碰边。偏了 4 厘米时，较窄一侧实际还剩 4 厘米，低于要求的 5 厘米。这个判断说明余量不足，不能据此断言一定会撞。

</details>

想看一次完整的反馈过程，接着做[两米停车实验](robotics/delivery.md)。只想研究控制约束，可以接着读 [LQR 与 LQG](robotics/control/optimal.md)、[MPC](robotics/control/mpc.md) 和[模型失配](robotics/control/uncertainty.md)。

## 换一个任务

### 清扫轨迹经过了，为什么地上还有一条白带？

读[覆盖规划](robotics/planning/coverage.md)，先检查扫幅与条带间距。门口一度被挡住，就看[动态重规划](robotics/planning/replanning.md)和[断点续扫](robotics/planning/vacuum.md)。如果整片记录一起偏移，回到[回环校正](slam/mapping/loop-closure.md)检查地图坐标。

### 看到了杯子，为什么还是抓不起来？

先用[坐标变换](slam/spatial/coordinate-frames.md)把点云放到机械臂基座系。再读[抓取候选](robotics/applications/candidates.md)、[摩擦与夹持力](robotics/applications/grasp.md)和[柔顺放置](robotics/applications/compliance.md)，分清伸不进去、夹不住、放不稳。需要在手中调整物体时，再看[指间重抓](robotics/applications/dexterity.md)。

### 离线预测更准，机器人就更会完成任务吗？

从[示范和奖励](robotics/autonomy/learning.md)入手。能与环境交互时，读[强化学习](robotics/autonomy/rl.md)。手头只有固定数据时，读[离线学习与动作序列](robotics/autonomy/policies.md)。最后用[闭环评价](robotics/autonomy/evaluation.md)统一任务成功标准，把人工接管单独计数。

## 哪些结论还要验证？

- **可复现**　两米停车有 Python 一维仿真。窄门通行与夹持力是纸笔算例，数值来自设定的条件。
- **待实测**　相机标定、带噪声的二维闭环导航和接触仿真仍需补充数据。示例参数不能直接当作实机验收标准。
- **待核对的推导**　[SE(2) 伴随矩阵约定](slam/spatial/se2.md)、[三维角速度的左乘形式](slam/spatial/se3.md)、[位姿误差重置雅可比](slam/spatial/pose-uncertainty.md)。
