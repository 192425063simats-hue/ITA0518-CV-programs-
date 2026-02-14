import cv2
import numpy as np

def subtract_background():
    # Read input image
    image = cv2.imread(r"F:\photos\57_Animal_wallpaper_1080x1920px.jpg.webp")  # Give your image path

    if image is None:
        print("Error: Image not found")
        return

    # Convert image from BGR to HSV (better for color detection)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Define color range for background (Example: Green background)
    lower_color = np.array([35, 40, 40])   # Lower HSV value
    upper_color = np.array([85, 255, 255]) # Upper HSV value

    # Create mask for background color
    mask = cv2.inRange(hsv, lower_color, upper_color)

    # Invert mask to keep foreground
    mask_inv = cv2.bitwise_not(mask)

    # Extract foreground (background removed)
    foreground = cv2.bitwise_and(image, image, mask=mask_inv)

    # Show results
    cv2.imshow("Original Image", image)
    cv2.imshow("Background Mask", mask)
    cv2.imshow("Foreground (Background Removed)", foreground)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Call function
subtract_background()
