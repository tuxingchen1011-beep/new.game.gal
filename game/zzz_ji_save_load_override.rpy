# -*- coding: utf-8 -*-
# 纪明烛视角保存/读取界面。zzz 前缀确保在原界面之后载入并覆盖旧 screen。

screen ji_save_load_navigation(save_mode=False, extra_mode=False, active=None):
    $ nav_active = active if active is not None else ("save" if save_mode else "load")
    $ nav_y = {"history": 166, "save": 282, "load": 400, "settings": 516}.get(nav_active, 282)
    add Solid("#52e8f2") xpos 19 ypos nav_y xysize (2, 88)
    add Solid("#52e8f21f") xpos 20 ypos nav_y xysize (405, 88)

    # Cover the baked English labels, but keep the original line-art icons.
    # Wider covers remove every baked English copy while leaving the icons at
    # x <= 103 untouched. One code-rendered English label is drawn afterwards.
    add Solid("#0d1d29f2") xpos 104 ypos 186 xysize (280, 70)
    add Solid("#102532f2") xpos 104 ypos 301 xysize (280, 70)
    add Solid("#0d1d29f2") xpos 104 ypos 416 xysize (280, 70)
    add Solid("#0d1d29f2") xpos 104 ypos 532 xysize (280, 70)
    add Solid("#0d1d29f2") xpos 104 ypos 648 xysize (280, 70)
    add Solid("#0d1d29f2") xpos 104 ypos 764 xysize (280, 70)
    add Solid("#0d1d29f2") xpos 104 ypos 880 xysize (280, 70)

    # Explicit English watermarks. They no longer depend on the baked labels
    # in the background image, so SAVE cannot disappear independently.
    text "HISTORY" style "ji_nav_en_text" xpos 220 ypos 211
    text "SAVE" style "ji_nav_en_text" xpos 248 ypos 326
    text "LOAD GAME" style "ji_nav_en_text" xpos 218 ypos 441
    text "SETTINGS" style "ji_nav_en_text" xpos 220 ypos 557
    text "TITLE MENU" style "ji_nav_en_text" xpos 205 ypos 673
    text "QUIT GAME" style "ji_nav_en_text" xpos 218 ypos 789
    text "BACK" style "ji_nav_en_text" xpos 250 ypos 905

    text u"\u5386\u53f2" style "ji_nav_cn_text" xpos 138 ypos 202
    text u"\u4fdd\u5b58" style "ji_nav_cn_text" xpos 138 ypos 317
    text u"\u8bfb\u53d6\u6e38\u620f" style "ji_nav_cn_text" xpos 138 ypos 432
    text u"\u8bbe\u7f6e" style "ji_nav_cn_text" xpos 138 ypos 548
    text u"\u6807\u9898\u83dc\u5355" style "ji_nav_cn_text" xpos 138 ypos 664
    text u"\u9000\u51fa\u6e38\u620f" style "ji_nav_cn_text" xpos 138 ypos 780
    text u"\u8fd4\u56de" style "ji_nav_cn_text" xpos 138 ypos 896

    # Selected label: RGB separation + occasional horizontal distortion.
    if nav_active == "history":
        text u"\u5386\u53f2" style "ji_nav_glitch_cyan" xpos 141 ypos 201 at ji_glitch_shift_a
        text u"\u5386\u53f2" style "ji_nav_glitch_red" xpos 135 ypos 203 at ji_glitch_shift_b
        add Solid("#52f4ffb0") xpos 122 ypos 214 xysize (220, 2) at ji_glitch_bar_a
        add Solid("#f04b62a0") xpos 148 ypos 233 xysize (170, 2) at ji_glitch_bar_b
    elif nav_active == "save":
        text u"\u4fdd\u5b58" style "ji_nav_glitch_cyan" xpos 141 ypos 316 at ji_glitch_shift_a
        text u"\u4fdd\u5b58" style "ji_nav_glitch_red" xpos 135 ypos 318 at ji_glitch_shift_b
        add Solid("#52f4ffb0") xpos 122 ypos 329 xysize (220, 2) at ji_glitch_bar_a
        add Solid("#f04b62a0") xpos 148 ypos 348 xysize (170, 2) at ji_glitch_bar_b
    elif nav_active == "load":
        text u"\u8bfb\u53d6\u6e38\u620f" style "ji_nav_glitch_cyan" xpos 141 ypos 431 at ji_glitch_shift_a
        text u"\u8bfb\u53d6\u6e38\u620f" style "ji_nav_glitch_red" xpos 135 ypos 433 at ji_glitch_shift_b
        add Solid("#52f4ffb0") xpos 122 ypos 444 xysize (220, 2) at ji_glitch_bar_a
        add Solid("#f04b62a0") xpos 148 ypos 463 xysize (170, 2) at ji_glitch_bar_b
    elif nav_active == "settings":
        text u"\u8bbe\u7f6e" style "ji_nav_glitch_cyan" xpos 141 ypos 547 at ji_glitch_shift_a
        text u"\u8bbe\u7f6e" style "ji_nav_glitch_red" xpos 135 ypos 549 at ji_glitch_shift_b
        add Solid("#52f4ffb0") xpos 122 ypos 560 xysize (220, 2) at ji_glitch_bar_a
        add Solid("#f04b62a0") xpos 148 ypos 579 xysize (170, 2) at ji_glitch_bar_b

    button:
        style "ji_nav_hotspot"
        xpos 18 ypos 150 xysize (390, 100)
        action ShowMenu("ji_history", extra_mode=extra_mode)
    button:
        style "ji_nav_hotspot"
        xpos 18 ypos 282 xysize (390, 88)
        action (ShowMenu("extra_save") if extra_mode else ShowMenu("save"))
        sensitive not main_menu
    button:
        style "ji_nav_hotspot"
        xpos 18 ypos 400 xysize (390, 98)
        action (ShowMenu("extra_load") if extra_mode else ShowMenu("load"))
    button:
        style "ji_nav_hotspot"
        xpos 18 ypos 510 xysize (390, 105)
        action ShowMenu("ji_preferences", extra_mode=extra_mode)
    button:
        style "ji_nav_hotspot"
        xpos 18 ypos 630 xysize (390, 105)
        action MainMenu(confirm=True)
    button:
        style "ji_nav_hotspot"
        xpos 18 ypos 755 xysize (390, 105)
        action Quit(confirm=True)
    button:
        style "ji_nav_hotspot"
        xpos 18 ypos 875 xysize (390, 125)
        action Return()


