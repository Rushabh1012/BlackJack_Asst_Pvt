import cv2

cap = cv2.VideoCapture(1)  # try 1 or 2 for DroidCam

if not cap.isOpened():
    print("Error: Could not open video stream. Try another index (0, 1, 2).")
else:
    print("Streaming from phone... Press 'q' to quit.")
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to capture frame.")
            break
        cv2.imshow('Phone Camera (DroidCam)', frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
