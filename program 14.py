import cv2
import numpy as np

# Read the image
image = cv2.imread(r"F:\photos\images (1).jpg")   # change image name if required

# Check if image is loaded
if image is None:
    print("Error: Image not found")
    exit()

# Get image dimensions
rows, cols = image.shape[:2]

# Define four points in the original image
pts1 = np.float32([
    [50, 50],
    [cols - 50, 50],
    [50, rows - 50],
    [cols - 50, rows - 50]
])

# Define corresponding points in the transformed image
pts2 = np.float32([
    [0, 0],
    [cols, 0],
    [100, rows],
    [cols - 100, rows]
])

# Compute Perspective Transformation matrix
perspective_matrix = cv2.getPerspectiveTransform(pts1, pts2)

# Apply perspective transformation
perspective_transformed = cv2.warpPerspective(image, perspective_matrix, (cols, rows))

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Perspective Transformed Image", perspective_transformed)

cv2.waitKey(0)
cv2.destroyAllWindows()
