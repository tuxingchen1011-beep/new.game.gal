# -*- coding: utf-8 -*-

# 存档内进度（每个存档一份）
default main_time = 0
default in_extra = False

init -1 python:
    # 全局进度（标题界面也能读）
    if not hasattr(persistent, "main_time") or persistent.main_time is None:
        persistent.main_time = 0

    def mark_main_time(v):
        import renpy
        s = renpy.store

        # 防御：如果有人删了 default 或被改成 None，也不炸
        if not hasattr(s, "main_time") or s.main_time is None:
            s.main_time = 0
        if persistent.main_time is None:
            persistent.main_time = 0

        # 更新存档内进度
        if v > s.main_time:
            s.main_time = v

        # 更新全局进度
        if v > persistent.main_time:
            persistent.main_time = v