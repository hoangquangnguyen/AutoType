import keyboard
import pyautogui
import time
import configparser

# Load config
config = configparser.ConfigParser()
config.read("config.ini")

# Read values (with defaults)
speed1 = float(config["settings"].get("speed_farm", 0.1))
speed2 = float(config["settings"].get("speed_boss", 0.1))
auto_key = config["settings"].get("key", "X")
toggle_hotkey1 = config["settings"].get("toggle_farm", "ctrl+l")
toggle_hotkey2 = config["settings"].get("toggle_boss", "ctrl+l")
quit_hotkey = config["settings"].get("quit", "ctrl+esc")

running1 = False
running2 = False


def toggle_run1():
    global running1
    global running2
    running1 = not running1
    running2 = False
    print("Auto-type1:", "ON" if running1 else "OFF")


def toggle_run2():
    global running1
    global running2
    running2 = not running2
    running1 = False
    print("Auto-type2:", "ON" if running2 else "OFF")


# Toggle ON/OFF using config hotkey
keyboard.add_hotkey(toggle_hotkey1, toggle_run1)
keyboard.add_hotkey(toggle_hotkey2, toggle_run2)

print(
    f"Press {toggle_hotkey1.upper()} or {toggle_hotkey2.upper()} to START/STOP auto-typing '{auto_key}'. '{quit_hotkey}' to quit."
)

while True:
    time.sleep(0.01)
    if running1:
        if auto_key == "rightClick":
            pyautogui.rightClick()
        else:
            pyautogui.typewrite(auto_key)
        time.sleep(speed1)
    if running2:
        if auto_key == "rightClick":
            pyautogui.rightClick()
        else:
            pyautogui.typewrite(auto_key)
        time.sleep(0.3)
        if auto_key == "rightClick":
            pyautogui.rightClick()
        else:
            pyautogui.typewrite(auto_key)
        time.sleep(speed2)

    if keyboard.is_pressed(quit_hotkey):
        break
