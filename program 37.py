import cv2
import numpy as np

def subtract_foreground():
    # Read input image
    image = cv2.imread(r"F:\photos\57_Animal_wallpaper_1080x1920px.jpg.webp")   # Give your image path here

    if image is None:
        print("Error: Image not found")
        return

    # Convert BGR to HSV (better color segmentation)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Define color range of foreground to remove
    # Example: Red foreground object
    lower_color1 = np.array([0, 120, 70])
    upper_color1 = np.array([10, 255, 255])

    lower_color2 = np.array([170, 120, 70])
    upper_color2 = np.array([180, 255, 255])

    # Create masks for red color (two ranges in HSV)
    mask1 = cv2.inRange(hsv, lower_color1, upper_color1)
    mask2 = cv2.inRange(hsv, lower_color2, upper_color2)

    mask = mask1 + mask2

    # Remove foreground (set detected region to white)
    result = image.copy()
    result[mask != 0] = [255, 255, 255]

    # Show results
    cv2.imshow("Original Image", image)
    cv2.imshow("Foreground Mask", mask)
    cv2.imshow("Image after Foreground Removal", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Call function
subtract_foreground()
