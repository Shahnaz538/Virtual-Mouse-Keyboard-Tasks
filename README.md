# Virtual Mouse & Keyboard System

This project allows you to control your computer's mouse and keyboard using hand gestures captured through your webcam.

## Features

- **Cursor Movement:** Move your index finger to guide the mouse cursor on screen.
- **Left Click:** Pinch your thumb and index finger together.
- **Right Click:** Pinch your thumb and middle finger together.
- **Scrolling:** Raise both index and middle fingers together and move your hand up or down.
- **Virtual Keyboard:** Toggle to keyboard mode. Hover over a key with your index finger and pinch (thumb + index) to type.

## Requirements

The project uses `opencv-python`, `mediapipe`, and `pyautogui`. You can install them by running:

```bash
pip install -r requirements.txt
```

## How to Run

1. Open your terminal in this directory.
2. Run the main script:
```bash
python main.py
```
3. A window will pop up showing your webcam feed.
4. **Important Safety Feature:** If your mouse cursor gets stuck or behaves unexpectedly, quickly move your physical mouse to any of the four corners of your screen. This triggers PyAutoGUI's failsafe and interrupts the script.
5. **Mode Toggle:** There is a yellow button at the top left of the webcam feed. Move your index finger into the box and pinch (thumb + index) to toggle between "Mouse" and "Keyboard" mode.
6. Press the `q` key on your physical keyboard to exit the application.
