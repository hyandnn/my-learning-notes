---
description: 第一次读，从一次停车误差开始。复习时，先用阶段自测找到需要补的那一课。
icon: compass
---

# 阅读指南

## 先猜小车停在哪儿

目标在前方 2 米。轮子按计划转完了，编码器也报了 2 米。地面有点滑，车身每次只走出轮程的九成。此时仪表显示多少？车身实际在哪儿？

<details>
<summary>算完再看结果</summary>

只按轮程估计，仪表仍显示 2 米。车身实际前进了 1.8 米，离目标还差 20 厘米。即便轮速控制完全准确，这个误差也会出现。

现在给车一把能测出实际位置的尺子。停车时读一次数，估计值就可以改成 1.8 米。**改完读数，车还停在原地。** 要让车到达目标，还得重新下达运动指令。

</details>

这一个例子可以沿三条线读下去。

- **定位**　[里程计为什么会漂移](slam/foundations/odometry-and-drift.md)？哪些观测能[修正估计](slam/foundations/prediction-and-correction.md)？
- **控制**　[轮速反馈](robotics/control/feedback.md)能纠正哪种误差？为什么它看不到这里的打滑？
- **验证**　如果每次停车后都能量一次真实位置，补走两次还差多少？打开[两米停车实验](robotics/delivery.md)复算。

## 沿着 SLAM 学

第一次接触机器人，可以从[系统的信息流](slam/foundations/robot-systems.md)开始。Part I 先讲直觉，遇到条件概率再跟着[贝叶斯例题](reference/bayes-worked-example.md)算一遍。

Part II 用到向量、协方差和导数。Part III 需要矩阵乘法和坐标变换。Part IV 把几何与估计放回同一个系统。需要补哪一块，可以先挑一道题。

[基础自测](slam/foundations/summary.md) · [概率自测](slam/probabilistic/summary.md) · [空间自测](slam/spatial/summary.md) · [建图自测](slam/mapping/summary.md) · [进阶自测](slam/intelligence/summary.md)

## 读完一章，换个条件试试

合上答案，先说清楚系统想估计什么、传感器实际测到了什么、模型又假设了什么。把其中一个条件改掉，看看原来的结论是否还能成立。比如把固定打滑换成随机打滑，刚才的 1.8 米还能直接算出来吗？

<details>
<summary>几个容易混淆的词</summary>

**State** 是模型描述的状态。**Belief** 表达我们对状态的概率判断。**Observation** 是传感器提供的证据，如何使用它取决于观测模型和不确定性。

在两米实验里，车身位置、里程计给出的位置估计和传感器读数分别承担不同的角色。只保存一个估计值，也不一定保留了完整的概率分布。

[术语表](reference/glossary.md) · [用状态、观测、预测与校正拆解任务](reference/state-thinking.md)

</details>

已经熟悉 SLAM，可以[按问题选一条路线](roadmap.md)。想对照早期课堂编号，见[课程计划与学习轨迹](slam/study-plan.md)。

继续跟车出发，读 [A02 · 轮子走了两米，车怎么还差二十厘米？](journey/start/system/drift.md)，或到[随手读](journey/short.md)换个故事。
