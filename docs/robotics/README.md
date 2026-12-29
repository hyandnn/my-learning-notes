---
title: 跨领域练习
description: 用停车、漏扫和搬运三个案例，练习从故障现象找证据。
icon: flask
---

# 跨领域练习

同样一句“到达目标”，里程计、控制器和任务记录可能各有一套判断。任选一个案例，先写下要看的两条记录，再展开答案。

## 送物车走完两米了吗

轮速完全跟上指令，里程计显示 2 m，地面标记却还在车前 20 cm。把轮速控制的增益调大，车就能停准吗？

<details>
<summary>先分清轮子转了多远和车身走了多远</summary>

[轮速反馈](control/feedback.md)只看目标与实测轮速的差。用一份独立的位置观测和同一时段的轮程对照，才能检查纯滚动假设。即便[预测与校正](../slam/foundations/prediction-and-correction.md)把估计改回 1.8 m，车身也还在原地，需要重新规划并执行剩下的一段。

若误差主要发生在转弯，再对照[差速运动模型](../slam/spatial/robot-motion-models.md)和[路径跟踪](control/tracking.md)，从转弯指令反算两轮应有的速度。

</details>

[动手复现两米停车实验](delivery.md) · 可用纸笔或 Python 比较三次停车结果。

## 清扫结束，地图上还有一条白带

把显示的轨迹、刷头覆盖记录和实际地面放在一起。什么情况下应当先查定位？

<details>
<summary>看白带出现的位置和时间</summary>

- 门口就断了。用[距离场](../slam/intelligence/occupancy-and-distance-field.md)和[车体轮廓](planning/collision.md)检查剩余净空。
- 两趟轨迹之间有缝。对照[实际扫幅与条带间距](planning/coverage.md)，同时检查刷头有没有开启。
- [回环校正](../slam/mapping/loop-closure.md)后整片记录错位。先查历史轨迹和覆盖记录是否用同一版地图，再决定[从哪里补扫](planning/vacuum.md)。

即使刷头经过，仍需独立观察地面才能判断清洁效果。

</details>

## 把盒子送到桌边，算交付成功吗

机械臂到了指定高度，夹爪也张开了。现在能把这次取放记为成功吗？

<details>
<summary>检查放手之前和之后</summary>

先看[夹持力](applications/grasp.md)和盒子相对手的位置，排除途中滑落。再核实桌面是否已接管重量，松手后盒子是否留在交付区。若桌面估计高度有误，可结合[雅可比与线性化](../slam/probabilistic/jacobian.md)理解关节微小转动怎样改变指尖位置，再看[柔顺放置](applications/compliance.md)怎样限制额外压力。

[具身智能](../slam/intelligence/embodied-ai.md)把动作后的新观测作为决策依据。把这一点写进[任务切换条件](planning/tasks.md)，再用[独立的验收指标](autonomy/evaluation.md)核对最终结果。

</details>

**从故事切入**　[X03 · 录像上成功了，装回车上为什么反而失败？](../journey/field/validation/closed-loop.md) · [X06 · 跑了两米，究竟是谁到了终点？](../journey/field/validation/stop.md)
