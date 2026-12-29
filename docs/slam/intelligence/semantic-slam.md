---
title: Semantic SLAM
description: 怎样跨帧维护语义地图，并在必要时用语义约束定位？
icon: book-open
course: Robot Perception & SLAM
part: Part V Modern Robot Intelligence
week: 5
chapter: 52
chapter_type: lecture
status: organized
tags: [slam, semantic]
---

# Chapter 52：Semantic SLAM

## 本章目标

把类别、实例与关系写入持久空间状态，并理解跨帧融合与反向定位约束。

## 本章位置

进入 Section 5.2 智能 SLAM。几何地图见 [49–51](map-representation.md)；动态对象见 [Dynamic SLAM](dynamic-slam.md)。

## 核心问题

单帧分割不是 Semantic SLAM；关键是跨时间、跨视角、与位姿一致地维护语义状态。

## 正文

### 几何地图不知道世界中有什么

几何地图描述位置、形状与占据，但同样高度的台阶、地毯或玩具可能需要完全不同的行为。语义 SLAM 将类别、实例、物体属性和关系引入持久空间状态。注意：单帧 segmentation 不是 semantic SLAM；关键在于跨时间、跨视角、与位姿一致地维护语义地图，某些系统还让语义反过来约束定位。

### 扩展 SLAM 的状态

原问题为 $$p(x_{0:t},m\mid z_{1:t},u_{1:t})$$。把地图拆成几何 $$g$$ 与语义 $$c$$，观测拆为几何测量 $$z^g$$、语义测量 $$z^s$$，则目标可写为

$$p(x_{0:t},g,c\mid z^g_{1:t},z^s_{1:t},u_{1:t}).$$

不能默认 $$z^g,z^s$$ 条件独立：同一 RGB 图像生成深度和分割时，遮挡、光照和模糊可能造成相关错误。工程上常用分层系统近似：先估计 pose，再将像素语义投影到地图，但这没有显式优化完整联合分布。

| 粒度 | 表示 | 查询 |
|---|---|---|
| 像素/点/体素 | 类别概率或特征向量 | 此处是地板还是墙面 |
| 实例 | ID、pose、3D bbox、形状、类别 | 同一把椅子是否已见过 |
| 场景图 | 房间、物体及空间关系 | 杯子是否在桌上、桌位于何处 |

Semantic class 表示类别，instance 表示个体；两个外观相同的椅子并不是同一个 landmark。

### 跨帧概率融合

设一个地图元素的类别为 $$C\in\{1,\ldots,K\}$$，先验 $$p_0(k)$$。若分类器输出经校准的 $$q_t(k)=p(C=k\mid z_t)$$，且采用同一先验，则在条件独立近似下

$$p_t(k)=\frac{p_{t-1}(k)q_t(k)/p_0(k)}{\sum_j p_{t-1}(j)q_t(j)/p_0(j)}.$$

若先验均匀，其因子可约掉。假设两类等先验，第一帧 carpet 概率 0.8，第二帧 0.6，融合 odds 为 $$4\times1.5=6$$，概率约 0.857。若两帧源自几乎相同的图像，该结果可能过度自信。

网络 softmax 并不天然等价于准确后验，可利用 held-out data 进行 temperature scaling、按观测可靠性折扣，或用有限记忆更新。被遮挡时不更新；新出现的类别可能意味着实例改变而不只是分类错误。

### 从二维 mask 到三维语义地图

```text
RGB / Depth → Segmentation / Detection → 2D association
                      ↓                         ↓
                Semantic scores → 投影到世界 → map element association
                                                ↓
                                          概率或特征更新
```

步骤：时间对齐、内外参转换、有效深度筛选、可见性验证、数据关联、语义融合。Mask 边界是高风险区，因为前景与背景会被同一个像素或深度窗口混合。实例 bbox 也不表示内部所有点都属于该物体。可使用腐蚀、深度 discontinuity、点云聚类、表面高度与置信度联合筛选可靠 seed，再逐步扩展。

例如地毯 mask 可能覆盖地毯上的鞋。直接将全部深度点标记 carpet 会抹去障碍信息；应维护「语义候选 + 几何支持 + 未确定」三个概念，允许一个空间位置关联不同高度上的不同对象。

### 语义如何反过来提供定位约束？

若第 $$j$$ 个静态物体在世界系的位置为 $$\mathbf o_j$$，机器人观测到相对位置 $$\hat{\mathbf o}_{tj}^C$$，可形成残差

$$r_{tj}=\hat{\mathbf o}_{tj}^C-(T^W_{C,t})^{-1}\mathbf o_j.$$

这里采用三维点或对象中心简化模型；真实 bbox center 随视角变化，不一定是稳定物理中心。联合优化可将物体观测因子与重投影、里程计因子合并，使用各自 covariance 和 robust loss。

语义可以提高数据关联候选质量，但类别相同并不保证同一物体。多个同类物体、对称形状以及可移动家具可能产生错误约束。应通过空间门限、实例外观、可见性和持续时间共同判断。

### Open-vocabulary 与场景图

固定分类器只识别训练类；open-vocabulary map 可以存储图像/文本对齐的特征 $$\mathbf f_i$$，查询文本向量 $$\mathbf e_q$$ 时计算 cosine similarity $$s_i=\mathbf f_i^T\mathbf e_q/(\|\mathbf f_i\|\|\mathbf e_q\|)$$。这种相似度不是占据概率，也不保证存在目标；需要结合空间支持、查询阈值、拒识与验证。

场景图将房间、物体和关系组织成节点、边。关系可帮助查询和高层计划，但「杯子在桌上」必须有几何/观测支持，并且随场景变化更新，不能将语言常识当测量。

### 工程取舍与评价

像素 mIoU 衡量类别区域重叠，但不保证 3D 障碍识别可靠。地图任务还应评估 3D semantic IoU、instance ID consistency、定位误差、unknown/reject coverage、误清除率和下游成功率。对于安全相关的 obstacle map，语义误判与几何误判的损失并不对称。

一个实用设计是保留独立几何、语义与可通行性层：语义提升决策信息，几何约束防止不可靠语义直接清除真实障碍。用质量分级而不是全有全无的语义覆盖。

## 本章小结

Semantic SLAM 的关键不是在点云上涂颜色，而是将语义作为可更新、有不确定性、具有跨帧一致性的空间状态。

## 思考题

1. mask 误把背景识别为 carpet 时，地图端应该怎样防止错误扩大？
2. 物体中心与几何 landmark 在长期定位中有哪些不同假设？
3. 是否应该对所有语义地图元素使用同样的时间衰减？

## 延伸阅读

- McCormac et al., [SemanticFusion](https://arxiv.org/abs/1609.05130), ICRA 2017：CNN 语义预测的跨视角地图融合。
- [ConceptFusion](https://arxiv.org/abs/2302.07241)：开放词汇的三维地图表示。
- [Hydra](https://arxiv.org/abs/2201.13360)：实时 3D 场景图的构建与优化。

## 相关笔记

- 上一章：[稠密建图](dense-mapping.md)
- 下一章：[Dynamic SLAM](dynamic-slam.md)

---

**换个故事再读**　[L05 · 地图上写了杯子，明天还能找到同一只吗？](../../journey/mapping/maps/semantic.md)
