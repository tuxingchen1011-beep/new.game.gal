# -*- coding: utf-8 -*-
# game/extra_save_load.rpy
# =========================================================
# 纪明烛外传：独立存档 / 读档系统
# ---------------------------------------------------------
# 设计原则：
# 1. 界面继续复用正文 game_menu / slot 样式，因此外观与正文一致。
# 2. 正文继续使用 Ren'Py 默认页槽（例如 1-1、1-2……）。
# 3. 外传显式使用 extra-<page>-<slot> 槽名，并给所有文件操作传 slot=True。
#    因此正文 save/load 不会显示外传档，外传 save/load 也不会显示正文档。
# 4. 第一版只做 1~9 页手动存档，不接正文的 A/Q 自动/快速页，避免重新混回正文存档池。
# =========================================================

# 外传存档页。正文的 persistent._file_page 不参与这里的分页。
default extra_file_page = 1

init python:
    def extra_slot_name(page, slot):
        """生成外传专属的完整 Ren'Py slot name。"""
        return "extra-{}-{}".format(int(page), int(slot))


screen extra_save():
    tag menu
    use extra_file_slots(_("保存"), save_mode=True, background="gui/game_menu_main.png")


screen extra_load():
    tag menu
    use extra_file_slots(_("读取游戏"), save_mode=False, background="gui/game_menu_main.png")


screen extra_file_slots(title, save_mode=False, background=None):

    # 继续使用正文的 game_menu，所以背景、左侧导航、存档按钮样式、返回按钮都保持一致。
    use game_menu(title, scroll=None, yinitial=0.0, spacing=0, background=background):

        fixed:

            # 与正文 file_slots 使用同一组偏移。
            $ slots_xoffset = -100
            $ slots_yoffset = -35

            # 页码标题。外传使用自己的 extra_file_page，不碰正文当前存档页。
            button:
                style "page_label"
                xalign 0.5
                action NullAction()

                text _("第 [extra_file_page] 页"):
                    style "page_label_text"

            # 存档位网格：尺寸、间距和正文一致。
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5
                xoffset slots_xoffset
                yoffset slots_yoffset

                xspacing 70
                yspacing 35

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ visible_slot = i + 1
                    $ full_slot = extra_slot_name(extra_file_page, visible_slot)

                    button:
                        if save_mode:
                            action FileSave(full_slot, slot=True)
                        else:
                            action FileLoad(full_slot, slot=True)

                        has vbox

                        add FileScreenshot(full_slot, slot=True):
                            xalign 0.5
                            xysize (config.thumbnail_width, config.thumbnail_height)

                        text FileTime(
                            full_slot,
                            format=_("{#file_time}%Y-%m-%d %H:%M"),
                            empty=_("空存档位"),
                            slot=True
                        ):
                            style "slot_time_text"

                        text FileSaveName(full_slot, slot=True):
                            style "slot_name_text"

                        # Delete 键删除当前外传存档，不会碰正文槽位。
                        key "save_delete" action FileDelete(full_slot, slot=True)

            # 外传自己的 1~9 页分页。
            vbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0
                xoffset slots_xoffset
                yoffset -70

                hbox:
                    xalign 0.5
                    spacing gui.page_spacing

                    textbutton _("<"):
                        action SetVariable("extra_file_page", max(1, extra_file_page - 1))
                        sensitive extra_file_page > 1

                    key "save_page_prev" action SetVariable(
                        "extra_file_page", max(1, extra_file_page - 1)
                    )

                    for page in range(1, 10):
                        textbutton "[page]":
                            action SetVariable("extra_file_page", page)
                            selected extra_file_page == page

                    textbutton _(">"):
                        action SetVariable("extra_file_page", min(9, extra_file_page + 1))
                        sensitive extra_file_page < 9

                    key "save_page_next" action SetVariable(
                        "extra_file_page", min(9, extra_file_page + 1)
                    )
