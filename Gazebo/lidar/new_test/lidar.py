import cv2
import numpy as np
from gz.transport13 import Node
from gz.msgs10.laserscan_pb2 import LaserScan
import time

scan = LaserScan()

def lidar_callback(scan):
    print(f"\nReceived LIDAR scan with {len(scan.ranges)} ranges")

    ranges = np.array(scan.ranges)
    angles = np.linspace(scan.angle_min, scan.angle_max, len(scan.ranges))

    # Print distances of all LIDAR points
    print("LIDAR distances:")
    for i, distance in enumerate(ranges):
        if np.isfinite(distance):  # Filter out invalid measurements (e.g., inf)
            print(f"Point {i}: Distance = {distance:.2f} meters")
        else:
            print(f"Point {i}: Invalid measurement")

    # Convert to Cartesian coordinates
    x = ranges * np.cos(angles)
    y = ranges * np.sin(angles)

    # Create visualization image
    img = np.zeros((500, 500, 3), dtype=np.uint8)
    cx, cy = 250, 250

    for xi, yi in zip(x, y):
        if np.isfinite(xi) and np.isfinite(yi):
            px = int(cx + xi * 50)
            py = int(cy - yi * 50)
            if 0 <= px < 500 and 0 <= py < 500:
                cv2.circle(img, (px, py), 1, (0, 255, 0), -1)

    rotated_img = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)
    cv2.imshow("LIDAR Scan", rotated_img)
    cv2.waitKey(1)


def main():
    node = Node()

    lidar_topic = "/lidar"
    node.subscribe(LaserScan, lidar_topic, lidar_callback)

    print("Listening to LIDAR data...")
    while True:
        time.sleep(0.1)


if __name__ == "__main__":
    main()