screen ji_file_slots(save_mode=False, extra_mode=False):
    tag menu
    modal True

    default page_name_value = FilePageNameInputValue(
        pattern=_("{:0>2} / 09"), auto=_("AUTO / 09"), quick=_("QUICK / 09")
    )

    add "gui/jimingzhu/save_load_bg.png" xysize (1920, 1080)
    use ji_save_load_navigation(save_mode=save_mode, extra_mode=extra_mode)

    $ ji_page_word = "SAVE" if save_mode else "LOAD"
    $ ji_page_word_x = 690 if save_mode else 720
    text ji_page_word:
        style "ji_page_watermark"
        xpos ji_page_word_x
        ypos 735
        at ji_watermark_tilt(-7.0)
    text ji_page_word:
        style "ji_page_watermark_cyan"
        xpos ji_page_word_x
        ypos 735
        at ji_pref_word_glitch_a
    text ji_page_word:
        style "ji_page_watermark_red"
        xpos ji_page_word_x
        ypos 735
        at ji_pref_word_glitch_b

    fixed:
        xpos 875 ypos 102
        xysize (500, 100)
        add Solid("#e9edef")
        add "gui/jimingzhu/page_title_panel.svg"
        if extra_mode:
            text "[extra_file_page:02d] / 09":
                style "ji_page_title_text"
                xalign 0.5 yalign 0.5
        else:
            input:
                style "ji_page_title_text"
                value page_name_value
                xalign 0.5 yalign 0.5

    $ ji_slot_x = (538, 973, 1419)
    $ ji_slot_y = (270, 577)

    for i in range(6):
        $ visible_slot = i + 1
        $ col = i % 3
        $ row = i // 3
        $ sx = ji_slot_x[col]
        $ sy = ji_slot_y[row]
        if extra_mode:
            $ real_slot = extra_slot_name(extra_file_page, visible_slot)
        else:
            $ real_slot = visible_slot

        button:
            style "ji_slot_button"
            xpos sx ypos sy
            xysize (392, 250)
            if extra_mode:
                if save_mode:
                    action FileSave(real_slot, slot=True)
                else:
                    action FileLoad(real_slot, slot=True)
                key "save_delete" action FileDelete(real_slot, slot=True)
            else:
                action FileAction(real_slot)
                key "save_delete" action FileDelete(real_slot)

            fixed:
                xysize (392, 250)
                if extra_mode:
                    add FileScreenshot(real_slot, slot=True):
                        xpos 9 ypos 8
                        xysize (374, 188)
                else:
                    add FileScreenshot(real_slot):
                        xpos 9 ypos 8
                        xysize (374, 188)

                # Cover the baked placeholder dashes before drawing the real time.
                add Solid("#2d3a44") xpos 9 ypos 197 xysize (374, 45)

                if extra_mode:
                    text FileTime(real_slot, format=_("{#file_time}%Y-%m-%d  %H:%M"), empty=_("空存档位"), slot=True):
                        style "ji_slot_time_text"
                        xpos 8 ypos 202 xysize (376, 40)
                else:
                    text FileTime(real_slot, format=_("{#file_time}%Y-%m-%d  %H:%M"), empty=_("空存档位")):
                        style "ji_slot_time_text"
                        xpos 8 ypos 202 xysize (376, 40)

                add "gui/jimingzhu/slot_hover.png":
                    xysize (392, 250)
                    at ji_slot_hover_fx

    fixed:
        xpos 830 ypos 850
        xysize (700, 125)
        add Solid("#e9edef")
        add "gui/jimingzhu/page_nav_panel.svg"
        hbox:
            style_prefix "ji_page"
            xalign 0.5 yalign 0.5
            spacing 13
            if extra_mode:
                textbutton "‹" action SetVariable("extra_file_page", max(1, extra_file_page - 1)) sensitive extra_file_page > 1
                for page in range(1, 10):
                    textbutton "[page]" action SetVariable("extra_file_page", page) selected extra_file_page == page
                textbutton "›" action SetVariable("extra_file_page", min(9, extra_file_page + 1)) sensitive extra_file_page < 9
            else:
                textbutton "‹" action FilePagePrevious()
                for page in range(1, 10):
                    textbutton "[page]" action FilePage(page)
                textbutton "›" action FilePageNext()

    use ji_ambient_glitch

    key "game_menu" action Return()
    key "save_page_prev" action (SetVariable("extra_file_page", max(1, extra_file_page - 1)) if extra_mode else FilePagePrevious())
    key "save_page_next" action (SetVariable("extra_file_page", min(9, extra_file_page + 1)) if extra_mode else FilePageNext())


