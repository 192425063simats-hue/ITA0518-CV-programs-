import cv2

def add_text_on_image():
    # Read image (give your image path here)
    image = cv2.imread(r"F:\photos\57_Animal_wallpaper_1080x1920px.jpg.webp")

    if image is None:
        print("Error: Image not found")
        return

    # Get text from user
    text = input("Enter the text to display on image: ")

    # Text properties
    position = (50, 100)                 # (x, y) position
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 1
    color = (0, 0, 255)                  # Red color in BGR
    thickness = 2

    # Put text on image
    cv2.putText(image, text, position, font, font_scale, color, thickness)

    # Show result
    cv2.imshow("Image with Text", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Call function
add_text_on_image()
