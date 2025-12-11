import cv2 as cv
import matplotlib.pyplot as plt


img = cv.imread('photos/tokyo.jpg')
cv.imshow('Tokyo', img)

# plt.imshow(img)
# plt.show()

#BGR to GRAY
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow('Gray Tokyo', gray)

#BGR to HSV
hsv = cv.cvtColor(img, cv.COLOR_BGR2HSV)
cv.imshow('HSV Tokyo', hsv)

#BGR to LAB
lab = cv.cvtColor(img, cv.COLOR_BGR2Lab)
cv.imshow('LAB Tokyo', lab)

#BGR to RGB
rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
cv.imshow('RGB Tokyo', rgb)

#HSV to BGR
hsv_bgr = cv.cvtColor(hsv, cv.COLOR_HSV2BGR)
cv.imshow('HSV to BGR', hsv_bgr)

#LAB to BGR
lab_bgr = cv.cvtColor(lab, cv.COLOR_Lab2BGR)
cv.imshow('LAB to BGR', lab_bgr)

# plt.imshow(rgb)
# plt.show()

cv.waitKey(0)