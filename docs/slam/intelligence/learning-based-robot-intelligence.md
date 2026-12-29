---
title: Learning-Based Robot Intelligence
description: 策略、VLA 与显式 SLAM 如何分工，部署边界在哪里？
icon: book-open
course: Robot Perception & SLAM
part: Part V Modern Robot Intelligence
week: 5
chapter: 61
chapter_type: lecture
status: organized
tags: [robot-learning, vla, policy]
---

# Chapter 61：Learning-Based Robot Intelligence

## 本章目标

比较模仿学习、强化学习与 VLA 路线，并判断何时仍需要显式状态估计。

## 本章位置

收束学习式决策。全课程统一框架与自测见 [Chapter 62](unified-framework.md)。

## 核心问题

Action space 连接通用感知与具体身体；VLA 不自动取消 SLAM，但可改变接口位置。

## 正文

### 从预测未来到选择行动

上一章描述了具身智能的闭环。本章关注如何通过数据学习其中的 decision/policy 模块，并理解 Vision-Language-Action（VLA）与传统机器人架构的关系。我们不深入强化学习优化器或控制理论，重点是空间感知、任务状态与动作的接口。

策略 $$\pi_\theta(a\mid o,g,h)$$ 根据当前观测、任务目标和历史选择行动。World Model 预测某个行动的后果，policy 直接或间接选择行动；二者可以结合，但不是同一个概念。一个 VLA 不必拥有显式世界模型，一个世界模型也不必接收自然语言。

### 三种主要学习路线

| 路线 | 数据与目标 | 典型挑战 |
|---|---|---|
| Imitation Learning | 专家轨迹、预测专家动作 | 分布偏移、错误累积 |
| Reinforcement Learning | 交互经验、最大化累计收益 | 数据成本、奖励设计、探索安全 |
| Model-based Learning | 学习动力学、利用预测规划或训练策略 | 模型偏差、长时预测误差 |

Behavior cloning 的典型目标为 $$\min_\theta-\mathbb E_{(o,g,a^*)\sim\mathcal D}\log\pi_\theta(a^*\mid o,g)$$。若动作为连续量且使用固定方差高斯策略，可近似为 MSE。若专家存在多种同样合理的操作方式，简单 MSE 可能输出不可行的平均动作；概率策略、分块动作预测或生成式 action model 可以表达多模态。

训练数据多来自专家成功轨迹，部署时策略可能偏离训练分布，随后遇到从未见过的状态。因此错误恢复数据、闭环采样及真实执行反馈和高质量成功示范同样重要。

### VLM 与 VLA 的区别

Vision-Language Model（VLM）通常从图像和文本中产生语言输出或跨模态特征。VLA 在此基础上生成与机器人执行相关的动作表示，例如离散 action tokens、连续末端位姿增量、动作序列或技能命令。具体接口由模型和机器人定义。

```text
Image / Video ─┐
Language goal ─┼→ Multimodal encoder / policy → Action representation
Robot state ───┘                                   ↓
                                      身体特定解码 / 规划 / 控制
                                                    ↓
                                               Real feedback
```

RT-2（2023）展示将视觉语言知识与机器人动作 token 训练结合的路线；OpenVLA（2024）是开放视觉语言动作模型的代表。它们有不同的模型、训练数据与动作接口，不应认为所有 VLA 都是同一种架构。

### Action space 是连接通用智能与具体身体的核心

动作可以定义为 joint velocity、joint position、end-effector delta pose、移动底盘速度、离散技能等。相同数值在不同平台上可能对应完全不同的物理运动。若使用归一化动作 $$\tilde a\in[-1,1]^d$$，解码需要恢复单位、尺度、坐标系与控制周期。

一种可讨论的跨本体架构是共享 latent action $$z_a$$，由 embodiment-specific decoder $$D_e$$ 输出具体动作：

$$z_a\sim\pi_\theta(z_a\mid o,g,h,e),\qquad a_e=D_e(z_a,s_e).$$

