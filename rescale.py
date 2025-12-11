import cv2 as cv

# img = cv.imread('photos/dog_large.jpg')

def rescaleFrame(frame, scale=0.75):
    # works for images, videos and live video
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    
    dimensions = (width, height)
    
    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

def changeRes(frame, width, height):
    capture.set(3, width)  # 3 is the code for width
    capture.set(4, height) # 4 is the code for height
    
    
# resized_image = rescaleFrame(img)
# cv.imshow('Image', resized_image)

# reading video
capture = cv.VideoCapture('videos/dog.mp4')
while True:
    isTrue, frame = capture.read()
    
    frame_resized = rescaleFrame(frame, scale=0.2)
    
    cv.imshow('Video', frame)
    cv.imshow('Video Rescaled', frame_resized)
    
    if cv.waitKey(20) & 0xFF==ord('d'):
        break 
    
capture.release()
cv.destroyAllWindows()