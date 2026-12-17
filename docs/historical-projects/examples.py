"""New synthetic-data examples, not historical project firmware.

No hardware or network access. No real actuator, vehicle or power-system control.
"""
from dataclasses import dataclass
from math import isfinite


def finite(value):
    if not isfinite(value):
        raise ValueError("non-finite sample")
    return value


def vehicle_telemetry(speed_kmh, coolant_c, battery_v):
    """H01: summarize already-decoded, synthetic vehicle samples."""
    speed_kmh, coolant_c, battery_v = map(finite, (speed_kmh, coolant_c, battery_v))
    if speed_kmh < 0 or battery_v < 0:
        raise ValueError("invalid sample")
    return {"speed_kmh": speed_kmh, "coolant_c": coolant_c, "battery_v": battery_v}


def joint_position_error(target_deg, measured_deg):
    """H02: offline error calculation, not an actuator controller."""
    return finite(target_deg) - finite(measured_deg)


def transformer_summary(temperature_c, current_a):
    """H03: generic synthetic instrumentation record, no alarm thresholds."""
    return {"temperature_c": finite(temperature_c), "current_a": finite(current_a)}


def training_truth_table(a, b):
    """H05: digital logic for an educational board."""
    return {"and": bool(a and b), "or": bool(a or b), "xor": bool(a) != bool(b)}


def pv_power_samples(samples):
    """H06: offline voltage/current analysis, not inverter firmware."""
    output = []
    for voltage, current in samples:
        voltage, current = finite(voltage), finite(current)
        if voltage < 0 or current < 0:
            raise ValueError("negative PV sample")
        output.append(voltage * current)
    return output


def assistant_intent(text):
    """H07: local text intent classification; no cloud or device commands."""
    return {"hello": "greeting", "time": "clock_query", "help": "help"}.get(
        text.strip().lower(), "unknown")


def dustbin_request(text):
    """H08: text-only UI demonstration, no actuator output."""
    return text.strip().lower() in {"open bin", "open dustbin"}


def irrigation_dashboard(moisture_pct):
    """H09/R05: sensor display, no pump switching."""
    moisture_pct = finite(moisture_pct)
    if not 0 <= moisture_pct <= 100:
        raise ValueError("moisture out of range")
    return {"moisture_pct": moisture_pct}


def parking_count(occupied):
    """H10: aggregate simulated slot states."""
    states = list(occupied)
    if not all(isinstance(state, bool) for state in states):
        raise ValueError("slot states must be boolean")
    return {"total": len(states), "occupied": sum(states),
            "free": len(states) - sum(states)}


def decode_register_pair(high, low):
    """H11: generic unsigned register assembly using synthetic data only."""
    if not all(isinstance(n, int) and 0 <= n <= 65535 for n in (high, low)):
        raise ValueError("expected two unsigned 16-bit integers")
    return (high << 16) | low


@dataclass(frozen=True)
class InventoryEvent:
    asset: str
    event: str


def inventory_counts(events):
    """H12/R11: mock asset inventory; no location or identity data."""
    counts = {}
    for item in events:
        if item.event not in ("in", "out"):
            raise ValueError("unknown inventory event")
        counts[item.asset] = counts.get(item.asset, 0) + (1 if item.event == "in" else -1)
    return counts


def temperature_display(celsius):
    """R06: generic sensor unit conversion."""
    celsius = finite(celsius)
    return {"celsius": celsius, "fahrenheit": celsius * 9 / 5 + 32}


def home_status(light_on, door_open):
    """R02/R03/R04: simulated display state, not remote device control."""
    return {"light_on": bool(light_on), "door_open": bool(door_open)}


if __name__ == "__main__":
    print("Synthetic parking:", parking_count([True, False, False]))
    print("Synthetic solar power (W):", pv_power_samples([(12, 2), (15, 2)]))
    print("Synthetic temperature:", temperature_display(25))
