---
title: 差速底盘的路径跟踪与限速
description: 从车体坐标中的前视点求曲率，再把转弯命令分给两轮并检查跟踪误差。
icon: book-open
course: Robotics
part: 运动控制
chapter: 3
chapter_type: lecture
status: organized
---

# 差速底盘的路径跟踪与限速

车轮都能维持 8 rad/s，小车如何左转？[SLAM 的运动模型](../../slam/spatial/robot-motion-models.md)用轮速预测位姿。这里反过来，用估计位姿和前方路径计算两个[轮速内环](feedback.md)的目标。

## 用一个圆弧追上路径

**路径**指定经过哪里，**轨迹**还指定何时到达。先用纯追踪法（Pure Pursuit）解决前一个问题。

沿路径前进方向选一个前视点，用当前估计位姿把它[变换到车体坐标系](../../slam/spatial/coordinate-frames.md)。原点为轮轴中点，向前为 $$x$$，向左为 $$y$$。设目标坐标为 $$(x_g,y_g)$$，单位为米，且 $$x_g>0$$。每次更新位姿后重新选点。

假设平地纯滚动、无侧滑，先找一段与车头方向相切且经过目标的圆弧。起点处的半径垂直于车头方向，故圆心位于车体的 $$y$$ 轴上，记作 $$(0,R)$$。其中 $$R$$ 为带符号的转弯半径。由目标点到圆心的距离可得

$$
x_g^2+(y_g-R)^2=R^2
\quad\Rightarrow\quad
x_g^2+y_g^2=2Ry_g.
$$

因此曲率 $$\kappa=2y_g/(x_g^2+y_g^2)$$，单位为 $$\mathrm{m}^{-1}$$。目标在正前方时取直线极限，曲率为零。分母是两点间的直线距离平方。前视点过近，横向读数的小变化就可能引起剧烈转向。选得过远，又容易切过弯道内侧。

## 转弯时哪只轮子先碰到上限

取 $$(x_g,y_g)=(0.40,0.20)\,\mathrm m$$，算出 $$\kappa=2\,\mathrm{m}^{-1}$$。车速 $$v=0.40\,\mathrm{m/s}$$，则车身角速度 $$\omega=v\kappa=0.80\,\mathrm{rad/s}$$，正号表示左转。

轮距 $$b=0.30\,\mathrm m$$，外侧右轮转弯半径比轮轴中点大半个轮距，左轮则小半个轮距。各轮线速度再除以轮半径 $$r=0.05\,\mathrm m$$，得到

$$
\begin{aligned}
\Omega_L&=(v-b\omega/2)/r=(0.40-0.12)/0.05=5.6\,\mathrm{rad/s},\\
\Omega_R&=(v+b\omega/2)/r=(0.40+0.12)/0.05=10.4\,\mathrm{rad/s}.
\end{aligned}
$$

若两轮上限均为 10 rad/s，就把两轮目标同乘 $$10/10.4$$，得到约 5.38 和 10 rad/s。车速和角速度也同比缩小到约 0.385 m/s 和 0.769 rad/s，曲率保持不变。只压低右轮会把曲率降至约 $$1.88\,\mathrm{m}^{-1}$$，弯就转宽了。

## 换成汽车转向时，Stanley 怎样纠偏

纯追踪用前视点构造圆弧。Stanley 的基本形式在前轴中心量到路径的横向偏差，同时纠正车头方向。约定前进速度为正，左转为正，路径在前轴左侧时误差 $$e$$ 为正，参考航向减车身航向为 $$\psi_e$$。简化前轮转角为

$$
\delta=\psi_e+\arctan(ke/v).
$$

若航向已对齐，$$k=1\,\mathrm{s^{-1}}$$、偏差 0.1 m、车速 1 m/s，转角约为 5.7°。速度降到 0.2 m/s 后变成 26.6°。低速时要处理分母、转角上限和噪声。差速底盘没有前轮转角接口，不能把这个数直接当作角速度。参见 [Stanley 原论文的转向控制部分](https://robots.stanford.edu/papers/thrun.stanley05.pdf)。

## 怎样验证

在仿真里用真值位姿分别检查到路径的最短距离和到同一时刻参考位置的距离。例如在直路上，计划第 3 秒到达 1.2 m 处，小车却只行驶了 1.1 m。它的横向误差可以为零，同一时刻的位置误差却有 0.1 m。

上面的缩放只保证轮速指令不过限。还需在[轨迹规划](../planning/trajectory.md)中检查加速度和障碍物。若计划停车后原地转向，前进速度为零，此时要单独指定角速度，让两轮反向等速旋转。

## 自测

把前视点镜像到车身右侧，其他条件不变，能用什么结果检查坐标轴符号？

<details>
<summary>参考答案</summary>

曲率和车身角速度都应变为负值，左右轮的目标转速互换。此时应由左轮先碰到上限。若仍左转，检查目标点变换方向、坐标轴和轮子编号。

</details>

如果路线本身没有给转弯留出余量，可以回到[导航](../planning/README.md)检查规划条件。

## 参考来源

- Coulter，[Implementation of the Pure Pursuit Path Tracking Algorithm](https://publications.ri.cmu.edu/implementation-of-the-pure-pursuit-path-tracking-algorithm)，CMU-RI-TR-92-01，§2、§3.3、§4。原文横向坐标用 x，本章按车体向左为 y 重推。
- ros2_control Jazzy，[Wheeled Mobile Robot Kinematics · Differential Drive Robot](https://control.ros.org/jazzy/doc/ros2_controllers/doc/mobile_robot_kinematics.html)，差速正、逆运动学。

[返回运动控制目录](README.md) · [下一课 · 从 LQR 到 LQG](optimal.md)

---

**换个故事再读**　[O05 · 每次都追最近的路点，为什么拐不过弯？](../../journey/motion/feedback/tracking.md)
