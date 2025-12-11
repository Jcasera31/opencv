import cv2 as cv

img = cv.imread('photos/dog_large.jpg')

cv.imshow('Dog', img)

cv.waitKey(0)

# reading video

# capture = cv.VideoCapture('videos/dog.mp4')

# while True:
#     isTrue, frame = capture.read()
#     cv.imshow('Video', frame)
    
#     if cv.waitKey(20) & 0xFF==ord('d'):
#         break
    
# capture.release()
# cv.destroyAllWindows()