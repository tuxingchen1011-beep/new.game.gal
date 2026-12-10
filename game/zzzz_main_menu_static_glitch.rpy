# zzzz_main_menu_static_glitch.rpy
# Replaces the title-screen movie with a static image whose glitches are
# assembled at runtime. The old inner.mpg is therefore no longer referenced.

init -1 python:
    def _mm_static_glitch(st, at):
        source_name = "images/mm/inner_static.png"
        w, h = 1920, 1080
        base = Transform(source_name, xysize=(w, h))
        layers = [(0, 0), base]

        tick = int(st * 25.0)
        ghost_shift = 3 + ((tick // 4) % 3)
        cyan_ghost = Transform(source_name, xysize=(w, h),
            matrixcolor=ColorizeMatrix("#07141c", "#55f3ff"), alpha=0.085)
        red_ghost = Transform(source_name, xysize=(w, h),
            matrixcolor=ColorizeMatrix("#16070c", "#f0526c"), alpha=0.065)
        layers.extend([
            (ghost_shift, 0), cyan_ghost,
            (-ghost_shift, 0), red_ghost,
        ])

        # Visible scan lines remain inside the mouse-following circle.
        scan_alpha = 0.48 + (0.12 if int(st * 3.0) % 4 == 0 else 0.0)
        scan = Transform("images/mm/glitch_scanlines.png", alpha=scan_alpha)
        layers.extend([(0, 0), scan])

        # A thin chromatic split is always moving, so the PNG never looks
        # completely static even between the stronger glitch bursts.
        drift_y = 120 + (int(st * 7.0) * 149) % 760
        drift = Transform(source_name,
            crop=(0, drift_y, w, 12), xsize=w, ysize=12)
        drift_cyan = Transform(drift,
            matrixcolor=ColorizeMatrix("#07141c", "#55f3ff"), alpha=0.28)
        drift_red = Transform(drift,
            matrixcolor=ColorizeMatrix("#16070c", "#f0526c"), alpha=0.22)
        layers.extend([
            (5, drift_y - 1), drift_cyan,
            (-5, drift_y + 1), drift_red,
            (220 + (tick * 47) % 1080, drift_y + 15), Solid("#55f3ff88", xsize=280, ysize=2),
            (90 + (tick * 31) % 1320, drift_y + 20), Solid("#f0526c77", xsize=190, ysize=2),
        ])

        burst = tick % 42
        if burst < 7:
            strip_y = 100 + ((tick // 42) * 173) % 760
            strip_h = 30 + (burst * 7)
            shift = (18, -13, 22, -9, 15, -18, 8)[burst]
            strip = Transform(source_name,
                crop=(0, strip_y, w, strip_h),
                xsize=w, ysize=strip_h)
            cyan_strip = Transform(strip,
                matrixcolor=ColorizeMatrix("#07141c", "#55f3ff"),
                alpha=0.22)
            red_strip = Transform(strip,
                matrixcolor=ColorizeMatrix("#16070c", "#f0526c"),
                alpha=0.16)
            layers.extend([
                (shift, strip_y), strip,
                (shift + 7, strip_y - 2), cyan_strip,
                (shift - 8, strip_y + 2), red_strip,
            ])

        return LiveComposite((w, h), *layers), 0.04


image mm_inner_static_glitch = DynamicDisplayable(_mm_static_glitch)
image mm_inner_full = "mm_inner_static_glitch"
image mm_inner_reveal = AlphaMask("mm_inner_full", mask_dd)


init -1 python:
    def _mm_night_glitch(st, at):
        source_name = "images/mm/inner_night.jpg"
        w, h = 1920, 1080
        base = Transform(source_name, crop=(0, 85, 2732, 1537), xysize=(w, h))
        layers = [(0, 0), base]

        tick = int(st * 24.0)
        # Low-opacity chromatic registration keeps the night view alive.
        layers.extend([
            (2, 0), Transform(base, matrixcolor=ColorizeMatrix("#07131d", "#54e7ef"), alpha=0.055),
            (-2, 0), Transform(base, matrixcolor=ColorizeMatrix("#19070d", "#ed536b"), alpha=0.045),
            (0, 0), Transform("images/mm/glitch_scanlines.png", alpha=0.22),
        ])

        # Short strips appear during the fade and then recur quietly.
        burst = tick % 54
        if burst < 6:
            strip_y = 95 + ((tick // 54) * 197) % 780
            strip_h = 12 + burst * 5
            strip = Transform(base, crop=(0, strip_y, w, strip_h), xsize=w, ysize=strip_h)
            shift = (12, -9, 15, -7, 10, -12)[burst]
            layers.extend([
                (shift, strip_y), Transform(strip, alpha=0.62),
                (shift + 5, strip_y - 1), Transform(strip, matrixcolor=ColorizeMatrix("#07131d", "#54e7ef"), alpha=0.18),
                (shift - 5, strip_y + 1), Transform(strip, matrixcolor=ColorizeMatrix("#19070d", "#ed536b"), alpha=0.15),
            ])
        return LiveComposite((w, h), *layers), 0.04


image mm_night_glitch = DynamicDisplayable(_mm_night_glitch)


transform mm_night_fade_in:
    alpha 0.0
    linear 0.62 alpha 1.0


transform mm_nav_hover_glitch:
    subpixel True
    on idle:
        linear 0.10 xoffset 0
    on hover:
        linear 0.12 xoffset 4
        block:
            pause 0.78
            xoffset 5
            pause 0.025
            xoffset 3
            pause 0.025
            xoffset 4
            pause 0.82
            repeat


screen mm_redesigned_navigation():
    default mm_nav_hovered = ""
    vbox:
        xpos 140
        ypos 525
        spacing 6

        for key, label, english, idle_img, hover_img, nav_action in [
            ("start", u"\u5f00\u59cb\u6e38\u620f", "START", "gui/nav3/menu_idle.svg", "gui/nav3/menu_hover.svg", Start()),
            ("load", u"\u7ee7\u7eed\u6e38\u620f", "CONTINUE", "gui/nav3/menu_idle.svg", "gui/nav3/menu_hover.svg", ShowMenu("load")),
            ("prefs", u"\u8bbe\u7f6e", "SETTINGS", "gui/nav3/menu_idle.svg", "gui/nav3/menu_hover.svg", ShowMenu("preferences")),
            ("quit", u"\u9000\u51fa\u6e38\u620f", "QUIT", "gui/nav3/menu_idle.svg", "gui/nav3/menu_hover.svg", Quit(confirm=not main_menu)),
        ]:
            if key != "quit" or renpy.variant("pc"):
                button:
                    xysize (340, 72)
                    padding (0, 0)
                    # Layer the translucent idle shape twice. This raises its
                    # effective opacity from 12% to about 23% without needing
                    # a separate edited copy of gui/nav3/menu_idle.svg.
                    background Composite((340, 72), (0, 0), idle_img, (0, 0), idle_img)
                    hover_background hover_img
                    action nav_action
                    hovered SetScreenVariable("mm_nav_hovered", key)
                    unhovered SetScreenVariable("mm_nav_hovered", "")
                    at mm_nav_hover_glitch

                    fixed:
                        text label style "mm_nav_cn"
                        text english style "mm_nav_en"
                        if mm_nav_hovered == key:
                            text label style "mm_nav_cn_cyan" at ji_panel_title_glitch_a
                            text label style "mm_nav_cn_red" at ji_panel_title_glitch_b


screen main_menu():
    tag menu
    use mm_reveal_bg
    frame:
        style "main_menu_frame"

    use mm_redesigned_navigation
    use extra_girl_hotspot

    text "[config.version]" style "mm_version" xpos 1770 ypos 1016 xanchor 1.0


# Override the original hotspot so opening and closing use the same fade.
screen extra_girl_hotspot():
    zorder 9999
    modal False
    $ w = int(EXTRA_GIRL_W * EXTRA_GIRL_ZOOM)
    $ h = int(EXTRA_GIRL_H * EXTRA_GIRL_ZOOM)
    button:
        xpos EXTRA_GIRL_X
        ypos EXTRA_GIRL_Y
        xsize w
        ysize h
        background Solid("#00000001")
        hover_background Solid("#00000001")
        action Show("extra_select", transition=Dissolve(0.62))


transform ji_timeline_hover_glitch:
    subpixel True
    on idle:
        linear 0.05 xoffset 0
    on hover:
        block:
            pause 0.72
            xoffset 1
            pause 0.025
            xoffset -1
            pause 0.025
            xoffset 0
            pause 0.88
            repeat

transform ji_panel_title_glitch_a:
    alpha 0.0
    block:
        pause 1.55
        linear 0.02 alpha 0.34 xoffset 2
        linear 0.04 alpha 0.0 xoffset 0
        pause 1.30
        repeat

transform ji_panel_title_glitch_b:
    alpha 0.0
    block:
        pause 2.05
        linear 0.02 alpha 0.28 xoffset -2
        linear 0.04 alpha 0.0 xoffset 0
        pause 1.65
        repeat


# Compact Ji Mingzhu timeline opened from the title-screen portrait.
screen extra_select():
    modal True
    zorder 10000
    key "game_menu" action Hide("extra_select", transition=Dissolve(0.55))

    add "mm_night_glitch" at mm_night_fade_in

    $ unlocked = getattr(persistent, "main_time", 0) or 0

    button:
        xfill True
        yfill True
        background Solid("#03101922")
        hover_background Solid("#03101922")
        action Hide("extra_select", transition=Dissolve(0.55))

    frame:
        xpos 1290
        ypos 170
        xysize (440, 560)
        padding (0, 0)
        background None

        fixed:
            add "gui/extra2/ji_timeline_panel.png"

            text "INNER" style "ji_timeline_inner" xpos 315 ypos 20

            text u"\u7eaa\u660e\u70db\u89c6\u89d2" style "ji_timeline_title" xpos 34 ypos 30
            text u"\u7eaa\u660e\u70db\u89c6\u89d2" style "ji_timeline_title_cyan" xpos 34 ypos 30 at ji_panel_title_glitch_a
            text u"\u7eaa\u660e\u70db\u89c6\u89d2" style "ji_timeline_title_red" xpos 34 ypos 30 at ji_panel_title_glitch_b

            viewport:
                id "ji_timeline_viewport"
                xpos 44 ypos 108
                xysize (350, 355)
                mousewheel True
                draggable True
                pagekeys True

                vbox:
                    xsize 350
                    spacing 8

                    textbutton u"\u524d\u4f20":
                        style "ji_timeline_row_button"
                        action [Hide("extra_select"), Start("extra_ming_intro")]
                        at ji_timeline_hover_glitch

                    if unlocked >= 1 and renpy.has_label("extra_0831"):
                        textbutton u"8\u670831\u65e5":
                            style "ji_timeline_row_button"
                            action [Hide("extra_select"), Start("extra_0831")]
                            at ji_timeline_hover_glitch

                    if unlocked >= 2 and renpy.has_label("extra_0901"):
                        textbutton u"9\u67081\u65e5":
                            style "ji_timeline_row_button"
                            action [Hide("extra_select"), Start("extra_0901")]
                            at ji_timeline_hover_glitch

                    if unlocked >= 3 and renpy.has_label("extra_0902"):
                        textbutton u"9\u67082\u65e5":
                            style "ji_timeline_row_button"
                            action [Hide("extra_select"), Start("extra_0902")]
                            at ji_timeline_hover_glitch

                    if unlocked >= 4 and renpy.has_label("extra_0902_loop"):
                        textbutton u"{s}9\u67082\u65e5{/s}  \u8f6e\u56de":
                            style "ji_timeline_row_button"
                            action [Hide("extra_select"), Start("extra_0902_loop")]
                            at ji_timeline_hover_glitch

                    if unlocked >= 5 and renpy.has_label("extra_0903"):
                        textbutton u"9\u67083\u65e5":
                            style "ji_timeline_row_button"
                            action [Hide("extra_select"), Start("extra_0903")]
                            at ji_timeline_hover_glitch

                    if unlocked >= 6 and renpy.has_label("extra_0903_loop"):
                        textbutton u"{s}9\u67083\u65e5{/s}  \u8f6e\u56de":
                            style "ji_timeline_row_button"
                            action [Hide("extra_select"), Start("extra_0903_loop")]
                            at ji_timeline_hover_glitch

                    if unlocked >= 7 and renpy.has_label("extra_0904"):
                        textbutton u"9\u67084\u65e5":
                            style "ji_timeline_row_button"
                            action [Hide("extra_select"), Start("extra_0904")]
                            at ji_timeline_hover_glitch

                    if unlocked >= 8 and renpy.has_label("extra_0905"):
                        textbutton u"9\u67085\u65e5":
                            style "ji_timeline_row_button"
                            action [Hide("extra_select"), Start("extra_0905")]
                            at ji_timeline_hover_glitch

                    if unlocked >= 9 and renpy.has_label("extra_0905_loop"):
                        textbutton u"{s}9\u67085\u65e5{/s}  \u8f6e\u56de":
                            style "ji_timeline_row_button"
                            action [Hide("extra_select"), Start("extra_0905_loop")]
                            at ji_timeline_hover_glitch

            vbar:
                value YScrollValue("ji_timeline_viewport")
                xpos 410 ypos 108
                xysize (6, 355)
                style "ji_timeline_vbar"

            textbutton u"\u5173\u95ed":
                style "ji_timeline_close_button"
                xpos 44 ypos 482
                action Hide("extra_select", transition=Dissolve(0.55))
                at ji_timeline_hover_glitch


style ji_timeline_row_button is button:
    xysize (350, 54)
    padding (25, 0)
    background "gui/extra2/timeline_row_idle.png"
    hover_background "gui/extra2/timeline_row_hover.png"
    focus_mask None
style ji_timeline_row_button_text is gui_button_text:
    font gui.interface_text_font
    size 24
    color "#b8c9cf"
    hover_color "#f1f9f8"
    selected_color "#69edf3"
    yalign 0.5
    outlines []

style ji_timeline_close_button is ji_timeline_row_button:
    xysize (180, 50)
style ji_timeline_close_button_text is ji_timeline_row_button_text:
    color "#aebbc0"
    hover_color "#f4eff0"

style ji_timeline_vbar is vbar:
    base_bar Solid("#29465a")
    thumb Solid("#83caff")
    unscrollable "hide"

style ji_timeline_title is gui_text:
    font gui.interface_text_font
    size 31
    color "#eef3f1"
    outlines []
style ji_timeline_title_cyan is ji_timeline_title:
    color "#58d8e2"
style ji_timeline_title_red is ji_timeline_title:
    color "#d9566d"

style mm_nav_cn is gui_text:
    font gui.interface_text_font
    size 30
    color "#172b35"
    hover_color "#0b222d"
    outlines []
    xpos 22
    yalign 0.5
style mm_nav_cn_cyan is mm_nav_cn:
    color "#3dbbc075"
    xpos 24
style mm_nav_cn_red is mm_nav_cn:
    color "#d84f6670"
    xpos 20
style mm_nav_en is gui_text:
    font gui.interface_text_font
    size 10
    kerning 3
    color "#314b5ab5"
    xalign 0.96
    yalign 0.5

style mm_version is gui_text:
    font gui.interface_text_font
    size 18
    color "#263d47d0"
    outlines [(1, "#f7fbf7c0", 0, 1)]
style ji_timeline_inner is gui_text:
    font gui.interface_text_font
    size 10
    kerning 5
    color "#b9d8df70"


# Shared hover labels and glow for the settings bottom navigation.
screen new_ui_bottom_navigation():
    use eotw_menu_bottom_navigation(active="settings", settings_page=True)
