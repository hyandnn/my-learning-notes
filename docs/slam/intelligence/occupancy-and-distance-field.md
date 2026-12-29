---
title: 概率占据与距离场
description: Occupancy、TSDF、ESDF 分别估计什么，怎样随观测更新？
icon: book-open
course: Robot Perception & SLAM
part: Part V Modern Robot Intelligence
week: 5
chapter: 50
chapter_type: lecture
status: organized
tags: [slam, occupancy, tsdf, esdf]
---

# Chapter 50：概率占据与距离场

## 本章目标

理解占据概率与距离场两类状态，以及 Log Odds、TSDF 融合与 ESDF 查询的分工。

## 本章位置

承接 [地图表示](map-representation.md)。后接 [稠密建图](dense-mapping.md) 讨论表面融合与地图维护。

## 核心问题

占据回答「这里是否被占」，距离场回答「离障碍还有多远」；三者可共享结构，但优化目标不同。

## 正文

### 本章的问题：如何让地图随着观测更新？

上一章区分了地图表示、估计和查询。本章研究两个不同的状态量：空间单元被占据的概率，以及空间位置到障碍表面的距离。前者回答「这里是否被占据」，后者回答「离障碍还有多远」。机器人不能因为某次没有检测到障碍就认定空间为空；同样，不能用一次异常深度永久污染地图。

### Occupancy Grid：把地图变成随机变量

对第 $$i$$ 个 cell，定义 $$m_i\in\{0,1\}$$，其中 1 为 occupied。假设位姿 $$x_t$$ 已知，且用独立 cell 近似联合分布：

$$p(m\mid z_{1:t},x_{1:t})\approx\prod_i p(m_i\mid z_{1:t},x_{1:t}).$$

这是一种计算近似，不意味着相邻空间物理独立。真实的墙面、传感器射线以及共同的位姿误差都会造成相关性。若每个 cell 只有一个 float，更新复杂度就与访问的 cell 数相关，而不必维护指数规模的联合状态。

对一条有效射线，通常将终点附近视为占据证据、终点之前视为自由证据、终点之后保持未知。无效深度和超量程返回必须按照传感器模型单独处理，不能一律当自由空间。

### 从 Bayes 到 Log Odds

令 $$b_t=p(m_i=1\mid z_{1:t},x_{1:t})$$，定义 odds $$O_t=b_t/(1-b_t)$$。在条件独立和静态地图假设下，Bayes 更新为：

$$O_t=O_{t-1}\frac{p(z_t\mid m_i=1,x_t)}{p(z_t\mid m_i=0,x_t)}.$$

取对数 $$l_t=\log O_t$$，如果使用 inverse sensor model $$q_t=p(m_i=1\mid z_t,x_t)$$，且该模型采用的先验为 $$b_0$$，则

$$l_t=l_{t-1}+\operatorname{logit}(q_t)-\operatorname{logit}(b_0),\qquad b_t=\frac{1}{1+e^{-l_t}}.$$

因此每次更新只需加法。这里减去先验是为了不重复计入同一个 prior。取 $$b_0=0.5$$，初始 $$l_0=0$$。一次 hit 设 $$q=0.7$$，增加约 0.847；第二次 hit 后概率约 0.845。再来一次 miss，设 $$q=0.3$$，概率退回 0.7。不是简单对概率取平均，而是累积证据。

工程上可以 clamp log odds，防止过度确信导致旧障碍无法消除。未知 cell 可以不分配内存，或额外维护观测次数。数值恰好为 0.5 不一定表示从未观测，也可能表示正负证据抵消。

### Inverse Sensor Model 与证据质量

| 观测情况 | 推荐的地图更新含义 |
|---|---|
| 可靠障碍表面 | 增加 occupied evidence |
| 射线经过且可信 | 增加 free evidence |
| 遮挡之后 | 不更新 |
| 深度无效、反光或分割边缘不可靠 | 保留未知或降低权重 |
| 传感器重复输出强相关帧 | 降采样或降低更新增益 |

这里可以联系避障中的涂色、消色与 noise：noise 更接近不提供可靠证据，而不是把 cell 的概率强制重置为 0.5。地面是否可通行还与机器人形态相关，不等价于三维空间完全没有物质。

### SDF：把距离变成可查询函数

给定一个具有明确内外的障碍集合 $$\Omega$$，定义外部为正、内部为负：

$$d(\mathbf p)=\begin{cases}\min_{\mathbf q\in\partial\Omega}\|\mathbf p-\mathbf q\|,&\mathbf p\notin\Omega,\\-\min_{\mathbf q\in\partial\Omega}\|\mathbf p-\mathbf q\|,&\mathbf p\in\Omega.\end{cases}$$

