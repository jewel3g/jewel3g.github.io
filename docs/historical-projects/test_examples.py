import unittest
from examples import (
    vehicle_telemetry, joint_position_error, transformer_summary,
    training_truth_table, pv_power_samples, assistant_intent,
    dustbin_request, irrigation_dashboard, parking_count,
    decode_register_pair, InventoryEvent, inventory_counts,
    temperature_display, home_status,
)


class TestExamples(unittest.TestCase):
    def test_vehicle(self):
        self.assertEqual(vehicle_telemetry(50, 80, 12)["speed_kmh"], 50)
        with self.assertRaises(ValueError):
            vehicle_telemetry(-1, 80, 12)

    def test_joint(self):
        self.assertEqual(joint_position_error(20, 15), 5)

    def test_transformer(self):
        self.assertEqual(transformer_summary(30, 2)["current_a"], 2)

    def test_training(self):
        self.assertEqual(training_truth_table(True, False),
                         {"and": False, "or": True, "xor": True})

    def test_pv(self):
        self.assertEqual(pv_power_samples([(12, 2), (15, 2)]), [24, 30])
        with self.assertRaises(ValueError):
            pv_power_samples([(-1, 2)])

    def test_assistant(self):
        self.assertEqual(assistant_intent(" HELLO "), "greeting")

    def test_dustbin(self):
        self.assertTrue(dustbin_request("open bin"))

    def test_irrigation(self):
        self.assertEqual(irrigation_dashboard(30)["moisture_pct"], 30)
        with self.assertRaises(ValueError):
            irrigation_dashboard(101)

    def test_parking(self):
        self.assertEqual(parking_count([True, False]),
                         {"total": 2, "occupied": 1, "free": 1})

    def test_registers(self):
        self.assertEqual(decode_register_pair(1, 2), 65538)

    def test_inventory(self):
        events = [InventoryEvent("sample", "in"), InventoryEvent("sample", "out")]
        self.assertEqual(inventory_counts(events), {"sample": 0})

    def test_temperature(self):
        self.assertEqual(temperature_display(25)["fahrenheit"], 77)

    def test_home(self):
        self.assertEqual(home_status(True, False),
                         {"light_on": True, "door_open": False})


if __name__ == "__main__":
    unittest.main()
