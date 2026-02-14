import cv2

# Give your video file path here
video_path = r"C:\Users\HP\Downloads\327101_medium.mp4"

# Open the video file
cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Error: Cannot open video")
    exit()

print("Press 'q' to exit")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Show Normal Speed
    cv2.imshow("Normal Video", frame)

    # Change speed using waitKey
    # Slow Motion (larger delay)
    key = cv2.waitKey(100)   # 100 ms delay → slow motion

    # For Fast Motion use:
    # key = cv2.waitKey(10)  # 10 ms delay → fast motion

    if key & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
