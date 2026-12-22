import unittest
import numpy as np
from gz.transport13 import Node
from gz.msgs10.laserscan_pb2 import LaserScan
import time


# Same functions used in simulation test
def compute_lidar_points(scan):
    ranges = np.array(scan.ranges)
    angles = np.linspace(scan.angle_min, scan.angle_max, len(scan.ranges))

    # Filter invalid ranges
    valid = np.isfinite(ranges)
    ranges = ranges[valid]
    angles = angles[valid]

    x = ranges * np.cos(angles)
    y = ranges * np.sin(angles)
    return x, y


class TestGazeboLidarIntegration(unittest.TestCase):
    def setUp(self):
        self.received_scan = None
        self.node = Node()

        # Setup listener
        def callback(scan):
            self.received_scan = scan

        self.node.subscribe(LaserScan, "/lidar", callback)

    def test_lidar_from_gazebo(self):
        timeout = 15
        start_time = time.time()
        while self.received_scan is None and (time.time() - start_time < timeout):
            time.sleep(0.1)

        self.assertIsNotNone(self.received_scan, "Did not receive LIDAR scan from Gazebo in time.")
        scan = self.received_scan

        x, y = compute_lidar_points(scan)

        print(f"Total scan points: {len(scan.ranges)}; valid computed points: {len(x)}")

        self.assertGreater(len(x), 0, "No valid X points computed")
        self.assertEqual(len(x), len(y), "X and Y arrays differ in length")
        self.assertTrue(np.all(np.isfinite(x)), "Non-finite value found in X")
        self.assertTrue(np.all(np.isfinite(y)), "Non-finite value found in Y")

        # Save to CSV for offline analysis
        import csv
        import os
        filename = "lidar_points.csv"
        with open(filename, mode='w', newline='') as csv_file:
            writer = csv.writer(csv_file)
            writer.writerow(['x', 'y'])
            for xi, yi in zip(x, y):
                writer.writerow([xi, yi])

        print(f"Saved LIDAR points to {os.path.abspath(filename)}")



if __name__ == '__main__':
    unittest.main()