这是设计抽象，而非所有现有模型的标准实现。$$z_a$$ 可以代表意图、技能或低维动作，但其语义必须由训练目标和数据建立。若轮式机器人不能执行某个三维抓取任务，decoder 不能凭空创造能力；还需要能力约束、失败反馈和可行性判定。

例如「接近目标」可以共享空间目标 $$\mathbf p_g$$，但底盘需要生成可行路径，机械臂需要解决可达性和碰撞，双足机器人还需考虑稳定性。共享目标和任务语义通常比直接共享所有电机命令更自然。

### VLA 是否需要 SLAM？

并非每个短时、局部桌面操作任务都需要全局 SLAM。对于跨房间导航、长期目标搜索、动态环境记忆、米制避障和定位恢复，显式空间状态能提供直接可验证的约束。模型可能从历史图像隐式学习定位或记忆，但应通过长时任务测试，而不能凭一次成功假定已解决 SLAM。

可以构建三种接口：

- VLA 只输出高层技能，由成熟定位、地图、规划系统执行。
- VLA 输出局部动作候选，显式空间地图检查碰撞与可达性。
- 将地图、pose、对象状态或查询结果输入 policy，使学习策略利用结构化空间信息。

三者可以混合使用。关键是明确每一层的能力边界和故障责任。

### World Model + VLA 的组合

World Model 可以预测候选 action 后的图像、状态或任务进度；policy 根据预测选择 action，或者通过模型生成训练经验。也可以让 VLA 生成候选动作，再由显式动力学与学习模型进行筛选。示意目标：

$$a^*=\arg\max_{a\in\mathcal A_{feasible}}\big(\hat V(s,a,g)-\lambda\hat R_{risk}(s,a)\big).$$

$$\mathcal A_{feasible}$$ 应由可靠的运动/几何/安全约束提供，而非完全相信预测风险评分。模型生成合理视频不代表机器人真的能实现该运动。对实际执行，必须持续感知、检测偏差并允许停止或重规划。

### 工程评价与部署边界

VLA 需要评估语言理解、未见目标/环境泛化、动作误差、任务成功率、失败恢复、长时延迟、算力和安全干预。数据集评价应区分训练场景与测试场景、机器人类型和任务复杂度。若模型使用 action chunk，一次预测多个动作，执行期间仍应允许高频反馈打断；否则长 chunk 可能增加错误持续时间。

模块化系统更易进行局部验证、复用与替换；学习端到端系统可能更容易共享统计知识并减少手工规则，但内部错误归因、数据需求和实时性需要单独验证。二者不是必然对立，最适合的结构取决于任务与约束。

## 本章小结

机器人学习策略的关键不只是把图像和语言映射到 action，而是使输出与真实身体、空间约束及闭环反馈一致。

## 思考题

1. 如果两个机器人共享视觉语言 backbone，但动作维度不同，可以在哪些层共享参数？
2. VLA 在新环境中能找到物体，却不能安全通过狭窄入口，缺失的是哪种能力？
3. 世界模型预测正确但策略失败、策略成功但世界模型预测错误，各应如何定位问题？

## 延伸阅读

- [RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control](https://arxiv.org/abs/2307.15818), 2023。
- [OpenVLA](https://arxiv.org/abs/2406.09246), 2024。
- [Open X-Embodiment](https://arxiv.org/abs/2310.08864)：跨机器人数据与模型。
- [Diffusion Policy](https://arxiv.org/abs/2303.04137)：连续、多模态动作序列的学习表示。

## 相关笔记

- 上一章：[Embodied AI](embodied-ai.md)
- 下一章：[统一框架](unified-framework.md)
- 应用练习：[从示范和奖励学习动作](../../robotics/autonomy/learning.md)，手算一个平均动作失效的反例，再做[闭环评价](../../robotics/autonomy/evaluation.md)。

---

**换个故事再读**　[U04 · 听懂了“拿红杯子”，下一步是谁的关节在动？](../../journey/learning/embodied/vla.md)