screen save():
    tag menu
    use book_file_slots(save_mode=True)
screen load():
    tag menu
    use book_file_slots(save_mode=False)
screen extra_save():
    tag menu
    use ji_file_slots(save_mode=True, extra_mode=True)
screen extra_load():
    tag menu
    use ji_file_slots(save_mode=False, extra_mode=True)


transform book_slot_tilt(degrees=0.0):
    rotate degrees
    rotate_pad False
    subpixel True


screen book_save_load_navigation(active="load"):
    vbox:
        xpos 185 ypos 315
        xsize 310
        spacing 15

        textbutton u"\u5386\u53f2" style "book_nav_button" action ShowMenu("history")
        textbutton u"\u4fdd\u5b58" style "book_nav_button" action ShowMenu("save") selected active == "save" sensitive not main_menu
        textbutton u"\u8bfb\u53d6\u6e38\u620f" style "book_nav_button" action ShowMenu("load") selected active == "load"
        textbutton u"\u8bbe\u7f6e" style "book_nav_button" action ShowMenu("preferences")
        textbutton u"\u6807\u9898\u83dc\u5355" style "book_nav_button" action MainMenu(confirm=not main_menu)
        textbutton u"\u9000\u51fa\u6e38\u620f" style "book_nav_button" action Quit(confirm=True)

    textbutton u"\u8fd4\u56de":
        style "book_back_button"
        xpos 160 ypos 930
        action Return()


screen book_save_load_left_tabs():
    # Keep the same visual spine used by the settings screen.
    add "gui/options/menu_img_on.png" xpos 0 ypos 614
    imagebutton:
        xpos 66 ypos 640
        idle "gui/options/menu_text_on.png"
        hover "gui/options/menu_text_on.png"
        action ShowMenu("preferences")
    imagebutton:
        xpos 66 ypos 740
        idle "gui/options/menu_sound_off.png"
        hover "gui/options/menu_sound_on.png"
        action ShowMenu("preferences")
    imagebutton:
        xpos 66 ypos 840
        idle "gui/options/menu_uniform_off.png"
        hover "gui/options/menu_uniform_on.png"
        action ShowMenu("preferences")


screen book_save_load_bottom_navigation(active="save"):
    use eotw_menu_bottom_navigation(active=active)


