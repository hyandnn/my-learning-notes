---
description: "从最小的一次训练开始，分开读模仿学习与强化学习，再回到具体机器人。"
icon: book
---

# 卷七 · 让经验改变动作

两段漂亮的示范，一段向左，一段向右。从它们学出来的第一台车，偏偏朝中间的箱子直冲过去。

**这一卷只读三篇**

- [S03 · 训练曲线降得很漂亮，换个房间怎么就坏了？](training/split.md)
- [T01 · 左绕右绕都行，怎么学出一个直行？](policy/imitation.md)
- [U03 · 知道把手在哪，就知道门该怎么开吗？](embodied/affordance.md)

## [S · 模型从哪里来](training/README.md)

先让模型学会一件小事，再接入真实的感知与定位。

- [S01 · 看过一百次刹车，能猜到下一次停在哪吗？](training/fit.md)
- [S02 · 猜错了十厘米，网络怎么知道该改哪个数？](training/gradient.md)
- [S03 · 训练曲线降得很漂亮，换个房间怎么就坏了？](training/split.md)
- [S04 · 一次看八张和六十四张，曲线能直接比吗？](training/batch.md)
- [S05 · 杯子挪到角落，还需要从头认一遍吗？](training/cnn.md)
- [S06 · 红杯子旁边的蓝杯子，模型怎么知道你说谁？](training/attention.md)
- [S07 · 有了特征图，怎样变出框、掩码和深度？](training/heads.md)
- [S08 · 网络给了一个深度，能直接塞进 SLAM 吗？](training/depth.md)

## [T · 从示范和试错学动作](policy/README.md)

两条并行读法。可以先学模仿，也可以直接翻到 T04 等门。

- [T01 · 左绕右绕都行，怎么学出一个直行？](policy/imitation.md)
- [T02 · 一次猜十步，真的能少犹豫吗？](policy/chunks.md)
- [T03 · 怎样让模型选左或右，又不在半路变卦？](policy/diffusion.md)
- [T04 · 门还没开，今天值得再等一会儿吗？](policy/mdp.md)
- [T05 · 最后才知道送错了，前面哪一步该扣分？](policy/value.md)
- [T06 · 方向盘可以转任意角度，怎样学会选动作？](policy/policy-gradient.md)
- [T07 · 好不容易学会走路，一次更新怎么又摔了？](policy/ppo.md)
- [T08 · 为什么给随机尝试也算一点好处？](policy/sac.md)
- [T09 · 旧录像里从没出现过的动作，凭什么分最高？](policy/offline.md)

## [U · 想象、语言与身体](embodied/README.md)

让模型预测行动后果，再把一句话变成可检查的动作。

- [U01 · 会背地图，能预见推门以后发生什么吗？](embodied/future.md)
- [U02 · 绕到柜子背后，没见过的一面该画出来吗？](embodied/unseen.md)
- [U03 · 知道把手在哪，就知道门该怎么开吗？](embodied/affordance.md)
- [U04 · 听懂了“拿红杯子”，下一步是谁的关节在动？](embodied/vla.md)
- [U05 · 模型主张直接抓，谁有理由喊停？](embodied/veto.md)

## 桌边实验

把同一画面配上向左和向右两条成功示范。若只能给一个数，怎样做会把车引向障碍物？

<details>
<summary>先猜一下，再核对</summary>

用平方误差拟合单个动作时，对称的两种示范会被平均到中间。可以补上选边的上下文，或保留多种候选再验证可行性。

</details>

接着读 [卷八 · 换一副身体，回到真实世界](../field/README.md)　·　[全书地图](../README.md)
