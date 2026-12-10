# new UI.rpy
# 1920x1080 设置界面，使用 gui/options 中的拆分素材。
# 旧的 zz_preferences_custom.rpy / .rpyc 需要禁用，避免重复定义 preferences。

default persistent.dialogue_box_alpha = 0.78
default persistent.dialogue_font_plus = 0
default persistent.uniform_style = "jp"

init python:
    def reset_new_ui_preferences():
        persistent.dialogue_box_alpha = 0.78
        persistent.dialogue_font_plus = 0
        persistent.uniform_style = "jp"
        renpy.restart_interaction()


transform new_ui_polaroid_angle(degrees=0.0):
    rotate degrees
    subpixel True


screen new_ui_toggle_pair(title, is_on, on_action, off_action):

    fixed:
        xsize 590
        ysize 78

        text title:
            style "new_ui_setting_text"
            xpos 0
            ypos 0

        textbutton u"\u5f00\u542f":
            style "new_ui_choice_button"
            xpos 0
            ypos 38
            xysize (180, 36)
            action on_action
            selected is_on

        textbutton u"\u5173\u95ed":
            style "new_ui_choice_button"
            xpos 190
            ypos 38
            xysize (180, 36)
            action off_action
            selected not is_on


screen new_ui_bottom_navigation():

    add "gui/options/manu_frame.png" xpos 0 ypos 988
    add "gui/options/menu_line.png" xpos 620 ypos 1033

    imagebutton:
        xpos 64
        ypos 1000
        idle "gui/options/botton_back_idle.png"
        hover "gui/options/botton_back_hover.png"
        action Return()

    imagebutton:
        xpos 620
        ypos 1006
        idle "gui/options/backlog_idle.png"
        hover "gui/options/backlog_hover.png"
        action ShowMenu("history")

    imagebutton:
        xpos 748
        ypos 1006
        idle "gui/options/load_idle.png"
        hover "gui/options/load_hover.png"
        action ShowMenu("load")

    imagebutton:
        xpos 876
        ypos 1006
        idle "gui/options/save_idle.png"
        hover "gui/options/save_hover.png"
        action ShowMenu("save")

    imagebutton:
        xpos 1004
        ypos 1006
        idle "gui/options/options_hover.png"
        hover "gui/options/options_hover.png"
        action NullAction()

    imagebutton:
        xpos 1132
        ypos 1006
        idle "gui/options/title_idle.png"
        hover "gui/options/title_hover.png"
        action MainMenu(confirm=True)

    imagebutton:
        xpos 1260
        ypos 1006
        idle "gui/options/exit_idle.png"
        hover "gui/options/exit_hover.png"
        action Quit(confirm=True)


screen new_ui_left_tabs(pref_page):

    # 统一修改标签位置：tab_x 控制左右，三个 y 控制上下顺序。
    $ tab_x = 66
    $ tab_text_y = 640
    $ tab_sound_y = 740
    $ tab_uniform_y = 840

    if pref_page == "text":
        add "gui/options/menu_img_on.png" xpos 0 ypos (tab_text_y - 26)
    elif pref_page == "sound":
        add "gui/options/menu_img_on.png" xpos 0 ypos (tab_sound_y - 26)
    else:
        add "gui/options/menu_img_on.png" xpos 0 ypos (tab_uniform_y - 26)

    if pref_page == "text":
        imagebutton:
            xpos tab_x
            ypos tab_text_y
            idle "gui/options/menu_text_on.png"
            hover "gui/options/menu_text_on.png"
            action SetScreenVariable("pref_page", "text")
    else:
        imagebutton:
            xpos tab_x
            ypos tab_text_y
            idle Transform("gui/options/menu_text_on.png", matrixcolor=ColorizeMatrix("#58bfe9", "#ffffff"))
            hover "gui/options/menu_text_on.png"
            action SetScreenVariable("pref_page", "text")

    imagebutton:
        id "settings_sound_tab"
        xpos tab_x
        ypos tab_sound_y
        idle ("gui/options/menu_sound_on.png" if pref_page == "sound" else "gui/options/menu_sound_off.png")
        hover "gui/options/menu_sound_on.png"
        action SetScreenVariable("pref_page", "sound")

    imagebutton:
        xpos tab_x
        ypos tab_uniform_y
        idle ("gui/options/menu_uniform_on.png" if pref_page == "uniform" else "gui/options/menu_uniform_off.png")
        hover "gui/options/menu_uniform_on.png"
        action SetScreenVariable("pref_page", "uniform")


