---
title: World Model
description: 世界模型相对地图多了什么，action-conditioned 预测为何重要？
icon: book-open
course: Robot Perception & SLAM
part: Part V Modern Robot Intelligence
week: 5
chapter: 58
chapter_type: lecture
status: organized
tags: [world-model, prediction]
---

# Chapter 58：World Model

## 本章目标

把状态、观测与动作条件预测统一到概率状态空间模型，并认清模型误差边界。

## 本章位置

进入 Section 5.4。地图回答「现在是什么」；世界模型进一步回答「行动后会怎样」。

## 核心问题

World Model 不是万能模拟器；它维护任务相关状态，并在动作条件下预测未来。

## 正文

### 为什么需要从 Map 走向 Model？

静态地图可以回答「桌子在哪里」，却不能单独回答「如果我推动桌子旁边的椅子，通道会不会打开」。后者需要关于状态变化、行动与后果的模型。World Model 是一个宽泛术语，本课程重点采用机器人中的工作定义：一种显式或学习得到的、能够利用历史信息估计任务相关世界状态并预测未来（尤其是行动条件下的未来）的内部模型。不同研究对该术语的范围并不完全一致。

这不是全新的数学问题。Part I–II 已学习 state transition、observation model、Bayes Filter；世界模型把这些思想扩展到高维感知、潜在状态与决策场景。

### 概率状态空间模型的统一视角

设真实环境状态 $$s_t$$ 不完全可见，观测 $$o_t$$，机器人 action $$a_t$$。可写出生成模型：

$$p(s_{0:T},o_{0:T}\mid a_{0:T-1})=p(s_0)p(o_0\mid s_0)\prod_{t=1}^T p(s_t\mid s_{t-1},a_{t-1})p(o_t\mid s_t).$$

其中 transition 预测行动后的状态，observation model 预测该状态下可见的信息。任务模型还可定义 reward $$r(s_t,a_t)$$、约束或目标完成条件。Bayesian filtering 仍成立：

$$b_t(s)\propto p(o_t\mid s)\int p(s\mid s',a_{t-1})b_{t-1}(s')ds'.$$

当真实状态包含大量物体、接触关系、隐藏变量时，直接显式建模困难。因此学习模型尝试用 latent state $$z_t$$ 压缩历史，让它保留对未来及任务有用的信息。

### Latent World Model 的模块

```text
实际观测 o_t → Encoder / posterior inference → z_t
                                      ↑          ↓
                   上一状态与行动 → Transition → z_(t+1)
                                                 ↓
                                  Decoder / reward / risk prediction
```

常见设计包括：encoder 将观测转换为特征；transition 根据状态与 action 预测下一状态分布；decoder 预测图像、深度、奖励等；posterior inference 用真实观测修正预测。可以采用确定性、随机性或二者结合的潜在状态。

Ha 与 Schmidhuber 的 *World Models*（2018）使用视觉压缩、时序预测和控制器，展示在学习的内部模型中训练策略的思路。PlaNet、Dreamer 系列进一步将潜在动力学与规划/策略学习结合。这些是代表性路线，并非世界模型的唯一架构。

### 如何学习潜在动力学？

以具有隐状态的简化变分模型为例，设 $$q_\phi(z_t\mid h_t,o_t)$$ 是观测后验，$$p_\theta(z_t\mid h_t)$$ 是基于历史与动作的先验，$$h_t$$ 是递归记忆。一个典型目标可抽象为

$$\mathcal L=\sum_t\mathbb E_q[-\log p_\theta(o_t\mid z_t,h_t)-\log p_\theta(r_t\mid z_t,h_t)]+\beta D_{KL}(q_\phi(z_t\mid h_t,o_t)\|p_\theta(z_t\mid h_t)).$$

这里 KL 使预测先验与看到实际观测后的状态推断保持一致，重建或预测损失约束状态保留有用信息。具体论文的 KL balancing、reward 和 continuation losses 不完全相同。也可以不重建像素，而在特征空间预测未来，使模型更关注任务相关抽象。

