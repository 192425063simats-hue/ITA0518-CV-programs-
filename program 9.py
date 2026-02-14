import cv2

# Read the image
image = cv2.imread(r"F:\photos\download (1).jpg")   # change image name if needed

# Check if image is loaded
if image is None:
    print("Error: Image not found")
    exit()

# Get original dimensions
height, width = image.shape[:2]

# -------- Scaling to smaller size (Downscaling) --------
scale_down = 0.5   # 50% of original size
small_image = cv2.resize(
    image,
    (int(width * scale_down), int(height * scale_down)),
    interpolation=cv2.INTER_AREA
)

# -------- Scaling to bigger size (Upscaling) --------
scale_up = 1.5     # 150% of original size
big_image = cv2.resize(
    image,
    (int(width * scale_up), int(height * scale_up)),
    interpolation=cv2.INTER_LINEAR
)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Scaled Down Image", small_image)
cv2.imshow("Scaled Up Image", big_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
