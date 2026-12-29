"""Progressive degradation scoring and analytical Paris' Law RUL helper.

Two-stage industrial engineering rationale:
  1. Visual detections aggregated per IR-indexed belt pass are blended with validated
     temperature/acoustic readings via EMA smoothing so isolated frame noise (dust
     occlusion, falling iron ore chunks) does not spike directly into a critical alarm.
  2. `paris_crack_growth_rate` and `estimate_rul_passes` provide a clean Paris' Law
     (da/dN = C * dK^m) analytical formulation to cross-check crack propagation trends.

HONESTY NOTE: Default Paris' Law constants in `config.PARIS_LAW_DEFAULTS` are
uncalibrated illustrative prototype parameters — NOT certified rupture dates or
industrial remaining-useful-life guarantees. Target mine-belt material constants
must be established through tensile/fatigue coupon testing before field deployment.
"""
from collections import deque
import math
import numpy as np
import config

T = config.THRESHOLDS
P = config.PARIS_LAW_DEFAULTS


def condition_of(score):
    """Map smoothed degradation score [0..100] to NORMAL / WARNING / CRITICAL."""
    if score >= T["critical_at"]:
        return "CRITICAL"
    return "WARNING" if score >= T["warning_at"] else "NORMAL"


def stage_of(score):
    """Map smoothed score to the 4-stage operator timeline (NORMAL -> ANOMALY -> WARNING -> CRITICAL)."""
    if score >= T["critical_at"]:
        return "CRITICAL"
    if score >= T["warning_at"]:
        return "WARNING"
    return "ANOMALY" if score >= T["anomaly_at"] else "NORMAL"


def paris_crack_growth_rate(delta_k_mpa_sqrt_m, c=P["c"], m=P["m"]):
    """Compute crack growth per load cycle using Paris' Law: da/dN = C * (delta_K)^m.

    Returns growth rate in **mm/cycle** (converted from m/cycle), or None when inputs
    are non-finite or non-positive so invalid physics states never masquerade as safe.
    """
    try:
        dk, coef, exp = float(delta_k_mpa_sqrt_m), float(c), float(m)
    except (TypeError, ValueError):
        return None
    if any(not math.isfinite(v) or v <= 0 for v in (dk, coef, exp)):
        return None
    rate_m_per_cycle = coef * (dk ** exp)
    if not math.isfinite(rate_m_per_cycle) or rate_m_per_cycle <= 0:
        return None
    return rate_m_per_cycle * 1000.0  # convert m/cycle -> mm/cycle


def estimate_rul_passes(crack_len_mm, critical_crack_mm, growth_rate_mm_per_pass):
    """Estimate remaining belt passes until crack length reaches `critical_crack_mm`.

    Returns:
      - `0` when current crack length already meets or exceeds the critical threshold.
      - Positive `int` (floor) of remaining passes under constant growth rate.
      - `None` when inputs are invalid or growth rate <= 0 (stable / non-propagating).
    """
    try:
        a, ac, rate = float(crack_len_mm), float(critical_crack_mm), float(growth_rate_mm_per_pass)
    except (TypeError, ValueError):
        return None
    if any(not math.isfinite(v) for v in (a, ac, rate)) or a < 0 or ac <= 0:
        return None
    if a >= ac:
        return 0
    if rate <= 0:
        return None
    return int((ac - a) // rate)


class DegradationScorer:
    def __init__(self):
        self.ema = 0.0
        self.hist = deque(maxlen=config.HISTORY_POINTS)   # (pass, score)

    def reset(self):
        self.ema = 0.0
        self.hist.clear()

    def load(self, rows):
        self.reset()
        for p, s in rows:
            self.hist.append((int(p), float(s)))
        if self.hist:
            self.ema = self.hist[-1][1]

    @staticmethod
    def _pts(val, warn, crit, pts):
        if val is None:                      # failed sensor contributes nothing (and is shown as FAULT/N/A in UI)
            return 0.0
        return pts[1] if val >= crit else pts[0] if val >= warn else 0.0

    def instant(self, cls, conf, temp, sound):
        vision = config.CLASS_WEIGHTS.get(cls, 0.0) * (conf or 0.0)
        tp = self._pts(temp, T["temp_warn_c"], T["temp_crit_c"], T["temp_points"])
        sp = self._pts(sound, T["sound_warn"], T["sound_crit"], T["sound_points"])
        return min(100.0, vision + tp + sp)

    def trend(self):
        pts = list(self.hist)[-T["trend_window"]:]
        if len(pts) < 3 or len({p for p, _ in pts}) < 2:
            return "INSUFFICIENT DATA", None
        x, y = zip(*pts)
        slope = float(np.polyfit(x, y, 1)[0])
        if slope > T["trend_eps"]:
            return "INCREASING", slope
        if slope < -T["trend_eps"]:
            return "DECREASING", slope
        return "STABLE", slope

    def estimate_crack_rul(
        self,
        crack_len_mm=P["initial_crack_mm"],
        critical_crack_mm=P["critical_crack_mm"],
        delta_k_mpa_sqrt_m=P["delta_k"],
        c=P["c"],
        m=P["m"],
    ):
        """Return analytical Paris' Law growth rate & pass-based RUL estimate.

        Clearly flagged `calibrated=False` when prototype defaults are used.
        """
        rate = paris_crack_growth_rate(delta_k_mpa_sqrt_m, c=c, m=m)
        rul = estimate_rul_passes(crack_len_mm, critical_crack_mm, rate) if rate is not None else None
        return {
            "crack_len_mm": crack_len_mm,
            "critical_crack_mm": critical_crack_mm,
            "growth_rate_mm_per_pass": rate,
            "remaining_passes": rul,
            "calibrated": False,
        }

    def update(self, pass_count, cls, conf, temp, sound):
        inst = self.instant(cls, conf, temp, sound)
        a = T["ema_alpha"]
        self.ema = inst if not self.hist else a * inst + (1 - a) * self.ema
        self.hist.append((pass_count, self.ema))
        trend, slope = self.trend()
        return {"score": round(self.ema, 1), "instant": round(inst, 1), "trend": trend, "slope": slope,
                "condition": condition_of(self.ema), "stage": stage_of(self.ema)}
