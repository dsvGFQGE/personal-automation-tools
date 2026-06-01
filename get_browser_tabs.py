"""
读取 Edge 浏览器标签页 - 通过 UI 树遍历
"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

import uiautomation as auto
import time

def get_edge_tabs():
    print("正在查找 Edge 浏览器...")
    edge = auto.WindowControl(ClassName='Chrome_WidgetWin_1', searchDepth=1)
    if not edge.Exists(3):
        print("[ERROR] 未找到 Edge 浏览器")
        return

    edge.SetFocus()
    time.sleep(0.5)

    # 方法1: 用 Ctrl+Shift+A 打开标签页列表
    edge.SendKeys("{Ctrl}{Shift}a", waitTime=0.5)
    time.sleep(1)

    # 读取弹出的标签搜索面板
    tabs = []
    try:
        # 查找弹出的搜索面板中的列表项
        popup = auto.WindowControl(ClassName='Chrome_WidgetWin_1', searchDepth=1)
        # 遍历所有 ListItem
        for item in edge.GetChildren():
            print(f"  控件: {item.ControlTypeName} - Name={item.Name}")

        # 尝试找所有可交互的列表项
        for item in edge.Control(ClassName="TabSearchContainer", searchDepth=20).GetChildren():
            print(f"  TabSearch: {item.ControlTypeName} - {item.Name}")
    except Exception as e:
        print(f"方法1异常: {e}")

    # 关闭搜索面板
    edge.SendKeys("{Esc}", waitTime=0.3)
    time.sleep(0.3)

    # 方法2: 遍历 Edge 内部 UI 树寻找 TabItem
    print("\n--- 遍历 UI 树查找标签页 ---")
    found_tabs = []
    def walk(control, depth=0):
        if depth > 12:
            return
        ct = control.ControlTypeName
        name = control.Name
        # 找 TabItem 或包含标签信息的控件
        if 'Tab' in ct and name:
            found_tabs.append(name)
            print(f"{'  '*depth}[FOUND] {ct}: {name}")
        elif depth < 5 and name and ('tab' in name.lower() or '页' in name):
            print(f"{'  '*depth}{ct}: {name}")
        for child in control.GetChildren():
            walk(child, depth + 1)

    walk(edge)

    if found_tabs:
        print(f"\n找到 {len(found_tabs)} 个标签页：")
        for i, t in enumerate(found_tabs, 1):
            print(f"  {i}. {t}")
    else:
        print("\n--- 备用：通过 Ctrl+Tab 切换读取 ---")
        tabs_set = []
        for i in range(8):
            edge.SendKeys("{Ctrl}{Tab}", waitTime=0.4)
            time.sleep(0.6)
            title = edge.Name
            # 窗口标题格式: "页面名 和另外 X 个页面 - ... - Edge"
            tab_name = title.split(" - 个人")[0].split(" - Microsoft")[0].strip()
            # 如果标题包含"和另外"，说明当前标签页是第一个显示的
            if " 和另外 " in tab_name:
                tab_name = tab_name.split(" 和另外 ")[0].strip()
            if tab_name not in tabs_set:
                tabs_set.append(tab_name)
            elif len(tabs_set) > 0:
                # 循环回来
                break

        print(f"\n找到 {len(tabs_set)} 个标签页：")
        for i, t in enumerate(tabs_set, 1):
            print(f"  {i}. {t}")

get_edge_tabs()