零水平集 $$d=0$$ 是表面。若函数在查询点可微，梯度指向距离增加最快的方向。对中心 $$\mathbf p$$、半径 $$r$$ 的圆形机器人，净空约束可写为 $$d(\mathbf p)-r\geq d_{safe}$$；复杂机器人应查询实际 footprint 或多个几何代理，不能只看中心。

### TSDF：融合表面，而不是直接做规划

对相机系中的体素中心 $$\mathbf p^C=(X,Y,Z)$$，投影得到像素 $$(u,v)$$。深度图 $$D(u,v)$$ 存的是 optical-axis depth 时，projective signed distance 可以写为

$$s_t(\mathbf p)=D(u,v)-Z,\qquad f_t(\mathbf p)=\operatorname{clip}(s_t/\mu,-1,1).$$

$$\mu$$ 是 truncation distance。这里只在有效、可见且满足积分范围的体素上计算，不给远在表面背后的遮挡区域随意赋值。对 range sensor 要使用对应的射线几何。该距离近似并非严格欧氏距离。

$$F_t=\frac{W_{t-1}F_{t-1}+w_tf_t}{W_{t-1}+w_t},\quad W_t=\min(W_{t-1}+w_t,W_{max}).$$

若不截断权重，上式是加权平均；当权重饱和后，它更接近有限记忆的更新机制。权重可以依赖深度噪声、入射角或传感器可信度。举例：同一位置两次估计为 0.2、-0.1，权重 2、1，则融合值 0.1。零交叉附近可插值获得表面，而不是只能得到 voxel 中心。

TSDF 的截断与投影近似让它适合重建，但不适合直接作为任意位置的真实净空。

### ESDF：服务距离查询

ESDF（Euclidean Signed Distance Field）需要在已知空间上表达真实或离散近似的最近表面欧氏距离。可从 Occupancy 或 TSDF 提取种子，再向邻域传播距离信息。障碍增加、删除时都要更新；删除某障碍后曾以它为最近种子的 cell 必须重新寻找最近障碍。Unknown 不能自动作为安全自由空间。

| | Occupancy | TSDF | ESDF |
|---|---|---|---|
| 核心量 | 占据概率 | 截断表面距离 | 欧氏净空/有符号距离 |
| 更新 | 射线证据 | 深度加权融合 | 最近障碍传播 |
| 适用 | 自由/占据判断 | 表面重建 | 碰撞检测、路径优化 |

### 工程推演与边界

假设扫地机器人前方是 8 mm 地毯和 30 mm 硬障碍。高度阈值可能将两者都写成 occupied；即使地图分辨率无限高也无法自动修复这个任务语义问题。更合理的架构是将几何证据与 traversability（可通行性）解耦，再按底盘、地毯模式与任务生成规划 cost map。深度观测在边缘不可靠时不涂不消；确认障碍移走后用新自由证据或时间模型消除。

位姿误差也会被积分成地图厚度。若机器人转弯时误差大，重复投影会产生假墙；只改融合权重不能纠正系统性坐标偏差。

## 本章小结

Occupancy 是概率估计，TSDF 是局部表面融合，ESDF 是面向距离查询的表示。三者可以共享数据结构，但优化目标不同。回到 Part II：信息质量决定更新力度，地图状态是否可观测决定哪些值能够被更新。

## 思考题

1. 为什么对连续 30 帧几乎相同的图像进行独立 Bayes 更新会过于自信？
2. 如果将 TSDF 的截断距离从 2 cm 增大到 20 cm，噪声、薄结构、计算量分别会怎样变化？
3. 如果规划器不知道某个 ESDF cell 是 unknown，可能产生什么问题？

## 延伸阅读

- Thrun et al., *Probabilistic Robotics*, 2005，Occupancy Grid Mapping。
- [OctoMap 官方文档](https://octomap.github.io/octomap/doc/)：概率占据与八叉树。
- Oleynikova et al., [Voxblox](https://arxiv.org/abs/1611.03631), IROS 2017：TSDF 到 ESDF 的增量构建。

## 相关笔记

- 上一章：[地图表示](map-representation.md)
- 下一章：[稠密建图与三维重建](dense-mapping.md)
- 应用练习：[用距离场检查窄门净空](../../robotics/planning/collision.md)，判断车心还能偏离中线多少。

---

**换个故事再读**　[L02 · 激光打在椅背上，椅背后面算空吗？](../../journey/mapping/maps/occupancy.md) · [L03 · 知道墙在哪，怎么还答不出离墙多远？](../../journey/mapping/maps/distance.md)
