import cv2
import numpy as np

def create_image_with_circle():
    # Get image size from user
    height = int(input("Enter image height: "))
    width = int(input("Enter image width: "))

    # Create white image (BGR format)
    image = np.ones((height, width, 3), dtype=np.uint8) * 255

    # Define circle properties
    center = (width // 2, height // 2)  # Center of image
    radius = min(height, width) // 4    # Radius is 1/4 of smaller dimension
    color = (255, 0, 0)  # Blue color in BGR
    thickness = 3        # Use -1 to fill the circle

    # Draw circle
    cv2.circle(image, center, radius, color, thickness)

    # Display image
    cv2.imshow("Circle on White Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Call the function
create_image_with_circle()
