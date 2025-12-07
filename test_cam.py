import cv2

print(cv2.__version__)

cap = cv2.VideoCapture(0)
ret, im = cap.read()

cv2.imshow('camera', im)
cv2.waitKey()

cap.release()
