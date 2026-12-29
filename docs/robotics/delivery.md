---
title: 综合实验 · 送物车走完两米了吗
description: 用三次可复现的一维仿真，区分轮程、位置估计和实际到达。
icon: book-open
course: Robotics
part: 综合实验
chapter: Lab1
chapter_type: lab
status: organized
---

# 综合实验 · 送物车走完两米了吗

小车从 S 沿直路驶向 2 m 外的 B。轮子完全跟上了计划，为什么还会停在 B 前面？先用纸笔预测三次停车结果，再用本地脚本核对。

## 先把问题缩小

只取[规划路线](planning/search.md)的第一段。初始位置为零，直行、无障碍、不倒车。按照[梯形速度曲线](planning/trajectory.md)把车轮加速到 0.40 m/s 再减速，首段耗时 5.8 s。每 0.1 s 取该段时间内的平均轮缘线速度，乘以时间得到轮程增量 $$\Delta s$$。

在每一步里，仿真器负责真实位置 $$x$$，车上只维护估计 $$\hat x$$。设轮程能转换成车身位移的比例为 $$\alpha$$。这个数只给仿真器。

$$
x\leftarrow x+\alpha\Delta s,\qquad
\hat x\leftarrow\hat x+\Delta s.
$$

比较理想纯滚动与固定比例打滑，再加入停车校正。校正组在每段停稳后读取一次独立、无噪声的绝对位置，直接替换估计。若估计距前方终点超过 1 cm，按剩余距离重算一段从静止到静止的运动，最多补走两次。**评分只看最终真实位置**，绝对误差不超过 1 cm 算成功。

## 复现与手算

在 [my-learning-notes](https://github.com/hyandnn/my-learning-notes) 仓库根目录运行以下命令。[仿真脚本](https://github.com/hyandnn/my-learning-notes/blob/main/experiments/delivery.py)只用 Python 标准库。用手机阅读时，可以直接按下表复算。

~~~bash
python3 experiments/delivery.py
python3 -m unittest discover -s experiments -p 'test_*.py'
~~~

| 条件 | 估计终点 | 真实终点 | 误差 | 结果 |
| --- | ---: | ---: | ---: | --- |
| 纯滚动 | 2.000 m | 2.000 m | 0 | 成功 |
| 位移为轮程的 90%，仅里程计 | 2.000 m | 1.800 m | 20 cm | 失败 |
| 同样打滑，停车校正并补走两次 | 1.998 m | 1.998 m | 2 mm | 成功 |

第三组第一次停车才知道还差 0.20 m。补走时依然打滑，只前进 0.18 m。第二次补走 0.02 m，实际前进 0.018 m，合计 1.998 m。两次距离都不足以达到巡航速度，改用三角形速度曲线。三段分别占 58、13、4 个采样周期，末步剩余时间按静止处理。

## 这次实验能说明什么

- 这里假设车轮精确跟随计划。即使[轮速反馈](control/feedback.md)显示误差为零，编码器仍无法单独识别车身打滑。再准确地积累同一组轮程，位置仍会偏。
- [位置观测](../slam/foundations/prediction-and-correction.md)提供独立信息。校正只改变估计，真正减少停车误差还要靠重规划和执行。真实观测若有噪声，要再考虑[观测检验](../slam/probabilistic/observation-validation.md)和[融合权重](../slam/probabilistic/kalman-filter.md)。
- 本例有已知的一维目标和理想传感器，没有建图、转弯或动态障碍。它只验证这一段的到达条件。进门前仍需[净空检查](planning/collision.md)，到货架还要[确认持有目标](planning/tasks.md)。

## 改一个条件再预测

若位移只剩轮程的一半，两次补走够吗？若传感器总报告 2 m，谁能发现失败？

<details>
<summary>参考答案</summary>

每段后剩余距离减半，三段后还差 0.25 m。第二种情况会提前结束补走，独立评分器仍会报告失败。可在测试文件中对照这两个反例。

</details>

[Modern Robotics §13.4 · Odometry](https://modernrobotics.northwestern.edu/nu-gm-book-resource/13-4-odometry/)说明车轮运动与车身估计的关系。打滑比例与验收阈值为本地教学设定。

[回到跨领域练习](README.md) · [继续学习 SLAM](../slam/README.md)

---

**换个故事再读**　[X06 · 跑了两米，究竟是谁到了终点？](../journey/field/validation/stop.md)
