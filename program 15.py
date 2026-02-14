import cv2
import numpy as np

# Read the image
image = cv2.imread(r"F:\photos\images.jpg")   # change image name if needed

# Check if image is loaded
if image is None:
    print("Error: Image not found")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Convert to float32 (required for Harris)
gray = np.float32(gray)

# Apply Harris Corner Detection
dst = cv2.cornerHarris(gray, blockSize=2, ksize=3, k=0.04)

# Dilate the result to mark the corners clearly
dst = cv2.dilate(dst, None)

# Mark detected corners in red
image[dst > 0.01 * dst.max()] = [0, 0, 255]

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Harris Corner Detection", image)

cv2.waitKey(0)
cv2.destroyAllWindows()
