import os
import cv2 as cv
import numpy as np

people = ["daniel padilla", "dwight ramos", "joshua garcia", "jillian ward", "marian rivera"]
DIR = r'faces'

features = []
labels = []

def create_trains():
    for person in people:
        path = os.path.join(DIR, person)
        label = people.index(person)
        
        for img_name in os.listdir(path):
            img_path = os.path.join(path, img_name)
            img_array = cv.imread(img_path)
            if img_array is None:
                continue
            gray = cv.cvtColor(img_array, cv.COLOR_BGR2GRAY)
            
            haar_cascade = cv.CascadeClassifier('haar_face.xml')
            faces_rect = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=4)
            
            for (x, y, w, h) in faces_rect:
                faces_roi = gray[y:y+h, x:x+w]
                features.append(faces_roi)
                labels.append(label)
                
create_trains()
print('Training Done ------------------')

if len(features) == 0:
    print("Error: No valid features found!")
    exit(1)

features = np.array(features, dtype='object')
labels = np.array(labels)

face_recognizer = cv.face.LBPHFaceRecognizer_create()

# Train the recognizer on the features list and the labels list
face_recognizer.train(features, np.array(labels))

face_recognizer.save('face_trained.yml')
np.save('features.npy', features)
np.save('labels.npy', labels)