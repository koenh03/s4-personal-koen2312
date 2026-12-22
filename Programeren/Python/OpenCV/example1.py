import cv2
import numpy as np

image = cv2.imread("koen-blue.png")

def gaussian():
    radius=5
    filterd_img_5 = cv2.getGaussianKernel(radius, radius)
    return filterd_img_5

def sobel():
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    sobel_kernel_x = np.array([[-1, 0, 1],
                                [-2, 0, 2],
                                [-1, 0, 1]])


    img = cv2.filter2D(gray, -1, sobel_kernel_x)

# result_image = gaussian()

# cv2.imshow("filterd 5", result_image)


def sharpeningfilter():

    m, n = img.shape 

    mask = np.ones([3, 3], dtype = int) 
    mask = mask / 9
    
    img_new = np.zeros([m, n]) 

    for i in range(1, m-1): 
        for j in range(1, n-1): 
            temp = img[i-1, j-1]*mask[0, 0]+img[i-1, j]*mask[0, 1]+img[i-1, j + 1]*mask[0, 2]+img[i, j-1]*mask[1, 0]+ img[i, j]*mask[1, 1]+img[i, j + 1]*mask[1, 2]+img[i + 1, j-1]*mask[2, 0]+img[i + 1, j]*mask[2, 1]+img[i + 1, j + 1]*mask[2, 2] 
            
            img_new[i, j]= temp 
            
    img_new = img_new.astype(np.uint8)
    return img_new


# # sobel_y = cv2.Sobel(gray,-1, 0,1)
# cv2.imshow("Processed Image", img_new)
# # cv2.imshow("Processed Image", sobel_x)
# cv2.waitKey(0)  # Wait for a key press
# cv2.destroyAllWindows()  # Close the window


def colorfilter():

    img2=cv2.inRange(image, np.array([0, 0, 100]), np.array([100, 100, 255]))

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    lower_blue = np.array([60, 35, 140]) 
    upper_blue = np.array([180, 255, 255]) 

    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    cv2.imshow("Original Image", image)
    cv2.waitKey(0) # Wait for a key press
    cv2.imshow("Processed Image", img2)
    cv2.waitKey(0)  # Wait for a key press
    cv2.imshow("color", mask)
    cv2.waitKey(0)  # Wait for a key press
    cv2.destroyAllWindows()  # Close the window