screen book_file_slots(save_mode=False):
    tag menu
    modal True

    default page_name_value = FilePageNameInputValue(
        pattern=_(u"\u7b2c {} \u9875"), auto=_(u"\u81ea\u52a8\u5b58\u6863"), quick=_(u"\u5feb\u901f\u5b58\u6863")
    )

    if main_menu:
        add "gui/game_menu_main.png" xysize (1920, 1080)
    else:
        add "gui/game_menu.png" xysize (1920, 1080)
    add "gui/options/background_cover.png" xysize (1920, 1080)
    add "gui/options/background_upper.png" xpos 0 ypos 0
    add "gui/options/book_normal.png" xpos 124 ypos 105
    add "gui/options/menu_cover.png" xpos 0 ypos 0

    use book_save_load_left_tabs
    use book_save_load_bottom_navigation(active=("save" if save_mode else "load"))

    # Match the save/load heading to the system-settings title plaque.
    if save_mode:
        add "gui/options/title_save.png" xpos 175 ypos 105
    else:
        add "gui/options/title_load.png" xpos 175 ypos 105

    fixed:
        xpos 890 ypos 150
        xysize (520, 70)
        input:
            style "book_page_title_text"
            value page_name_value
            xalign 0.5 yalign 0.5

    $ book_slot_x = (570, 970, 1370)
    $ book_slot_y = (275, 575)
    $ book_slot_angle = (-1.5, -0.35, 1.25, -1.0, 0.25, 1.55)

    for i in range(6):
        $ slot = i + 1
        $ col = i % 3
        $ row = i // 3

        button:
            style "book_slot_button"
            xpos book_slot_x[col]
            ypos book_slot_y[row]
            xysize (360, 245)
            at book_slot_tilt(book_slot_angle[i])
            action FileAction(slot)
            key "save_delete" action FileDelete(slot)

            fixed:
                xysize (360, 245)
                add FileScreenshot(slot):
                    xpos 17 ypos 15
                    xysize (326, 164)
                add Solid("#ebe8df") xpos 17 ypos 179 xysize (326, 46)
                text FileTime(slot, format=_("{#file_time}%Y-%m-%d  %H:%M"), empty=_(u"\u7a7a\u5b58\u6863\u4f4d")):
                    style "book_slot_time_text"
                    xpos 17 ypos 183 xysize (326, 36)

    fixed:
        xpos 850 ypos 870
        xysize (720, 92)
        hbox:
            style_prefix "book_page"
            xalign 0.5 yalign 0.5
            spacing 10
            textbutton "<" action FilePagePrevious()
            if config.has_autosave:
                textbutton "A" action FilePage("auto")
            if config.has_quicksave:
                textbutton "Q" action FilePage("quick")
            for page in range(1, 10):
                textbutton "[page]" action FilePage(page)
            textbutton ">" action FilePageNext()

    key "game_menu" action Return()
    key "save_page_prev" action FilePagePrevious()
    key "save_page_next" action FilePageNext()


# Ji Mingzhu history does not use game_menu/navigation, so the old white menu
# can no longer be layered over the dark left rail.
screen ji_history(extra_mode=False):
    tag menu
    modal True
    predict False

    add "gui/jimingzhu/save_load_bg.png" xysize (1920, 1080)
    add "gui/jimingzhu/history_panel_opaque.svg" xpos 425 ypos 75
    use ji_save_load_navigation(extra_mode=extra_mode, active="history")

    text u"\u5bf9\u8bdd\u5386\u53f2" style "ji_history_title" xpos 500 ypos 105
    add Solid("#29536b55") xpos 500 ypos 158 xysize (1280, 1)

    viewport:
        xpos 500 ypos 185
        xysize (1280, 750)
        mousewheel True
        draggable True
        pagekeys True
        scrollbars "vertical"
        yinitial 1.0

        vbox:
            xsize 1210
            spacing 16

            # Ren'Py's native history entries carry rollback identifiers in
            # both the main story and Ji Mingzhu's extra story. Using them here
            # makes every visible sentence a real rollback target.
            for h in _history_list:
                $ rid = getattr(h, "rollback_identifier", None)
                button:
                    style "ji_history_entry"
                    xfill True
                    action (RollbackToIdentifier(rid) if rid is not None else NullAction())

                    has vbox
                    spacing 5

                    if h.who:
                        text h.who:
                            style "ji_history_name"
                            substitute False

                    $ ji_what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                    text ji_what:
                        style "ji_history_text"
                        substitute False

            if not _history_list:
                text u"\u6682\u65e0\u5bf9\u8bdd\u5386\u53f2\u8bb0\u5f55\u3002" style "ji_history_text"

                if not _history_list:
                    text u"\u6682\u65e0\u5bf9\u8bdd\u5386\u53f2\u8bb0\u5f55\u3002" style "ji_history_text"

    use ji_ambient_glitch

    key "game_menu" action Return()


screen ji_pref_toggle_pair(title, is_on, on_action, off_action):
    fixed:
        xsize 430 ysize 78
        text title style "ji_pref_label" xpos 0 ypos 0
        textbutton u"\u5f00\u542f":
            style "ji_pref_choice_button"
            xpos 0 ypos 37 xysize (180, 36)
            action on_action
            selected is_on
        textbutton u"\u5173\u95ed":
            style "ji_pref_choice_button"
            xpos 188 ypos 37 xysize (180, 36)
            action off_action
            selected not is_on


