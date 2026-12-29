---
title: 3D Gaussian Splatting
description: Gaussian 原语如何投影与合成，和 NeRF、传统地图差在哪里？
icon: book-open
course: Robot Perception & SLAM
part: Part V Modern Robot Intelligence
week: 5
chapter: 56
chapter_type: lecture
status: organized
tags: [slam, 3dgs, gaussian-splatting]
---

# Chapter 56：3D Gaussian Splatting

## 本章目标

掌握 3DGS 的参数、投影与 alpha compositing，并与 NeRF、传统地图对照。

## 本章位置

承接 [NeRF](neural-implicit-nerf.md)。下一章把它接回跟踪、建图与回环。

## 核心问题

从沿射线采样转向可微投影场景元素；表示变了，观测仍是图像一致性。

## 正文

### 从沿射线采样到投影场景元素

NeRF 使用连续函数查询射线上的密度与颜色。3D Gaussian Splatting（3DGS）则用一组可优化的三维高斯 primitive 描述场景，并把它们投影到图像平面进行合成。其核心变化不是用高斯概率替代 SLAM 中的 Gaussian Belief，而是换了一种场景参数化和渲染方式。

原始 3DGS（Kerbl 等，2023）通常从已知相机位姿及稀疏重建点初始化，优化可渲染的三维场景，并通过密度控制调整 primitive 数量。

### 一个 Gaussian primitive 包含什么？

$$G_i=(\boldsymbol\mu_i,\Sigma_i,\alpha_i,\mathbf c_i).$$

$$\boldsymbol\mu_i$$ 是世界系中心；$$\Sigma_i$$ 定义三维椭球的大小和方向；$$\alpha_i\in[0,1]$$ 是不透明度参数；$$\mathbf c_i$$ 是颜色（可使用 spherical harmonics 表示视角相关颜色）。空间形状核可以写为

$$g_i(\mathbf x)=\exp\left[-\tfrac12(\mathbf x-\boldsymbol\mu_i)^T\Sigma_i^{-1}(\mathbf x-\boldsymbol\mu_i)\right].$$

为确保协方差正定，可令 $$\Sigma=R\operatorname{diag}(s_x^2,s_y^2,s_z^2)R^T$$，以旋转和正尺度参数化。三个尺度相同时为球形；一个方向很薄、其他方向较长时，可近似局部表面。原始渲染核并不要求使用归一化概率密度的系数。

重要区分：这里的 $$\Sigma_i$$ 描述场景元素的空间形状，不是对其中心位置估计误差的 covariance。若要量化地图不确定性，需另建误差模型。

### 如何投影到图像？

首先将中心变换到相机系 $$\mu_C=R_{CW}\mu_W+t_{CW}$$，三维形状变为 $$\Sigma_C=R_{CW}\Sigma_WR_{CW}^T$$。透视投影为 $$\pi(X,Y,Z)=(f_xX/Z+c_x,f_yY/Z+c_y)$$，在中心处线性化：

$$J_\pi=\begin{bmatrix}f_x/Z&0&-f_xX/Z^2\\0&f_y/Z&-f_yY/Z^2\end{bmatrix}.$$

$$\mu_{2D}=\pi(\mu_C),\quad\Sigma_{2D}\approx J_\pi\Sigma_CJ_\pi^T.$$

这是对非线性透视投影的局部一阶近似。实现中通常加入数值稳定或抗锯齿处理。Gaussian 投影到图像成为椭圆 footprint，而非单个像素。

例：中心在光轴、$$f=500$$ px、横向尺度 1 cm、深度 2 m，则图像横向标准差约 2.5 px；深度变为 1 m 后约 5 px。由此可理解相同物理元素在不同距离下的屏幕覆盖面积。

### Splatting 与 alpha compositing

对于像素 $$u$$，第 $$i$$ 个投影椭圆给出有效 alpha：

$$a_i(u)=\alpha_i\exp[-\tfrac12(u-\mu_{2D,i})^T\Sigma_{2D,i}^{-1}(u-\mu_{2D,i})].$$

