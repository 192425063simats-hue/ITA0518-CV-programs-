import cv2

# Read the image
image = cv2.imread(r"F:\photos\download.jpg")   # change image name if needed

# Check if image is loaded
if image is None:
    print("Error: Image not found")
    exit()

# Rotate image by 180 degrees
rotated_image = cv2.rotate(image, cv2.ROTATE_180)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("180 Degree Rotated Image", rotated_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
