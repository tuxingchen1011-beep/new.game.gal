# -*- coding: utf-8 -*-

# =========================
# A) 背景图片声明（你现在只有一张）
# 目录：game/images/bg/bg_school_gate.png
# =========================
image bg school_gate = "images/bg/bg_school_gate.png"

# =========================
# B) 通用背景 Transform
# 1) bg_cover：铺满屏幕（尽量不拉伸、保持比例）
# 2) bg_pan：在 bg_cover 基础上允许放大/移动焦点（推拉镜头）
#
# 注意：
# - fit "cover" 在新版本 Ren'Py 基本都支持；
# - 如果你运行时报 “fit” 相关错误，就把 fit 那行注释掉（会变成拉伸铺满）。
# =========================
transform bg_cover:
    xalign 0.5
    yalign 0.5
    xysize (config.screen_width, config.screen_height)
    fit "cover"

transform bg_pan(zoom=1, x=0.5, y=0.5):
    xalign x
    yalign y
    xysize (config.screen_width, config.screen_height)
    fit "cover"
    zoom zoom