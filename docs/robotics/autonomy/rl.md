---
title: 从 MDP 到 Q-Learning、PPO 与 SAC
description: 用门口等待和绕行比较不同强化学习方法。
icon: book-open
course: Robotics
part: 机器人学习
chapter: 2
chapter_type: lecture
status: organized
---

# 从 MDP 到 Q-Learning、PPO 与 SAC

把扫地机的选择简化成等待、绕行和回座。马尔可夫决策过程（MDP）需要状态、动作、转移概率、奖励和折扣因子。状态可包含当前位置、电量、剩余区域与门口阻塞情况。若门何时打开取决于已经等待多久，就应把持续时间也纳入状态。真实观测经常只提供部分信息，可用[信念状态](../../slam/foundations/observation-and-belief.md)或历史序列辅助决策。

## 手算一次 Q 更新

$$Q(s,a)$$ 估计在状态 $$s$$ 先做动作 $$a$$ 后能获得的折扣回报。离散动作的 Q-Learning 用下一状态的最高估值构造目标。对非终止转移，

$$
y=r+\gamma\max_{a'}Q(s',a'),\quad
Q_{\rm new}=Q_{\rm old}+\alpha(y-Q_{\rm old}).
$$

等待一步奖励 −1，下一状态最佳动作价值为 6，折扣 0.9，目标就是 4.4。旧值 2，学习率 0.25，更新后为 2.6。若下一状态是真正终点，去掉未来项，结果为 1.25。仅因采样时间窗结束而截断时，要依据任务定义判断是否继续估值。

## 连续动作怎么办

| 方法 | 更新依据 | 用在本例时关注什么 |
| --- | --- | --- |
| 表格 Q-Learning | 状态动作表与最大值 | 适合少量离散技能，细分速度后表格迅速膨胀 |
| PPO | 用新策略与采样策略的概率比乘优势，裁剪目标抑制过大更新 | 可输出连续速度分布，需要持续收集新策略轨迹 |
| SAC | 从回放池更新价值和策略，同时奖励策略熵 | 可复用交互数据，需检查奖励尺度与探索强度 |

例如 PPO 的优势为正、概率比为 1.4、裁剪宽度为 0.2 时，该样本的裁剪目标只按 1.2 倍优势计。它没有把物理速度限制到某个范围。三种方法都需要外部可行性检查。

## 自测

能否把奖励最高的策略直接当作送达率最高的策略？

<details>
<summary>参考答案</summary>

若等待惩罚很大，策略可能通过提前放弃减少扣分。应另记自主送达率、超时和碰撞，检查奖励是否与任务一致。

</details>

## 核对与复习

[Spinning Up · PPO](https://spinningup.openai.com/en/latest/algorithms/ppo.html) · [Spinning Up · SAC](https://spinningup.openai.com/en/latest/algorithms/sac.html)

[返回机器人学习目录](README.md) · [下一课 · 离线学习、ACT 与扩散策略](policies.md)

---

**换个故事再读**　[T05 · 最后才知道送错了，前面哪一步该扣分？](../../journey/learning/policy/value.md) · [T07 · 好不容易学会走路，一次更新怎么又摔了？](../../journey/learning/policy/ppo.md) · [T08 · 为什么给随机尝试也算一点好处？](../../journey/learning/policy/sac.md)
