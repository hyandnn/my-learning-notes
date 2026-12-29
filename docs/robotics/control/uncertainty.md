---
title: 鲁棒控制与自适应控制
description: 比较固定误差边界与在线参数更新怎样处理负载变化。
icon: book-open
course: Robotics
part: 运动控制
chapter: 6
chapter_type: lecture
status: organized
---

# 鲁棒控制与自适应控制

同一条速度指令，空载与满载时的响应不同。把一个采样周期的无量纲误差写成 $$e^+=e+bu$$。未知增益 $$b$$ 表示单位输入能带来多大修正。下面只讨论这个无延迟的标量教学模型。

## 鲁棒设计先问最坏情况

假设 $$0.5\le b\le1.5$$，固定反馈 $$u=-ke$$ 后，误差倍率为 $$1-bk$$。要让所有允许增益下的误差都收缩，需 $$|1-bk|<1$$，因此 $$0<k<2/1.5$$。选 $$k=1$$，最坏幅值倍率是 0.5。选 1.5，名义增益为 1 时仍收缩，但增益为 1.5 时倍率变成 −1.25，误差振荡放大。

## 自适应设计再问能学到什么

用观测增量 $$y=e^+-e$$ 拟合 $$y\approx\hat b u$$。对一半预测残差平方求负梯度，得到一种在线辨识更新

$$
\hat b^+=\hat b+\eta u(y-\hat b u).
$$

设初值 1，输入 0.5，实测增量 0.3，学习率 0.4。预测增量 0.5，更新后估计为 0.96。若按估计增益调整反馈，应限制估计范围和调整速率。辨识误差下降本身不能证明闭环稳定。

## 如何比较

固定同一条参考轨迹，分别模拟增益阶跃、传感器偏置和额外一拍延迟。对照峰值误差、恢复时间和饱和时长。前面的鲁棒界只覆盖增益变化，不能外推到延迟。

## 自测

长时间保持零误差，能否认为增益已经学准？

<details>
<summary>参考答案</summary>

不能。输入接近零时，不同增益产生的输出几乎相同，辨识缺少激励。先检查数据的信息量。

</details>

## 核对与复习

[MIT · Robust and Stochastic Control](https://underactuated.mit.edu/robust.html) · [可观测性与信息强度](../../slam/probabilistic/observability.md)

[返回运动控制目录](README.md) · [用反馈调节接触力](../applications/compliance.md)

---

**换个故事再读**　[O08 · 空车和满载只能共用一套参数吗？](../../journey/motion/feedback/uncertainty.md)
