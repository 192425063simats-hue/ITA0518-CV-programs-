import cv2

# Read the original image
original = cv2.imread(r"F:\photos\images.jpg")   # main image
watermark = cv2.imread(r"F:\photos\images.jpg")       # watermark image

# Check if images are loaded
if original is None or watermark is None:
    print("Error: Image not found")
    exit()

# Resize watermark to fit original image
h, w = original.shape[:2]
watermark = cv2.resize(watermark, (w, h))

# Set transparency factor
alpha = 0.7   # original image weight
beta = 0.3    # watermark weight

# Apply watermark using weighted addition
watermarked_image = cv2.addWeighted(original, alpha, watermark, beta, 0)

# Display images
cv2.imshow("Original Image", original)
cv2.imshow("Watermark Image", watermark)
cv2.imshow("Watermarked Image", watermarked_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
