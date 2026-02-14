import cv2

# Read the image
image = cv2.imread(r"F:\photos\download.jpg")

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply Canny edge detection
edges = cv2.Canny(gray, 100, 200)

# Display original image
cv2.imshow("Original Image", image)

# Display edge-detected image
cv2.imshow("Canny Edge Detection", edges)

# Save the output image
cv2.imwrite("edges.jpg", edges)

# Wait and close windows
cv2.waitKey(0)
cv2.destroyAllWindows()
