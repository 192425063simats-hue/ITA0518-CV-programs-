import cv2

cap = cv2.VideoCapture(r"C:\Users\HP\Downloads\WhatsApp Video 2026-02-14 at 11.51.07 AM.mp4")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 100, 200)

    cv2.imshow("Text Region Detection", edges)

    if cv2.waitKey(30) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
