# 菜单/选项的点击确认音。原素材虽放在bgm目录，仍按音效播放。
define EOTW_UI_CLICK = "<volume 0.8>audio/bgm/按键音效2.ogg"

# 最后统一按钮音效，涵盖已有自定义按钮继承链。
# image_button、quick_button、choice_button在本项目直接继承default，单独补上。
# 不修改default样式，不给对白推进、打字、悬停或拖动滑条加声音。
# 原生activate_sound走audio通道、sfx混音器，不抢占music或voice_if使用的sound。
init 999 python:
    style.button.activate_sound = EOTW_UI_CLICK
    style.image_button.activate_sound = EOTW_UI_CLICK
    style.quick_button.activate_sound = EOTW_UI_CLICK
    style.choice_button.activate_sound = EOTW_UI_CLICK
