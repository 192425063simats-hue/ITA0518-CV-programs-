import cv2

# Read the image
image = cv2.imread(r"C:\Users\HP\OneDrive\Pictures\Screenshots\Screenshot 2026-02-07 121231.png")

# Apply Gaussian Blur
# (5,5) is the kernel size, 0 is the standard deviation
blur_image = cv2.GaussianBlur(image, (5, 5), 0)

# Display original image
cv2.imshow("Original Image", image)

# Display blurred image
cv2.imshow("Gaussian Blurred Image", blur_image)

# Save the blurred image
cv2.imwrite("gaussian_blur.jpg", blur_image)

# Wait and close windows
cv2.waitKey(0)
cv2.destroyAllWindows()