按近到远顺序合成（简化形式）：

$$\hat C(u)=\sum_i\mathbf c_i a_i(u)\prod_{j<i}(1-a_j(u))+C_{bg}\prod_i(1-a_i(u)).$$

与 NeRF 的离散体渲染类似，前层的不透明度控制后层的可见性。区别在于 NeRF 主要沿射线查询场，而 3DGS 主要将可见 primitive rasterize 到屏幕，并通过高效分块、排序和合成减少计算。实际排序通常基于深度近似，复杂相交几何可能有误差。

### 如何训练：优化与 density control

固定相机参数时，可优化中心、形状、颜色与 opacity，典型颜色损失形式为 $$\mathcal L=(1-\lambda)\mathcal L_1+\lambda\mathcal L_{DSSIM}$$。梯度经过投影和合成传递到场景参数。仅改变已有 primitive 可能无法覆盖缺失结构，因此原始方法还包括 clone/split 等 densification 与 pruning。概念上：缺细节的区域增加表示容量，低贡献或异常 primitive 删除。

这不是普通点云的均匀插值。参数数量随场景复杂度和优化策略变化。过度 densification 会消耗内存并产生漂浮元素；过度 pruning 则丢失细节和可跟踪结构。

### 3DGS、NeRF 与传统地图比较

| 维度 | NeRF | 3DGS | TSDF/Occupancy |
|---|---|---|---|
| 参数化 | 连续函数/特征编码 | 显式高斯 primitive | 离散几何属性 |
| 图像预测 | 射线积分 | 投影与合成 | 通常几何 raycast |
| 地图修改 | 更新参数、局部特征 | 增删、更新 primitive | 局部 cell 更新 |
| 几何查询 | 需定义密度/表面规则 | 需额外几何约束或转换 | 直接服务几何任务 |

3DGS 不是 mesh，也没有自动保证 watertight surface。椭球可能跨越真实空隙，opacity 不直接是占据概率。高渲染质量可以与不准确的物体厚度同时存在。

### 机器人场景中的取舍

在室内机器人上，3DGS 可以用于重定位、视觉地图显示或预测视角观测。但实时 render 不等于实时 SLAM：还要计算 tracking、mapping、densification、回环、内存管理和 GPU 数据迁移。一个资源有限的平台可以保留局部 Gaussian map 用于视觉任务，另维护低成本 occupancy/ESDF 供高频规划。

若机器人只需要毫米级地面障碍判断，应优先验证深度和表面误差，而非直接追求照片级渲染。渲染损失优化的是外观解释能力，不是碰撞风险。

## 本章小结

3DGS 将连续的局部空间核、显式场景元素与可微 rasterization 结合。它与 NeRF 共享可微图像预测的思想，但具有不同的查询、更新和资源特性。

## 思考题

1. 为什么 Gaussian 的形状 covariance 不等于地图状态 covariance？
2. 投影近似在哪些情况下会不准确？
3. 如果一个 Gaussian 跨过狭窄通道，是否意味着通道被占据？需要何种额外信息判断？

## 延伸阅读

- Kerbl et al., [3D Gaussian Splatting for Real-Time Radiance Field Rendering](https://arxiv.org/abs/2308.04079), SIGGRAPH 2023。[项目页](https://repo-sam.inria.fr/fungraph/3d-gaussian-splatting/)。
- [2D Gaussian Splatting for Geometrically Accurate Radiance Fields](https://arxiv.org/abs/2403.17888), SIGGRAPH 2024：以几何表面准确性为出发点的表示改进。

## 相关笔记

- 上一章：[Neural Implicit 与 NeRF](neural-implicit-nerf.md)
- 下一章：[Neural 与 Gaussian Splatting SLAM](neural-gaussian-slam.md)

---

**换个故事再读**　[L08 · 把房间画成一团团椭球，转头时为什么还像真的？](../../journey/mapping/maps/splats.md)
