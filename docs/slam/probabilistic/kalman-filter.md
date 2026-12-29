---
title: Kalman Filter：一维推导与位置-速度模型
description: 从一维 Gaussian 更新推到位置-速度线性 KF，并说明交叉协方差如何传递信息。
icon: book-open
course: Robot Perception & SLAM
part: Part II Probabilistic State Estimation
week: 2
chapter: "16-17"
chapter_type: derivation
status: organized
tags: [slam, kalman-filter, gaussian, kalman-gain, motion-model]
---

# Kalman Filter：一维推导与位置-速度模型

## 本章目标

- 从两个 Gaussian 相乘推导一维更新与完整递归
- 建立位置-速度线性模型，推导 $$\mathbf Q$$ 与协方差传播
- 说明位置观测如何通过交叉协方差间接修正速度

## 本章位置

Bayes Filter 给出递推框架；本章在线性 Gaussian 假设下落到可计算的 Kalman Filter，并用二维运动学例子展示未被直接测量的状态如何获得信息。

## 基本假设

线性模型、Gaussian Belief、零均值且相互独立的过程噪声与观测噪声。

## 符号表

| 符号 | 含义 |
| --- | --- |
| $$\mu^-,P^-$$ | 预测均值与方差 |
| $$K$$ | Kalman Gain |
| $$\nu$$ | Innovation |
| $$\mathbf x=[p,v]^\top$$ | 位置-速度状态 |
| $$\mathbf F,\mathbf Q,\mathbf H,R$$ | 转移、过程噪声、观测与观测噪声 |

## 正文

### 1. 一维更新推导

Prediction 与 Measurement：

$$
x\sim\mathcal N(\mu^-,P^-),\qquad z=x+v,\quad v\sim\mathcal N(0,R)
$$

$$
p(x\mid z)\propto
\exp\left[-\frac{(x-\mu^-)^2}{2P^-}
-\frac{(z-x)^2}{2R}\right]
$$

配方得：

$$
P=\left(\frac1{P^-}+\frac1R\right)^{-1}=\frac{P^-R}{P^-+R}
$$

$$
\mu=\frac{R\mu^-+P^-z}{P^-+R}
$$

定义 $$K=\dfrac{P^-}{P^-+R}$$，则：

$$
\mu=\mu^-+K(z-\mu^-),\qquad P=(1-K)P^-
$$

**推导得到什么**：后验均值是按相对不确定性加权；后验信息是两者信息之和。

**在 SLAM 中怎么用**：$$z-\mu^-$$ 是 Innovation；$$P^-$$ 大或 $$R$$ 小时 $$K$$ 大，更信观测。

### 2. 一维时间递归

$$
x_t=Fx_{t-1}+Bu_t+w_t,\quad w_t\sim\mathcal N(0,Q)
$$

$$
z_t=Hx_t+v_t,\quad v_t\sim\mathcal N(0,R)
$$

$$
\begin{aligned}
\mu_t^- &= F\mu_{t-1}+Bu_t\\
P_t^- &= F^2P_{t-1}+Q\\
\nu_t &= z_t-H\mu_t^-\\
S_t &= H^2P_t^-+R\\
K_t &= \frac{P_t^-H}{S_t}\\
\mu_t &= \mu_t^-+K_t\nu_t\\
P_t &= (1-K_tH)P_t^-
\end{aligned}
$$

### 3. 位置-速度模型

$$
\mathbf x_t=\begin{bmatrix}p_t\\v_t\end{bmatrix},\quad
\mathbf x_t=\mathbf F\mathbf x_{t-1}+\mathbf G a_t
$$

采样间隔内恒速、未知加速度为白噪声：

$$
\mathbf F=\begin{bmatrix}1&\Delta t\\0&1\end{bmatrix},\qquad
\mathbf G=\begin{bmatrix}\frac12\Delta t^2\\\Delta t\end{bmatrix}
$$

若 $$a_t\sim\mathcal N(0,\sigma_a^2)$$：

