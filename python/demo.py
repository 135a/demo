import time
import ctypes

user32 = ctypes.WinDLL("user32")
KEY_1 = 0x31
1
def key_down(key_code):
    user32.keybd_event(key_code, 0, 0, 0)

def key_up(key_code):
    user32.keybd_event(key_code, 0, 2, 0)

def press_key(key_code):
    key_down(key_code)
    time.sleep(0.05)
    key_up(key_code)

print("每5秒自动按下数字1，Ctrl+C停止")
try:
    while True:
        press_key(KEY_1)
        print("按下 1")
        time.sleep(5)
except KeyboardInterrupt:
    print("\n已停止")