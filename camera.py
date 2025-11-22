import cv2
#camera read
cam = cv2.VideoCapture(0) #0 or 1
while True:
    ret, frame = cam.read()
    #display the screen
    cv2.imshow('vision',frame)

    if cv2.waitKey(1) == ord('q'):
        break
cam.release()
cv2.destroyAllWindows()
