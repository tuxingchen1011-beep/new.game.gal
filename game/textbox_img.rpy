# -*- coding: utf-8 -*-
# game/textbox_img.rpy
# 使用你画的对话框图片：images/ui/textbox_grad.png

init -2:
    style say_window:
        background Frame("images/ui/textbox_grad.png", 32, 32)
        padding (34, 26, 34, 26)

    # 文字颜色（学园风偏深色，保证可读）
    style say_dialogue:
        color "#1E2430"
        line_spacing 9

    style say_label:
        color "#1E2430"
        bold True
