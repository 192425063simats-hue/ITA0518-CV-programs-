import cv2
import numpy as np

# Read the input image
image = cv2.imread(r"F:\photos\57_Animal_wallpaper_1080x1920px.jpg.webp")   # Give your image path here

# Check if image loaded
if image is None:
    print("Error: Image not found")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply Threshold Segmentation
threshold_value = 127   # You can change this value
max_value = 255

ret, segmented = cv2.threshold(gray, threshold_value, max_value, cv2.THRESH_BINARY)

# Show Results
cv2.imshow("Original Image", image)
cv2.imshow("Grayscale Image", gray)
cv2.imshow("Segmented Image", segmented)

cv2.waitKey(0)
cv2.destroyAllWindows()
