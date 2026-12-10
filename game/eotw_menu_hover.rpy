# Shared menu navigation: immediate local hover labels and soft blue glow.

screen eotw_menu_nav_item(key, caption, asset, nav_action, item_x, item_y=1006, item_width=44, selected=False, enabled=True):

    default nav_hovered = False
    $ idle_image = "gui/options/" + asset + ("_hover.png" if selected else "_idle.png")
    $ hover_image = "gui/options/" + asset + "_hover.png"

    if nav_hovered and enabled:
        add Transform(hover_image, blur=7.0, alpha=0.85):
            id ("menu_glow_" + key)
            xpos item_x
            ypos item_y

    imagebutton:
        id ("menu_nav_" + key)
        xpos item_x
        ypos item_y
        idle idle_image
        hover hover_image
        insensitive ("gui/options/" + asset + "_idle.png")
        action nav_action
        sensitive (enabled and renpy.is_sensitive(nav_action))
        hovered SetLocalVariable("nav_hovered", True)
        unhovered SetLocalVariable("nav_hovered", False)

    if nav_hovered and enabled:
        fixed:
            xpos (item_x + item_width // 2)
            ypos (item_y - 54)
            xanchor 0.5
            xysize (148, 44)

            add Frame("gui/menu_hover/hint_background.svg", 12, 12) xysize (148, 44)

            add Transform(Text(caption, style="eotw_menu_hint_text", color="#63CFFF", outlines=[]), blur=5.0, alpha=0.85):
                xalign 0.5
                yalign 0.5

            text caption:
                id ("menu_hint_" + key)
                style "eotw_menu_hint_text"
                xalign 0.5
                yalign 0.5


screen eotw_menu_bottom_navigation(active="settings", settings_page=False):

    add "gui/options/manu_frame.png" xpos 0 ypos 988
    add "gui/options/menu_line.png" xpos 620 ypos 1033

    use eotw_menu_nav_item("back", "返回", "botton_back", Return(), 64, item_y=1000, item_width=198) id "back"
    use eotw_menu_nav_item("history", "历史", "backlog", ShowMenu("history"), 620) id "history"
    use eotw_menu_nav_item("load", "读档", "load", ShowMenu("load"), 748, item_width=43, selected=(active == "load")) id "load"
    use eotw_menu_nav_item("save", "存档", "save", ShowMenu("save"), 876, item_width=43, selected=(active == "save"), enabled=(settings_page or not main_menu)) id "save"
    use eotw_menu_nav_item("settings", "设置", "options", (NullAction() if settings_page else ShowMenu("preferences")), 1004, selected=(active == "settings")) id "settings"
    use eotw_menu_nav_item("title", "返回标题", "title", MainMenu(confirm=(True if settings_page else not main_menu)), 1132, item_width=45) id "title"
    use eotw_menu_nav_item("quit", "退出", "exit", Quit(confirm=True), 1260) id "quit"


style eotw_menu_hint_text is gui_text:
    font gui.interface_text_font
    size 25
    color "#F0FAFF"
    outlines [(1, "#173E62CC", 0, 0)]
    text_align 0.5
