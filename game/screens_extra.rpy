# -*- coding: utf-8 -*-

init python:
    import renpy.store as store

    EXTRA_GIRL_MASK = "images/ui/extra_girl.png"

    # 读取图片尺寸，用来计算头像热点区域。
    EXTRA_GIRL_W, EXTRA_GIRL_H = renpy.image_size(EXTRA_GIRL_MASK)

    # 头像在主菜单上的位置。需要微调时只改这三个值。
    EXTRA_GIRL_X = 841
    EXTRA_GIRL_Y = 40
    EXTRA_GIRL_ZOOM = 0.4

    # 调试开关：True 会显示淡淡的绿色热点区域。测试稳定后可以改成 False。
    EXTRA_DEBUG = False

    def open_extra_select_force():
        """稳定打开外传选择框。

        原来的头像按钮依赖 reveal_overlaps_rect / focus_mask / sensitive，
        偶尔会在某一帧被判定为不可点击。这里改成强制刷新：
        先隐藏旧的 extra_select，再重新显示，并重启当前 interaction。
        """
        try:
            store.extra_ui_hidden = False
        except Exception:
            pass

        renpy.hide_screen("extra_select")
        renpy.show_screen("extra_select")
        renpy.restart_interaction()


screen extra_girl_hotspot():
    # 最高层稳定矩形热点。不要 modal True，否则会挡住主菜单其他按钮。
    zorder 9999
    modal False

    $ w = int(EXTRA_GIRL_W * EXTRA_GIRL_ZOOM)
    $ h = int(EXTRA_GIRL_H * EXTRA_GIRL_ZOOM)

    # 调试用：显示热点范围。默认关闭。
    if EXTRA_DEBUG:
        add Solid("#00ff0033") xpos EXTRA_GIRL_X ypos EXTRA_GIRL_Y xsize w ysize h

    # 稳定点击入口：
    # 1. 不再使用 sensitive active。
    # 2. 不再使用 focus_mask。
    # 3. 不再跟随 ui_shift 漂移。
    # 4. 用 1/255 透明背景，避免完全空按钮偶发命中问题。
    button:
        xpos EXTRA_GIRL_X
        ypos EXTRA_GIRL_Y
        xsize w
        ysize h
        background Solid("#00000001")
        hover_background Solid("#00000001")
        action Function(open_extra_select_force)


screen extra_select():
    modal True
    zorder 10000
    key "game_menu" action Hide("extra_select")

    # 不遮左侧菜单的“点击关闭区”
    $ CLOSE_X = 640
    button:
        background None
        xpos CLOSE_X
        ypos 0
        xsize (config.screen_width - CLOSE_X)
        ysize config.screen_height
        action Hide("extra_select")

    # 读解锁进度
    $ unlocked = getattr(persistent, "main_time", 0) or 0

    # 弹窗框
    frame:
        xpos 780
        ypos 150
        xsize 420
        ysize 520
        padding (36, 28)
        background Solid("#000000E0")

        vbox:
            spacing 16

            text "纪明烛视角" size 40 color "#FFFFFF"

            # --- 可滚动列表区域 ---
            # 原来的列表高度为 360，会把底部“关闭”按钮挤出弹窗。
            # 缩短并略微收窄列表，给关闭按钮留出稳定空间。
            viewport:
                xsize 340
                ysize 290
                mousewheel True
                draggable True
                scrollbars "vertical"

                vbox:
                    spacing 14

                    # 永远可看：前传
                    textbutton "前传":
                        action [Hide("extra_select"),
                                Start("extra_ming_intro")]

                    if unlocked >= 1 and renpy.has_label("extra_0831"):
                        textbutton "8月31日":
                            action [Hide("extra_select"),
                                    Start("extra_0831")]

                    if unlocked >= 2 and renpy.has_label("extra_0901"):
                        textbutton "9月1日":
                            action [Hide("extra_select"),
                                    Start("extra_0901")]

                    if unlocked >= 3 and renpy.has_label("extra_0902"):
                        textbutton "9月2日":
                            action [Hide("extra_select"),
                                    Start("extra_0902")]

                    if unlocked >= 4 and renpy.has_label("extra_0902_loop"):
                        textbutton "{s}9月2日{/s} 轮回":
                            action [Hide("extra_select"),
                                    Start("extra_0902_loop")]

                    if unlocked >= 5 and renpy.has_label("extra_0903"):
                        textbutton "9月3日":
                            action [Hide("extra_select"),
                                    Start("extra_0903")]

                    if unlocked >= 6 and renpy.has_label("extra_0903_loop"):
                        textbutton "{s}9月3日{/s} 轮回":
                            action [Hide("extra_select"),
                                    Start("extra_0903_loop")]

                    if unlocked >= 7 and renpy.has_label("extra_0904"):
                        textbutton "9月4日":
                            action [Hide("extra_select"),
                                    Start("extra_0904")]

                    if unlocked >= 8 and renpy.has_label("extra_0905"):
                        textbutton "9月5日":
                            action [Hide("extra_select"),
                                    Start("extra_0905")]

                    if unlocked >= 9 and renpy.has_label("extra_0905_loop"):
                        textbutton "{s}9月5日{/s} 轮回":
                            action [Hide("extra_select"),
                                    Start("extra_0905_loop")]

            null height 2

            textbutton "关闭":
                xalign 0.0
                action Hide("extra_select")