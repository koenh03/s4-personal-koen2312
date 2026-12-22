import cv2
import numpy as np

# Load image in grayscale
image = cv2.imread('building.png', cv2.IMREAD_GRAYSCALE)

# THE FOLOWING LINE SHOULD BE REPLACED BY SOMETHING INTELLIGENT! Maybe filtering? Maybe edge detect? Maybe both?

blurred = cv2.GaussianBlur(image, (5, 5), 1.5)

edge = cv2.Canny(blurred, threshold1=50, threshold2=150)

# Hough Line Transform
lines = cv2.HoughLinesP(edge, 1, np.pi/180, threshold=100, minLineLength=50, maxLineGap=10)

# Convert grayscale to BGR for colored lines
output = cv2.cvtColor(edge, cv2.COLOR_GRAY2BGR)

# Draw lines
if lines is not None:
    for line in lines:
        x1, y1, x2, y2 = line[0]
        cv2.line(output, (x1, y1), (x2, y2), (0, 255, 0), 2)



# Show result
cv2.imshow('Hough Lines', output)
cv2.waitKey(0)
cv2.destroyAllWindows()