"""滯空時間法:由離地幀、落地幀與拍攝幀率換算滯空時間與跳躍高度。

公式 h = g * t^2 / 8,推導見 notes/01-flight-time.md(由使用者撰寫)。
注意:capture_fps 必須是「實際拍攝幀率」,不可直接信任影片檔頭
(慢動作檔常把 240 fps 標成 30 fps,見 PLAN.md 風險一節)。
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass

G = 9.80665  # 標準重力加速度 (m/s^2)


@dataclass(frozen=True)
class FlightResult:
    flight_time_s: float
    height_m: float

    @property
    def height_cm(self) -> float:
        return self.height_m * 100.0


def flight_time(takeoff_frame: int, landing_frame: int, capture_fps: float) -> float:
    """離地幀到落地幀的滯空時間(秒)。

    takeoff_frame:腳完全離開地面的第一幀。
    landing_frame:腳再次碰到地面的第一幀。
    """
    if capture_fps <= 0:
        raise ValueError(f"拍攝幀率必須為正數,收到 {capture_fps}")
    if landing_frame <= takeoff_frame:
        raise ValueError(
            f"落地幀 ({landing_frame}) 必須大於離地幀 ({takeoff_frame})"
        )
    return (landing_frame - takeoff_frame) / capture_fps


def height_from_flight_time(flight_time_s: float) -> float:
    """由滯空時間(秒)換算跳躍高度(公尺):h = g * t^2 / 8。"""
    if flight_time_s <= 0:
        raise ValueError(f"滯空時間必須為正數,收到 {flight_time_s}")
    return G * flight_time_s**2 / 8.0


def analyze(takeoff_frame: int, landing_frame: int, capture_fps: float) -> FlightResult:
    t = flight_time(takeoff_frame, landing_frame, capture_fps)
    return FlightResult(flight_time_s=t, height_m=height_from_flight_time(t))


def main() -> None:
    parser = argparse.ArgumentParser(description="滯空時間法計算跳躍高度")
    parser.add_argument("--takeoff", type=int, required=True, help="離地幀號")
    parser.add_argument("--landing", type=int, required=True, help="落地幀號")
    parser.add_argument("--fps", type=float, required=True, help="實際拍攝幀率")
    args = parser.parse_args()

    result = analyze(args.takeoff, args.landing, args.fps)
    print(f"滯空時間:{result.flight_time_s * 1000:.1f} ms")
    print(f"跳躍高度:{result.height_cm:.1f} cm")


if __name__ == "__main__":
    main()
