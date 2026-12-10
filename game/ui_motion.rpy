# game/ui_motion.rpy
# UI 静止版：保留 ui_shift 接口，但彻底关闭主菜单/外传菜单的轻微漂移。
# 这样 screens.rpy / z_say_override.rpy 里原本写的 at ui_shift(...) 不需要再改，
# 但实际效果只保留手动整体偏移 ui_dx/ui_dy，不再每帧飘动。

default ui_move_enable = False

# 手动整体偏移。如不需要偏移，保持 0 即可。
default ui_dx = 0
default ui_dy = 0

# 保留这些变量只是为了兼容旧存档/旧设置，不再参与实际计算。
default ui_sway_amp = 0
default ui_sway_speed = 0.0
default ui_oldbuild = False
default ui_glitch_amp = 0.0
default ui_glitch_speed = 0.0


init python:
    def _ui_shift_func(trans, st, at, depth=1.0, phase=0.0):
        # 静止版：无论 ui_move_enable 在旧存档里是什么值，都不再使用 sin/cos 漂移。
        trans.xoffset = int(ui_dx * depth)
        trans.yoffset = int(ui_dy * depth)
        return None


transform ui_shift(depth=1.0, phase=0.0):
    function renpy.curry(_ui_shift_func)(depth=depth, phase=phase)
