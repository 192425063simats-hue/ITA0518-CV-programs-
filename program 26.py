import cv2

# Read the video
cap = cv2.VideoCapture(r"F:\photos\WhatsApp Video 2026-02-11 at 9.35.08 AM.mp4")

frames = []

# Read all frames and store them
while True:
    ret, frame = cap.read()
    if not ret:
        break
    frames.append(frame)

cap.release()

# Display video in reverse order
for frame in reversed(frames):
    cv2.imshow("Reversed Video", frame)
    
    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

cv2.destroyAllWindows()
