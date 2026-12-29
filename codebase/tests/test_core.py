import math, re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import config
from telemetry import parse_line, normalize
from degradation import (
    DegradationScorer,
    condition_of,
    estimate_rul_passes,
    paris_crack_growth_rate,
)
from safety import ConsecutivePassGate, SafetyMonitor


def test_parse_errors():
    assert parse_line("")[1] == "empty"
    assert parse_line("boot msg")[1] == "non-JSON line"
    assert "malformed" in parse_line('{"a":')[1]
    assert parse_line('{"a":1}')[0] == {"a": 1}


def test_missing_and_fault_never_look_normal():
    t = normalize({"pass_count": 3, "sound": 420, "speed_rpm": 28}, "LIVE")
    assert t["temp_c"] is None and t["status"]["temp"] == "N/A"
    t = normalize({"temp_c": float("nan"), "sound": 99999, "speed_rpm": 5}, "LIVE")
    assert t["status"]["temp"] == "FAULT" and t["status"]["sound"] == "FAULT"
    t = normalize({"temp_c": 30, "status": {"temp": "FAULT"}}, "LIVE")
    assert t["temp_c"] is None and t["status"]["temp"] == "FAULT"


def test_score_progression_and_trend():
    s = DegradationScorer()
    for p in range(1, 6):
        r = s.update(p, "healthy_belt", 0.9, 30, 400)
    assert r["condition"] == "NORMAL"
    for p in range(6, 14):
        r = s.update(p, "center_cut", 0.9, 30, 400)
    assert r["condition"] == "CRITICAL" and r["trend"] == "INCREASING"


def test_failed_sensor_adds_nothing():
    s = DegradationScorer()
    assert s.instant("healthy_belt", 0.9, None, None) == 0.0
    assert condition_of(0) == "NORMAL"


def test_config_matches_ncnn_model_metadata():
    meta_path = config.MODEL_PRIMARY / "metadata.yaml"
    assert meta_path.exists(), f"missing model metadata: {meta_path}"
    text = meta_path.read_text(encoding="utf-8")
    names = [m.group(1).strip() for m in re.finditer(r"^\s+\d+:\s+(.+)$", text, flags=re.M)]
    assert names == config.CLASS_NAMES
    for name in names:
        assert name in config.CLASS_WEIGHTS
        assert name in config.CLASS_SEVERITY
    assert config.YOLO_IMGSZ == 640


def test_paris_crack_growth_rate_valid_and_invalid():
    # da/dN = 1.2e-11 * (8.0 ** 3.0) m/cycle * 1000 mm/m = 6.144e-6 mm/cycle
    rate = paris_crack_growth_rate(8.0, c=1.2e-11, m=3.0)
    assert rate is not None and math.isclose(rate, 6.144e-6, rel_tol=1e-9)
    assert paris_crack_growth_rate(0.0) is None
    assert paris_crack_growth_rate(-5.0) is None
    assert paris_crack_growth_rate(float("nan")) is None


def test_estimate_rul_passes_behavior():
    assert estimate_rul_passes(5.0, 25.0, 0.5) == 40
    assert estimate_rul_passes(25.0, 25.0, 0.5) == 0
    assert estimate_rul_passes(30.0, 25.0, 0.5) == 0
    assert estimate_rul_passes(5.0, 25.0, 0.0) is None
    assert estimate_rul_passes(5.0, 25.0, -0.2) is None
    assert estimate_rul_passes(-1.0, 25.0, 0.5) is None


def test_scorer_rul_helper_matches_defaults():
    s = DegradationScorer()
    res = s.estimate_crack_rul()
    assert res["calibrated"] is False
    assert res["growth_rate_mm_per_pass"] is not None
    assert isinstance(res["remaining_passes"], int) and res["remaining_passes"] > 0


def test_consecutive_pass_gate_rejects_single_pass_spike():
    gate = ConsecutivePassGate(confirm_passes=2)
    assert gate.update("CRITICAL") is False and gate.streak == 1
    # A clean pass resets the transient dust/ore spike counter
    assert gate.update("NORMAL") is False and gate.streak == 0
    # Two consecutive CRITICAL passes confirm the E-stop latch
    assert gate.update("CRITICAL") is False and gate.streak == 1
    assert gate.update("CRITICAL") is True and gate.streak == 2
    gate.reset()
    assert gate.streak == 0


def test_safety_monitor_heartbeat_timeout():
    sm = SafetyMonitor()
    assert sm.status(100.0) == ("NO DATA", None)
    sm.beat(100.0)
    state, age = sm.status(100.0 + config.HEARTBEAT_TIMEOUT_S - 0.5)
    assert state == "HEALTHY" and age < config.HEARTBEAT_TIMEOUT_S
    state, age = sm.status(100.0 + config.HEARTBEAT_TIMEOUT_S + 0.5)
    assert state == "TIMEOUT" and age > config.HEARTBEAT_TIMEOUT_S
