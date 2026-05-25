from win32gui import *  # 图形模块
from win32api import *  # 应用程序模块
from win32con import *  # 控制模块
import time             # 时间
import pyautogui        # 鼠标


def key(*args):
    if len(args) == 2:
        keybd_event(args[0], 0, 0, 0)
        time.sleep(0.01)
        keybd_event(args[1], 0, 0, 0)
        time.sleep(0.01)
        keybd_event(args[1], 0, 2, 0)
        time.sleep(0.01)
        keybd_event(args[0], 0, 2, 0)
        time.sleep(0.01)
    else:
        a = len(args)
        for i in range(0, a):
            keybd_event(args[i], 0, 0, 0)
            time.sleep(0.01)
            keybd_event(args[i], 0, 2, 0)
            time.sleep(0.01)


def mouse(*args):
    if len(args) == 2:
        x = args[0]
        y = args[1]
        pyautogui.click(x=x, y=y)
        time.sleep(0.01)
    else:
        return False
