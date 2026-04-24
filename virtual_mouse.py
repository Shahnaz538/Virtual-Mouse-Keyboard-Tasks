import pyautogui
import numpy as np
import time

class VirtualMouse:
    def __init__(self):
        pyautogui.FAILSAFE = False
        self.screen_w, self.screen_h = pyautogui.size()
        self.prev_x, self.prev_y = 0, 0
        self.curr_x, self.curr_y = 0, 0
        self.smooth_factor = 5
        self.last_click_time = 0
        
    def move_cursor(self, x, y, frame_w, frame_h, frame_reduction=100):
        # Define a region of interest to map to full screen for easier reach
        x3 = np.interp(x, (frame_reduction, frame_w - frame_reduction), (0, self.screen_w))
        y3 = np.interp(y, (frame_reduction, frame_h - frame_reduction), (0, self.screen_h))
        
        # Smoothing
        self.curr_x = self.prev_x + (x3 - self.prev_x) / self.smooth_factor
        self.curr_y = self.prev_y + (y3 - self.prev_y) / self.smooth_factor
        
        pyautogui.moveTo(self.curr_x, self.curr_y)
        self.prev_x, self.prev_y = self.curr_x, self.curr_y
        
    def click(self, button='left'):
        current_time = time.time()
        # Debounce
        if current_time - self.last_click_time > 0.3:
            pyautogui.click(button=button)
            self.last_click_time = current_time
            return True
        return False

    def double_click(self):
        current_time = time.time()
        if current_time - self.last_click_time > 0.5:
            pyautogui.doubleClick()
            self.last_click_time = current_time
            return True
        return False
        
    def scroll(self, direction='up', amount=150):
        if direction == 'up':
            pyautogui.scroll(amount)
        else:
            pyautogui.scroll(-amount)
