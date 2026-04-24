import cv2
import pyautogui
import time

class Button:
    def __init__(self, pos, text, size=None):
        if size is None:
            size = [80, 80]
        self.pos = pos
        self.size = size
        self.text = text

class VirtualKeyboard:
    def __init__(self):
        self.keys = [
            ["Q", "W", "E", "R", "T", "Y", "U", "I", "O", "P"],
            ["A", "S", "D", "F", "G", "H", "J", "K", "L", ";"],
            ["Z", "X", "C", "V", "B", "N", "M", ",", ".", "/"]
        ]
        self.button_list = []
        for i, row in enumerate(self.keys):
            for j, key in enumerate(row):
                self.button_list.append(Button([100 * j + 50, 100 * i + 100], key))
                
        # Add Space and Backspace
        self.button_list.append(Button([350, 400], "SPACE", [300, 80]))
        self.button_list.append(Button([700, 400], "DEL", [150, 80]))

        self.last_click_time = 0

    def draw(self, img):
        for button in self.button_list:
            x, y = button.pos
            w, h = button.size
            cv2.rectangle(img, (x, y), (x + w, y + h), (255, 0, 255), cv2.FILLED)
            cv2.putText(img, button.text, (x + 20, y + 60),
                        cv2.FONT_HERSHEY_PLAIN, 4, (255, 255, 255), 4)
        return img

    def check_hover_and_click(self, img, index_tip, click_distance, threshold=40):
        for button in self.button_list:
            x, y = button.pos
            w, h = button.size
            
            # Hover check
            if x < index_tip[0] < x + w and y < index_tip[1] < y + h:
                cv2.rectangle(img, (x - 5, y - 5), (x + w + 5, y + h + 5), (175, 0, 175), cv2.FILLED)
                cv2.putText(img, button.text, (x + 20, y + 60),
                            cv2.FONT_HERSHEY_PLAIN, 4, (255, 255, 255), 4)
                
                # Click check
                current_time = time.time()
                if click_distance < threshold and (current_time - self.last_click_time > 0.5):
                    cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), cv2.FILLED)
                    cv2.putText(img, button.text, (x + 20, y + 60),
                                cv2.FONT_HERSHEY_PLAIN, 4, (255, 255, 255), 4)
                    
                    if button.text == "SPACE":
                        pyautogui.press('space')
                    elif button.text == "DEL":
                        pyautogui.press('backspace')
                    else:
                        pyautogui.press(button.text.lower())
                        
                    self.last_click_time = current_time
                    return True
        return False
