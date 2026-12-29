---
description: "先拿两把尺子和一个杯子，逐步加上关节、重量、摩擦与反馈。"
icon: book
---

# 卷五 · 让身体听话

车停得离桌子越近，手反而越难够到杯子。等手指碰到了杯盖，再把杯子装满水，麻烦又变了一次。

**这一卷只读三篇**

- [M01 · 杯子推近了，机械臂怎么反而够不着了？](kinematics/reach.md)
- [N01 · 同一杯水，拿远一点怎么更费劲？](dynamics/torque.md)
- [O01 · 把油门固定住，车速为什么还在变？](feedback/load.md)

## [M · 关节和末端](kinematics/README.md)

从伸手的几何问题出发，第一次遇到奇异性。

- [M01 · 杯子推近了，机械臂怎么反而够不着了？](kinematics/reach.md)
- [M02 · 我只报两个关节角，你能在纸上点出指尖吗？](kinematics/forward.md)
- [M03 · 两种姿势都碰得到，肘子该往哪边弯？](kinematics/inverse.md)
- [M04 · 手臂伸直以后，哪一个方向突然动不了了？](kinematics/singularity.md)
- [M05 · 离目标只差一毫米，关节为什么突然要转很快？](kinematics/damping.md)
- [M06 · 明明有六个关节，为什么手腕姿态仍然卡住？](kinematics/axes.md)

## [N · 力、惯性与驱动](dynamics/README.md)

让纸上的机械臂长出重量，再让它动起来。

- [N01 · 同一杯水，拿远一点怎么更费劲？](dynamics/torque.md)
- [N02 · 指尖顶墙一牛顿，两个关节各要多出多少力矩？](dynamics/wrench.md)
- [N03 · 换个减速器，既有力又能跑得快吗？](dynamics/gears.md)
- [N04 · 轮子转得更快，车为什么没有更快？](dynamics/friction.md)
- [N05 · 推了一下小车松开手，车为什么还在走？](dynamics/inertia.md)
- [N06 · 只动肩膀，肘关节怎么也要出力？](dynamics/coupling.md)
- [N07 · 电池还有三成，为什么不一定回得去？](dynamics/energy.md)

## [O · 反馈控制](feedback/README.md)

先给一条理想的速度指令，暂时把路线规划放到一边。

- [O01 · 把油门固定住，车速为什么还在变？](feedback/load.md)
- [O02 · 车慢了就多给点力，为什么会来回闯？](feedback/pid.md)
- [O03 · 地毯上慢了一拍，回到地板为什么还在加速？](feedback/windup.md)
- [O04 · 不再来回摆，就算调好了吗？](feedback/response.md)
- [O05 · 每次都追最近的路点，为什么拐不过弯？](feedback/tracking.md)
- [O06 · 偏一点和多用一点力，哪个代价更大？](feedback/lqr.md)
- [O07 · 已经算好未来十步，为什么只执行第一步？](feedback/mpc.md)
- [O08 · 空车和满载只能共用一套参数吗？](feedback/uncertainty.md)

## 桌边实验

把半瓶水拿在胸前，再平举到远处。水没变重，变化的是哪一个量？再想想如何改车停的位置。

<details>
<summary>先猜一下，再核对</summary>

重力相同，重力作用线到关节轴的力臂变了。把底盘停近些通常能减小重力矩，还要检查工作空间的内边界。

</details>

接着读 [卷六 · 从这里到那里](../action/README.md)　·　[全书地图](../README.md)
