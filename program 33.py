import cv2
import numpy as np

def create_image_with_rectangle():
    # Get image size from user
    height = int(input("Enter image height: "))
    width = int(input("Enter image width: "))

    # Create white image (BGR format)
    image = np.ones((height, width, 3), dtype=np.uint8) * 255

    # Define rectangle coordinates
    start_point = (width // 4, height // 4)
    end_point = (3 * width // 4, 3 * height // 4)

    # Define rectangle properties
    color = (0, 0, 255)  # Red color in BGR
    thickness = 3        # Border thickness (use -1 to fill)

    # Draw rectangle
    cv2.rectangle(image, start_point, end_point, color, thickness)

    # Display image
    cv2.imshow("Rectangle on White Image", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Call the function
create_image_with_rectangle()
