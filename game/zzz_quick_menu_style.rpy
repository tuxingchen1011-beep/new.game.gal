# zzz_quick_menu_style.rpy
# 文件名以 zzz_ 开头，确保晚于 screens.rpy 和 z_say_override.rpy 加载。


# 正文与沈照月线共用的快捷栏。
screen quick_menu():

    zorder 100

    if quick_menu and not in_extra_story and not main_ui_hidden:

        $ toolbar_style = "choice_ui_quick" if renpy.get_screen("choice") is not None else "new_ui_quick"
        hbox:
            style (toolbar_style + "_menu")

            textbutton _("回退"):
                style (toolbar_style + "_button")
                action Rollback()

            textbutton _("历史"):
                style (toolbar_style + "_button")
                action ShowMenu("history")

            textbutton _("快进"):
                style (toolbar_style + "_button")
                action Skip()
                alternate Skip(fast=True, confirm=True)

            textbutton _("自动"):
                style (toolbar_style + "_button")
                action Preference("auto-forward", "toggle")

            textbutton _("保存"):
                style (toolbar_style + "_button")
                action ShowMenu("save")

            textbutton _("读取"):
                style (toolbar_style + "_button")
                action ShowMenu("load")

            textbutton _("快存"):
                style (toolbar_style + "_button")
                action QuickSave()

            textbutton _("快读"):
                style (toolbar_style + "_button")
                action QuickLoad()

            textbutton _("设置"):
                style (toolbar_style + "_button")
                action ShowMenu("preferences")

            textbutton _("返回标题"):
                style (toolbar_style + "_button")
                xsize 104
                action MainMenu(confirm=True)

            textbutton _("×"):
                style (toolbar_style + "_close_button")
                action Function(dialogue_ui_hide)


# 外传快捷栏：样式相同，继续使用外传独立的历史、保存和读取入口。
screen extra_tool_row(for_choice=False):

    if in_extra_story and not extra_ui_hidden and (for_choice or renpy.get_screen("choice") is None):
        $ toolbar_style = "choice_ui_quick" if for_choice else "new_ui_quick"

        key "game_menu" action ShowMenu("ji_history", extra_mode=True)

        hbox:
            style (toolbar_style + "_menu")

            textbutton _("回退"):
                style (toolbar_style + "_button")
                action Rollback()

            textbutton _("历史"):
                style (toolbar_style + "_button")
                action ShowMenu("ji_history", extra_mode=True)

            textbutton _("快进"):
                style (toolbar_style + "_button")
                action Skip()
                alternate Skip(fast=True, confirm=True)

            textbutton _("自动"):
                style (toolbar_style + "_button")
                action Preference("auto-forward", "toggle")

            textbutton _("保存"):
                style (toolbar_style + "_button")
                action [FileTakeScreenshot(), ShowMenu("extra_save")]

            textbutton _("读取"):
                style (toolbar_style + "_button")
                action ShowMenu("extra_load")

            textbutton _("设置"):
                style (toolbar_style + "_button")
                action ShowMenu("ji_preferences", extra_mode=True)

            textbutton _("返回标题"):
                style (toolbar_style + "_button")
                xsize 104
                action Function(extra_return_title)

            textbutton _("×"):
                style (toolbar_style + "_close_button")
                action Function(dialogue_ui_hide)


style new_ui_quick_menu is hbox:
    xalign 0.5
    yalign 1.0
    yoffset -12
    spacing 4


style new_ui_quick_button is button:
    xsize 104
    ysize 38
    xpadding 0
    ypadding 0
    background None
    hover_background None
    selected_background None
    selected_hover_background None


style new_ui_quick_button_text is button_text:
    font gui.interface_text_font
    size 18
    color "#566a76cc"
    hover_color "#159bd8"
    selected_color "#087fc0"
    selected_hover_color "#21b3ef"
    insensitive_color "#77838a77"
    xalign 0.5
    yalign 0.5
    text_align 0.5


style new_ui_quick_close_button is new_ui_quick_button:
    xsize 48


style new_ui_quick_close_button_text is new_ui_quick_button_text:
    size 21


# 快捷项沿用剧情选项的蓝色悬停底图，加深蓝色以衬托白字。
define choice_ui_quick_highlight = Frame(Transform("gui/button/choice_hover_background.png", matrixcolor=TintMatrix("#658db8")), 0, 0)

style choice_ui_quick_menu is new_ui_quick_menu:
    yoffset -16
    spacing 10

style choice_ui_quick_button is new_ui_quick_button:
    xsize 78
    ysize 38
    background None
    selected_background None
    insensitive_background None
    hover_background choice_ui_quick_highlight
    selected_hover_background choice_ui_quick_highlight

style choice_ui_quick_button_text is new_ui_quick_button_text:
    size 21
    color "#ffffff"
    hover_color "#ffffff"
    selected_color "#ffffff"
    selected_hover_color "#ffffff"
    insensitive_color "#ffffffcc"
    outlines [(1, "#122331b3", 0, 0)]

# 触屏版保留较大的操作区域，外接鼠标时也能使用同一悬停效果。
style choice_touch_quick_button is choice_ui_quick_button:
    xsize 148
    ysize 64

style choice_touch_quick_button_text is choice_ui_quick_button_text:
    size gui.quick_button_text_size

style choice_ui_quick_close_button is choice_ui_quick_button:
    xsize 40

style choice_ui_quick_close_button_text is choice_ui_quick_button_text:
    size 23