screen ji_pref_text_page():
    $ skip_all_action = Preference("skip", "all")
    $ skip_seen_action = Preference("skip", "seen")
    $ skip_unread_on = skip_all_action.get_selected()
    $ after_choices_toggle = Preference("after choices", "toggle")
    $ after_choices_on = after_choices_toggle.get_selected()
    $ transitions_toggle = Preference("transitions", "toggle")
    $ ignore_transitions_on = not transitions_toggle.get_selected()

    fixed:
        xpos 475 ypos 205 xysize (470, 285)
        add Solid("#f4f6f7e8")
        add Solid("#28516a66") xysize (470, 1)
        text u"\u64ad\u653e\u8bbe\u7f6e" style "ji_pref_section" xpos 25 ypos 18
        text u"\u6587\u5b57\u901f\u5ea6" style "ji_pref_label" xpos 25 ypos 80
        bar value Preference("text speed") style "ji_pref_bar" xpos 25 ypos 113
        text u"\u81ea\u52a8\u524d\u8fdb\u65f6\u95f4" style "ji_pref_label" xpos 25 ypos 172
        bar value Preference("auto-forward time") style "ji_pref_bar" xpos 25 ypos 205

    fixed:
        xpos 475 ypos 515 xysize (470, 365)
        add Solid("#f4f6f7e8")
        add Solid("#28516a66") xysize (470, 1)
        text u"\u5feb\u8fdb\u8bbe\u7f6e" style "ji_pref_section" xpos 25 ypos 18
        fixed:
            xpos 25 ypos 70
            use ji_pref_toggle_pair(u"\u5feb\u8fdb\u672a\u8bfb\u6587\u672c", skip_unread_on, skip_all_action, skip_seen_action)
        fixed:
            xpos 25 ypos 165
            use ji_pref_toggle_pair(u"\u9009\u9879\u540e\u7ee7\u7eed\u5feb\u8fdb", after_choices_on, after_choices_toggle, after_choices_toggle)
        fixed:
            xpos 25 ypos 260
            use ji_pref_toggle_pair(u"\u5ffd\u7565\u8f6c\u573a\u52a8\u753b", ignore_transitions_on, transitions_toggle, transitions_toggle)

    fixed:
        xpos 985 ypos 205 xysize (720, 330)
        add Solid("#152936")
        text u"\u5bf9\u8bdd\u9884\u89c8" style "ji_pref_section_light" xpos 24 ypos 16
        add "gui/options/preview_image_example.png" xpos 18 ypos 58 xysize (684, 238)
        add "gui/options/preview_dialoguebox.png":
            xpos 18 ypos 168
            xysize (684, 128)
            alpha persistent.dialogue_box_alpha
        text u"\u8fd9\u662f\u4e00\u6761\u5bf9\u8bdd\u6548\u679c\u9884\u89c8\u3002":
            style "ji_preview_text"
            xpos 65 ypos 218
            size (27 + persistent.dialogue_font_plus)

    fixed:
        xpos 985 ypos 565 xysize (720, 315)
        add Solid("#f4f6f7e8")
        add Solid("#28516a66") xysize (720, 1)
        text u"\u5bf9\u8bdd\u6846\u8bbe\u7f6e" style "ji_pref_section" xpos 25 ypos 18
        text u"\u5bf9\u8bdd\u6846\u900f\u660e\u5ea6" style "ji_pref_label" xpos 25 ypos 85
        bar value FieldValue(persistent, "dialogue_box_alpha", range=1.0) style "ji_pref_bar_wide" xpos 25 ypos 118
        text u"\u5bf9\u8bdd\u5b57\u4f53\u5927\u5c0f" style "ji_pref_label" xpos 25 ypos 185
        bar value FieldValue(persistent, "dialogue_font_plus", range=16) style "ji_pref_bar_wide" xpos 25 ypos 218


screen ji_pref_sound_page():
    $ all_audio_muted = eotw_all_audio_muted()
    fixed:
        xpos 520 ypos 245 xysize (1120, 570)
        add Solid("#f4f6f7e8")
        add Solid("#28516a66") xysize (1120, 1)
        text u"\u58f0\u97f3\u8bbe\u7f6e" style "ji_pref_section" xpos 45 ypos 30
        if config.has_music:
            text u"\u97f3\u4e50\u97f3\u91cf" style "ji_pref_label" xpos 65 ypos 120
            bar value Preference("music volume") style "ji_pref_sound_bar" xpos 265 ypos 105 at Transform(alpha=0.55 if all_audio_muted else 1.0)
        if config.has_sound:
            text u"\u97f3\u6548\u97f3\u91cf" style "ji_pref_label" xpos 65 ypos 235
            bar value Preference("sound volume") style "ji_pref_sound_bar" xpos 265 ypos 220 at Transform(alpha=0.55 if all_audio_muted else 1.0)
        if config.has_voice:
            text u"\u8bed\u97f3\u97f3\u91cf" style "ji_pref_label" xpos 65 ypos 350
            bar value Preference("voice volume") style "ji_pref_sound_bar" xpos 265 ypos 335 at Transform(alpha=0.55 if all_audio_muted else 1.0)
        if config.has_music or config.has_sound or config.has_voice:
            use eotw_sound_toggle(65, 465)


