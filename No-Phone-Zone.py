import cv2
from ultralytics import YOLO
import pygame
import time

pygame.mixer.init()
sound = pygame.mixer.Sound("alert.mp3")

model = YOLO("yolov8n.pt")
webcam = cv2.VideoCapture(0)
last_alert = 0

while True:
    ret, frame = webcam.read()

    # camera error
    if not ret:
        break

    # YOLO
    result = model(frame, classes=[67], conf=0.4, verbose=False)[0]

    # Play sound
    if len(result.boxes) > 0 and time.time() - last_alert > 4:
        last_alert = time.time()
        sound.play()

    # show
    cv2.imshow("NoPhoneZone", result.plot())
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
