import cv2

def count_faces():
    # Load Haar Cascade file (comes with OpenCV)
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    # Read input image
    image = cv2.imread(r"F:\photos\WhatsApp Image 2026-02-11 at 8.48.41 AM.jpeg")   # Give your image path here

    if image is None:
        print("Error: Image not found")
        return

    # Convert to grayscale (required for detection)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.3,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # Count faces
    face_count = len(faces)

    # Draw rectangles around detected faces
    for (x, y, w, h) in faces:
        cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)

    # Display results
    print("Number of faces detected:", face_count)

    cv2.imshow("Detected Faces", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Call function
count_faces()
