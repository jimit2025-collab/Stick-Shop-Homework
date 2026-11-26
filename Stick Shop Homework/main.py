import cv2
import numpy as np
photo = np.full((256, 512, 3), (200, 210, 220), np.uint8)
cv2.circle(photo, (256, 150), 80, (40, 40, 200), -1)
cv2.ellipse(photo, (300, 58), (30, 14), -30, 0, 360, (60, 170, 60), -1)
cv2.rectangle(photo, (420, 30), (500, 110), (150, 110, 70), -1)
clicks = [(256, 150, 1), (460, 60, 0)]
guesses = np.full((3, 256, 256), -4.0, np.float32)
cv2.ellipse(guesses[0], (128, 150), (40, 80), 0, 0, 360, 4.0, -1)
cv2.ellipse(guesses[1], (128, 150), (10, 20), 0, 0, 360, 4.0, -1)
cv2.ellipse(guesses[2], (128, 150), (40, 80), 0, 0, 360, 4.0, -1)
cv2.ellipse(guesses[2], (150, 58), (15, 14), -30, 0, 360, 4.0, -1)
print("Photo", photo.shape, "guesses", guesses.shape)
print("\nPART 1: Prompts for SAM")
print("\nPART 2: Part, bigger, whole")
print("\nPART 3: Mask")
print("\nPART 4: Sticker")