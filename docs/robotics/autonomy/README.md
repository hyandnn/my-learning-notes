---
title: 机器人学习
description: 从相机换视角的动作，到整项任务的自主成功率。
icon: brain
course: Robotics
part: 机器人学习
chapter: 概览
chapter_type: overview
status: organized
---

# 机器人学习

盒子被挡住了。示范者有时把相机向左移，有时向右移，两边都能看见盒子。为什么照着这些示范训练，机器人却可能一动不动？

## 先看动作是怎样学出来的

- [第 1 课 · 示范与奖励](learning.md)　手算两个相反动作的平均值，再比较换视角和原地等待的回报。
- [第 2 课 · 从 MDP 到强化学习](rl.md)　更新一次 Q 值，再看 PPO 和 SAC 怎样处理连续动作。
- [第 3 课 · 离线学习、ACT 与扩散策略](policies.md)　一次预测一段动作，检查推理时间能否赶上控制周期。

## 再看换个场景还能不能成功

- [第 4 课 · 仿真到实机](transfer.md)　改变包装反光和摩擦，分开排查抓空与滑落。
- [第 5 课 · 世界模型与视觉语言动作策略](embodied.md)　SLAM Part V 解释[动作如何改变未来状态](../../slam/intelligence/world-model.md)。这里用红杯取放比较直接抓、侧移和重新观察。
- [第 6 课 · 仿真、对照与任务验收](evaluation.md)　区分日志回放和闭环试验，给成功、绕路与中途失败分别打分。

若只想对比两套现有策略，可以从第 6 课开始。任务何时重试或退出，见[行为树与失败恢复](../planning/tasks.md)。

## 阶段练习

两套方案在同一批 20 个场景中分别送达 18 次和 19 次。第二套允许人工接管两次，这两次均送达。若目标是全程自主完成，你会如何报告结果？

<details>
<summary>参考答案</summary>

若第一套全程自主，它的自主成功率为 18/20。第二套总送达 19/20，自主成功只有 17/20，同时单列两次接管。再按场景配对比较失败原因。小样本的一次差异还不足以说明哪种方法能稳定泛化。

</details>

试着为[两米停车实验](../delivery.md)选一个独立于里程计的评分依据。

**从故事切入**　[S01 · 看过一百次刹车，能猜到下一次停在哪吗？](../../journey/learning/training/fit.md) · [T01 · 左绕右绕都行，怎么学出一个直行？](../../journey/learning/policy/imitation.md) · [U03 · 知道把手在哪，就知道门该怎么开吗？](../../journey/learning/embodied/affordance.md)
