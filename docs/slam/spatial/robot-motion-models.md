---
title: 运动模型与传感器观测模型
description: 轮速如何变成带协方差的位姿预测，状态和地图又如何预测传感器读数？
icon: book-open
course: Robot Perception & SLAM
part: Part III Spatial State Estimation
week: 3
chapter: "32-33"
chapter_type: lecture
status: organized
tags: [slam, geometry, state-estimation]
---

# 运动模型与传感器观测模型

## 本章目标

把差速底盘和轮编码器写成位姿预测，并把距离-方位、相机、激光和 IMU 写成从状态到观测的函数。

## 本章位置

[位姿不确定性](pose-uncertainty.md) 说明误差放在哪里。本章给出预测用的 $$f$$ 和校正用的 $$h$$，供 [已知地图定位与数据关联](localization.md) 使用。平面公式是欧氏参数上的线性化；三维位姿要把增量改成与左右扰动一致的 $$\operatorname{Exp}$$。

## 核心问题

已知上一时刻的位姿和“轮子转了多少”，当前位姿的分布是什么？若位姿和地图是真的，传感器应该读到什么？

## 前置知识

[二维旋转与 SE(2)](se2.md)、[里程计漂移](../foundations/odometry-and-drift.md)、[EKF](../probabilistic/ekf.md)、[坐标变换](coordinate-frames.md)。

## 符号表

| 符号 | 含义 | 单位 |
| --- | --- | --- |
| $$x=[X,Y,\theta]^\top$$ | 世界系平面位姿 | $$\mathrm{m},\mathrm{m},\mathrm{rad}$$ |
| $$v_L,v_R$$ | 左右轮速度 | $$\mathrm{m/s}$$ |
| $$b$$ | 轮距，$$b>0$$ | $$\mathrm{m}$$ |
| $$v,\omega$$ | 机体中心线速度、角速度 | $$\mathrm{m/s}$$，$$\mathrm{rad/s}$$ |
| $$Q_u$$ | 输入 $$[v,\omega]$$ 的协方差 | $$2\times2$$ |
| $$Q_w$$ | 额外加性状态噪声协方差 | $$3\times3$$ |
| $$z=h(x,m)+v$$ | 观测、预测函数、噪声 | 与传感器一致 |

## 正文

### 运动模型给出的是分布

预测的形状仍是

$$
x_t=f(x_{t-1},u_t)+w_t,\qquad p(x_t\mid x_{t-1},u_t).
$$

控制指令不是真实运动。地毯、碰撞、打滑、轮径和地面都会让轮速命令和位移脱节。模型输出的是“可能在哪里”，不是真值。

### 差速运动学与两种积分

左右轮速度 $$v_L,v_R$$ 合成

$$
v=\frac{v_R+v_L}{2},\qquad \omega=\frac{v_R-v_L}{b}.
$$

$$v_R=v_L$$ 时直行；$$v_R=-v_L$$ 时原地转。编码器给出轮转角 $$\Delta\phi_L,\Delta\phi_R$$、轮半径 $$r$$ 时，弧长 $$\Delta s_L=r\Delta\phi_L$$，$$\Delta s_R=r\Delta\phi_R$$，再

$$
\Delta s=\frac{\Delta s_R+\Delta s_L}{2},\qquad \Delta\theta=\frac{\Delta s_R-\Delta s_L}{b}.
$$

这是轮式里程计：它测量轮子转过的弧，再通过模型换成机体位移。

**假设**：平面运动、轮子纯滚动且无侧滑。最简单的离散化还假设整个 $$\Delta t$$ 内 $$\theta$$ 不变：

$$
X\leftarrow X+v\cos\theta\,\Delta t,\qquad Y\leftarrow Y+v\sin\theta\,\Delta t,\qquad \theta\leftarrow\theta+\omega\Delta t.
$$

同时前进和转弯时，轨迹是圆弧。$$v,\omega$$ 在 $$\Delta t$$ 内恒定且 $$\omega\neq0$$ 时，积分 $$\dot X=v\cos\theta$$、$$\dot Y=v\sin\theta$$、$$\dot\theta=\omega$$ 得到

$$
\begin{aligned}
\theta'&=\theta+\omega\Delta t,\\
X'&=X+\frac{v}{\omega}\big(\sin(\theta+\omega\Delta t)-\sin\theta\big),\\
Y'&=Y+\frac{v}{\omega}\big(\cos\theta-\cos(\theta+\omega\Delta t)\big).
\end{aligned}
$$

转弯半径是 $$v/\omega$$。$$\omega\to0$$ 时连续退回直线模型。这和 $$SE(2)$$ 指数映射是同一件事：把恒定 twist 积成有限刚体运动。速度随时间变化时，要分段积分。

例：$$b=0.5\,\mathrm{m}$$，$$v_L=0.2$$，$$v_R=0.4\,\mathrm{m/s}$$，起点 $$[0,0,0]^\top$$，$$\Delta t=1\,\mathrm{s}$$。则 $$v=0.3$$，$$\omega=0.4$$，半径 $$0.75\,\mathrm{m}$$，

