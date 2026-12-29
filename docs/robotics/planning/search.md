---
title: 从 A* 搜索到 RRT 采样
description: 手算两条送物路线的代价，理解图上的最优性和采样规划的局限。
icon: book-open
course: Robotics
part: 导航
chapter: 2
chapter_type: lecture
status: organized
---

# 从 A* 搜索到 RRT 采样

[检查完通道](collision.md)，把岔路口画成节点，把已验证可双向通行的路段画成边。假设地图静止，小车可在节点原地转向，暂时只比较路长。起点 S 到货架 G 有两条路线。

* S → A → G，先走 1 m 再走 6 m。
* S → B → G，先走 2 m 再走 3 m，后半段穿过窄门。

## 先比较三种经典搜索

三种方法都维护一批候选节点，区别在于下一个先取谁。

| 算法 | 取出顺序 | 适合的任务 |
| --- | --- | --- |
| BFS 广度优先 | 按入队先后逐层扩展 | 等代价四邻域栅格，找最少步数 |
| Dijkstra | 累计代价最小者优先 | 边权非负，求从起点到多个房间的代价 |
| A* | 累计代价加剩余代价估计 | 已有明确目标，想减少无关扩展 |

在上面的图里，两条路都是两步。BFS 若先访问 A，可能返回 7 m 的路线。Dijkstra 先按 1 m 到 A，再按 2 m 到 B，将到 G 的候选从 7 m 降到 5 m。A* 进一步利用目标方向。若把剩余代价估计全部设为零，就回到了 Dijkstra。

在单位步长的四邻域栅格上，横向差 3 格、纵向差 4 格，忽略障碍至少要走 7 步。这就是曼哈顿距离。若允许每步代价为 √2 的斜走，无障碍时三步斜走加一步直行只需约 5.24，继续用 7 就会高估。可对照 [Red Blob Games 的交互式搜索演示](https://www.redblobgames.com/pathfinding/a-star/introduction.html)。

## 为什么第一次找到终点还要继续

A* 用两个量给候选节点 $$n$$ 排序。$$g(n)$$ 是从 S 到这里已找到的最短路长，$$h(n)$$ 是估计还要走多远。每次从候选队列中取出总估价最小的节点。

$$
f(n)=g(n)+h(n).
$$

从 $$g(S)=0$$ 开始。经过节点 $$u$$ 前往邻居 $$v$$，若 $$g(u)+c(u,v) < g(v)$$，就用更短的路长更新 $$g(v)$$，并记下前驱 $$u$$。这里 $$c$$ 是边长，未到过的节点初始路长为无穷大。

取 S、A、B、G 的剩余距离估计依次为 3、2、2、0 m。下表按估价从小到大列候选项。

| 本轮取出 | 更新后的候选项及总估价（m） | G 的前驱 |
| --- | --- | --- |
| S | A 得 1 + 2 = 3，B 得 2 + 2 = 4 | 未知 |
| A | B 仍为 4，G 得 1 + 6 = 7 | A |
| B | G 改为 2 + 3 = 5 | B |
| G | 回溯得到 S → B → G | B |

若在 G 首次入队时结束，就会多走 2 m。本例的图有限，边长为正，每个节点只展开一次。要保证找到最短路，可以选非负的**一致启发函数**，让 $$h(G)=0$$，并让每条边都满足

$$
h(u)\le c(u,v)+h(v).
$$

这样沿边前进时，总估价不会下降。终点被取出时，尚未走完的候选路线都无法更短。以路长为代价时，可用到目标的直线距离作为估计，三角不等式保证它满足此条件。若改为最短时间，需改用时间下界，例如直线距离除以全程速度上限。

## 关节太多，怎样找路

若把车上的二连杆机械臂换成六关节机械臂，每个关节离散为 20 档，组合已有 $$20^6=64\,000\,000$$ 种。可以从起点逐步生长一棵快速探索随机树（RRT）。每次采样一个构型，从树上最近的节点朝样本试走一小步，整段可行才加入树。到达目标区域后沿前驱回溯。

基本 RRT 不保证最短，窄通道也可能在有限时间内采不到。A* 的最短路保证则只针对给定的图，粗糙的网格同样可能漏掉通道。

## 自测

如果把 B 的剩余距离估为 6 m，其他值不变，结果如何？

<details>
<summary>参考答案</summary>

B 的总估价变成 8 m。经 A 到达的 G 会以 7 m 先出队，错过 5 m 的路线。B 到终点实际只要 3 m，过高的估计破坏了最优性条件。

</details>

## 来源与下一步

* Lynch 与 Park，[Modern Robotics §10.2.4 · Graph Search](https://modernrobotics.northwestern.edu/nu-gm-book-resource/10-2-4-graph-search/) 讲解候选队列和回溯，[§10.5 · Sampling Methods，第 2 部分](https://modernrobotics.northwestern.edu/nu-gm-book-resource/10-5-sampling-methods-for-motion-planning-part-2-of-2/) 演示 RRT 扩展。
* Poole 与 Mackworth，[Artificial Intelligence: Foundations of Computational Agents，第 3 版 §3.7.2](https://artint.info/3e/html/ArtInt3e.Ch3.S7.html) 解释一致性如何保证剪枝后的最优性。

接着给 S → B 这段 2 m 的直路安排速度与停车时机。

[返回导航目录](README.md) · [下一课 · 轨迹生成、局部避障与重规划](trajectory.md)

---

**换个故事再读**　[P02 · 格子走得更少，路就一定更短吗？](../../journey/action/planning/search.md) · [P04 · 六个关节排成格子，要搜到哪一年？](../../journey/action/planning/sampling.md)
