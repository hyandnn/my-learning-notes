---
description: "看、猜、走、拿，跟一台小车从第一次出发读到整机复盘。"
icon: map
---

# 八卷导览

一台小车要把桌上的水送到窗边。你可以顺着它走，也可以挑一个自己感到奇怪的地方停下来。

[从第一篇开始](start/system/instruction.md)　·　[每部分只读一篇](short.md)　·　[定位与建图 · SLAM](../slam/README.md)

<table data-card-size="large" data-view="cards">
  <thead><tr><th></th><th></th><th data-hidden data-card-target data-type="content-ref"></th></tr></thead>
  <tbody>
    <tr><td><strong>卷一 · 小车醒了</strong></td><td>轮子转了两米，车还差一截</td><td><a href="start/README.md">卷一 · 小车醒了</a></td></tr>
    <tr><td><strong>卷二 · 从像素到物体</strong></td><td>看清了杯子，怎么还会抓空</td><td><a href="perception/README.md">卷二 · 从像素到物体</a></td></tr>
    <tr><td><strong>卷三 · 我在哪里</strong></td><td>一条走廊，两个可能的自己</td><td><a href="location/README.md">卷三 · 我在哪里</a></td></tr>
    <tr><td><strong>卷四 · 把世界画下来</strong></td><td>没有地图，第一面墙画在哪儿</td><td><a href="mapping/README.md">卷四 · 把世界画下来</a></td></tr>
    <tr><td><strong>卷五 · 让身体听话</strong></td><td>碰得到杯子，为什么提不起来</td><td><a href="motion/README.md">卷五 · 让身体听话</a></td></tr>
    <tr><td><strong>卷六 · 从这里到那里</strong></td><td>穿过窄门，把杯子稳稳放下</td><td><a href="action/README.md">卷六 · 从这里到那里</a></td></tr>
    <tr><td><strong>卷七 · 让经验改变动作</strong></td><td>示范都没撞，学出来却撞了</td><td><a href="learning/README.md">卷七 · 让经验改变动作</a></td></tr>
    <tr><td><strong>卷八 · 换一副身体，回到真实世界</strong></td><td>同一杯水，换一台机器来送</td><td><a href="field/README.md">卷八 · 换一副身体，回到真实世界</a></td></tr>
  </tbody>
</table>

## 从自己的兴趣出发

**从 SLAM 回看感知**

从一像素的视差，到一个分对了却投错位置的杯沿，最后回到已有的稠密地图。遇到坐标问题再翻 [坐标变换调试](start/frames/debug.md)。

[双目视差](perception/camera/stereo.md) → [匹配歧义](perception/camera/correspondence.md) → [分割](perception/recognition/mask.md) → [错位点云](perception/recognition/depth.md) → [时间差](perception/fusion/timing.md) → [稠密地图](mapping/maps/dense.md)

**从够到杯盖，到把杯子放稳**

保留同一张桌子。加一块隔板，换成满杯，再把桌面抬高五毫米。每次只换一个条件。

[工作空间](motion/kinematics/reach.md) → [正运动学](motion/kinematics/forward.md) → [逆解](motion/kinematics/inverse.md) → [避碰](action/planning/collision.md) → [力矩](motion/dynamics/torque.md) → [摩擦](action/grasp/slip.md) → [选抓法](action/grasp/candidates.md) → [接触](action/grasp/compliance.md) → [放稳](action/grasp/release.md)

**从课堂追问读到两米实验**

问完轮子、厨房和地图，再估计一扇门值不值得等，最后回到两米停车实验。

[轮程](start/system/drift.md) → [贝叶斯](location/probability/fridge.md) → [可观测性](location/filters/observability.md) → [基准](mapping/slam/gauge.md) → [门宽](action/planning/door.md) → [等待](action/navigation/wait.md) → [停车实验](field/validation/stop.md)

**想补学习基础，先从自己能算的地方进**

亲手改一个参数，区分训练表现和任务表现。模仿与试错可以分别开读，PPO、SAC 留到感兴趣时。

[拟合](learning/training/fit.md) → [反传](learning/training/gradient.md) → [泛化](learning/training/split.md) → [批大小](learning/training/batch.md) → [模仿](learning/policy/imitation.md) → [回报](learning/policy/mdp.md) → [Q 学习](learning/policy/value.md)

**从仿真一路追到实机**

从宽阶段碰撞筛选到接触响应，再问仿真成功的证据能否支持一次实机结论。

[碰撞筛选](field/validation/broadphase.md) → [连续碰撞](field/validation/contact.md) → [延迟](field/software/latency.md) → [闭环](field/validation/closed-loop.md) → [迁移](field/validation/transfer.md) → [对照](field/validation/test.md)

## 想从旧课找过来？

[定位与建图 · SLAM](../slam/README.md) · [导航](../robotics/planning/README.md) · [运动控制](../robotics/control/README.md) · [机器人操作](../robotics/applications/README.md) · [机器人学习](../robotics/autonomy/README.md)。旧课末尾的“换个故事再读”能跳到对应故事，故事下方也能返回原来的算例和推导。

**随手读**可以从故事开始。**接着读**在章末给出前情。**深一层**留给想核对推导和适用条件的时候。原来的课堂疑问和讲次仍在[课程计划与学习轨迹](../slam/study-plan.md)里，故事里新编的算例均为教学情境，实测与仿真另行标明。

[术语表](../reference/glossary.md) · [跨领域练习](../robotics/README.md) · [随用随查的数学工具](maths.md) · [关于这份笔记](../about.md)
