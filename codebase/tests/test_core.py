import re, sys, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import config
from telemetry import parse_line, normalize
from degradation import DegradationScorer, condition_of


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
