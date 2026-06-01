"""
微信自动发消息脚本
使用 UI 自动化操作微信桌面客户端
前提：微信已登录并打开
"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import uiautomation as auto
import pyperclip
import time

def send_wechat_msg(contact_name: str, message: str):
    """给指定微信联系人发送消息"""

    # 1. 查找微信窗口
    print("正在查找微信窗口...")
    wechat = auto.WindowControl(Name="微信", searchDepth=1)
    if not wechat.Exists(3):
        print("[ERROR] 未找到微信窗口，请确保微信已打开并登录")
        return False

    wechat.SetFocus()
    time.sleep(0.5)

    # 2. Ctrl+F 快捷搜索
    print(f"正在搜索联系人: {contact_name}...")
    wechat.SendKeys("{Ctrl}f", waitTime=0.5)
    time.sleep(0.5)

    # 3. 输入联系人名称
    pyperclip.copy(contact_name)
    wechat.SendKeys("{Ctrl}v", waitTime=0.5)
    time.sleep(1.5)  # 等待搜索结果

    # 4. 按回车进入聊天
    wechat.SendKeys("{Enter}", waitTime=0.5)
    time.sleep(0.5)

    # 5. 输入消息内容
    print(f"正在发送消息: {message[:50]}...")
    pyperclip.copy(message)
    wechat.SendKeys("{Ctrl}v", waitTime=0.5)
    time.sleep(0.5)

    # 6. 按回车发送
    wechat.SendKeys("{Enter}", waitTime=0.5)
    time.sleep(0.5)

    # 7. 按 Esc 关闭搜索
    wechat.SendKeys("{Esc}", waitTime=0.3)

    print(f"[OK] 消息已发送给 [{contact_name}]")
    return True


if __name__ == "__main__":
    love_letter = """宝：

想了很久，还是想把这些话写给你。

遇见你之前，我以为生活就是按部就班地过。遇见你之后才发现，原来每一天都可以因为一个人而变得不一样。

你笑的时候，世界都亮了；你说"没事"的时候，我却想给你所有的好；你不在的时候，连手机里的消息提示音都变得格外让人期待。

我不太会说甜言蜜语，但我想告诉你：在我心里，你是特别的存在。你的小脾气、你的碎碎念、你偶尔的任性——我都喜欢。

想和你一起看很多场电影，吃很多顿饭，走很多条路，说很多句废话。想在每一个平凡的日子里，都和你在一起。

无论你在哪里，在做什么，记得有个人一直在想你。

——想你的我"""

    print("情书内容预览：")
    print("=" * 40)
    print(love_letter)
    print("=" * 40)
    print()

    # 确认发送
    confirm = input("是否发给「宝」？(y/n): ").strip().lower()
    if confirm == 'y':
        send_wechat_msg("宝", love_letter)
    else:
        print("已取消发送。")
