# 哈哈哈 - 个人自动化工具集

通过 Python 脚本实现日常任务的自动化操作。

## 工具列表

### 🤖 微信自动发消息 (`send_wechat_msg.py`)
基于 UI 自动化（uiautomation）的微信消息发送工具，支持：
- 自动搜索联系人
- 自动发送文本消息
- 无需 Hook，低封号风险

**依赖**：`uiautomation`, `pyperclip`

```bash
python send_wechat_msg.py
```

### 🌐 浏览器标签页读取 (`get_browser_tabs.py`)
自动读取 Edge 浏览器中当前打开的所有标签页标题。

**依赖**：`uiautomation`

```bash
python get_browser_tabs.py
```

## 环境要求

- Python 3.13+
- Windows 系统（UI 自动化依赖）

## 安装

```bash
pip install uiautomation pyperclip
```
