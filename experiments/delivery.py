"""一维送物车仿真。长度用米，时间用秒，速度用米每秒。"""

from dataclasses import dataclass
from math import isclose, sqrt

GOAL = 2.0
TOLERANCE = 0.01
DT = 0.1
ACCEL = 0.5
MAX_SPEED = 0.4
MAX_RETRIES = 2


def mean_speeds(distance):
    """从静止到静止，每 0.1 秒给出一段平均轮缘线速度。"""
    if distance < 0:
        raise ValueError("只模拟前进")
    if distance == 0:
        return

    peak = min(MAX_SPEED, sqrt(ACCEL * distance))
    ramp = peak / ACCEL
    duration = ramp + distance / peak

    # 对分段线性速度积分，得到各采样时刻的累计轮程。
    previous = 0.0
    step = 1
    while True:
        t = step * DT
        if t >= duration or isclose(t, duration, abs_tol=1e-12, rel_tol=0):
            yield (distance - previous) / DT  # 最后不足一步的时间保持静止
            return
        if t < ramp:
            position = ACCEL * t**2 / 2
        elif t < duration - ramp:
            position = peak * (t - ramp / 2)
        else:
            position = distance - ACCEL * (duration - t)**2 / 2
        yield (position - previous) / DT
        previous = position
        step += 1


@dataclass(frozen=True)
class Result:
    estimate: float
    truth: float
    retries: int

    @property
    def error(self):
        return abs(GOAL - self.truth)

    @property
    def success(self):
        return self.error <= TOLERANCE + 1e-12  # 避免恰好 1 cm 时的浮点舍入误判


def position_sensor(truth):
    """仿真中的独立绝对位置传感器，假定无噪声、无延迟。"""
    return truth


def simulate(travel_ratio, sensor=None):
    """travel_ratio 只作用于仿真环境，规划器只能使用 estimate。"""
    estimate = truth = 0.0
    for retries in range(MAX_RETRIES + 1):
        remaining = GOAL - estimate
        for speed in mean_speeds(remaining):
            wheel_distance = speed * DT
            estimate += wheel_distance
            truth += travel_ratio * wheel_distance
        if sensor is not None:
            estimate = sensor(truth)
        # 只补走前方的剩余路段，超出目标也停车，最终按真实偏差评分。
        if GOAL - estimate <= TOLERANCE + 1e-12:
            break
    return Result(estimate, truth, retries)


if __name__ == "__main__":
    for name, ratio, sensor in [
        ("理想里程计", 1.0, None),
        ("打滑，仅里程计", 0.9, None),
        ("打滑，停车校正", 0.9, position_sensor),
    ]:
        result = simulate(ratio, sensor)
        print(f"{name}  补走 {result.retries} 次  估计 {result.estimate:.3f} m  "
              f"真值 {result.truth:.3f} m  误差 {result.error:.3f} m  "
              f"{'成功' if result.success else '失败'}")
