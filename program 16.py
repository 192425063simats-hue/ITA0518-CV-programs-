import cv2
import numpy as np

# Read the image
image = cv2.imread(r"F:\photos\download.jpg")   # change image name if required

# Check if image is loaded
if image is None:
    print("Error: Image not found")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply Sobel filter in X direction
sobel_x = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)

# Apply Sobel filter in Y direction
sobel_y = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)

# Compute magnitude of gradients
sobel_magnitude = cv2.magnitude(sobel_x, sobel_y)

# Convert to 8-bit image
sobel_magnitude = cv2.convertScaleAbs(sobel_magnitude)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Sobel X", cv2.convertScaleAbs(sobel_x))
cv2.imshow("Sobel Y", cv2.convertScaleAbs(sobel_y))
cv2.imshow("Sobel Edge Detection", sobel_magnitude)

cv2.waitKey(0)
cv2.destroyAllWindows()
