# -*- coding: utf-8 -*-

default day_label = ""   # 正文：8月31日；番外：前传

screen date_badge():
    zorder 500

    if day_label:
        frame:
            xalign 0.02
            yalign 0.02
            padding (16, 10)

            # 你想更透明一点就把 0.55 改小
            background Solid("#00000055")

            text day_label size 28 color "#FFFFFF"