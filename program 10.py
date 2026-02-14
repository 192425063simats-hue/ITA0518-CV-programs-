import cv2

# Read the image
image = cv2.imread(r"F:\photos\images.jpg")   # change image name if required

# Check if image is loaded
if image is None:
    print("Error: Image not found")
    exit()

# Rotate image by 90 degrees clockwise
rotated_image = cv2.rotate(image, cv2.ROTATE_90_CLOCKWISE)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("90 Degree Clockwise Rotated Image", rotated_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
