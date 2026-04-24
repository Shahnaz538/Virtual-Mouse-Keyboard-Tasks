import cv2
import time
from hand_tracker import HandTracker
from virtual_mouse import VirtualMouse
from virtual_keyboard import VirtualKeyboard

def main():
    wCam, hCam = 1280, 720
    frameR = 150 # Frame Reduction for better mouse movement

    cap = cv2.VideoCapture(0)
    cap.set(3, wCam)
    cap.set(4, hCam)

    tracker = HandTracker(max_hands=1)
    mouse = VirtualMouse()
    keyboard = VirtualKeyboard()

    mode = 'mouse' # 'mouse' or 'keyboard'
    click_threshold = 40

    pTime = 0

    while True:
        success, img = cap.read()
        if not success:
            break
            
        img = cv2.flip(img, 1) # Mirror display
        img = tracker.find_hands(img)
        lmList = tracker.find_position(img, draw=False)
        
        # Draw frame reduction box in mouse mode
        if mode == 'mouse':
            cv2.rectangle(img, (frameR, frameR), (wCam - frameR, hCam - frameR), (255, 0, 255), 2)
        
        # Toggle Button
        cv2.rectangle(img, (20, 20), (280, 80), (0, 255, 255), cv2.FILLED)
        cv2.putText(img, f"Mode: {mode.upper()}", (30, 60), cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 0), 2)

        if len(lmList) != 0:
            x1, y1 = lmList[8][1:] # Index
            x2, y2 = lmList[12][1:] # Middle
            
            fingers = tracker.fingers_up()
            
            # Check toggle mode click (Thumb to Index) inside toggle button
            length, img, _ = tracker.find_distance(4, 8, img, draw=False)
            if 20 < x1 < 280 and 20 < y1 < 80 and length < click_threshold:
                if mode == 'mouse':
                    mode = 'keyboard'
                else:
                    mode = 'mouse'
                time.sleep(0.3) # Debounce toggle
            
            if mode == 'mouse':
                # 1. Moving Mode: Index finger up, Middle finger down
                if fingers[1] == 1 and fingers[2] == 0:
                    mouse.move_cursor(x1, y1, wCam, hCam, frameR)
                    cv2.circle(img, (x1, y1), 15, (255, 0, 255), cv2.FILLED)
                    
                # 2. Clicking Mode: Index and Thumb
                elif fingers[1] == 1:
                    # Let's see if middle is also up
                    if fingers[2] == 1:
                        # 3. Right Click: Middle and Thumb
                        length_right, img, lineInfo_right = tracker.find_distance(4, 12, img)
                        if length_right < click_threshold:
                            cv2.circle(img, (lineInfo_right[4], lineInfo_right[5]), 15, (255, 0, 0), cv2.FILLED)
                            mouse.click('right')
                        
                        # 4. Scroll: Index and Middle fingers up and apart from thumb
                        # distance between index and middle
                        length_scroll, _, _ = tracker.find_distance(8, 12, img, draw=False)
                        if length_scroll < 50 and length_right > click_threshold:
                            if y1 > hCam / 2 + 50:
                                mouse.scroll('down')
                                cv2.putText(img, "SCROLL DOWN", (50, 150), cv2.FONT_HERSHEY_PLAIN, 3, (0, 255, 255), 3)
                            elif y1 < hCam / 2 - 50:
                                mouse.scroll('up')
                                cv2.putText(img, "SCROLL UP", (50, 150), cv2.FONT_HERSHEY_PLAIN, 3, (0, 255, 255), 3)
                    else:
                        length, img, lineInfo = tracker.find_distance(4, 8, img)
                        if length < click_threshold:
                            cv2.circle(img, (lineInfo[4], lineInfo[5]), 15, (0, 255, 0), cv2.FILLED)
                            mouse.click('left')

            elif mode == 'keyboard':
                img = keyboard.draw(img)
                length, img, _ = tracker.find_distance(4, 8, img, draw=False)
                # Check for hover and click
                if fingers[1] == 1:
                    keyboard.check_hover_and_click(img, (x1, y1), length, click_threshold)

        # FPS
        cTime = time.time()
        fps = 1 / (cTime - pTime) if pTime != 0 else 0
        pTime = cTime
        cv2.putText(img, f'FPS: {int(fps)}', (wCam - 200, 70), cv2.FONT_HERSHEY_PLAIN, 3, (255, 0, 0), 3)

        cv2.imshow("Virtual Mouse & Keyboard", img)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
