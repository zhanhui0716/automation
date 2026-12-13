"""根据交互输入生成一封本地邮件草稿；不联网、不发送。"""

from email import policy
from email.errors import HeaderParseError
from email.headerregistry import Address
from email.message import EmailMessage
from pathlib import Path
from tempfile import NamedTemporaryFile


def main():
    # 这里输入自己的发件邮箱和一个收件邮箱，不要把真实地址写进源码。
    # 练习时可用 sender@example.com 和 recipient@example.com。
    # 只生成草稿，不需要 QQ 密码、邮箱授权码或任何登录信息。
    try:
        sender = Address(addr_spec=input("发件邮箱：").strip())
        recipient = Address(addr_spec=input("收件邮箱：").strip())
        if not sender.domain or not recipient.domain:
            raise ValueError("地址缺少域名")
    except (ValueError, HeaderParseError):
        raise SystemExit("请输入单个完整邮箱地址，例如 sender@example.com。")

    subject = input("邮件主题：").strip()
    print("输入正文，可分多行；单独输入 . 结束：")
    lines = []
    for line in iter(input, "."):
        lines.append(line)

    message = EmailMessage(policy=policy.SMTP)
    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = subject
    message.set_content("\n".join(lines))

    # 草稿含填写的邮箱和正文，因此保存到 .gitignore 已忽略的本地目录。
    drafts = Path(__file__).resolve().parent / "drafts"
    drafts.mkdir(exist_ok=True)
    with NamedTemporaryFile(dir=drafts, prefix="mail-", suffix=".eml", delete=False) as draft:
        draft.write(message.as_bytes())
    print(f"草稿已保存：{draft.name}（未发送）")


if __name__ == "__main__":
    main()
