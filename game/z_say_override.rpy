# -*- coding: utf-8 -*-
# game/z_say_override.rpy
# 自定义对话框 + 名字条
# 支线专用：返回标题 / 自定义历史 / 隐藏界面

default persistent.dialogue_box_alpha = 0.78

default in_extra_story = False
default extra_ui_hidden = False
# 正文专用的界面隐藏状态。
default main_ui_hidden = False
# 记录正文隐藏前 quick_menu 的状态，恢复时原样还原。
default main_quick_menu_was_visible = True
default extra_history_log = []

init python:
    import renpy.store as store

    def get_speaker_text_style(who):
        # 旁白保持默认深色，不额外上色
        if who is None:
            return {
                "text_color": "#1E2430",
                "name_color": "#1E2430",
                "text_outlines": [],
                "name_outlines": [ (2, "#2B3B55", 0, 0) ],
            }

        mapping = {
            "茂灿星": {
                "text_color": "#DEC2FF",
                "name_color": "#DEC2FF",
                "text_outlines": [ (2, "#4B2A73", 0, 0) ],
                "name_outlines": [ (2, "#4B2A73", 0, 0) ],
            },
            "沈照月": {
                "text_color": "#B9DDFF",
                "name_color": "#B9DDFF",
                "text_outlines": [ (2, "#1F4F82", 0, 0) ],
                "name_outlines": [ (2, "#1F4F82", 0, 0) ],
            },
            "纪明烛": {
                "text_color": "#FFB3B3",
                "name_color": "#FFB3B3",
                "text_outlines": [ (2, "#7A2020", 0, 0) ],
                "name_outlines": [ (2, "#7A2020", 0, 0) ],
            },
            "程溯": {
                "text_color": "#FFFDF8",
                "name_color": "#FFFDF8",
                "text_outlines": [ (2, "#2B3B55", 0, 0) ],
                "name_outlines": [ (2, "#2B3B55", 0, 0) ],
            },
            "朱小悠": {
                "text_color": "#FFF0B8",
                "name_color": "#FFF0B8",
                "text_outlines": [ (2, "#6E5A13", 0, 0) ],
                "name_outlines": [ (2, "#6E5A13", 0, 0) ],
            },
        }

        return mapping.get(who, {
            "text_color": "#1E2430",
            "name_color": "#1E2430",
            "text_outlines": [ (1, "#FFFFFFAA", 0, 0) ],
            "name_outlines": [ (2, "#2B3B55", 0, 0) ],
        })

    def extra_history_add(who, what):
        if not getattr(store, 'in_extra_story', False):
            return

        try:
            text = renpy.filter_text_tags(what, allow=gui.history_allow_tags)
        except Exception:
            text = what

        name = who if who is not None else ""
        entry = {"who": name, "what": text}

        if store.extra_history_log and store.extra_history_log[-1] == entry:
            return

        store.extra_history_log.append(entry)
        if len(store.extra_history_log) > 300:
            store.extra_history_log = store.extra_history_log[-300:]

    def dialogue_ui_hide():
        """隐藏当前对话框与底部快捷栏；正文、外传共用。"""
        if getattr(store, "in_extra_story", False):
            store.extra_ui_hidden = True
        else:
            store.main_ui_hidden = True
            # 正文快捷栏是 overlay screen，隐藏对话框时也要一并关掉。
            store.main_quick_menu_was_visible = getattr(store, "quick_menu", True)
            try:
                store.quick_menu = False
            except Exception:
                pass

        renpy.show_screen("extra_hidden_overlay")
        renpy.restart_interaction()

    def dialogue_ui_restore():
        """点击空白处、按确认键、右键或 Esc 后恢复界面。"""
        if getattr(store, "in_extra_story", False):
            store.extra_ui_hidden = False
        else:
            store.main_ui_hidden = False
            try:
                store.quick_menu = store.main_quick_menu_was_visible
            except Exception:
                pass

        renpy.hide_screen("extra_hidden_overlay")
        renpy.restart_interaction()

    def extra_return_title_now():
        store.in_extra_story = False
        store.extra_ui_hidden = False
        store.main_ui_hidden = False
        try:
            store.quick_menu = store.main_quick_menu_was_visible
        except Exception:
            pass
        store.extra_history_log = []
        renpy.hide_screen("extra_history")
        renpy.hide_screen("extra_hidden_overlay")
        renpy.hide_screen("confirm")
        renpy.full_restart()

    def extra_return_title():
        # 外传内返回标题时，不直接跳转；先弹出和正文一致的确认框。
        renpy.show_screen(
            "confirm",
            message="您确定要返回到标题界面吗？\n此操作将会使未保存的进度丢失。",
            yes_action=store.Function(extra_return_title_now),
            no_action=store.Hide("confirm"),
        )
        renpy.restart_interaction()

    def extra_window_quit_request():
        # 点击窗口右上角 X 时，弹出与游戏内退出一致的确认框。
        renpy.show_screen(
            "confirm",
            message="您确定要退出吗？",
            yes_action=store.Quit(confirm=False),
            no_action=store.Hide("confirm"),
        )
        renpy.restart_interaction()

    try:
        config.quit_action = store.Function(extra_window_quit_request)
    except Exception:
        pass

