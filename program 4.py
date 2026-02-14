import cv2

# Read the image
image = cv2.imread(r"F:\photos\57_Animal_wallpaper_1080x1920px.jpg.webp")

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply histogram equalization
equalized = cv2.equalizeHist(gray)

# Display original and equalized images
cv2.imshow("Original Grayscale Image", gray)
cv2.imshow("Histogram Equalized Image", equalized)

# Save output image
cv2.imwrite("equalized.jpg", equalized)

# Wait and close windows
cv2.waitKey(0)
cv2.destroyAllWindows()