screen new_ui_text_page():

    add "gui/options/tip_text.png" xpos 850 ypos 750

    # 左页：播放与快进设置。
    fixed:
        xpos 358
        ypos 225
        xsize 460
        ysize 680

        add "gui/options/title2_tip.png" xpos -28 ypos 0
        text _("播放设置") style "new_ui_section_text" xpos -15 ypos -12 size 41

        text _("文字速度") style "new_ui_setting_text" xpos 0 ypos 55
        bar value Preference("text speed") style "new_ui_slider" xpos 0 ypos 98
        add "gui/options/scroll_slowfast.png" xpos 0 ypos 143

        text _("自动前进时间") style "new_ui_setting_text" xpos 0 ypos 157
        bar value Preference("auto-forward time") style "new_ui_slider" xpos 0 ypos 200
        add "gui/options/scroll_slowfast.png" xpos 0 ypos 245

        add "gui/options/title2_tip.png" xpos -28 ypos 310
        text _("快进设置") style "new_ui_section_text" xpos -15 ypos 298 size 41

        $ skip_all_action = Preference("skip", "all")
        $ skip_seen_action = Preference("skip", "seen")
        $ skip_unread_on = skip_all_action.get_selected()

        $ after_choices_toggle = Preference("after choices", "toggle")
        $ after_choices_on = after_choices_toggle.get_selected()

        $ transitions_toggle = Preference("transitions", "toggle")
        $ ignore_transitions_on = not transitions_toggle.get_selected()

        fixed:
            xpos 0
            ypos 352
            use new_ui_toggle_pair(
                _("快进未读文本"),
                skip_unread_on,
                skip_all_action,
                skip_seen_action
            )

        fixed:
            xpos 0
            ypos 462
            use new_ui_toggle_pair(
                _("选项后继续快进"),
                after_choices_on,
                after_choices_toggle,
                after_choices_toggle
            )

        fixed:
            xpos 0
            ypos 572
            use new_ui_toggle_pair(
                _("忽略转场动画"),
                ignore_transitions_on,
                transitions_toggle,
                transitions_toggle
            )

    # 右页：预览、透明度和字号。
    fixed:
        xpos 881
        ypos 225
        xsize 600
        ysize 680

        add "gui/options/preview_frame.png" xpos 0 ypos 0
        add "gui/options/preview_image_example.png" xpos 10 ypos 33
        add "gui/options/preview_dialoguebox.png":
            xpos 10
            ypos 85
            alpha persistent.dialogue_box_alpha

        text _("这是一条对话效果预览。"):
            style "new_ui_preview_text"
            xpos 72
            ypos 133
            size (31 + persistent.dialogue_font_plus)

        add "gui/options/title2_tip.png" xpos 0 ypos 292
        text _("对话框设置") style "new_ui_section_text" xpos 14 ypos 280 size 41

        text _("对话框透明度") style "new_ui_setting_text" xpos 32 ypos 350
        bar value FieldValue(persistent, "dialogue_box_alpha", range=1.0) style "new_ui_slider" xpos 32 ypos 393
        add "gui/options/scroll_transparent.png" xpos 32 ypos 438

        text _("对话字体大小") style "new_ui_setting_text" xpos 32 ypos 452
        bar value FieldValue(persistent, "dialogue_font_plus", range=16) style "new_ui_slider" xpos 32 ypos 495
        add "gui/options/scroll_smallbig.png" xpos 32 ypos 540