init -2:

    # 对话文字样式：继续沿用你之前喜欢的参数
    style say_dialogue:
        color "#1E2430"
        line_spacing 9
        xpos gui.dialogue_xpos
        ypos gui.dialogue_ypos + 28
        xsize gui.dialogue_width
        xalign gui.dialogue_text_xalign
        adjust_spacing False

    # 名字文字样式
    style say_label:
        color "#1E2430"
        bold True
        outlines [ (2, "#2B3B55", 0, 0) ]
        xalign gui.name_xalign
        yalign 0.5

    style extra_tool_textbutton:
        background None
        padding (0, 0)
        hover_sound None

    style extra_tool_textbutton_text:
        color "#F2F2F2"
        hover_color "#B9D9FF"
        outlines [ (2, "#5A5A5A", 0, 0) ]
        size 28

    style extra_history_title_text:
        color "#1E2430"
        size 38
        bold True

    style extra_history_name_text:
        color "#1E2430"
        size 28
        bold True

    style extra_history_text:
        color "#1E2430"
        size 28
        line_spacing 6
        xmaximum 980

screen extra_tool_row():

    if in_extra_story and not extra_ui_hidden:
        # Esc / 右键直接进入外传历史，不落入正文默认的保存菜单。
        key "game_menu" action ShowMenu("extra_history")

        # 外传底部工具栏继续沿用正文 quick_menu 的视觉样式，
        # 但保存 / 读取进入外传专属 extra_save / extra_load。
        # 外传不再调用正文 QuickSave / QuickLoad，避免两个存档池重新混在一起。
        hbox:
            style_prefix "quick"
            style "quick_menu"

            textbutton _("回退") action Rollback()
            textbutton _("历史") action ShowMenu("extra_history")
            textbutton _("快进") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("自动") action Preference("auto-forward", "toggle")

            textbutton _("保存"):
                action [FileTakeScreenshot(), ShowMenu("extra_save")]

            textbutton _("读取"):
                action ShowMenu("extra_load")

            textbutton _("设置"):
                action ShowMenu("preferences")

            textbutton _("返回标题"):
                action Function(extra_return_title)

            textbutton _("×"):
                style "extra_quick_close_button"
                action Function(dialogue_ui_hide)

screen extra_history():

    # 外传历史现在作为正式的 Ren'Py 游戏菜单运行。
    # 使用 tag menu 后，它会和保存、读取、设置等菜单互相替换，
    # 不会再出现“历史叠在设置界面上”的情况。
    tag menu

    predict False

    # 与正文历史一致：保留当前外传场景，并在上方叠加暗色遮罩。
    if not main_menu:
        add Solid("#00000088")

    use game_menu(_("历史"), scroll="vpgrid", yinitial=1.0, spacing=24, background="current_scene"):

        style_prefix "history"

        for h in extra_history_log:

            button:
                style "history_rollback_button"
                xfill True
                action NullAction()

                has fixed:
                    yfit True

                if h["who"]:
                    label h["who"]:
                        style "history_name"
                        substitute False

                text h["what"]:
                    style "history_text"
                    substitute False

        if not extra_history_log:
            label _("尚无对话历史记录。")


