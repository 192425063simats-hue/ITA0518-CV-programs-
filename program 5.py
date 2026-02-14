import cv2
import matplotlib.pyplot as plt

def analyze_histogram(image_path):
    # Read the image
    image = cv2.imread(image_path)

    if image is None:
        print("Error: Image not found!")
        return

    # Split BGR channels
    b, g, r = cv2.split(image)

    # Calculate histograms
    hist_b = cv2.calcHist([b], [0], None, [256], [0, 256])
    hist_g = cv2.calcHist([g], [0], None, [256], [0, 256])
    hist_r = cv2.calcHist([r], [0], None, [256], [0, 256])

    # Plot histograms
    plt.figure()
    plt.title("Color Histogram")
    plt.xlabel("Pixel Intensity (0-255)")
    plt.ylabel("Number of Pixels")

    plt.plot(hist_b, color='blue')
    plt.plot(hist_g, color='green')
    plt.plot(hist_r, color='red')

    plt.xlim([0, 256])
    plt.show()


# 🔹 Call the function
analyze_histogram(r"F:\photos\57_Animal_wallpaper_1080x1920px.jpg.webp")   # Replace with your image path