screen new_ui_sound_page():

    $ all_audio_muted = eotw_all_audio_muted()

    add "gui/options/tip_sound.png" xpos 700 ypos 745

    fixed:
        xpos 358
        ypos 225
        xsize 520
        ysize 450

        add "gui/options/title2_tip.png" xpos -28 ypos 0
        text _("声音设置") style "new_ui_section_text" xpos -15 ypos -12

        if config.has_music:
            text _("音乐音量") style "new_ui_setting_text" xpos 0 ypos 55
            bar:
                id "sound_music_volume"
                value Preference("music volume")
                style "new_ui_slider"
                xpos 0 ypos 98
                at Transform(alpha=0.55 if all_audio_muted else 1.0)
            add "gui/options/scroll_smallbig.png" xpos 0 ypos 143

        if config.has_sound:
            text _("音效音量") style "new_ui_setting_text" xpos 0 ypos 157
            bar:
                id "sound_sfx_volume"
                value Preference("sound volume")
                style "new_ui_slider"
                xpos 0 ypos 200
                at Transform(alpha=0.55 if all_audio_muted else 1.0)
            add "gui/options/scroll_smallbig.png" xpos 0 ypos 245

        if config.has_voice:
            text _("语音音量") style "new_ui_setting_text" xpos 0 ypos 259
            bar:
                id "sound_voice_volume"
                value Preference("voice volume")
                style "new_ui_slider"
                xpos 0 ypos 302
                at Transform(alpha=0.55 if all_audio_muted else 1.0)
            add "gui/options/scroll_smallbig.png" xpos 0 ypos 347

        # 平时显示当前状态，悬停显示点击后执行的操作。
        if config.has_music or config.has_sound or config.has_voice:
            use eotw_sound_toggle(0, 390)


screen new_ui_uniform_page():

    add "gui/options/tip_uniform.png" xpos 850 ypos 380

    imagebutton:
        xpos 370
        ypos 182
        idle ("gui/options/uni_ch_on.png" if persistent.uniform_style == "cn" else "gui/options/uni_ch_off.png")
        hover "gui/options/uni_ch_on.png"
        action [SetField(persistent, "uniform_style", "cn"), Notify(_("已选择中式校服"))]

    imagebutton:
        xpos 750
        ypos 182
        idle ("gui/options/uni_jp_on.png" if persistent.uniform_style == "jp" else "gui/options/uni_jp_off.png")
        hover "gui/options/uni_jp_on.png"
        action [SetField(persistent, "uniform_style", "jp"), Notify(_("已选择日式校服"))]

    if persistent.uniform_style == "cn":
        add "gui/options/uni_using.png" xpos 487 ypos 774
    else:
        add "gui/options/uni_using.png" xpos 867 ypos 774


# 右侧照片墙：同一张 bg35.jpg 裁成三个不同视角。
# crop 的四个数字依次是：原图 x、原图 y、裁剪宽度、裁剪高度。
# 每个 fixed 的 xpos / ypos 控制相框位置，角度在 at 后修改。
screen new_ui_polaroid_collage():

    # 上方：教学楼、天空和庭院入口。
    fixed:
        xpos 1460
        ypos 35
        xsize 330
        ysize 405
        at new_ui_polaroid_angle(10.0)

        add Solid("#fffdf9") xysize (330, 405)
        add "gui/options/bg35_collage_source.jpg":
            xpos 18
            ypos 18
            crop (0, 0, 1080, 720)
            xysize (294, 305)

    # 中间：右侧树木和长椅。
    fixed:
        xpos 1680
        ypos 355
        xsize 245
        ysize 310
        at new_ui_polaroid_angle(-8.0)

        add Solid("#fffdf9") xysize (245, 310)
        add "gui/options/bg35_collage_source.jpg":
            xpos 14
            ypos 14
            crop (1080, 245, 760, 610)
            xysize (217, 225)

    # 下方：花坛、道路和多张长椅。
    fixed:
        xpos 1390
        ypos 510
        xsize 350
        ysize 445
        at new_ui_polaroid_angle(7.0)

        add Solid("#fffdf9") xysize (350, 445)
        add "gui/options/bg35_collage_source.jpg":
            xpos 18
            ypos 18
            crop (260, 300, 1380, 760)
            xysize (314, 340)


