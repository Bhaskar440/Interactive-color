import cv2
import numpy as np

def nothing(x):
    pass

img = cv2.imread('input.jpg')

if img is None:
    print("Error: Could not open input.jpg")
    exit()


window_name = 'Color Filter Controls'
cv2.namedWindow(window_name)


cv2.createTrackbar('Min H', window_name, 0, 179, nothing)
cv2.createTrackbar('Min S', window_name, 0, 255, nothing)
cv2.createTrackbar('Min V', window_name, 0, 255, nothing)
cv2.createTrackbar('Max H', window_name, 179, 179, nothing)
cv2.createTrackbar('Max S', window_name, 255, 255, nothing)
cv2.createTrackbar('Max V', window_name, 255, 255, nothing)

cv2.imshow(window_name, img)

print("Adjust the sliders to isolate a specific color. Press 's' to save, 'q' to quit.")

while True:
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Get current values from all 6 trackbars
    h_min = cv2.getTrackbarPos('Min H', window_name)
    s_min = cv2.getTrackbarPos('Min S', window_name)
    v_min = cv2.getTrackbarPos('Min V', window_name)
    h_max = cv2.getTrackbarPos('Max H', window_name)
    s_max = cv2.getTrackbarPos('Max S', window_name)
    v_max = cv2.getTrackbarPos('Max V', window_name)

    lower_bound = np.array([h_min, s_min, v_min])
    upper_bound = np.array([h_max, s_max, v_max])

    mask = cv2.inRange(hsv, lower_bound, upper_bound)
    
    filtered_result = cv2.bitwise_and(img, img, mask=mask)
    
    cv2.imshow('Original Mask (Black & White)', mask)
    cv2.imshow('Filtered Color Output', filtered_result)
    
    key = cv2.waitKey(1) & 0xFF
    if key == ord('s'):
        cv2.imwrite('output_mask.jpg', mask)
        cv2.imwrite('output_color_filtered.jpg', filtered_result)
        print("Saved current color filtering outputs!")
    elif key == ord('q'):
        break

cv2.destroyAllWindows()