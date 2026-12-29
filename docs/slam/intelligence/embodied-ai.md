---
title: Embodied AI
description: 估计与决策怎样在 POMDP 与主动感知中闭环？
icon: book-open
course: Robot Perception & SLAM
part: Part V Modern Robot Intelligence
week: 5
chapter: 60
chapter_type: lecture
status: organized
tags: [embodied-ai, pomdp, active-perception]
---

# Chapter 60：Embodied AI

## 本章目标

把感知、状态估计与行动放进同一闭环，理解 POMDP、主动感知与多时间尺度。

## 本章位置

承接空间世界模型。策略与跨本体动作接口见下一章。

## 核心问题

具身智能不是外形标签；关键是在部分可观测世界中用行动获取信息并完成任务。

## 正文

### 具身智能不是机器人形态的同义词

Embodied AI 关注智能体如何借助其身体、传感器与环境交互，完成任务并在交互中获得信息。它不限定身体必须是人形，也不限定必须使用某种大模型。轮式机器人、机械臂、无人机都具有不同形式的 embodiment。身体的运动能力、感知范围、能耗与接触特性会决定哪些行为可行，以及哪些信息值得收集。

例如同一个「通过狭窄通道」的任务，对扫地机器人、双足机器人和机械臂的动作空间、可行约束和风险完全不同。通用的环境理解能力与身体特定的动作执行能力应区别讨论。

### 感知与行动构成闭环

```text
        ┌──────────── World ──────────────┐
        │                                  │
        ↓                                  ↑
Sensor / Observation → State / Belief → Decision → Action / Body
                             ↑                │
                             └── prediction ──┘
```

实际系统中还有低层反馈控制、执行确认、故障恢复和异步时序。行动改变自身状态，也可能改变环境，同时改变未来可获得的观测。SLAM 不再只是被动接收传感器数据，而可以为主动选择行动提供空间信念。

### POMDP：将估计与决策联系起来

Part II 的 Bayes Filter 告诉我们如何维护 $$b_t(s)=p(s_t=s\mid o_{1:t},a_{0:t-1})$$。Part V 可以进一步定义 partially observable Markov decision process：$$(\mathcal S,\mathcal A,\mathcal O,P,Z,R,\gamma)$$。其中 $$P$$ 是状态转移，$$Z$$ 是观测模型，$$R$$ 是任务奖励或目标评价。

策略可写为 $$\pi(a_t\mid b_t,g)$$，其中 $$g$$ 为任务目标。最优策略原则上最大化未来累计期望收益；工程上通常使用近似规划或模块化策略，而非精确求解整个 belief-space POMDP。

$$V^\pi(b)=\mathbb E_\pi\left[\sum_{k=0}^{\infty}\gamma^k r_{t+k}\mid b_t=b\right].$$

估计器不负责决定所有行动，但它必须提供行动需要的状态和不确定性。规划器不应将最大后验状态当作百分百真实世界。

### Active Perception：行动也可以是为了获得信息

假设机器人前方障碍类别无法确认，继续前进与侧向调整视角的风险不同。侧移可能暂时降低任务进度，却能获得更好的深度、解除遮挡或消除数据关联歧义。

信息增益可用 entropy reduction 表达：

$$IG(a)=H(b_t)-\mathbb E_{o\sim p(o\mid b_t,a)}[H(b_{t+1})],$$

其中对于动态状态，应明确比较同一目标变量或使用预测先验与后验的熵差，避免将动力学本身的状态变化误算为信息增益。一个简化动作目标为 $$U(a)=E[\text{task benefit}]+\lambda IG(a)-\beta\text{cost}(a)$$，并附加碰撞与运动可行约束。

例：地图有两种同等可能的房间布局，离开当前位置的某个视角能完美区分它们，则该离散假设的预期信息增益是 1 bit；另一个视角下两种布局仍不可区分，信息增益为 0。真实系统不需要计算完整联合熵才能应用此思想，可以用可见未知区域、几何退化指标或目标置信度作为代理。

### Affordance：语义如何变成行动可能性？

Affordance 描述对象或环境相对于智能体和任务所提供的行动可能性。例如一张地毯对某底盘可跨越，对另一种可能不可；杯子有可抓取区域，但是否能抓取取决于夹爪、姿态、障碍和物理属性。

可将 $$p(\text{success}\mid s,a,e)$$ 作为学习式 affordance 模型，其中 $$e$$ 表示 embodiment 参数。几何提供可达性和碰撞约束，语义提供目标和候选行为，执行反馈提供真实成功或失败证据。分类标签不能直接推出行为成功。

### 具身系统的多时间尺度

| 层级 | 输入/输出示例 | 典型特点 |
|---|---|---|
| 任务层 | 用户目标 → 子任务 | 低频、语言与全局记忆 |
| 技能/规划层 | 目标与地图 → 路径、抓取候选 | 空间约束与可行性检查 |
| 状态与局部感知层 | 传感器 → pose、障碍、对象 | 高频、观测质量控制 |
| 执行/反馈层 | 目标轨迹 → 实际运动 | 低延迟、限幅、故障检测 |

频率没有固定通用值，取决于硬件和任务。任务层的模型不能阻塞紧急避障；局部反馈发现障碍后可停止并通知高层重新规划。设计接口时要明确 action 的坐标系、单位、有效期、约束与执行结果。

### 工程案例：寻找目标并完成任务

用户要求机器人清扫桌下。系统先利用语义地图检索桌子，结合当前 pose 与障碍层规划路径；到达桌边后使用近端深度确认入口高度及地毯状态。若深度不可靠，可以降低速度、改变观察角度或重新定位。若入口不满足机器人几何约束，应记录不可达，而不是让高层反复发出相同命令。

这个例子体现具身智能的关键：目标理解、空间记忆、状态估计、行动可行性与反馈。仅能够回答「桌子在哪里」的模型还不是一个完整执行系统。

### 仿真、现实与评价

仿真可以提供大量可重复的交互数据和 ground truth，但摩擦、传感器噪声、接触与外观模型可能不同于现实。应分别评价 perception accuracy、task success、路径效率、碰撞/接触风险、干预次数和失败恢复；同时记录真实运行资源与环境覆盖。单次成功不能说明可靠泛化。

## 本章小结

具身智能建立在感知—状态—预测—决策—行动的闭环上。身体不是附加在模型之外的壳，而是决定观测和行动可行性的系统组成。

## 思考题

1. 如果两个机器人共享同样的空间地图，它们是否可以共享相同 action？什么信息可以通用？
2. 主动观察与立即完成任务之间如何权衡？
3. 高层任务成功率高，但偶尔忽略近端障碍，应怎样重新划分安全责任？

## 延伸阅读

- Kaelbling, Littman & Cassandra, *Planning and Acting in Partially Observable Stochastic Domains*, Artificial Intelligence, 1998。
- [Habitat: A Platform for Embodied AI Research](https://arxiv.org/abs/1904.01201), ICCV 2019。
- [Learning to Explore Using Active Neural SLAM](https://arxiv.org/abs/2004.05155)：将 SLAM 与主动探索联系起来。
- [SayCan: Do As I Can, Not As I Say](https://arxiv.org/abs/2204.01691)：语言任务与可执行技能约束。

## 相关笔记

- 上一章：[Spatial World Model](spatial-world-model.md)
- 下一章：[Learning-Based Robot Intelligence](learning-based-robot-intelligence.md)

---

**换个故事再读**　[U03 · 知道把手在哪，就知道门该怎么开吗？](../../journey/learning/embodied/affordance.md)