如果模型只优化图像重建，可能把大量容量用在墙面纹理，却忽略小障碍物；如果只优化短期 reward，又可能遗漏未来任务需要的空间记忆。表示目标决定哪些信息被保留。

### Action-conditioned prediction：行动为什么重要？

假设当前位置距墙 0.4 m，简化运动模型 $$x_{t+1}=x_t+a_t+w_t$$。向前 0.1 m 与向前 0.3 m 对净空的后果不同；预测模型要比较 $$p(s_{t+1}\mid s_t,a=0.1)$$ 和 $$p(s_{t+1}\mid s_t,a=0.3)$$。只根据视频过去帧外推未来的模型未必能回答这种反事实问题。

实际机器人中，命令 action 与实际执行可能不同（打滑、接触、执行器饱和），应记录真实反馈。训练数据若没有某类 action，模型对该行动的预测只是外推，不能因为生成结果逼真就认为它可靠。行动条件模型也不自动等于具备完整因果识别能力。

### Rollout、Planning 与模型误差

从当前状态抽样未来轨迹 $$z_{t+1:t+H}$$，可评价行动序列：

$$a^*_{t:t+H-1}=\arg\max_a\mathbb E\left[\sum_{k=0}^{H-1}\gamma^k r(z_{t+k},a_{t+k})\right].$$

这是 model-based planning 的抽象。MPC 通常只执行第一步，然后接收真实观测并重规划，以降低长时预测误差。Dreamer 类方法则可在模型的 imagined trajectories 上学习策略。两者都依赖模型误差是否可控。

若每步有 0.02 m 的系统性位置偏差，在同向累计的简化情况下 10 步可能达到 0.2 m；独立零均值误差则具有不同传播规律。不能把 one-step prediction accuracy 直接解释为 long-horizon reliability。

### 世界模型不是万能模拟器

| 类型 | 长处 | 局限 |
|---|---|---|
| 显式物理模型 | 约束清晰、可解释 | 接触、复杂环境难精确建模 |
| Latent dynamics | 压缩高维观测、任务适应 | 隐状态语义不透明、OOD 风险 |
| 视频生成模型 | 表达丰富外观变化 | 几何、动作一致性与物理可靠性需验证 |
| 混合模型 | 结合物理结构与学习残差 | 接口、误差相关性及训练更复杂 |

一个机器人可以同时拥有地图、运动模型、对象状态与学习预测器，不必将全部信息压入单个网络。对安全关键任务，世界模型的预测应通过真实传感器反馈、显式几何与约束验证。

## 本章小结

World Model 的核心是「状态—行动—未来」之间的可预测关系。地图是其中可能的一部分，感知为状态提供证据，动力学给出预测，真实观测不断纠正模型。

## 思考题

1. 一个只能生成下一帧图像、无法接收 action 的模型，对机器人规划有什么局限？
2. 什么情况下显式模型比 latent model 更适合？
3. 世界模型如何表达未观测到的物体以及未来多种可能性？

## 延伸阅读

- Ha & Schmidhuber, [World Models](https://arxiv.org/abs/1803.10122), 2018。
- Hafner et al., [Learning Latent Dynamics for Planning from Pixels (PlaNet)](https://arxiv.org/abs/1811.04551), ICML 2019。
- Hafner et al., [Mastering Diverse Domains through World Models (DreamerV3)](https://arxiv.org/abs/2301.04104)：潜在动力学与 imagined policy learning。

## 相关笔记

- 上一章：[Neural 与 Gaussian Splatting SLAM](neural-gaussian-slam.md)
- 下一章：[Spatial World Model](spatial-world-model.md)

---

**换个故事再读**　[U01 · 会背地图，能预见推门以后发生什么吗？](../../journey/learning/embodied/future.md)
