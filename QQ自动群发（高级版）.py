"""生成一条 QQ 消息的本地预览，不读取联系人、不登录、不发送。"""


def main():
    # 这里填昵称或备注，例如“小明”；不需要 QQ 号、QQ 密码或验证码。
    name = input("对方的昵称或备注：").strip()
    if not name:
        raise SystemExit("请输入昵称或备注。")

    # 使用 {name} 表示昵称；回车使用示例。真实内容在运行时输入，不写进源码。
    template = input("消息模板（{name} 会替换成昵称，回车使用示例）：").strip()
    if not template:
        template = "你好，{name}！这是一条消息预览。"

    print("\n消息预览（未发送）：")
    print(template.replace("{name}", name))


if __name__ == "__main__":
    main()
