import cv2

# Read the image
image = cv2.imread(r"C:\Users\HP\OneDrive\Pictures\Screenshots\Screenshot 2026-02-07 121231.png")

# Convert the image to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Display the original image
cv2.imshow("Original Image", image)

# Display the grayscale image
cv2.imshow("Grayscale Image", gray_image)

# Save the grayscale image
cv2.imwrite("grayscale.jpg", gray_image)

# Wait for a key press and close windows
cv2.waitKey(0)
cv2.destroyAllWindows()
