---
title: 从 LQR 到 LQG
description: 从误差与控制代价推导反馈增益，再接入状态估计。
icon: book-open
course: Robotics
part: 运动控制
chapter: 4
chapter_type: lecture
status: organized
---

# 从 LQR 到 LQG

底盘偏离路径 10 cm，是立刻回正，还是分几次小幅修正？线性二次调节器（LQR）把两种偏好分别写进误差代价和输入代价。

## 先解一步

把横向误差按 10 cm 归一化为 $$x$$，把一个周期内的有效纠偏位移按同一尺度记为 $$u$$。仅作标量近似，$$x^+=x+u$$，真实差速车不能直接横移。终点误差权重为 4，输入权重为 1。

$$
J=4(x+u)^2+u^2,\quad
\frac{\partial J}{\partial u}=8x+10u=0.
$$

因此 $$u=-0.8x$$。二阶导数为 10，确为最小值。初始误差为 1 时，修正后还剩 2 cm。若输入权重也提高到 4，最优动作变成消除一半误差。

## 从一步推广到多步

沿参考轨迹线性化得到 $$x^+=Ax+Bu$$。此处状态可含横向和航向误差，输入是相对参考角速度的修正。每步代价为 $$x^\top Qx+u^\top Ru$$，其中状态权重半正定、输入权重正定。让下一步最优剩余代价为 $$(x^+)^\top P x^+$$。代入、对输入求导，得到

$$
(R+B^\top PB)u=-B^\top PAx.
$$

从终端权重出发反向求解，每步将最优输入代回代价即可得到前一步的权重。米与弧度需按容许误差分别缩放。

## 位姿有噪声时

在线性系统、已知模型、独立高斯过程噪声与测量噪声、二次期望代价和无硬约束的经典设定下，LQG 用[卡尔曼滤波](../../slam/probabilistic/kalman-filter.md)估计状态，再将估计送入 LQR。回环跳变、执行饱和或明显非线性会破坏直接套用这一结论的条件。

## 自测

若单步最多纠偏 3 cm，第一例还能达到 2 cm 残差吗？

<details>
<summary>参考答案</summary>

不能。最好的可行单步动作仍留下 7 cm。多步时硬约束还会影响什么时候开始转向。

</details>

## 核对与复习

[MIT · LQR](https://underactuated.mit.edu/lqr.html) · [MIT · Output Feedback](https://underactuated.mit.edu/output_feedback.html)

[返回运动控制目录](README.md) · [下一课 · MPC 与非线性预测控制](mpc.md)

---

**换个故事再读**　[O06 · 偏一点和多用一点力，哪个代价更大？](../../journey/motion/feedback/lqr.md)
