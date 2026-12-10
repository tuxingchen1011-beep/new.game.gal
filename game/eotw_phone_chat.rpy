# -*- coding: utf-8 -*-
# Shared phone-chat presentation. Story labels and Character calls stay intact.
# The story's Character screens keep ownership of dialogue, history and advancement.
init offset = 20

define eotw_cheng_chat_art = "images/ch1/NPC/chengsu_phone/cheng_chat_sheet.webp"

init python:
    def eotw_cheng_chat_size(compact=False):
        # Keep the portrait above the narration box, including the small-screen GUI.
        height = min(735, config.screen_height - gui.textbox_height - 60) if compact else 947
        return int(round(height * 933.0 / 1686.0)), height

    def eotw_chat_text(value):
        value = value or ""
        return value[1:-1] if value.startswith("【") and value.endswith("】") else value

    def eotw_chat_name(who, peer):
        return peer if who in ("【信息】", "信息", None) else who

    def eotw_chat_sticker(who, what):
        if who != "茂灿星":
            return None
        # Deterministic, exact-message matching: rollback and loading show the
        # same sticker. No random selection, timers, or new dialogue steps.
        stickers = {
            "睡不着QAQ，一闭眼就觉得自己还在图书馆里。": "cry",
            "(=･ω･=)": "sleep",
            "老地方集合～给你看个好玩的，别问，快点！": "celebrate",
            "啊～好吧。那明天不许忘了！": "disappointed",
            "我还没去呢，你就开始嫌弃我了？翻脸不认人！": "angry",
            "哎呀，就出去半天嘛，回来再学不行吗？": "plead",
            "我还以为你会答应呢。": "disappointed",
            "呜呜呜，说的我好焦虑。": "cry",
            "月妈，就一把，求你了。": "plead",
            "再来一把，求求你了。": "plead",
            "少瞧不起人！": "angry",
            "看见没，进步巨大！": "smug",
            "知道啦。": "agree",
            "好！": "celebrate",
            "任务完成！月妈来两把。": "celebrate",
            "呜呜呜。": "cry",
        }
        name = stickers.get(eotw_chat_text(what))
        return "images/phone_chat/sticker_" + name + ".png" if name else None

    def eotw_chat_avatar(who, size=52):
        path = {
            "茂灿星": "mao_avatar_source.png",
            "纪明烛": "ji_avatar.png",
            "程溯": "cheng_avatar.svg",
            "沈照月": "shen_avatar.svg",
            "朱小悠": "zhu_avatar.svg",
        }.get(who, "cheng_avatar.svg")
        return AlphaMask(
            Transform("images/phone_chat/" + path, xysize=(size, size), fit="cover"),
            Transform("images/phone_chat/circle_mask.svg", xysize=(size, size)))

    def eotw_chat_font_size():
        return max(22, 28 + int(persistent.dialogue_font_plus or 0))

# Reused by existing notifications / erasure scenes, including their intentional
# later avatar disappearance. Only the avatar source changes here.
image eotw_aftercare_avatar = Transform(
    AlphaMask(Transform("images/phone_chat/mao_avatar_source.png", xysize=(72, 72), fit="cover"),
              Transform("images/phone_chat/circle_mask.svg", xysize=(72, 72))),
    xysize=(72, 72))

style eotw_chat_text is default:
    font gui.text_font
    size 28
    color "#23262B"
    outlines []
    line_spacing 6
    xpos 0
    ypos 0
    xanchor 0
    yanchor 0

style eotw_chat_small is eotw_chat_text:
    size 20
    color "#656B72"

