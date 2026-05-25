import time
#SMTP是发送邮件的协议
#python对SMTP支持有smtplib和email两个模块，email负责构造邮件，smtplib负责发送邮件
#邮件传输协议
import smtplib
# email 用于构建邮件内容

from email.mime.text import MIMEText
# 用于构建邮件头
from email.header import Header

def sendMail(mail, content, title):
    # 发信方的信息：发信邮箱，QQ 邮箱授权码
    from_addr = '1413094928@qq.com'
    password = 'xtxtfkpqdzmbigbi'
    # 收信方邮箱
    to_addr = mail
    # 发信服务器 地址
    # 服务器是一种高性能计算机，作为网络的节点，存储、处理网络上80％的数据、信息
    #做一个形象的比喻：服务器就像是邮局的交换机，而微机、笔记本、PDA、手机等固定或移动的网络终端
    smtp_server = 'smtp.qq.com'
    # 邮箱正文内容，第一个参数为内容，第二个参数为格式(plain 为纯文本)，第三个参数为编码
    msg = MIMEText(content, 'plain', 'utf-8')
    # 邮件头信息
    msg['From'] = Header(from_addr)
    msg['To'] = Header(to_addr)
    msg['Subject'] = Header(title)
    # 开启发信服务，这里使用的是加密传输 端口号
    #发送邮件的整个过程可能会被窃听。要更安全地发送邮件，可以加密SMTP会话，
    # 实际上就是先创建SSL安全连接，然后再使用SMTP协议发送邮件
    server = smtplib.SMTP_SSL(host=smtp_server)
    server.connect(smtp_server, 465)
    # 登录发信邮箱
    server.login(from_addr, password)
    # 发送邮件
    server.sendmail(from_addr, to_addr, msg.as_string())
    # 关闭服务器
    server.quit()
    print('发送成功')
    # 玫玫老师真漂亮

mail=input('请输入你想轰炸的邮箱：')
content = input('请输入你想发送的内容:')
title = input('请输入邮件的标题:')
for i in range(10):
    sendMail(mail, content, title)
    time.sleep(1)

# 3501439808@qq.com

