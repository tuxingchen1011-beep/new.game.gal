# 剧情背景音乐过渡，单位为秒。数值越大，声音变化越慢。
define EOTW_BGM_FADE_IN = 1.2   # 新曲从无声到正常音量
define EOTW_BGM_FADE_OUT = 0.8  # 换曲或停曲时，旧曲渐弱到无声

# 剧情写法（同曲默认续播）：
#   $ bgm_if("audio/bgm/开端.ogg")
#   $ stop_bgm()
# 单场可以指定秒数，例如 $ stop_bgm(fadeout=0) 会立即停曲。

# Shared sound controls. Muting changes mixer flags, never volume levels.
define config.preserve_volume_when_muted = True

init python:
    def stop_bgm(fadeout=None):
        if fadeout is None:
            fadeout = EOTW_BGM_FADE_OUT
        renpy.music.stop(channel="music", fadeout=fadeout)

    def bgm_if(path=None, fadeout=None, fadein=None, restart=False, loop=True):
        if not path or not renpy.loadable(path):
            stop_bgm(fadeout)
            return

        renpy.music.play(
            path, channel="music", loop=loop, if_changed=not restart,
            fadeout=EOTW_BGM_FADE_OUT if fadeout is None else fadeout,
            fadein=EOTW_BGM_FADE_IN if fadein is None else fadein,
        )

    def eotw_all_audio_muted():
        # "sound" is a Preference alias; the actual mixer is "sfx".
        mixers = [mixer for mixer, enabled in (
            ("music", config.has_music),
            ("sfx", config.has_sound),
            ("voice", config.has_voice),
        ) if enabled]
        return bool(mixers) and all(preferences.get_mute(mixer) for mixer in mixers)


transform eotw_sound_glow_fade(visible=False):
    alpha 0.0
    ease 0.14 alpha (1.0 if visible else 0.0)


screen eotw_sound_toggle(button_x=0, button_y=0):
    default mute_hovered = False
    $ audio_muted = eotw_all_audio_muted()
    $ idle_caption = _("已静音") if audio_muted else _("声音已开启")
    $ action_caption = _("开启声音") if audio_muted else _("关闭声音")
    $ mute_caption = action_caption if mute_hovered else idle_caption
    $ icon_file = "gui/sound_toggle/speaker_muted.svg" if audio_muted else "gui/sound_toggle/speaker_on.svg"

    fixed:
        xpos button_x
        ypos button_y
        xysize (220, 50)

        add Transform("gui/sound_toggle/hover_glow.svg", blur=8.0):
            xpos -16
            ypos -16
            at eotw_sound_glow_fade(mute_hovered)

        button:
            id "sound_mute_toggle"
            style "new_ui_mute_button"
            xysize (220, 50)
            action Preference("all mute", "disable" if audio_muted else "enable")
            selected audio_muted
            hovered SetLocalVariable("mute_hovered", True)
            unhovered SetLocalVariable("mute_hovered", False)
            alt (idle_caption + "，" + action_caption)

            hbox:
                align (0.5, 0.5)
                spacing 10

                add icon_file:
                    xysize (26, 26)
                    yalign 0.5
                    matrixcolor ColorizeMatrix("#000000", "#2e6889" if mute_hovered else ("#fff8ec" if audio_muted else "#76583d"))

                text mute_caption:
                    id "sound_mute_caption"
                    style "new_ui_mute_button_text"
                    yalign 0.5

