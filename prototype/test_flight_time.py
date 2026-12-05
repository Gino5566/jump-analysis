import pytest

from flight_time import G, analyze, flight_time, height_from_flight_time


class TestFlightTime:
    def test_basic(self):
        # 240 fps 下相差 181 幀
        assert flight_time(100, 281, 240.0) == pytest.approx(181 / 240)

    def test_one_frame(self):
        # 最小合法輸入:只差 1 幀
        assert flight_time(0, 1, 240.0) == pytest.approx(1 / 240)

    def test_landing_equal_takeoff_raises(self):
        with pytest.raises(ValueError):
            flight_time(100, 100, 240.0)

    def test_landing_before_takeoff_raises(self):
        with pytest.raises(ValueError):
            flight_time(281, 100, 240.0)

    def test_zero_fps_raises(self):
        with pytest.raises(ValueError):
            flight_time(100, 281, 0.0)

    def test_negative_fps_raises(self):
        with pytest.raises(ValueError):
            flight_time(100, 281, -240.0)


class TestHeight:
    def test_known_case(self):
        # PLAN.md 的驗證案例:滯空 0.756 秒對應約 0.70 m
        assert height_from_flight_time(0.756) == pytest.approx(0.70, abs=0.005)

    def test_formula(self):
        # 對照公式本身:t = 1 s 時 h = g / 8
        assert height_from_flight_time(1.0) == pytest.approx(G / 8)

    def test_zero_time_raises(self):
        with pytest.raises(ValueError):
            height_from_flight_time(0.0)

    def test_negative_time_raises(self):
        with pytest.raises(ValueError):
            height_from_flight_time(-0.5)


class TestAnalyze:
    def test_end_to_end(self):
        # 240 fps、差 181 幀 → t ≈ 0.754 s → h ≈ 0.697 m
        result = analyze(100, 281, 240.0)
        assert result.flight_time_s == pytest.approx(181 / 240)
        assert result.height_m == pytest.approx(G * (181 / 240) ** 2 / 8)
        assert result.height_cm == pytest.approx(result.height_m * 100)

    def test_one_frame_error_at_240fps(self):
        # PLAN.md 誤差表:約 70 cm 的跳躍在 240 fps 下差 1 幀,高度差約 0.8 cm
        base = analyze(100, 281, 240.0)
        off_by_one = analyze(100, 282, 240.0)
        diff_cm = off_by_one.height_cm - base.height_cm
        assert diff_cm == pytest.approx(0.8, abs=0.1)

    def test_lower_fps_larger_error(self):
        # 幀率越低,差 1 幀造成的高度誤差越大(誤差表的趨勢)
        def one_frame_error_cm(fps: float, frames: int) -> float:
            return analyze(0, frames + 1, fps).height_cm - analyze(0, frames, fps).height_cm

        # 同樣約 0.75 s 的滯空時間
        err_240 = one_frame_error_cm(240.0, 181)
        err_120 = one_frame_error_cm(120.0, 90)
        err_60 = one_frame_error_cm(60.0, 45)
        assert err_240 < err_120 < err_60
