import unittest
import numpy as np
import cv2
from unittest.mock import MagicMock
from lidar import lidar_callback 

# Mock LaserScan class to simulate Gazebo message
class MockLaserScan:
    def __init__(self, ranges, angle_min, angle_max):
        self.ranges = ranges
        self.angle_min = angle_min
        self.angle_max = angle_max

class TestLidarCallback(unittest.TestCase):

    def setUp(self):
        # Mock OpenCV functions to suppress GUI during tests
        cv2.imshow = MagicMock()
        cv2.waitKey = MagicMock()

    def test_valid_lidar_data(self):
        ranges = np.linspace(1.0, 5.0, 100).tolist()
        scan = MockLaserScan(ranges, -np.pi/4, np.pi/4)
        lidar_callback(scan)
        cv2.imshow.assert_called_once()
        cv2.waitKey.assert_called_once()

    def test_empty_ranges(self):
        scan = MockLaserScan([], -np.pi/4, np.pi/4)
        lidar_callback(scan)
        cv2.imshow.assert_called_once()
        cv2.waitKey.assert_called_once()

    def test_nan_values(self):
        ranges = [1.0, float('nan'), 2.0, float('nan')] * 25
        scan = MockLaserScan(ranges, -np.pi/4, np.pi/4)
        lidar_callback(scan)
        cv2.imshow.assert_called_once()
        cv2.waitKey.assert_called_once()

    def test_infinite_values(self):
        ranges = [1.0, float('inf'), 2.0, float('-inf')] * 25
        scan = MockLaserScan(ranges, -np.pi/4, np.pi/4)
        lidar_callback(scan)
        # Inf values should be skipped safely
        cv2.imshow.assert_called_once()
        cv2.waitKey.assert_called_once()

if __name__ == "__main__":
    unittest.main()
