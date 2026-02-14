import cv2

def play_reverse_slow_motion():
    # Give your video path here
    video_path = r"C:\Users\HP\Downloads\27260-362770008_medium.mp4"

    cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("Error: Cannot open video")
        return

    frames = []

    # Read all frames and store them in a list
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)

    cap.release()

    print("Total frames:", len(frames))

    # Play frames in reverse order (slow motion)
    for frame in reversed(frames):
        cv2.imshow("Reverse Slow Motion Video", frame)

        # Increase delay for slow motion (adjust value for speed)
        if cv2.waitKey(50) & 0xFF == ord('q'):  # 50 ms delay
            break

    cv2.destroyAllWindows()

# Call function
play_reverse_slow_motion()