screen preferences():

    tag menu
    default pref_page = "text"
    # 背景图层顺序：游戏背景 -> 暗色罩层 -> 顶部 -> 书页 -> 菜单 -> 右侧照片。
    if main_menu:
        add "gui/game_menu_main.png" xysize (1920, 1080)
    else:
        add "gui/game_menu.png" xysize (1920, 1080)
    add "gui/options/background_cover.png"
    add "gui/options/background_upper.png"
    add "gui/options/book_normal.png" xpos 124 ypos 105
    add "gui/options/menu_cover.png" xpos 0 ypos 0

    # 新背景已经包含蓝白边框、纸张和校园淡影；旧书页/蓝色底板不再叠加。
    #add "gui/options/settings_background_new.png" xysize (1920, 1080)

    # 内容必须放在照片层之前，右侧照片会像目标图一样覆盖书页右边缘。
    if pref_page == "text":
        use new_ui_text_page
    elif pref_page == "sound":
        use new_ui_sound_page
    else:
        use new_ui_uniform_page

    use new_ui_left_tabs(pref_page)

    add "gui/options/title_options.png" xpos 175 ypos 105

    # 先放照片和白色相框，再用 pld_example 覆盖蓝线、圆点和手写字。
    # pld_example.png is an opaque green chroma-key template, not a real
    # transparent overlay. Draw three real campus crops in its place.
    use new_ui_polaroid_collage

    # 底部两个操作按钮。
    imagebutton:
        xpos 899
        ypos 904
        idle "gui/options/botton_title_idle.png"
        hover "gui/options/botton_title_hover.png"
        action (Return() if main_menu else MainMenu(confirm=True))

    imagebutton:
        xpos 1134
        ypos 904
        idle "gui/options/botton_default_idle.png"
        hover "gui/options/botton_default_hover.png"
        action [Function(reset_new_ui_preferences), Notify(_("已恢复默认设置"))]

    use new_ui_bottom_navigation

    key "game_menu" action Return()


style new_ui_section_text is gui_text:
    font gui.interface_text_font
    size 24
    color "#222834"

style new_ui_setting_text is gui_text:
    font gui.interface_text_font
    size 26
    color "#7e603c"

style new_ui_preview_text is gui_text:
    font gui.text_font
    size 31
    color "#222834"

style new_ui_choice_button is button:
    background Solid("#f2e8d7f2")
    hover_background Solid("#d8bd9af5")
    selected_background Solid("#b7895cf5")
    selected_hover_background Solid("#d8bd9af5")
    padding (0, 0)
style new_ui_choice_button_text is gui_button_text:
    font gui.interface_text_font
    size 20
    color "#76583d"
    hover_color "#5f422c"
    selected_color "#fff8ec"
    textalign 0.5
    xalign 0.5
    yalign 0.5

style new_ui_mute_button is new_ui_choice_button:
    xysize (220, 50)
    hover_background Solid("#e5f0f4")
    selected_hover_background Solid("#e5f0f4")

style new_ui_mute_button_text is new_ui_choice_button_text:
    size 22
    hover_color "#2e6889"
    selected_hover_color "#2e6889"

style new_ui_slider is gui_slider:
    xsize 363
    ysize 48
    left_bar "gui/options/scroll_inside.png"
    right_bar "gui/options/scroll_bar.png"
    thumb "gui/options/scroll_botton_idle.png"
    hover_thumb "gui/options/scroll_botton_hover.png"
    thumb_offset 19
