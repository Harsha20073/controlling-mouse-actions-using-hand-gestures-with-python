import cv2
import mediapipe
import pyautogui
capture_hands = mediapipe.solution.hands.hands()
drawing_option = mediapipe.solution.drawing_utils
camera = cv2.videocapture(0)
while True:
    _,image =camera.read()
    image = cv2.flip(image,1)
    rgb_image = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)
    output_hands = capture_hands.process(rgb_image)
    all_hands = output_hands.multi_hand_landmarks
    if all_hands:
        for hand in all_hands
        drawing_option.draw_landmarks(image,hand)
        one_hand_landmarks = hand.landmark
        for id, lm in enumerate(one_hand_landmarks):
            x= int(lm.x * image_width)
            y= int(lm.y * image_height)
            print(x,y)
            if id == 8;
                mouse_x =int(screen_width / image_width * x)
                mouse_y = int(screen_height / image_height *y)
                pyautogui.moveto(mouse_x,mouse_y)
             cv2.circle(image(x,y),10,(0,255,255)))
            if id == 4:
                cv2.circle(image,(x,y),10,(0,255,255)))


    cv2.imshow("Hand movement video capture",image)
    key = cv2.waitkey(100)
    if key ==27:
        break