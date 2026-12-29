---
title: 稠密建图与三维重建
description: 深度观测怎样融成全局表面，回环后又如何维护地图？
icon: book-open
course: Robot Perception & SLAM
part: Part V Modern Robot Intelligence
week: 5
chapter: 51
chapter_type: lecture
status: organized
tags: [slam, dense-mapping, reconstruction]
---

# Chapter 51：稠密建图与三维重建

## 本章目标

理解稠密表面融合、frame-to-model tracking，以及回环后地图校正的基本思路。

## 本章位置

承接 [占据与距离场](occupancy-and-distance-field.md)。Section 5.1 收束后进入 [Semantic SLAM](semantic-slam.md)。

## 核心问题

融合不是点云堆叠；地图既服务重建，也反过来约束定位，回环后还要能变形或重建。

## 正文

### 从深度图到全局表面

单帧深度图是相机视角中的 2.5D 观测：每条可见射线通常只有第一个有效表面。三维重建要把不同视角下的这些观测放到同一世界坐标系中，并处理重叠、噪声、遮挡和冲突。Dense mapping 不意味着所有空间都已被观测；墙后、桌底或玻璃表面仍然可能没有可靠数据。

对于内参 $$K$$ 和 optical-axis depth $$D$$，反投影为

$$\mathbf p^C=D(u,v)K^{-1}[u,v,1]^T,\qquad \mathbf p^W=T^W_C\mathbf p^C.$$

坐标变换使用齐次坐标约定。若深度为射线长度，必须先归一化射线方向。双目中 $$Z=fB/d$$，深度误差一阶近似为 $$\sigma_Z\approx fB\sigma_d/d^2=Z^2\sigma_d/(fB)$$。这说明相同的 disparity 误差在远处会造成更大的米制误差。

例：$$f=400$$ px、$$B=0.06$$ m、$$\sigma_d=0.25$$ px，1 m 深度标准差约 1.04 cm，0.5 m 时约 2.6 mm（仅考虑 disparity 噪声）。因此融合不能一律同权。

### 融合不是堆叠

如果多次测量是同一标量的独立无偏高斯观测，最小方差线性融合是

$$\hat z=\frac{\sum_i z_i/\sigma_i^2}{\sum_i1/\sigma_i^2},\qquad \operatorname{Var}(\hat z)=\left(\sum_i1/\sigma_i^2\right)^{-1}.$$

但在空间融合中首先需要确认它们来自同一个表面；遮挡边缘两侧的深度不是同一物理量，直接平均会制造不存在的中间层。相关误差（例如同一标定偏差）也不能通过多次平均消除。

| 表示 | 融合与查询 | 优势 | 代价 |
|---|---|---|---|
| 点云 | 邻域关联、降采样 | 简单、保留原始采样 | 重复点多、拓扑缺失 |
| Surfel | 位置、法向、颜色、半径的更新 | 表面局部连续、适合渲染 | 关联与拓扑变化复杂 |
| TSDF | 体素距离积分、零交叉 | 鲁棒表面融合 | 分辨率与内存受限 |
| Mesh | 顶点与三角形连接 | 显式表面、易于可视化 | 在线编辑、拓扑修正较难 |

### Surfel 与 Mesh

Surfel（surface element）可以表示为 $$s_i=(\mathbf p_i,\mathbf n_i,r_i,\mathbf c_i,w_i)$$。位置与颜色可加权平均，法向融合后重新归一化。关联时考虑空间距离、法向一致性及投影可见性；位于薄物体不同侧的点不应错误合并。

Mesh 明确记录表面连接关系。Marching Cubes 在每个 cube 内依据八个角点的标量符号确定表面交叉并插值生成三角形。若边两端值为 $$F_a,F_b$$ 且异号，零交叉位置为 $$\mathbf p_a+\frac{F_a}{F_a-F_b}(\mathbf p_b-\mathbf p_a)$$。未知角点不能盲目参与提取，否则可能产生虚假封闭表面。

### Frame-to-model tracking：地图与定位互相提供约束