screen ji_pref_sprite_page():
    text u"\u9009\u62e9\u7eaa\u660e\u70db\u5728\u6e38\u620f\u4e2d\u7684\u7acb\u7ed8\u4e0e\u6821\u670d\u98ce\u683c" style "ji_pref_section" xpos 520 ypos 205
    imagebutton:
        xpos 540 ypos 280
        idle ("gui/options/uni_ch_on.png" if persistent.uniform_style == "cn" else "gui/options/uni_ch_off.png")
        hover "gui/options/uni_ch_on.png"
        action SetField(persistent, "uniform_style", "cn")
    imagebutton:
        xpos 990 ypos 280
        idle ("gui/options/uni_jp_on.png" if persistent.uniform_style == "jp" else "gui/options/uni_jp_off.png")
        hover "gui/options/uni_jp_on.png"
        action SetField(persistent, "uniform_style", "jp")


screen ji_preferences(extra_mode=False):
    tag menu
    modal True
    default pref_page = "text"

    add "gui/jimingzhu/settings_bg.png" xysize (1920, 1080)
    # Neutral corner patches hide the square baked panel before the rounded,
    # textured overlay is drawn.
    add Solid("#e7ebee") xpos 425 ypos 120 xysize (42, 42)
    add Solid("#e7ebee") xpos 1843 ypos 120 xysize (42, 42)
    add Solid("#e7ebee") xpos 425 ypos 948 xysize (42, 42)
    add Solid("#e7ebee") xpos 1843 ypos 948 xysize (42, 42)
    add "gui/jimingzhu/settings_panel.svg" xpos 425 ypos 120

    use ji_save_load_navigation(extra_mode=extra_mode, active="settings")

    hbox:
        style_prefix "ji_pref_tab"
        xpos 1280 ypos 65
        spacing 22
        textbutton u"\u6587\u672c" action SetScreenVariable("pref_page", "text") selected pref_page == "text"
        textbutton u"\u58f0\u97f3" action SetScreenVariable("pref_page", "sound") selected pref_page == "sound"
        textbutton u"\u7acb\u7ed8" action SetScreenVariable("pref_page", "sprite") selected pref_page == "sprite"

    $ tab_line_x = {"text": 1288, "sound": 1430, "sprite": 1572}[pref_page]
    add Solid("#43e8f2") xpos tab_line_x ypos 119 xysize (104, 3)
    add Solid("#ef5268a0") xpos (tab_line_x + 22) ypos 123 xysize (66, 1) at ji_glitch_bar_b

    if pref_page == "text":
        use ji_pref_text_page
    elif pref_page == "sound":
        use ji_pref_sound_page
    else:
        use ji_pref_sprite_page

    # Drawn last at very low opacity so it remains visible through the pale
    # cards as a watermark without reducing control legibility.
    text "SETTINGS" style "ji_pref_big_english" xpos 585 ypos 705 at ji_watermark_tilt(-7.0)
    text "SETTINGS" style "ji_pref_big_english_cyan" xpos 585 ypos 705 at ji_pref_word_glitch_a
    text "SETTINGS" style "ji_pref_big_english_red" xpos 585 ypos 705 at ji_pref_word_glitch_b

    use ji_ambient_glitch

    key "game_menu" action Return()


# Keep compatibility with every old extra-story entry point.
screen extra_history():
    tag menu
    use ji_history(extra_mode=True)


transform ji_slot_hover_fx:
    alpha 0.0
    on hover:
        linear 0.10 alpha 1.0
    on idle:
        linear 0.10 alpha 0.0

transform ji_glitch_shift_a:
    alpha 0.58
    block:
        pause 1.10
        linear 0.025 xoffset 7
        linear 0.025 xoffset -4
        linear 0.035 xoffset 0
        pause 0.72
        repeat

transform ji_glitch_shift_b:
    alpha 0.45
    block:
        pause 0.82
        linear 0.025 xoffset -6
        linear 0.025 xoffset 3
        linear 0.035 xoffset 0
        pause 1.04
        repeat

transform ji_glitch_bar_a:
    alpha 0.0
    block:
        pause 1.10
        linear 0.02 alpha 0.85 xoffset 12
        linear 0.04 alpha 0.0 xoffset -5
        xoffset 0
        pause 0.75
        repeat

transform ji_glitch_bar_b:
    alpha 0.0
    block:
        pause 0.86
        linear 0.02 alpha 0.72 xoffset -10
        linear 0.04 alpha 0.0 xoffset 4
        xoffset 0
        pause 1.03
        repeat

