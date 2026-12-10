# -*- coding: utf-8 -*-
# debug_tools.rpy —— 调试用：发布前删除本文件

init python:
    def dbg_reset_unlock():
        persistent.main_time = 0
        renpy.save_persistent()
        renpy.notify("已重置：persistent.main_time = 0")

    def dbg_unlock_to(v):
        persistent.main_time = int(v)
        renpy.save_persistent()
        renpy.notify("已设置：persistent.main_time = %d" % int(v))


# 在标题界面按 F8 打开调试面板（你也可以改成别的键）
screen debug_panel():
    modal True
    zorder 9999
    key "K_ESCAPE" action Hide("debug_panel")

    frame:
        xalign 0.5
        yalign 0.5
        padding (30, 25)

        vbox:
            spacing 10

            text "DEBUG 解锁面板（发布前删掉 debug_tools.rpy）" size 28

            text "当前 persistent.main_time = [persistent.main_time]" size 22

            textbutton "重置解锁（=0）" action Function(dbg_reset_unlock)

            hbox:
                spacing 10
                textbutton "解锁到 8/31（=1）" action Function(dbg_unlock_to, 1)
                textbutton "解锁到 9/1（=2）" action Function(dbg_unlock_to, 2)
                textbutton "解锁到 9/2（=3）" action Function(dbg_unlock_to, 3)

            textbutton "关闭" action Hide("debug_panel")


# 给主菜单加一个快捷键：F8 打开
# 不改你原来的 main_menu，只额外加一个 overlay screen
init python:
    if "debug_hotkey" not in config.overlay_screens:
        config.overlay_screens.append("debug_hotkey")

screen debug_hotkey():
    key "K_F8" action ToggleScreen("debug_panel")