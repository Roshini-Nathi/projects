import cv2

def detect_people():
    face_cascade = cv2.CascadeClassifier("models/haarcascade_frontalface_default.xml")
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    cap.release()

    if not ret:
        return False

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    return len(faces) > 0