screen eotw_chat_message(who, what, peer="茂灿星", reading=False, width=484, compact=False):
    $ sender = eotw_chat_name(who, peer)
    $ outgoing = sender == "程溯"
    $ sticker = eotw_chat_sticker(sender, what)
    $ avatar_size = 36 if compact else 46
    $ gap = 10
    $ lane = width - avatar_size - gap
    $ bubble_width = lane - 18
    hbox:
        xsize width
        spacing gap
        if not outgoing:
            add eotw_chat_avatar(sender, avatar_size)
        vbox:
            xsize lane
            spacing 5
            if reading:
                text sender id "who":
                    prefer_screen_to_id True
                    style "eotw_chat_small"
                    xalign (1.0 if outgoing else 0.0)
                    ypos 0
                    yanchor 0
                    font gui.text_font
                    size 20
                    color "#656B72"
                    outlines []
            else:
                text sender style "eotw_chat_small" xalign (1.0 if outgoing else 0.0)
            frame:
                xalign (1.0 if outgoing else 0.0)
                xmaximum bubble_width
                padding (14, 10)
                background Frame("images/phone_chat/bubble_blue.svg" if outgoing else "images/phone_chat/bubble_white.svg", 16, 16)
                if reading:
                    text what id "what":
                        prefer_screen_to_id True
                        style "eotw_chat_text"
                        xpos 0
                        ypos 0
                        xanchor 0
                        yanchor 0
                        xmaximum (bubble_width - 28)
                        font gui.text_font
                        size eotw_chat_font_size()
                        color "#23262B"
                        outlines []
                        line_spacing 6
                else:
                    text eotw_chat_text(what):
                        style "eotw_chat_text"
                        xmaximum (bubble_width - 28)
                        size eotw_chat_font_size()
                        slow_cps 0
            if sticker:
                add sticker xysize ((80, 80) if compact else (100, 100)) fit "contain" xalign (1.0 if outgoing else 0.0)
        if outgoing:
            add eotw_chat_avatar(sender, avatar_size)

# Both the full chat and the staged history screens share the approved artwork.
screen eotw_cheng_chat_surface(width, height, footer=True):
    if footer:
        add eotw_cheng_chat_art xysize (width, height)
    else:
        add Transform(eotw_cheng_chat_art, crop=(0, 0, 933, 1460)) xysize (width, height)

screen eotw_chat_panel(who, what, previous=None, peer="茂灿星", title=None, reading=False, compact=False, status=None):
    $ panel_width, panel_height = eotw_cheng_chat_size(compact)
    $ inset = 16 if compact else 20
    $ header_height = int(round(panel_height * 102.0 / 1686.0))
    $ footer_y = int(round(panel_height * 1460.0 / 1686.0))
    $ message_width = panel_width - inset * 2
    add Solid("#09132150")
    fixed:
        xalign 0.5
        ypos (28 if compact else 34)
        xysize (panel_width, panel_height)
        use eotw_cheng_chat_surface(panel_width, panel_height)
        fixed:
            xysize (panel_width, header_height)
            add "images/phone_chat/back.svg" xpos inset yalign 0.5 xysize (16, 19)
            text (title or peer):
                style "eotw_chat_text"
                size (22 if compact else 26)
                align (0.5, 0.5)
            add "images/phone_chat/menu.svg" xalign 1.0 xoffset -inset yalign 0.5 xysize (21, 18)
        viewport:
            id "phone_chat_messages"
            xpos inset ypos (header_height + inset)
            xysize (message_width, footer_y - header_height - inset * 2)
            yinitial 1.0
            mousewheel True
            draggable True
            vbox:
                xsize message_width
                spacing (15 if compact else 22)
                if previous:
                    use eotw_chat_message(previous[0], previous[1], peer=peer, width=message_width, compact=compact)
                use eotw_chat_message(who, what, peer=peer, reading=reading, width=message_width, compact=compact)
                if status:
                    text status style "eotw_chat_small" xalign 0.5
                null height 7

# 旁白接入时只切换聊天界面的层级，私聊和群聊都沿用读消息时的完整布局。
screen eotw_aftercare_sms(who, what, previous=None):
    zorder 10
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_chat_panel(who, what, previous=previous, reading=True)

screen eotw_race_absence_sms(who, what):
    zorder 10
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_chat_panel(who, what, peer="纪明烛", reading=True)

screen eotw_reject_phone_body(who, what, previous=None, status=None, reading=False):
    use eotw_chat_panel(who, what, previous=previous, status=status, reading=reading)

screen eotw_reject_sms(who, what, previous=None):
    zorder 10
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_reject_phone_body(who, what, previous=previous, reading=True)

screen eotw_reject_phone(who, what, previous=None, status=None):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_reject_phone_body(who, what, previous=previous, status=status)

screen eotw_shen_dorm_sms(who, what, previous=None):
    zorder 10
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_chat_panel(who, what, previous=previous, title="超神，并且一次不（4）", reading=True)

screen eotw_shen_dorm_phone(mode="chat", who=None, what=None, previous=None, result_round=1, reveal=0):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        if mode == "chat":
            use eotw_chat_panel(who, what, previous=previous, title="超神，并且一次不（4）")
        elif mode == "clock":
            use eotw_cheng_lock("23:20", "9月1日", "星期一", time_id="shen_dorm_time")
        else:
            use eotw_shen_dorm_panel(mode=mode, who=who, what=what, previous=previous, result_round=result_round, reveal=reveal)

init offset = 0