$$
\mathbf Q=\mathbf G\sigma_a^2\mathbf G^\top
=\sigma_a^2
\begin{bmatrix}
\frac14\Delta t^4&\frac12\Delta t^3\\
\frac12\Delta t^3&\Delta t^2
\end{bmatrix}
$$

> 连续白噪声加速度模型会得到不同 $$\Delta t$$ 次幂的 $$\mathbf Q$$；形式对应不同噪声假设。

### 4. 协方差传播与位置校正速度

$$
\hat{\mathbf x}_t^-=\mathbf F\hat{\mathbf x}_{t-1},\qquad
\mathbf P_t^-=\mathbf F\mathbf P_{t-1}\mathbf F^\top+\mathbf Q
$$

忽略 $$\mathbf Q$$ 时：

$$
\mathbf F\mathbf P\mathbf F^\top=
\begin{bmatrix}
P_{pp}+2\Delta tP_{pv}+\Delta t^2P_{vv}&P_{pv}+\Delta tP_{vv}\\
P_{pv}+\Delta tP_{vv}&P_{vv}
\end{bmatrix}
$$

即使初始 $$P_{pv}=0$$，只要 $$P_{vv}>0$$，运动模型也会产生位置-速度交叉协方差。

只测位置时 $$\mathbf H=\begin{bmatrix}1&0\end{bmatrix}$$：

$$
\mathbf K_t
=\frac1{P_{pp}^-+R}
\begin{bmatrix}P_{pp}^-\\P_{pv}^-\end{bmatrix}
$$

$$
\hat v_t=\hat v_t^-+\frac{P_{pv}^-}{P_{pp}^-+R}\nu_t
$$

**推导得到什么**：位置观测能修正速度，是因为 Motion Model 在协方差中建立了相关性。

**数值例子**：$$\Delta t=1$$，$$\mathbf P_0=\operatorname{diag}(1,4)$$，暂忽略 $$\mathbf Q$$，则 $$\mathbf P_1^-=\begin{bmatrix}5&4\\4&4\end{bmatrix}$$；$$R=1$$ 时 $$\mathbf K=\frac16\begin{bmatrix}5\\4\end{bmatrix}$$。

## 关键直觉

> Kalman Gain 不是手工调出来的融合权重，而是在线性 Gaussian 假设下由相对不确定性推导出的权重。未被直接测量的状态，可通过动力学与交叉协方差接受间接信息。

## 易混点

- Innovation 小只表示观测与预测接近，不等于估计准。
- $$Q$$ 是过程模型不确定性，$$R$$ 是测量不确定性。
- 若 $$P_{pv}^-=0$$，单次位置观测不能改速度；后续 Prediction 可能再建立交叉项。

## 本章小结

1. 一维 KF 更新来自两个 Gaussian 的信息相加与加权。
2. 完整递归是预测协方差 → Innovation → Gain → 校正。
3. 位置-速度 KF 展示：模型相关性让观测信息流向未测状态。
4. 这自然引出可观测性与信息强度问题。

## 思考题

### 思考题 1

$$P^-=9$$、$$R=1$$ 时，$$K$$ 是多少？

<details>
<summary>参考答案</summary>
$$K=9/(9+1)=0.9$$。预测更不确定，更新吸收 90% 的 Innovation。
</details>

### 思考题 2

若 $$P_{pv}^-=0$$，一次位置观测能否修正速度？

<details>
<summary>参考答案</summary>
不能；速度 Gain 分量为 $$P_{pv}^-/(P_{pp}^-+R)$$。后续 Prediction 可能通过 $$\mathbf F$$ 再建交叉协方差。
</details>

## 相关笔记

- [Bayes Filter](bayes-filter.md)
- [可观测性与信息强度](observability.md)
- [预测、校正与融合权重](../foundations/prediction-and-correction.md)

---

**换个故事再读**　[H03 · 一份读数该占几成？](../../journey/location/filters/gain.md) · [H05 · 只量位置，滤波器怎么把速度也改了？](../../journey/location/filters/velocity.md)
