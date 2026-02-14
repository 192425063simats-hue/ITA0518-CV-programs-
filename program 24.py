import cv2
import numpy as np

# Read the image
image = cv2.imread(r"F:\photos\57_Animal_wallpaper_1080x1920px.jpg.webp")   # change image name if required

# Check if image is loaded
if image is None:
    print("Error: Image not found")
    exit()

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Create structuring element (kernel)
kernel = np.ones((5, 5), np.uint8)

# Apply Black-Hat operation
blackhat_image = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, kernel)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Black-Hat Operation", blackhat_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