KinectFusion（Newcombe 等，2011）是理解稠密 SLAM 的经典例子。概念流程：

```text
Depth image → Vertex/Normal map → 对齐当前地图预测
                    ↑                  ↓
             Raycast TSDF ← 融合新帧 ← Pose
```

地图经 raycasting 生成预测顶点、法向。当前帧通过 point-to-plane ICP 更新位姿：

$$\min_T\sum_i\rho\big((\mathbf n_i^T(T\mathbf p_i-\mathbf q_i))^2\big).$$

$$\mathbf q_i,\mathbf n_i$$ 是预测地图上的关联表面点和法向。地图比单一上一帧具有更丰富的历史信息，但也引入正反馈风险：错误位姿污染地图，污染地图再产生错误位姿。

平墙场景下 point-to-plane residual 对沿墙平移约束弱；增加更多同方向的平面点并不能解决退化。这是 Ch.14、39 的可观测性在稠密系统中的体现。

### 回环后的地图怎么办？

轨迹优化从 $$T_t$$ 变成 $$T'_t$$ 后，之前积分到世界坐标的观测不会自动移动。三种思路：

- Re-integration：保留关键帧原始深度及位姿，移除旧贡献后重新融合。若原始权重有截断或其他非线性更新，精确逆积分不一定可行。
- Submap：每个子地图内部采用局部坐标系，回环时优化子地图之间的刚体关系；内部累积形变仍需处理。
- Deformation graph：为地图附加形变控制节点，使用约束优化局部几何位置；需保证表面一致性，尤其避免不合理拉伸。

这说明 SLAM 后端并不仅仅是在更新轨迹，它还必须与地图生命周期协同设计。

### 评价重建质量

对估计表面 $$P$$ 和参考表面 $$Q$$，可计算双向最近点距离：$$d(P\to Q)=|P|^{-1}\sum_{p\in P}\min_{q\in Q}\|p-q\|$$，反向类似。前者偏向 accuracy，后者反映 completeness。也可统计阈值内的 precision/recall 及 F-score。比较时明确参考区域、对齐方式、采样密度与阈值；单向距离可能鼓励只重建小块精确表面。

视觉质量高不代表几何可靠；而几何准确也不保证障碍查询延迟、未知空间处理和资源消耗满足机器人要求。

### 工程实例：低矮物体重建

桌腿、线材和地毯卷边的几何尺度可能接近深度噪声与 voxel 大小。大体素会吞掉薄结构，小体素使表面稀疏且资源增长。可采用局部高分辨率区域、置信度驱动融合、保留关键帧或专用障碍层。对于 6 mm 级别避障，应该先量化传感器精度和地面参考误差，再选择地图分辨率，不能仅靠调小 voxel 达到可靠检测。

## 本章小结

稠密建图是观测关联、位姿估计、表面融合和地图维护的联合设计。未来 NeRF/3DGS 依然需要解决这些问题，只是改变了表面或场景的表达与观测预测方式。

## 思考题

1. 为什么同一块墙由两帧观测融合时可能变厚？如何区分位姿误差与深度误差？
2. TSDF 和 surfel 各自怎样处理障碍移动？
3. 如果只保存全局点云而不保留关键帧，回环后还能实现哪些修正？

## 延伸阅读

- Newcombe et al., [KinectFusion: Real-Time Dense Surface Mapping and Tracking](https://www.microsoft.com/en-us/research/publication/kinectfusion-real-time-dense-surface-mapping-tracking/), ISMAR 2011。
- Whelan et al., *ElasticFusion: Dense SLAM Without A Pose Graph*, RSS 2015。
- Lorensen & Cline, *Marching Cubes: A High Resolution 3D Surface Construction Algorithm*, SIGGRAPH 1987。

## 相关笔记

- 上一章：[概率占据与距离场](occupancy-and-distance-field.md)
- 下一章：[Semantic SLAM](semantic-slam.md)

---

**换个故事再读**　[L04 · 多拍了十帧，杯沿怎么变成两层？](../../journey/mapping/maps/dense.md)