$$
X'=0.75\sin0.4\approx0.292\,\mathrm{m},\quad Y'=0.75(1-\cos0.4)\approx0.059\,\mathrm{m},\quad\theta'=0.4.
$$

欧拉法给出 $$[0.3,0,0.4]^\top$$，漏掉转弯带来的侧向位移。

### 编码器准，里程计仍会漂

编码器可以准确报告轮子转角。卡住时轮子在转、机体不动，测量没有错，错的是“轮转角 $$\to$$ 机体位移”。严重打滑是模型失效，不是把过程噪声调大就能恢复的小高斯。这和 Part II 的判断一致：创新异常时，先分清是传感器、关联还是运动模型。

过程噪声写成 $$w_t\sim\mathcal N(0,Q)$$ 只是计算模型。来源包括打滑、量化、轮径标定、地面和未建模动态。$$Q$$ 不能把这些都说成零均值高斯已经成立。

### 预测协方差

对欧拉模型，输入 $$u=[v,\omega]^\top$$，

$$
F=\begin{bmatrix}1&0&-v\sin\theta\,\Delta t\\0&1&v\cos\theta\,\Delta t\\0&0&1\end{bmatrix},\qquad
G=\begin{bmatrix}\cos\theta\,\Delta t&0\\\sin\theta\,\Delta t&0\\0&\Delta t\end{bmatrix}.
$$

**假设**：输入噪声、加性状态噪声与上一时刻状态误差相互独立。一阶结果

$$
P'\approx FPF^\top+GQ_uG^\top+Q_w.
$$

$$Q_u$$ 在速度空间，$$GQ_uG^\top$$ 才是它在位姿上的贡献。同一误差来源不能既放进 $$Q_u$$ 又放进 $$Q_w$$。$$F$$ 的第三列把朝向误差转成下一步的位置误差：朝哪开，前进不确定性就指向哪。只靠里程计时不确定性通常积累，但协方差没有“每个元素都严格变大”的一般定理。

> 修订说明：课堂稿把加性噪声和输入噪声都写成 $$Q$$。这里分成 $$Q_w$$ 与 $$Q_u$$。阿克曼和全向底盘在该稿里只有预告，没有推导，本章不补。

### 观测模型是反方向的箭头

运动模型从过去推现在。观测模型问：如果状态是 $$x$$、地图是 $$m$$，传感器应该看到什么？

$$
z_t=h(x_t,m)+v_t,\qquad \hat z=h(x,m),\qquad r=z-\hat z.
$$

残差在观测空间里算，单位必须和 $$z$$ 相同。加性零均值噪声是建模选择，不是传感器的物理定律。

距离-方位：地标 $$m_i=[m_x,m_y]^\top$$，机器人 $$[X,Y,\theta]^\top$$，

$$
\hat r=\sqrt{(m_x-X)^2+(m_y-Y)^2},\qquad \hat\alpha=\operatorname{atan2}(m_y-Y,m_x-X)-\theta.
$$

方向创新要折回与 $$\hat\alpha$$ 相同的角度区间，跨过 $$\pm\pi$$ 的差不是接近 $$2\pi$$ 的误差。

相机：已标定、忽略畸变的针孔模型。世界点经 $${}^C p=T_{CW}\,{}^W p$$（齐次变换后再取三维坐标），要求 $$Z_C>0$$，

$$
u=f_x\frac{X_C}{Z_C}+c_x,\qquad v=f_y\frac{Y_C}{Z_C}+c_y.
$$

观测是像素，状态是位姿，地图是 $$P_W$$。

激光可以理解成：从当前位姿沿某方向，射线应打到地图的何处。工程上不一定做显式光线投射；ICP 是在找一个位姿，使当前扫描和地图或上一帧一致。

IMU 同时受运动、重力和零偏影响。本课程的写法是

$$
\omega_m=\omega+b_g+n_g,\qquad a_m=R^\top(a-g)+b_a+n_a.
$$

$$R$$ 把 IMU 系转到世界系，$$a$$ 与 $$g$$ 在世界系，$$a_m$$ 是 IMU 系比力，单位 $$\mathrm{m/s^2}$$；角速度单位 $$\mathrm{rad/s}$$，零偏与对应测量同单位。视觉惯性状态通常含位置、速度、姿态和两种零偏，不是相机与编码器的加权平均。

### 观测雅可比

欧氏状态附近 $$h(x+\delta x)\approx h(x)+H\delta x$$，$$H=\partial h/\partial x$$。某个方向上 $$H\delta x\approx0$$，观测就几乎不约束它。位姿状态应在与左/右扰动一致的 $$\operatorname{Exp}$$ 上求导，不能把 $$\delta x$$ 理解成对矩阵元或对欧拉角的随意加法。

距离-方位：令 $$d_x=m_x-X$$，$$d_y=m_y-Y$$，$$q=d_x^2+d_y^2>0$$，

