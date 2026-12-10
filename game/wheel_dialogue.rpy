# 阅读剧情时，向下滚一格和左键一样补全或推进对白。
init python:
    if "mousedown_5" in config.keymap["rollforward"]:
        config.keymap["rollforward"].remove("mousedown_5")

    # 历史、存读档和长文本先处理滚动。剩下的一格交给原生对白动作。
    config.underlay.append(renpy.Keymap(mousedown_5=QueueEvent("dismiss")))
