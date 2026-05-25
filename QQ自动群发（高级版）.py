import mnk
import pyperclip  # 用于操作剪贴板
# import subprocess  # 用于执行系统命令



# 提前准备的内容模板
message_template = "你好，{name}！这是一个自动发送的消息。请查收。"
# QQ号和备注的映射字典
qq_remarks = {
    '3660724675': '自己'
}
# id = '3660724675'
# password = 'W20070716'
while True:
    time_now = mnk.time.strftime("%H:%M:%S", mnk.time.localtime())
    if time_now == time_now:
        # 打开qq
        # subprocess.Popen(['D:\QQ\Bin\QQ.exe'])  # 请根据你的QQ安装路径修改
        # mnk.time.sleep(5)
        # mnk.mouse(821, 555)
        # mnk.time.sleep(0.5)
        # 输入账号密码
        # for char in id:
        #     mnk.key(ord(char))
        # mnk.mouse(821, 622)
        # for char in password:
        #     mnk.key(ord(char))
        # mnk.key(mnk.VK_RETURN)
        # mnk.time.sleep(20)
        # 点QQ图标
        mnk.mouse(1512, 1062)
        mnk.time.sleep(1)
        for qq, name in qq_remarks.items():
            # 动态生成内容
            message = message_template.format(name=name)
            # 将内容复制到剪贴板
            pyperclip.copy(message)
            # 查找联系人 输入qqid
            for char in qq:
                mnk.key(ord(char))
            mnk.time.sleep(0.5)
            # 打开聊天框
            mnk.key(mnk.VK_RETURN)
            mnk.time.sleep(0.5)
            # 粘贴提前准备好的内容
            mnk.key(mnk.VK_CONTROL, ord('V'))  # 模拟 Ctrl + V 粘贴
            mnk.key(mnk.VK_SHIFT)  # 按下 Shift 键 切换中英文
            mnk.key(191, 87, 87) # 狗头
            mnk.key(mnk.VK_RETURN)  # 发送
            mnk.key(mnk.VK_ESCAPE)  # 关闭
        break
