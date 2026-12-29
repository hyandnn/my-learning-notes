---
description: "看、猜、走、拿，跟一台小车从第一次出发读到整机复盘。"
icon: map
---

# 八卷导览

一台小车要把桌上的水送到窗边。你可以顺着它走，也可以挑一个自己感到奇怪的地方停下来。

[从第一篇开始](start/system/instruction.md)　·　[每部分只读一篇](short.md)　·　[定位与建图 · SLAM](../slam/README.md)

全书分八卷，当前可以读到卷七。下面有链接的部分已收录正文。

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
  </tbody>
</table>

## 后续各卷

- 卷八 · 换一副身体，回到真实世界　轮子换成腿、手或旋翼，看看哪些推理能带走。最后回到日志、实验和整机成败。

## 从自己的兴趣出发

**跟着已学的 SLAM，走向感知**

从一像素的视差，到一个分对了却投错位置的杯沿，最后回到已有的稠密地图。遇到坐标问题再翻 B05。

[D03](perception/camera/stereo.md) → [D04](perception/camera/correspondence.md) → [E03](perception/recognition/mask.md) → [E06](perception/recognition/depth.md) → [F01](perception/fusion/timing.md) → [L04](mapping/maps/dense.md)

**接着样章，想办法真的拿起杯子**

保留同一张桌子。加一块隔板，换成满杯，再把桌面抬高五毫米。每次只换一个条件。

[M01](motion/kinematics/reach.md) → [M02](motion/kinematics/forward.md) → [M03](motion/kinematics/inverse.md) → [P03](action/planning/collision.md) → [N01](motion/dynamics/torque.md) → [R02](action/grasp/slip.md) → [R03](action/grasp/candidates.md) → [R05](action/grasp/compliance.md) → [R06](action/grasp/release.md)

**想补学习基础，先从自己能算的地方进**

亲手改一个参数，区分训练表现和任务表现。模仿与试错可以分别开读，PPO、SAC 留到感兴趣时。

[S01](learning/training/fit.md) → [S02](learning/training/gradient.md) → [S03](learning/training/split.md) → [S04](learning/training/batch.md) → [T01](learning/policy/imitation.md) → [T04](learning/policy/mdp.md) → [T05](learning/policy/value.md)

**随手读**可以从故事开始。**接着读**在章末给出前情。**深一层**留给想核对推导和适用条件的时候。原来的课堂疑问和讲次仍在[课程计划与学习轨迹](../slam/study-plan.md)里，故事里新编的算例均为教学情境，实测与仿真另行标明。

[术语表](../reference/glossary.md) · [跨领域练习](../robotics/README.md) · [关于这份笔记](../about.md)