transform ji_pref_word_glitch_a:
    rotate -7.0
    rotate_pad False
    subpixel True
    alpha 0.0
    block:
        pause 1.55
        linear 0.025 alpha 0.34 xoffset 10
        linear 0.035 alpha 0.0 xoffset -4
        xoffset 0
        pause 1.10
        repeat

transform ji_pref_word_glitch_b:
    rotate -7.0
    rotate_pad False
    subpixel True
    alpha 0.0
    block:
        pause 1.03
        linear 0.025 alpha 0.27 xoffset -8
        linear 0.035 alpha 0.0 xoffset 3
        xoffset 0
        pause 1.63
        repeat

transform ji_watermark_tilt(degrees=-7.0):
    rotate degrees
    rotate_pad False
    subpixel True

transform ji_ambient_glitch_a:
    alpha 0.0
    block:
        pause 1.35
        xoffset 0
        linear 0.025 alpha 0.45 xoffset 18
        linear 0.045 alpha 0.0 xoffset -8
        xoffset 0
        pause 1.75
        repeat

transform ji_ambient_glitch_b:
    alpha 0.0
    block:
        pause 2.10
        xoffset 0
        linear 0.02 alpha 0.34 xoffset -14
        linear 0.04 alpha 0.0 xoffset 7
        xoffset 0
        pause 1.30
        repeat

screen ji_ambient_glitch():
    # Broad console distortion over the right workspace. These blocks only
    # flash briefly and remain translucent, so controls stay readable.
    add Solid("#48e6ef18") xpos 470 ypos 255 xysize (1030, 72) at ji_ambient_glitch_a
    add Solid("#ef526814") xpos 760 ypos 472 xysize (910, 58) at ji_ambient_glitch_b
    add Solid("#48e6ef12") xpos 520 ypos 690 xysize (1160, 94) at ji_ambient_glitch_b
    add Solid("#ef526810") xpos 970 ypos 812 xysize (620, 46) at ji_ambient_glitch_a
    add "images/mm/glitch_scanlines.png" xpos 425 ypos 75 xysize (1460, 925) alpha 0.055 at ji_ambient_glitch_b
    add Solid("#52ecf2") xpos 455 ypos 167 xysize (255, 2) at ji_ambient_glitch_a
    add Solid("#ef5268") xpos 1280 ypos 203 xysize (190, 2) at ji_ambient_glitch_b
    add Solid("#52ecf2") xpos 1010 ypos 915 xysize (310, 1) at ji_ambient_glitch_b
    add Solid("#ef5268") xpos 550 ypos 886 xysize (145, 1) at ji_ambient_glitch_a

style ji_nav_hotspot is button:
    background None
    hover_background Solid("#4eeaf014")
    selected_background Solid("#4eeaf020")
    focus_mask None
style ji_slot_button is button:
    background None
    hover_background Solid("#54eaf00b")
    padding (0, 0)
    focus_mask None
style ji_slot_time_text is gui_text:
    font gui.interface_text_font
    size 20
    color "#c9d6de"
    hover_color "#f4feff"
    textalign 0.5
style ji_page_title_text is gui_text:
    font gui.interface_text_font
    size 25
    color "#214865"
    textalign 0.5
    yoffset 19
style ji_nav_cn_text is gui_text:
    font gui.interface_text_font
    size 27
    color "#d9e7ed"
    outlines [(1, "#06131caa", 0, 1)]
style ji_nav_en_text is gui_text:
    font gui.interface_text_font
    size 14
    kerning 3
    color "#8aa8b52d"
    outlines []
style ji_nav_glitch_cyan is ji_nav_cn_text:
    color "#5df4ff"
style ji_nav_glitch_red is ji_nav_cn_text:
    color "#f05267"
style ji_page_button is button:
    xysize (38, 46)
    padding (0, 0)
    background None
    hover_background Solid("#65dce622")
    selected_background Solid("#9cb7c533")
style ji_page_button_text is gui_button_text:
    font gui.interface_text_font
    size 23
    color "#263d50"
    hover_color "#25a8b9"
    selected_color "#183649"
    textalign 0.5
    xalign 0.5
    yalign 0.5

style ji_history_title is gui_text:
    font gui.interface_text_font
    size 34
    color "#173c55"
style ji_history_entry is button:
    background Solid("#ffffff45")
    hover_background Solid("#69dce52b")
    padding (24, 16)
style ji_history_name is gui_text:
    font gui.name_text_font
    size 25
    color "#278ba3"
style ji_history_text is gui_text:
    font gui.text_font
    size 27
    color "#263a4a"
    outlines []

style ji_pref_section is gui_text:
    font gui.interface_text_font
    size 27
    color "#183d55"
style ji_pref_section_light is ji_pref_section:
    color "#d8f5fa"
