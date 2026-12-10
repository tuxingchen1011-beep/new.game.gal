# -*- coding: utf-8 -*-
# z_reveal_circle_bg.rpy
# 外层图片 + 里层视频 + 圆形揭示
# 无面板版本：outer / inner 自动全铺屏幕

init -2:
    image mm_outer = "images/mm/outer.png"

    # 注意：这里必须是真正的 MPG 文件，不要用“MP4 改后缀成 mpg”的文件
    # The movie source is disabled; the late-loaded layer animates this PNG.
    image mm_inner = "images/mm/inner_static.png"

init python:
    REVEAL_SIZE = 360

    MASK_FILE = "images/mm/mask/reveal_circle.png"
    RING_FILE = "images/mm/mask/reveal_ring.png"

    SW, SH = config.screen_width, config.screen_height
    REFRESH = 0.04

    # =========================
    # 自动全铺：cover 模式
    # 不变形，铺满屏幕，多余部分裁掉
    # =========================

    # inner 显示大小
    # 1.0 = 当前大小
    # 0.90 = 缩小到当前的90%
    # 0.85 = 缩小到当前的85%
    INNER_DISPLAY_ZOOM = 0.80

    # inner 的位置
    INNER_XALIGN = 0.5
    INNER_YALIGN = 0.5


    def _get_cover_transform(
            child,
            src_w,
            src_h,
            zoom_adjust=1.0,
            xalign=0.5,
            yalign=0.5):

        scale = max(
            float(SW) / float(src_w),
            float(SH) / float(src_h)
        )

        return Transform(
            child,
            zoom=scale * zoom_adjust,
            xalign=xalign,
            yalign=yalign,
            subpixel=True
        )

    # outer.png 的原始尺寸
    try:
        OUTER_W, OUTER_H = renpy.image_size("images/mm/outer.png")
    except:
        OUTER_W, OUTER_H = 1920, 1080

    # inner.mpg 的尺寸
    # 你这个修复后的 inner.mpg 是 1920 x 1088
    INNER_W, INNER_H = 1920, 1080

    def _mask_dd(st, at):
        mx, my = renpy.get_mouse_pos()
        x = int(mx - REVEAL_SIZE / 2)
        y = int(my - REVEAL_SIZE / 2)
        return LiveComposite((SW, SH), (x, y), MASK_FILE), REFRESH

    mask_dd = DynamicDisplayable(_mask_dd)

    def _ring_dd(st, at):
        mx, my = renpy.get_mouse_pos()
        x = int(mx - REVEAL_SIZE / 2)
        y = int(my - REVEAL_SIZE / 2)
        return Transform(RING_FILE, xpos=x, ypos=y), REFRESH

    ring_dd = DynamicDisplayable(_ring_dd)

    def reveal_contains_point(px, py):
        mx, my = renpy.get_mouse_pos()
        r = REVEAL_SIZE / 2.0
        dx = mx - px
        dy = my - py
        return dx * dx + dy * dy <= r * r


# 全铺后的 outer
image mm_outer_full = DynamicDisplayable(
    lambda st, at: (_get_cover_transform("mm_outer", OUTER_W, OUTER_H), None)
)

# 全铺后的 inner
image mm_inner_full = DynamicDisplayable(
    lambda st, at: (
        _get_cover_transform(
            "mm_inner",
            INNER_W,
            INNER_H,
            INNER_DISPLAY_ZOOM,
            INNER_XALIGN,
            INNER_YALIGN
        ),
        None
    )
)

# 圆圈揭示 inner
image mm_inner_reveal = AlphaMask("mm_inner_full", mask_dd)


screen mm_reveal_bg():
    add "mm_outer_full"
    add "mm_inner_reveal"
    add ring_dd
