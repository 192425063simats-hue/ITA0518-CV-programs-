import cv2

# Read the image
image = cv2.imread(r"F:\photos\57_Animal_wallpaper_1080x1920px.jpg.webp")   # Give your image path here

# Check if image loaded successfully
if image is None:
    print("Error: Image not found!")
    exit()

# Display original image
cv2.imshow("Original Image", image)

# --------------------------------
# Step 1: Select ROI (Cropping)
# --------------------------------
# Format: image[y1:y2, x1:x2]
roi = image[100:250, 150:300]   # Change values as needed

# Show cropped ROI
cv2.imshow("Cropped ROI", roi)

# --------------------------------
# Step 2: Copy ROI
# --------------------------------
roi_copy = roi.copy()

# --------------------------------
# Step 3: Paste ROI at new location
# --------------------------------
image[300:450, 350:500] = roi_copy

# Show final image
cv2.imshow("Final Image with Pasted ROI", image)

cv2.waitKey(0)
cv2.destroyAllWindows()
