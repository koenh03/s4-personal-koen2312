import cv2
import pytesseract


def detect_license_plate(image_path):
    image = cv2.imread(image_path)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    filtered = cv2.bilateralFilter(gray, 11, 17, 17)

    edged = cv2.Canny(filtered, 30, 200)

    contours, _ = cv2.findContours(edged.copy(), cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    contours = sorted(contours, key=cv2.contourArea, reverse=True)[:10]

    license_plate = None

    for contour in contours:

        perimeter = cv2.arcLength(contour, True)
        approx = cv2.approxPolyDP(contour, 0.018 * perimeter, True)


        if len(approx) == 4:
            x, y, w, h = cv2.boundingRect(contour)
            license_plate = image[y:y + h, x:x + w]
            cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
            break

    if license_plate is not None:

        plate_text = pytesseract.image_to_string(license_plate, config='--psm 8',lang='eng')
        print("Detected License Plate Text:", plate_text.strip())


        cv2.imshow("Detected Plate", license_plate)
        cv2.imshow("Image", image)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("No license plate detected.")


# Replace with your image path
detect_license_plate('auto.jpg')
