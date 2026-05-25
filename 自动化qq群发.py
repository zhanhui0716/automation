# 安装pywin32
from win32gui import *  # 图形模块
from win32api import *  # 应用程序模块
from win32con import *  # 控制模块
from time import sleep
import pyautogui

def key(*args):
    if len(args) == 1:
        keybd_event(args[0], 0, 0, 0)
        sleep(0.01)
        keybd_event(args[0], 0, 2, 0)
        sleep(0.01)
    elif len(args) == 2:
        keybd_event(args[0], 0, 0, 0)
        sleep(0.01)
        keybd_event(args[1], 0, 0, 0)
        sleep(0.01)
        keybd_event(args[1], 0, 2, 0)
        sleep(0.01)
        keybd_event(args[0], 0, 2, 0)
        sleep(0.01)
    else:
        a = len(args)
        for i in range(0, a):
            keybd_event(args[i], 0, 0, 0)
            sleep(0.01)
            keybd_event(args[i], 0, 2, 0)
            sleep(0.01)


qq_wnd = FindWindow(None, 'QQ')  # 获得窗口的句柄,提供标题
SetForegroundWindow(qq_wnd)  # 设置到最前
for i in range(228):  # 有几个好友就设置几
    sleep(0.5)
    key(VK_TAB)
    key(VK_TAB)
    key(VK_DOWN)
    key(VK_RETURN)
    key(VK_DOWN)
    key(VK_RETURN)
    sleep(0.5)
    pyautogui.click(x=938, y=175)
    sleep(0.5)
    for i in range(3):
        pyautogui.click(x=656, y=762)
    key(VK_CONTROL, ord('C'))
    key(VK_ESCAPE)
    sleep(0.5)
    key(ord('X'), ord('L'), VK_SPACE, ord('C'), ord('J'), ord('S'), VK_SPACE, 188)  # 祥龙辞旧岁，
    key(ord('J'), ord('S'), VK_SPACE, ord('Q'), ord('X'), ord('C'), VK_SPACE)  # 金蛇启新程！
    key(VK_SHIFT, 49)
    key(ord('Z'), ord('H'), ord('U'), VK_SPACE)  # 祝
    key(VK_CONTROL, ord('V'))  # 粘贴
    key(ord('X'), ord('C'), ord('K'), ord('L'), VK_SPACE)  # 新春快乐！
    key(VK_SHIFT, 49)
    key(ord('X'), ord('D'), ord('Y'), ord('N'), VK_SPACE, 188)  # 新的一年，
    key(ord('D'), ord("J"), ord('D'), ord('L'), VK_SPACE)  # 大吉大利！
    key(VK_SHIFT, 49)
    sleep(0.5)
    for i in range(2):  # 发表情，举牌，摇荧光棒
        pyautogui.moveTo(x=540, y=720)
        sleep(0.5)
        pyautogui.click(x=545, y=543)
    # for i in range(3):
    #     pyautogui.click(x=522, y=755)  # 全选
    # key(VK_BACK)  # 删除
    sleep(0.5)
    key(VK_RETURN)  # 发送
    sleep(0.5)
    key(VK_ESCAPE)
