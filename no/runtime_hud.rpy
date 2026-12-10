# -*- coding: utf-8 -*-

default show_runtime_ui = False  # 运行时UI开关（正文/番外都可用）

screen runtime_hud():
    zorder 1000
    if show_runtime_ui:
        # 你的左上角日期角标（你已经有 date_badge 就继续用）
        use date_badge

        # 底部快捷菜单
        use runtime_quick_menu


screen runtime_quick_menu():
    zorder 1001

    fixed:
        xalign 0.5
        yalign 0.985

        frame:
            padding (18, 10)
            background Solid("#00000055")

            hbox:
                spacing 18

                textbutton "存档" action ShowMenu("save")
                textbutton "读档" action ShowMenu("load")
                textbutton "设置" action ShowMenu("preferences")
                textbutton "历史" action ShowMenu("history")

                textbutton "快存" action QuickSave()
                textbutton "快读" action QuickLoad()

                textbutton "返回标题" action MainMenu(confirm=True)