style ji_pref_label is gui_text:
    font gui.interface_text_font
    size 23
    color "#294251"
style ji_preview_text is gui_text:
    font gui.text_font
    size 27
    color "#eefaff"
    outlines [(1, "#0b1822aa", 0, 1)]

style ji_pref_bar is gui_slider:
    xsize 400
    ysize 44
    left_bar Frame("gui/jimingzhu/bar_left.png", 3, 3)
    right_bar Frame("gui/jimingzhu/bar_right.png", 3, 3)
    thumb "gui/jimingzhu/bar_thumb.png"
    hover_thumb "gui/jimingzhu/bar_thumb_hover.png"
    thumb_offset 12
style ji_pref_bar_wide is gui_slider:
    xsize 635
    ysize 44
    left_bar Frame("gui/jimingzhu/bar_left.png", 3, 3)
    right_bar Frame("gui/jimingzhu/bar_right.png", 3, 3)
    thumb "gui/jimingzhu/bar_thumb.png"
    hover_thumb "gui/jimingzhu/bar_thumb_hover.png"
    thumb_offset 12
style ji_pref_sound_bar is gui_slider:
    xsize 730
    ysize 48
    left_bar Frame("gui/jimingzhu/bar_left.png", 3, 3)
    right_bar Frame("gui/jimingzhu/bar_right.png", 3, 3)
    thumb "gui/jimingzhu/bar_thumb.png"
    hover_thumb "gui/jimingzhu/bar_thumb_hover.png"
    thumb_offset 12

style ji_pref_choice_button is button:
    # Three clear states: beige idle, light-brown hover, brown selected.
    background Solid("#f2e8d7f2")
    hover_background Solid("#d8bd9af5")
    selected_background Solid("#b7895cf5")
    selected_hover_background Solid("#d8bd9af5")
    padding (0, 0)
style ji_pref_choice_button_text is gui_button_text:
    font gui.interface_text_font
    size 20
    color "#76583d"
    hover_color "#5f422c"
    selected_color "#fff8ec"
    textalign 0.5
    xalign 0.5
    yalign 0.5

style ji_pref_big_english is gui_text:
    font gui.interface_text_font
    size 176
    bold True
    kerning 12
    color "#274b6013"
style ji_pref_big_english_cyan is ji_pref_big_english:
    color "#36e3ed35"
style ji_pref_big_english_red is ji_pref_big_english:
    color "#ee536c2d"

style ji_page_watermark is gui_text:
    font gui.interface_text_font
    size 170
    bold True
    kerning 14
    color "#2b526518"
style ji_page_watermark_cyan is ji_page_watermark:
    color "#36e3ed35"
style ji_page_watermark_red is ji_page_watermark:
    color "#ee536c2d"

style ji_pref_tab_button is button:
    xysize (120, 58)
    padding (0, 0)
    background None
    hover_background Solid("#4be8ef16")
    selected_background Solid("#17374712")
    bottom_margin 0
style ji_pref_tab_button_text is gui_button_text:
    font gui.interface_text_font
    size 25
    color "#25445a"
    hover_color "#16a8bb"
    selected_color "#12394e"
    textalign 0.5
    xalign 0.5
    yalign 0.5

style book_page_heading is gui_text:
    font gui.interface_text_font
    size 54
    color "#3268bd"
style book_nav_button is button:
    xysize (290, 58)
    padding (16, 0)
    background None
    hover_background Solid("#85b9ee22")
    selected_background Solid("#75aae62d")
style book_nav_button_text is gui_button_text:
    font gui.interface_text_font
    size 29
    color "#283646"
    hover_color "#2f78c9"
    selected_color "#2f78c9"
    yalign 0.5
style book_back_button is book_nav_button:
    xysize (260, 60)
style book_back_button_text is book_nav_button_text:
    size 30
style book_page_title_text is gui_text:
    font gui.interface_text_font
    size 29
    color "#6d85a3"
    textalign 0.5

style book_slot_button is button:
    padding (0, 0)
    background "gui/book_ui/slot_idle.png"
    hover_background "gui/book_ui/slot_hover.png"
    selected_background "gui/book_ui/slot_selected.png"
    focus_mask None
style book_slot_time_text is gui_text:
    font gui.interface_text_font
    size 20
    color "#6d6b68"
    hover_color "#2f78c9"
    textalign 0.5
style book_page_button is button:
    xysize (38, 45)
    padding (0, 0)
    background None
    hover_background Solid("#80baf02c")
    selected_background Solid("#77a9dc35")
style book_page_button_text is gui_button_text:
    font gui.interface_text_font
    size 22
    color "#747b86"
    hover_color "#3379c6"
    selected_color "#2f68aa"
    textalign 0.5
    xalign 0.5
    yalign 0.5
