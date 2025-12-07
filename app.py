import keyboard
import pyautogui
import time
import configparser

# Load config
config = configparser.ConfigParser()
config.read("config.ini")

# Read values (with defaults)
speed = float(config["settings"].get("speed", 0.1))
auto_key = config["settings"].get("key", "X")
toggle_hotkey = config["settings"].get("toggle", "ctrl+l")
quit_hotkey = config["settings"].get("quit", "ctrl+esc")

running = False


def toggle_run():
    global running
    running = not running
    print("Auto-type:", "ON" if running else "OFF")


# Toggle ON/OFF using config hotkey
keyboard.add_hotkey(toggle_hotkey, toggle_run)

print(
    f"Press {toggle_hotkey.upper()} to START/STOP auto-typing '{auto_key}'. '{quit_hotkey}' to quit."
)

while True:
    if running:
        pyautogui.typewrite(auto_key)
        time.sleep(speed)

    if keyboard.is_pressed(quit_hotkey):
        break