$$
H=\begin{bmatrix}-d_x/\sqrt q&-d_y/\sqrt q&0\\ d_y/q&-d_x/q&-1\end{bmatrix}.
$$

记 $$r=\sqrt q$$。$$\partial r/\partial d_x=d_x/r$$，而 $$\partial d_x/\partial X=-1$$，所以 $$\partial\hat r/\partial X=-d_x/r$$，$$\partial\hat r/\partial Y=-d_y/r$$，距离对 $$\theta$$ 的导数为 $$0$$。

方位 $$\hat\alpha=\operatorname{atan2}(d_y,d_x)-\theta$$。在 $$q>0$$ 处，

$$
\frac{\partial\operatorname{atan2}(d_y,d_x)}{\partial d_x}=-\frac{d_y}{q},\qquad
\frac{\partial\operatorname{atan2}(d_y,d_x)}{\partial d_y}=\frac{d_x}{q}.
$$

再乘 $$\partial d_x/\partial X=\partial d_y/\partial Y=-1$$，得到第二行的 $$d_y/q$$ 与 $$-d_x/q$$；对 $$\theta$$ 的导数是 $$-1$$。$$H$$ 因此是 $$2\times3$$：一个地标给两个局部约束，不能单独钉死三个位姿自由度。$$q=0$$ 时方向没有定义，模型不适用。$$H$$ 进入卡尔曼增益、创新协方差和数据关联的门限。

## 公式推导

### 圆弧积分

$$\omega$$ 恒定，故 $$\theta(\tau)=\theta+\omega\tau$$。

$$
X'=X+\int_0^{\Delta t}v\cos(\theta+\omega\tau)\,\mathrm d\tau=X+\frac{v}{\omega}\big(\sin(\theta+\omega\Delta t)-\sin\theta\big).
$$

$$Y$$ 的积分把 $$\cos$$ 的原函数换成 $$-\sin$$，整理后就是正文的第二式。$$\omega\to0$$ 时用 $$\sin\alpha=\alpha+O(\alpha^3)$$、$$1-\cos\alpha=\alpha^2/2+O(\alpha^4)$$ 可收回欧拉直线式。这里不把该极限展开成独立习题。

### 推导得到什么

恒定 $$v,\omega$$ 的有限位移由转角和弦长决定，侧向位移是转弯的几何结果，不是额外噪声。

### 在 SLAM 中怎么用

预测均值用这段积分或等价的 $$SE(2)$$ 指数映射；预测协方差用 $$F,G$$ 把朝向误差和轮速误差送进位姿。观测侧用 $$h$$ 产生和测量同单位的残差，再用 $$H$$ 把残差送回状态。

## 关键直觉

- 运动模型回答“根据过去，我可能在哪”；观测模型回答“如果我在这，我该看见什么”。校正比较的是这两个预测与测量，不是把传感器读数直接当成状态。
- 轮编码器的精度不能代替纯滚动假设。打滑是另一套数据生成过程。
- 一个距离-方位观测只有两行雅可比。缺的那个方向要靠运动、其他地标或别的传感器。

## 思考题

### 思考题 1

编码器非常准，为什么里程计仍会漂？

<details>
<summary>参考答案</summary>

编码器测量轮子转角。从转角到位移还依赖轮径、轮距和纯滚动。打滑或卡死时，轮子的测量可以正确，机体位移却不符合模型。没有外部观测时，这段模型误差会随组合进全局位姿，朝向误差还会放大后续平移。

</details>

### 思考题 2

为什么要先预测观测，再写残差？

<details>
<summary>参考答案</summary>

残差必须在测量所在的空间里计算，单位和几何含义才与噪声协方差一致。距离-方位的角度还要折回主值区间。雅可比再把这个观测差映射成对状态的约束。直接把像素或距离当成位姿增量，帧和单位都对不上。

</details>

## 本章小结

差速模型把轮速变成 $$v,\omega$$，再用直线近似或圆弧积分写成位姿增量，并用 $$F,G$$ 传播输入噪声。观测模型从状态和地图预测测量；距离-方位的 $$H$$ 是 $$2\times3$$，相机是针孔投影，IMU 还带重力与零偏。两侧都依赖坐标系、单位和模型假设。

## 相关笔记

- 上一章：[SE(3) 上的位姿不确定性](pose-uncertainty.md)
- 下一章：[已知地图定位与数据关联](localization.md)
- 反向计算：[从前视点求左右轮速](../../robotics/control/tracking.md)。再用[停车实验](../../robotics/delivery.md)检查纯滚动假设失效时的偏差。
- 来源：合并原「机器人运动模型」与「传感器观测模型」。噪声符号拆成 $$Q_u,Q_w$$；未讲解的底盘类型不补公式。

---

**换个故事再读**　[C01 · 车一拐弯，左右轮为什么要吵架？](../../journey/start/sensors/wheels.md) · [I02 · 轮子、陀螺和墙距，谁负责往前推？](../../journey/location/localization/models.md)
