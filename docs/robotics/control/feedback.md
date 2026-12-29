---
title: 轮速反馈与离散 PID
description: 手算一次轮速控制，解释驱动饱和和测量延迟如何影响误差。
icon: book-open
course: Robotics
part: 运动控制
chapter: 2
chapter_type: lecture
status: organized
---

# 轮速反馈与离散 PID

[上一章](actuators.md)算出直行需要每轮 8 rad/s。车驶上地毯，维持原来的电机电压，轮速却下降了。反馈控制每隔一小段时间重测轮速，依据偏差调整下一段的驱动。

## 一次更新要算什么

第 $$k$$ 次采样时，目标轮速减去实测轮速得到 $$e_k=\Omega_k^\star-\widehat\Omega_k$$，单位为 rad/s。正误差表示轮子转得慢。把电压指令归一化到 $$[-1,1]$$，约定正指令促使车轮正转。以下是一种离散 PID 写法，采样间隔 $$T$$ 以秒计。

$$
\begin{aligned}
I_k^{\rm trial}&=I_{k-1}+K_i e_k T,\\
a_k&=K_p e_k+I_k^{\rm trial}+K_d\frac{e_k-e_{k-1}}{T}.
\end{aligned}
$$

| 分量 | 它根据什么调节 | 增益单位 |
| --- | --- | --- |
| 比例 P | 当前误差越大，立即修正越多 | s/rad |
| 积分 I | 累计过去的偏差，可补偿持续负载 | 1/rad |
| 微分 D | 看误差变化率，也会放大计数跳变 | s²/rad |

$$I_k^{\rm trial}$$ 是暂定积分项，$$a_k$$ 是尚未限幅的指令。例取 $$K_p=0.6$$、$$K_i=0.5$$、$$K_d=0$$，即 PI 控制。设 $$T=0.020$$，前次积分项为 0.20，实测轮速为 6 rad/s，故

$$
\begin{aligned}
e_k&=8-6=2,\\
I_k^{\rm trial}&=0.20+0.5\times2\times0.020=0.22,\\
a_k&=0.6\times 2+0.22=1.42.
\end{aligned}
$$

## 输出到顶时如何避免积分越积越多

指令最多只能给 1，这叫**饱和**。若积分快速增加，轮速超过目标后还可能继续加速。这里采用条件积分，若暂定指令超限且本次积分使它进一步超限，就保留旧积分项，否则接受新值。用选定的积分项重算指令，再截到允许区间。

本例保留 0.20，重算得到 1.40，最终输出 $$u_k=1$$。误差反向时允许积分往回减。若长期饱和，回到上一章检查负载和电流上限。

## 多等一个采样周期会怎样

用一个独立的简化模型观察延迟。假设固定采样、测量准确，轮速按 $$\Omega_{k+1}=0.8\Omega_k+2u_k$$ 更新，系数 2 表示单位指令对应的轮速增量，单位为 rad/s。保持 8 rad/s 所需的基准指令为 $$0.8$$。只加比例修正，考察没有饱和的小误差。

- 立即使用 $$u_k=0.8+0.6e_k$$。代入模型，用 8 减去下一步轮速，得到 $$e_{k+1}=(0.8-2\times0.6)e_k=-0.4e_k$$。误差交替变号，幅值逐步缩小。
- 延迟一拍，改用 $$e_{k-1}$$ 修正。此时 $$e_{k+1}=0.8e_k-1.2e_{k-1}$$。若起始两次误差均为 0.10，接下来依次为 −0.04、−0.152、−0.0736 rad/s。纠偏时还在使用上次的偏差。

进一步把 $$e_k=z^k$$ 代入延迟式，得到 $$z^2-0.8z+1.2=0$$。两根共轭、乘积为 1.2，模均为 $$\sqrt{1.2}>1$$，振荡的包络会增长。这个例子说明同样的增益在多一拍延迟后可能失稳。实际系统还要测量延迟，核对模型和限幅。

## 自测

控制周期稳定在 20 ms，能否排除测量延迟？

<details>
<summary>参考答案</summary>

不能。每次控制都可能取到固定晚一拍的读数。分别记录传感器采样、控制计算和驱动生效的时刻，才能分清采样间隔与数据滞后。

</details>

## 参考来源

- ros2_control Jazzy，[control_toolbox · PID Equation 与 Anti-Windup Strategies](https://control.ros.org/jazzy/doc/control_toolbox/doc/index.html)，离散各项与条件积分。文中的试算次序是教学实现。
- MIT 18.03，[Difference Equations and Z-Transforms，第 4–5 页](https://ocw.mit.edu/courses/18-03-differential-equations-spring-2010/2f55994351a6524953ac067bea36e80f_MIT18_03S10_Reading_Lec29.pdf)，差分方程解与稳定性。

[返回运动控制目录](README.md) · [下一课 · 差速底盘的路径跟踪与限速](tracking.md)

---

**换个故事再读**　[O02 · 车慢了就多给点力，为什么会来回闯？](../../journey/motion/feedback/pid.md) · [O03 · 地毯上慢了一拍，回到地板为什么还在加速？](../../journey/motion/feedback/windup.md)
