import cv2
import numpy as np

# Read the image
image = cv2.imread(r"F:\photos\images (1).jpg")   # change to your image file name

# Check if image is loaded
if image is None:
    print("Error: Image not found")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Create a kernel (structuring element)
kernel = np.ones((5, 5), np.uint8)

# Apply dilation
dilated_image = cv2.dilate(gray, kernel, iterations=1)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Dilated Image", dilated_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
