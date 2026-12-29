---
title: 轨迹生成、局部避障与重规划
description: 给两米直路安排加减速，估算延迟对停车距离的影响，并判断何时换路。
icon: book-open
course: Robotics
part: 导航
chapter: 3
chapter_type: lecture
status: organized
---

# 轨迹生成、局部避障与重规划

[路径搜索](search.md)选出了 S → B → G。**路径**描述经过哪些位置，**轨迹**还指定每个时刻应该到哪里。沿路径量出已走距离 $$s$$，把位置写成 $$p(s)$$。给出时间安排 $$s(t)$$，就得到参考位置 $$p(s(t))$$，沿路速度为 $$v=\mathrm ds/\mathrm dt$$。

## 两米直路要走多久

设 S → B 是 2 m 直路，小车从静止出发，到 B 停车转向。限速 $$v_m=0.4\,\mathrm{m/s}$$，加减速大小均取 $$a=0.5\,\mathrm{m/s^2}$$。先匀加速，接着巡航，最后匀减速，速度图呈梯形。

加速用时为速度变化量除以加速度。加速段平均速度是末速度的一半，故

$$
t_a=v_m/a=0.8\,\mathrm s,\qquad
s_a=\tfrac12 v_m t_a=0.16\,\mathrm m.
$$

减速段同样走 0.16 m。中间 1.68 m 以限速巡航，耗时 4.2 s。共需 **5.8 s**，另计转向时间。[底盘跟踪](../control/tracking.md)还要验证轮速和实际偏差。若想不停地过直角弯，须把拐角改为可跟踪的曲线，并重新做[碰撞检查](collision.md)。

## 门后出现纸箱怎么办

局部规划可借用动态窗口法的思路。在短时间内能达到的线速度和角速度中，按[运动模型](../../slam/spatial/robot-motion-models.md)预测每条候选轨迹，剔除会碰撞或来不及停下的选项，再比较剩余选项的进度和净空。

用直线运动做一次简化检查。假设纸箱静止，从观测到制动生效有 $$\tau=0.2\,\mathrm s$$ 的匀速延迟，随后以恒定减速度大小 $$a$$ 刹车。沿用上面的减速段推导，停车距离为

$$
d_{\rm stop}=v\tau+\frac{v^2}{2a}
=0.4\times0.2+\frac{0.4^2}{2\times0.5}
=0.24\,\mathrm m.
$$

若扣除车身和余量后，前方可用距离仅 0.20 m，此时才制动已经太迟。在仿真中应提前限制接近速度。实际延迟、负载、打滑或障碍运动都会改变结果，不能把算例当作实车停车保证。

若纸箱一直堵门，局部绕行又没有足够空间，就在可停处等待，更新地图并从当前位置重新搜索。已经到达 B 时，改走 A 还要把返回岔路口的路程算进去。

## 自测

直段缩到 0.18 m，两端仍要静止，能达到限速吗？

<details>
<summary>参考答案</summary>

加速到限速再减速需要 0.32 m。现在只能各用 0.09 m 加速和减速，峰值速度是 0.30 m/s，速度图变成三角形。

</details>

## 来源与下一步

* Lynch 与 Park，[Modern Robotics §§9.1–9.2 · Point-to-Point Trajectories，第 2 部分](https://modernrobotics.northwestern.edu/nu-gm-book-resource/9-1-and-9-2-point-to-point-trajectories-part-2-of-2/) 比较梯形和其他速度曲线。
* Fox、Burgard 与 Thrun，[The Dynamic Window Approach to Collision Avoidance](https://publications.ri.cmu.edu/the-dynamic-window-approach-to-collision-avoidance)，1997，图 3 和式 14 讨论可达、可停速度。本文另加了匀速延迟。
* [Nav2 Jazzy · Detailed Behavior Tree Walkthrough](https://docs.nav2.org/jazzy/getting_started/nav2_behavior_trees/detailed_behavior_tree_walkthrough/detailed_behavior_tree_walkthrough/) 展示如何协调全局重规划、路径跟踪和失败恢复。

想验证第一段是否真的走完，可以先做[两米停车实验](../delivery.md)。

[返回导航目录](README.md) · [下一课 · 动态障碍与增量重规划](replanning.md)

---

**换个故事再读**　[P06 · 两米直线，为什么开不了五秒整？](../../journey/action/planning/trajectory.md) · [Q01 · 看见纸箱时还有一米，真的刹得住吗？](../../journey/action/navigation/brake.md)
