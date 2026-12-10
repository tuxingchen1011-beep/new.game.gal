# 医院序章专用便装。原PSD同画布导出，共用裁切，不因表情切换而跳位。
# 灰块/留白不重绘，旧casual和CG定义仍保留用于既有存档。
image eotw_hospital_mao surprised = Transform(Crop((740, 226, 1483, 4649), "images/prologue/mao_casual/surprised.png"), xysize=(766, 2400))
image eotw_hospital_mao relieved = Transform(Crop((740, 226, 1483, 4649), "images/prologue/mao_casual/relieved.png"), xysize=(766, 2400))
image eotw_hospital_mao gentle = Transform(Crop((740, 226, 1483, 4649), "images/prologue/mao_casual/gentle.png"), xysize=(766, 2400))
image eotw_hospital_mao tease = Transform(Crop((740, 226, 1483, 4649), "images/prologue/mao_casual/tease.png"), xysize=(766, 2400))
image eotw_hospital_mao neutral = Transform(Crop((740, 226, 1483, 4649), "images/prologue/mao_casual/neutral.png"), xysize=(766, 2400))
image eotw_hospital_mao worried = Transform(Crop((740, 226, 1483, 4649), "images/prologue/mao_casual/worried.png"), xysize=(766, 2400))
image eotw_hospital_mao worried_talk = Transform(Crop((740, 226, 1483, 4649), "images/prologue/mao_casual/worried_talk.png"), xysize=(766, 2400))
image eotw_hospital_mao happy = Transform(Crop((740, 226, 1483, 4649), "images/prologue/mao_casual/happy.png"), xysize=(766, 2400))

# 文件名happy实际为专注表情，gaming实际带浅笑；按画面内容命名别名。
image eotw_hospital_cg focused = "images/prologue/mao_gaming_happy.png"
image eotw_hospital_cg soft_smile = "images/prologue/mao_gaming.png"

# 只转场画面层，切表情时对白框与快捷栏保持稳定。
define eotw_intro_expression = {"master": Dissolve(0.14)}
define eotw_intro_move = {"master": Dissolve(0.12)}

transform eotw_intro_bedside:
    anchor (0.5, 0.0)
    pos (1180, 90)
    offset (0, 0)
    zoom 0.77
    rotate 0
    alpha 1.0

# 原图是扶膝前倾；轻微拉近只表现她凑近，不伪造新手势。
transform eotw_intro_lean:
    eotw_intro_bedside
    ease 0.24 xpos 1135 ypos 65 zoom 0.84

transform eotw_intro_return:
    eotw_intro_bedside
    pos (1135, 65)
    zoom 0.84
    ease 0.24 xpos 1180 ypos 90 zoom 0.77

transform eotw_intro_bell:
    eotw_intro_bedside
    ease 0.24 xpos 1270

transform eotw_intro_departure:
    eotw_intro_bedside
    pos (1180, 120)
    zoom 0.70