screen extra_hidden_overlay():
    # 名称沿用旧版以兼容已有代码；现在正文和外传都会使用它。
    modal True
    zorder 4000
    add Solid("#00000000")

    key "mouseup_1" action Function(dialogue_ui_restore)
    key "dismiss" action Function(dialogue_ui_restore)
    key "game_menu" action Function(dialogue_ui_restore)

    button:
        background None
        xfill True
        yfill True
        action Function(dialogue_ui_restore)

# 覆盖正文默认快捷栏：原有功能保持不变，最右侧增加“×”。
# 文件名以 z_ 开头时通常会晚于 screens.rpy 加载，因此这里会接管正文 quick_menu。
screen quick_menu():

    zorder 100

    if quick_menu and not in_extra_story and not main_ui_hidden:
        hbox:
            style_prefix "quick"
            style "quick_menu"

            textbutton _("回退") action Rollback()
            textbutton _("历史") action ShowMenu("history")
            textbutton _("快进") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("自动") action Preference("auto-forward", "toggle")
            textbutton _("保存") action ShowMenu("save")
            textbutton _("快存") action QuickSave()
            textbutton _("快读") action QuickLoad()
            textbutton _("设置") action ShowMenu("preferences")

            textbutton _("×"):
                style "extra_quick_close_button"
                action Function(dialogue_ui_hide)

screen eotw_original_dialogue_body(what, speaker_style, area_height):

    default dialogue_scroll = ui.adjustment()

    viewport:
        id "dialogue_body"
        xysize (gui.dialogue_width, area_height)
        yadjustment dialogue_scroll
        yinitial 0.0
        mousewheel "change"
        draggable True

        text what id "what":
            style "say_dialogue"
            prefer_screen_to_id True
            xpos 0
            ypos 0
            xanchor 0.0
            yanchor 0.0
            xsize gui.dialogue_width
            color speaker_style["text_color"]
            outlines speaker_style["text_outlines"]
            size int(gui.text_size + persistent.dialogue_font_plus)
            line_spacing int((gui.text_size + persistent.dialogue_font_plus) * 0.28)

    vbar:
        xpos (gui.dialogue_width + 10)
        xsize 5
        ysize area_height
        adjustment dialogue_scroll
        unscrollable "hide"
        base_bar Solid("#73849324")
        thumb Solid("#667F9299")
        thumb_shadow None
        thumb_offset 0


screen say(who, what):

    style_prefix "say"

    $ speaker_style = get_speaker_text_style(who)

    $ current_dialogue_ui_hidden = extra_ui_hidden if in_extra_story else main_ui_hidden

    if not current_dialogue_ui_hidden:
        fixed:
            xsize config.screen_width
            ysize gui.textbox_height
            xalign 0.5
            yalign gui.textbox_yalign

            timer 0.01 action Function(extra_history_add, who, what)

            # 对话框底图：只让底图透明，不让文字一起透明
            add Frame("images/ui/textbox_grad.png", 32, 32) xpos 0 ypos 0 xsize config.screen_width ysize gui.textbox_height alpha persistent.dialogue_box_alpha

            # 名字框
            if who is not None:
                frame:
                    id "namebox"
                    background Frame("images/ui/namebox.png", 24, 24)
                    xpos 230
                    ypos -10
                    xsize 667
                    ysize 100
                    padding (200, 8, 1, 8)

                    text who id "who"
                    

            # 只将正文上移，底图、名字和快捷栏保持原版位置。
            # 底部预留 54 像素；长文本可滚动，不进入按钮区域。
            $ dialogue_body_y = max(0, gui.dialogue_ypos - 40)
            $ dialogue_body_height = max(1, gui.textbox_height - dialogue_body_y - 54)
            fixed:
                xpos gui.dialogue_xpos
                ypos dialogue_body_y
                xysize (gui.dialogue_width + 16, dialogue_body_height)
                use eotw_original_dialogue_body(what, speaker_style, dialogue_body_height) id (what, persistent.dialogue_font_plus)

            use extra_tool_row
