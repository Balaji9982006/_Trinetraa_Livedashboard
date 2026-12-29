"""Heartbeat monitoring, consecutive-pass false-positive defense, and motor/switch states.

False-positive defense rationale (dusty iron-ore environments):
  Single-frame or single-pass anomalies (falling hematite ore chunks, transient dust
  occlusions, brief lighting glare) must not immediately halt an active conveyor.
  `ConsecutivePassGate` requires `confirm_passes` consecutive `CRITICAL` belt-pass
  assessments before authorizing the software stop latch.

Prototype logic only — NOT an industrial SIL-certified safety system. The physical
hardwired motor E-stop / pull-cord switch remains the primary safety barrier.
"""
import threading, time
import config


class ConsecutivePassGate:
    """Rejects isolated single-pass CRITICAL spikes before escalating to an E-stop latch."""

    def __init__(self, confirm_passes=config.STOP_CONFIRM_PASSES):
        self.confirm_passes = max(1, int(confirm_passes))
        self.streak = 0

    def reset(self):
        self.streak = 0

    def update(self, condition):
        """Feed one scored belt-pass condition; returns True only when latch is confirmed."""
        if str(condition).upper() == "CRITICAL":
            self.streak += 1
        else:
            self.streak = 0
        return self.streak >= self.confirm_passes


class SafetyMonitor:
    def __init__(self):
        self._lock = threading.Lock()
        self.last = None

    def beat(self, t=None):
        with self._lock:
            self.last = t or time.time()

    def reset(self):
        with self._lock:
            self.last = None

    def status(self, now):
        """-> (state, age_s). state: HEALTHY | TIMEOUT | NO DATA"""
        with self._lock:
            last = self.last
        if last is None:
            return "NO DATA", None
        age = now - last
        return ("HEALTHY" if age <= config.HEARTBEAT_TIMEOUT_S else "TIMEOUT"), age


def motor_state_of(tel):
    if not tel:
        return "UNKNOWN"
    if tel.get("motor"):
        return tel["motor"]
    sp = tel.get("speed_rpm")
    if sp is None:
        return "UNKNOWN"
    return "RUNNING (inferred)" if sp > 0 else "STOPPED (inferred)"


def switch_state_of(tel):
    if not tel or not tel.get("safety_switch"):
        return "UNKNOWN (not in telemetry)"
    return tel["safety_switch"]
