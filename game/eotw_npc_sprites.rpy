# NPC素材保持原样；按透明边界裁切，统一可见身高为2400。
# 原图灰色参考块的alpha为0，不需要删除或重绘。
image eotw_race_runner = Transform(Crop((463, 217, 2011, 4765), "images/ch1/NPC/npc1.png"), xysize=(1013, 2400))
image eotw_race_replacement = Transform(Crop((821, 335, 1338, 4659), "images/ch1/NPC/npc2.png"), xysize=(689, 2400))
image eotw_library_junior = Transform(Crop((715, 178, 1256, 4774), "images/ch1/NPC/NPC3.png"), xysize=(631, 2400))


transform eotw_npc_track_pose(px, foot, height):
    anchor (0.5, 1.0)
    pos (px, foot)
    offset (0, 0)
    zoom (height / 2400.0)
    rotate 0
    alpha 1.0


transform eotw_npc_library_pose(px=520):
    anchor (0.5, 0.0)
    pos (eotw_dialogue_x(px), 160 - EOTW_DIALOGUE_LIFT)
    offset (0, 0)
    zoom 0.75
    rotate 0
    alpha 1.0
