import cv2

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()

    if not success:
        break

    # Flip horizontally to correct mirror
    img = cv2.flip(img, 1)

    cv2.imshow("Image", img)

    if cv2.getWindowProperty("Image", cv2.WND_PROP_VISIBLE) < 1:
        break

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
