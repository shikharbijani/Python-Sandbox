import numpy as np
import cv2

def make_range(h, s, v, hue_tol=10):
    """Takes picker values (H 0-360, S 0-100, V 0-100)
    and returns (lower, upper) for cv2.inRange."""
    h_cv = int(h / 2)
    lower = np.array([max(h_cv - hue_tol, 0), 100, 100])
    upper = np.array([min(h_cv + hue_tol, 179), 255, 255])
    return lower, upper

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    width = int(cap.get(3))
    height = int(cap.get(4))

    frame=cv2.flip(frame,1)

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lower_red,upper_red=make_range(14,37,67)

    mask = cv2.inRange(hsv, lower_red, upper_red)

    result = cv2.bitwise_and(frame, frame, mask=mask)

    cv2.imshow('frame', result)
    cv2.imshow('mask', mask)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows() 