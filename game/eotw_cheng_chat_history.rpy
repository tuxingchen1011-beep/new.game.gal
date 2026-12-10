# -*- coding: utf-8 -*-
# Narrative-only states of Cheng Su's message app, including the disappearing conversation.
init offset = 20

screen eotw_cheng_chat_record(stage):
    $ phone_w, phone_h = eotw_cheng_chat_size(compact=True)
    $ header_h = int(phone_h * .061)
    $ avatar_present = stage in ("chat_first", "chat_both", "call_ready", "avatar_flash", "avatar_fade")
    $ recent = stage in ("chat_first", "chat_both", "call_ready", "avatar_flash", "avatar_fade", "avatar_empty", "garbled", "delete_recent")
    add Solid("#09132150")
    fixed:
        xalign .5 ypos 28
        xysize (phone_w, phone_h)
        use eotw_cheng_chat_surface(phone_w, phone_h)
        text "6:39" style "eotw_chat_small" size 19 xpos 18 ycenter (header_h // 2)
        text "周一" style "eotw_chat_small" size 19 xpos (phone_w - 18) xanchor 1.0 ycenter (header_h // 2)
        text "消息" style "eotw_chat_text" size 23 xalign .5 ycenter (header_h // 2)
        hbox:
            xpos 17 ypos (header_h + 16)
            spacing 12
            fixed:
                xysize (52, 52)
                if not avatar_present or stage in ("avatar_flash", "avatar_fade"):
                    add Solid("#D6DADF") id "erasure_avatar_empty"
                if avatar_present:
                    $ avatar = eotw_chat_avatar("茂灿星", size=52)
                    if stage == "avatar_flash":
                        add avatar id "erasure_avatar" at eotw_erasure_avatar_flick
                    elif stage == "avatar_fade":
                        add avatar id "erasure_avatar" at eotw_erasure_avatar_fade
                    else:
                        add avatar id "erasure_avatar"
            text "茂灿星" style "eotw_chat_text" size 25 yalign .5
        text "通话" style "eotw_chat_small" size 20 xpos (phone_w - 18) xanchor 1.0 ycenter (header_h + 42) color ("#17669D" if stage == "call_ready" else "#5E6872")
        add Solid("#D9DDE0") ypos (header_h + 84) xysize (phone_w, 1)
        if recent:
            text "周六早晨" style "eotw_chat_small" size 19 xalign .5 ypos (header_h + 110)
            vbox:
                xpos 18 ypos (header_h + 160)
                spacing 24
                for index, line in enumerate(("我还以为你会答应呢。", "那我自己找点事做去。")):
                    if index == 0 or stage != "chat_first":
                        frame:
                            id ("erasure_message_first" if index == 0 else "erasure_message_second")
                            if stage == "delete_recent":
                                at eotw_erasure_remove(0.42 if index == 0 else 0.08)
                            padding (16, 12)
                            xmaximum (phone_w - 72)
                            background Frame("images/phone_chat/bubble_white.svg", 16, 16)
                            text ("锟斤拷锟斤拷锟斤拷／锟斤拷＝NULL" if stage in ("garbled", "delete_recent") else line):
                                style "eotw_chat_text"
                                size 24
                                xmaximum (phone_w - 104)
        elif stage in ("history", "copy_lost"):
            for n in range(3 if stage == "history" else 1):
                frame:
                    id ("erasure_history_" + str(n))
                    at eotw_erasure_remove(n * .23 if stage == "history" else .12)
                    xpos (18 if n != 1 else phone_w - 238)
                    ypos (header_h + 124 + n * 80)
                    xysize (220, 60)
                    padding (15, 14)
                    background Frame("images/phone_chat/bubble_blue.svg" if n == 1 else "images/phone_chat/bubble_white.svg", 16, 16)
                    fixed:
                        add Solid("#BAC1C7") xysize (148, 6)
                        add Solid("#D5DADF") ypos 17 xysize (106, 5)
        elif stage == "chat_empty":
            text "暂无消息" id "erasure_empty_result" style "eotw_chat_small" size 23 xalign .5 yalign .47

screen eotw_cheng_inbox(quiet=False, date_text=None, weekday=None):
    $ phone_w, phone_h = eotw_cheng_chat_size(compact=True)
    $ header_h = int(phone_h * .061)
    add Solid("#09132150")
    fixed:
        xalign .5 ypos 28
        xysize (phone_w, phone_h)
        use eotw_cheng_chat_surface(phone_w, phone_h, footer=False)
        text "消息" style "eotw_chat_text" size 23 xalign .5 ycenter (header_h // 2)
        if quiet:
            hbox:
                xpos 18 ypos (header_h + 20)
                spacing 14
                add eotw_chat_avatar("茂灿星")
                text "茂灿星" style "eotw_chat_text" size 25 yalign .5
            text "暂无新消息" style "eotw_chat_text" size 26 xalign .5 yalign .45
            text "9月7日 · 周日" style "eotw_chat_small" size 21 xalign .5 yalign .53
        else:
            text "6:39" style "eotw_chat_small" size 19 xpos 18 ycenter (header_h // 2)
            text (date_text + " · " + weekday) style "eotw_chat_small" size 20 xalign .5 ypos (header_h + 28)
            text "没有未读消息" id "final_unread_status" style "eotw_chat_text" size 25 xalign .5 ypos (header_h + 90)
            fixed:
                id "final_existing_rows"
                xpos 20 ypos (header_h + 175)
                for n in range(2):
                    fixed:
                        ypos (n * 78)
                        add Solid("#CDD3D8") xysize (46, 46)
                        add Solid("#B9C2C9") xpos 61 ypos 6 xysize (93, 8)
                        add Solid("#D5DBE0") xpos 61 ypos 26 xysize (153, 6)
                        add Solid("#DDE0E4") ypos 61 xysize (phone_w - 40, 1)

init offset = 0
