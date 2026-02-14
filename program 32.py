import cv2
import numpy as np

def create_image_with_boxes():
    # Get user input
    height = int(input("Enter image height: "))
    width = int(input("Enter image width: "))

    # Create white image (3 channel - BGR)
    image = np.ones((height, width, 3), dtype=np.uint8) * 255

    # Calculate box size (1/10th of image size)
    box_h = height // 10
    box_w = width // 10

    # Define colors in BGR format
    black = (0, 0, 0)
    blue = (255, 0, 0)
    green = (0, 255, 0)
    red = (0, 0, 255)

    # Top-left corner (Black)
    image[0:box_h, 0:box_w] = black

    # Top-right corner (Blue)
    image[0:box_h, width-box_w:width] = blue

    # Bottom-left corner (Green)
    image[height-box_h:height, 0:box_w] = green

    # Bottom-right corner (Red)
    image[height-box_h:height, width-box_w:width] = red

    # Show the image
    cv2.imshow("Image with Colored Boxes", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Call function
create_image_with_boxes()
