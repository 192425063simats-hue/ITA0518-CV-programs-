import cv2
import numpy as np

# Read the image
image = cv2.imread(r"F:\photos\57_Animal_wallpaper_1080x1920px.jpg.webp")   # change image name if required

# Check if image is loaded
if image is None:
    print("Error: Image not found")
    exit()

# Get image dimensions
rows, cols = image.shape[:2]

# Define three points in the original image
pts1 = np.float32([
    [50, 50],
    [200, 50],
    [50, 200]
])

# Define corresponding points in the transformed image
pts2 = np.float32([
    [100, 100],
    [250, 50],
    [100, 250]
])

# Compute Affine Transformation matrix
affine_matrix = cv2.getAffineTransform(pts1, pts2)

# Apply affine transformation
affine_transformed = cv2.warpAffine(image, affine_matrix, (cols, rows))

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Affine Transformed Image", affine_transformed)

cv2.waitKey(0)
cv2.destroyAllWindows()
