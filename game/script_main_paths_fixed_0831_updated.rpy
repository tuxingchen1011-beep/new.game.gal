# -*- coding: utf-8 -*-

define config.screen_width = 1920
define config.screen_height = 1080

# 常规对话立绘，按 1920×1080 的游戏画布调节。
# 上移像素数。数值越大，人物越靠上。
define EOTW_DIALOGUE_LIFT = 60
# 人物到画面中心的距离倍率。1.00 使用剧本坐标，0.92 收窄 8%。
define EOTW_DIALOGUE_SPACING = 0.92

init python:
    def eotw_dialogue_x(px):
        if px <= 0 or px >= config.screen_width:
            return px
        center = config.screen_width // 2
        return int(round(center + (px - center) * EOTW_DIALOGUE_SPACING))

define mao_name  = Character("茂灿星")
define zhu_name  = Character("朱小悠")
define pro_name  = Character("程溯")
define ji_name   = Character("纪明烛")
define shen_name = Character("沈照月")
define ban_name  = Character("班主任")
define chem_name = Character("化学老师")
define familiar_name = Character("熟悉的声音")
define strange_name  = Character("陌生的声音")
define studenta_name = Character("学生A")
define studentb_name = Character("学生B")
define tu_name = Character("图书馆管理员")
define jiao_name = Character("教务老师")
define duo_name = Character("朱小悠&茂灿星")
define cheng = Character("程溯")
define girl_a_name = Character("女生甲")
define girl_b_name = Character("女生乙")


define banzhang_name = Character("班长")
define dorm_manager_name = Character("宿管阿姨")

define studentc_name = Character("同学C")
define studentd_name = Character("同学D")
define studente_name = Character("同学E")
define studentf_name = Character("同学F")

define studentjia_name = Character("同学甲")
define studentyi_name = Character("同学乙")
define studentbing_name = Character("同学丙")
define studentding_name = Character("同学丁")
define studentwu_name = Character("同学戊")

define broadcast_name = Character("广播")
define teacher_name = Character("老师")

define judge_name = Character("裁判")
define girl_name = Character("女生")
define info_name = Character("信息")

init python:
    def voice_if(path):
        if path and renpy.loadable(path):
            renpy.sound.play(path)
        else:
            renpy.sound.stop()

# ============================================================
# 角色统一站位、大小与动态效果系统
# ============================================================
#
# 基础站位：
#
# pose_left
# pose_center
# pose_right
#
#
# 效果编号：
#
# _01 = 放大
# _02 = 上下轻微晃动
# _03 = 上下剧烈晃动
# _04 = 左右轻微晃动
# _05 = 左右剧烈晃动
# _06 = 水平翻转
# _07 = 突然靠近镜头
# _08 = 原地缩小
#
#
# 示例：
#
# show zhu finger_pout_annoyed at pose_left
#
# show zhu finger_pout_annoyed at pose_left_01
#
# show zhu finger_pout_annoyed at pose_left_05
#
# show zhu finger_pout_annoyed at pose_left_01_05
#
# show zhu finger_pout_annoyed at pose_left_06
#
# show zhu finger_pout_annoyed at pose_left_07
#
# show zhu finger_pout_annoyed at pose_left_08
#
# ============================================================


# ============================================================
# 一、角色基础大小和位置
# ============================================================

# 角色基础大小
define CH_ZOOM = 0.75

# 原画的纵向留白补偿，再应用全剧对话高度。
define CH_DOWN = 50 - EOTW_DIALOGUE_LIFT

# 角色纵向锚点
define CH_YANCHOR = 0.08


# 三个基础站位
define CH_LEFT_X = 520
define CH_CENTER_X = 960
define CH_RIGHT_X = 1400


# 剧情中人物靠近时使用
define MEET_GAP = 260


# ============================================================
# 二、效果参数
# ============================================================

# _01：普通放大
# 1.10 = 比原来大 10%
define FX_ZOOM_BIG = 1.10


# _07：突然靠近镜头
# 1.42 = 比原来大 42%
define FX_ZOOM_NEAR = 1.42


# _08：原地缩小
# 0.82 = 缩小到原来的 82%
define FX_ZOOM_SMALL = 0.82


# _02：上下轻微晃动距离
define FX_Y_LIGHT = 10


# _03：上下剧烈晃动距离
define FX_Y_HEAVY = 28


# _04：左右轻微晃动距离
define FX_X_LIGHT = 10


# _05：左右剧烈晃动距离
define FX_X_HEAVY = 32



# ============================================================
# 三、基础站位
# ============================================================


# ---------- 中间 ----------

transform pose_center:

    zoom CH_ZOOM

    xanchor 0.5
    xpos eotw_dialogue_x(CH_CENTER_X)
    xoffset 0

    yanchor CH_YANCHOR
    yalign 0.0
    yoffset CH_DOWN

    alpha 1.0



# ---------- 左边 ----------

transform pose_left:

    zoom CH_ZOOM

    xanchor 0.5
    xpos eotw_dialogue_x(CH_LEFT_X)
    xoffset 0

    yanchor CH_YANCHOR
    yalign 0.0
    yoffset CH_DOWN

    alpha 1.0



# ---------- 右边 ----------

transform pose_right:

    zoom CH_ZOOM

    xanchor 0.5
    xpos eotw_dialogue_x(CH_RIGHT_X)
    xoffset 0

    yanchor CH_YANCHOR
    yalign 0.0
    yoffset CH_DOWN

    alpha 1.0



# ============================================================
# 四、通用动态效果
# ============================================================


# ------------------------------------------------------------
# _02：上下轻微晃动
#
# 适合：
# 高兴
# 小跳
# 轻微吃惊
# 活泼说话
# ------------------------------------------------------------

transform fx_y_light:

    linear 0.08 yoffset (CH_DOWN - FX_Y_LIGHT)

    linear 0.10 yoffset (CH_DOWN + 3)

    linear 0.08 yoffset CH_DOWN



# ------------------------------------------------------------
# _03：上下剧烈晃动
#
# 适合：
# 震惊
# 尖叫
# 暴跳
# 被吓到
# ------------------------------------------------------------

transform fx_y_heavy:

    linear 0.045 yoffset (CH_DOWN - FX_Y_HEAVY)

    linear 0.045 yoffset (CH_DOWN + 18)

    linear 0.045 yoffset (CH_DOWN - 22)

    linear 0.045 yoffset (CH_DOWN + 13)

    linear 0.045 yoffset (CH_DOWN - 10)

    linear 0.060 yoffset CH_DOWN



# ------------------------------------------------------------
# _04：左右轻微晃动
#
# 适合：
# 轻轻摇头
# 尴尬
# 不满
# 小幅挣扎
# ------------------------------------------------------------

transform fx_x_light:

    xoffset 0

    linear 0.07 xoffset (-FX_X_LIGHT)

    linear 0.07 xoffset FX_X_LIGHT

    linear 0.07 xoffset 0



# ------------------------------------------------------------
# _05：左右剧烈晃动
#
# 适合：
# 气炸
# 疯狂挣扎
# 惊恐
# 强烈吐槽
# ------------------------------------------------------------

transform fx_x_heavy:

    xoffset 0

    linear 0.040 xoffset (-FX_X_HEAVY)

    linear 0.040 xoffset 30

    linear 0.040 xoffset -26

    linear 0.040 xoffset 21

    linear 0.040 xoffset -15

    linear 0.055 xoffset 0



# ============================================================
# 五、_01：放大
# ============================================================
#
# 普通静态放大
#
# 原大小：
# 0.75
#
# 使用 _01：
# 0.75 × 1.10 = 0.825
#
# ============================================================


transform pose_center_01:

    pose_center

    zoom (CH_ZOOM * FX_ZOOM_BIG)



transform pose_left_01:

    pose_left

    zoom (CH_ZOOM * FX_ZOOM_BIG)



transform pose_right_01:

    pose_right

    zoom (CH_ZOOM * FX_ZOOM_BIG)



# ============================================================
# 六、_02：上下轻微晃动
# ============================================================


transform pose_center_02:

    pose_center

    fx_y_light



transform pose_left_02:

    pose_left

    fx_y_light



transform pose_right_02:

    pose_right

    fx_y_light



# ============================================================
# 七、_03：上下剧烈晃动
# ============================================================


transform pose_center_03:

    pose_center

    fx_y_heavy



transform pose_left_03:

    pose_left

    fx_y_heavy



transform pose_right_03:

    pose_right

    fx_y_heavy



# ============================================================
# 八、_04：左右轻微晃动
# ============================================================


transform pose_center_04:

    pose_center

    fx_x_light



transform pose_left_04:

    pose_left

    fx_x_light



transform pose_right_04:

    pose_right

    fx_x_light



# ============================================================
# 九、_05：左右剧烈晃动
# ============================================================


transform pose_center_05:

    pose_center

    fx_x_heavy



transform pose_left_05:

    pose_left

    fx_x_heavy



transform pose_right_05:

    pose_right

    fx_x_heavy



# ============================================================
# 十、_06：水平翻转
# ============================================================
#
# 角色原地转身
#
# 适合：
# 面向另一个角色
# 突然回头
# 改变站立方向
#
# ============================================================


transform pose_center_06:

    pose_center

    xzoom -1.0



transform pose_left_06:

    pose_left

    xzoom -1.0



transform pose_right_06:

    pose_right

    xzoom -1.0



# ============================================================
# 十一、_07：突然靠近镜头
# ============================================================
#
# 与 _01 的区别：
#
# _01：
# 一开始就是普通放大
#
# _07：
# 角色会在 0.10 秒内突然冲到镜头前
#
# 适合：
# 震惊特写
# 吐槽
# 恐吓
# 突然靠近主角
# 颜艺
#
# ============================================================


transform pose_center_07:

    pose_center

    easeout 0.10 zoom (CH_ZOOM * FX_ZOOM_NEAR)



transform pose_left_07:

    pose_left

    easeout 0.10 zoom (CH_ZOOM * FX_ZOOM_NEAR)



transform pose_right_07:

    pose_right

    easeout 0.10 zoom (CH_ZOOM * FX_ZOOM_NEAR)



# ============================================================
# 十二、_08：原地缩小
# ============================================================
#
# 角色会快速缩小
#
# 适合：
# 尴尬
# 无语
# 受到打击
# 社死
# 气势突然消失
#
# ============================================================


transform pose_center_08:

    pose_center

    easeout 0.15 zoom (CH_ZOOM * FX_ZOOM_SMALL)



transform pose_left_08:

    pose_left

    easeout 0.15 zoom (CH_ZOOM * FX_ZOOM_SMALL)



transform pose_right_08:

    pose_right

    easeout 0.15 zoom (CH_ZOOM * FX_ZOOM_SMALL)



# ============================================================
# 十三、_01 + 动态效果组合
# ============================================================
#
# 放大 + 上下轻微晃动
# _01_02
#
# 放大 + 上下剧烈晃动
# _01_03
#
# 放大 + 左右轻微晃动
# _01_04
#
# 放大 + 左右剧烈晃动
# _01_05
#
# ============================================================



# ------------------------------------------------------------
# _01_02
# 放大 + 上下轻微晃动
# ------------------------------------------------------------


transform pose_center_01_02:

    pose_center_01

    fx_y_light



transform pose_left_01_02:

    pose_left_01

    fx_y_light



transform pose_right_01_02:

    pose_right_01

    fx_y_light



# ------------------------------------------------------------
# _01_03
# 放大 + 上下剧烈晃动
# ------------------------------------------------------------


transform pose_center_01_03:

    pose_center_01

    fx_y_heavy



transform pose_left_01_03:

    pose_left_01

    fx_y_heavy



transform pose_right_01_03:

    pose_right_01

    fx_y_heavy



# ------------------------------------------------------------
# _01_04
# 放大 + 左右轻微晃动
# ------------------------------------------------------------


transform pose_center_01_04:

    pose_center_01

    fx_x_light



transform pose_left_01_04:

    pose_left_01

    fx_x_light



transform pose_right_01_04:

    pose_right_01

    fx_x_light



# ------------------------------------------------------------
# _01_05
# 放大 + 左右剧烈晃动
# ------------------------------------------------------------


transform pose_center_01_05:

    pose_center_01

    fx_x_heavy



transform pose_left_01_05:

    pose_left_01

    fx_x_heavy



transform pose_right_01_05:

    pose_right_01

    fx_x_heavy



# ============================================================
# 十四、_06 + 动态效果组合
# ============================================================
#
# 翻转以后继续做动作
#
# _06_02 = 翻转 + 上下轻微晃动
# _06_03 = 翻转 + 上下剧烈晃动
# _06_04 = 翻转 + 左右轻微晃动
# _06_05 = 翻转 + 左右剧烈晃动
#
# ============================================================


transform pose_center_06_02:

    pose_center_06

    fx_y_light



transform pose_left_06_02:

    pose_left_06

    fx_y_light



transform pose_right_06_02:

    pose_right_06

    fx_y_light



transform pose_center_06_03:

    pose_center_06

    fx_y_heavy



transform pose_left_06_03:

    pose_left_06

    fx_y_heavy



transform pose_right_06_03:

    pose_right_06

    fx_y_heavy



transform pose_center_06_04:

    pose_center_06

    fx_x_light



transform pose_left_06_04:

    pose_left_06

    fx_x_light



transform pose_right_06_04:

    pose_right_06

    fx_x_light



transform pose_center_06_05:

    pose_center_06

    fx_x_heavy



transform pose_left_06_05:

    pose_left_06

    fx_x_heavy



transform pose_right_06_05:

    pose_right_06

    fx_x_heavy



# ============================================================
# 十五、_07 + 剧烈动作组合
# ============================================================
#
# 这两个最适合视觉小说的强烈演出：
#
# _07_03 = 冲到镜头前 + 上下剧烈震动
#
# _07_05 = 冲到镜头前 + 左右剧烈震动
#
# ============================================================


transform pose_center_07_03:

    pose_center_07

    fx_y_heavy



transform pose_left_07_03:

    pose_left_07

    fx_y_heavy



transform pose_right_07_03:

    pose_right_07

    fx_y_heavy



transform pose_center_07_05:

    pose_center_07

    fx_x_heavy



transform pose_left_07_05:

    pose_left_07

    fx_x_heavy



transform pose_right_07_05:

    pose_right_07

    fx_x_heavy



# ============================================================
# 十六、bob 旧写法全自动兼容系统
# ============================================================
#
# 以后不再手工定义：
#
# pose_right_bob_03
# pose_right_bob_04
# pose_right_bob_01_02
# pose_right_bob_01_05
#
# 系统会根据已经存在的新编号效果,
# 自动创建相应的 bob 兼容名称。
#
# ============================================================


init 100 python:

    import store


    # 左、中、右三个站位全部自动处理
    for _pos in ("left", "center", "right"):

        _prefix = "pose_" + _pos + "_"


        # ----------------------------------------------------
        # 自动扫描已经存在的新编号效果
        # ----------------------------------------------------
        #
        # 例如发现：
        #
        # pose_right_03
        #
        # 就自动生成：
        #
        # pose_right_bob_03
        #
        #
        # 例如发现：
        #
        # pose_right_01_05
        #
        # 就自动生成：
        #
        # pose_right_bob_01_05
        #
        # ----------------------------------------------------

        for _name in list(dir(store)):

            # 必须属于当前站位
            if not _name.startswith(_prefix):
                continue


            # 已经含有 bob 的名字跳过
            # 防止无限重复生成
            if "_bob" in _name:
                continue


            # 取得后缀
            #
            # 例如：
            #
            # pose_right_03
            #
            # 得到：
            #
            # 03
            #
            _suffix = _name[len(_prefix):]


            # 只处理数字效果
            if not _suffix:
                continue

            if not _suffix[0].isdigit():
                continue


            # 创建 bob 兼容名称
            _alias_name = _prefix + "bob_" + _suffix


            # 自动建立别名
            setattr(
                store,
                _alias_name,
                getattr(store, _name)
            )


        # ====================================================
        # 特殊兼容 1：
        #
        # pose_right_bob
        #
        # bob 本身就是旧版的上下轻微晃动,
        # 所以等价于：
        #
        # pose_right_02
        # ====================================================

        setattr(
            store,
            _prefix + "bob",
            getattr(store, _prefix + "02")
        )


        # ====================================================
        # 特殊兼容 2：
        #
        # pose_right_bob_01
        #
        # 你的旧逻辑是：
        #
        # bob + 放大
        #
        # 所以不能单纯变成 pose_right_01,
        # 必须变成：
        #
        # pose_right_01_02
        # ====================================================

        setattr(
            store,
            _prefix + "bob_01",
            getattr(store, _prefix + "01_02")
        )


        # ====================================================
        # 特殊兼容 3：
        #
        # pose_right_bob_06
        #
        # 表示：
        #
        # 翻转 + 原来的 bob 轻微上下晃动
        #
        # 等价于：
        #
        # pose_right_06_02
        # ====================================================

        setattr(
            store,
            _prefix + "bob_06",
            getattr(store, _prefix + "06_02")
        )



transform pose_right_bob:

    pose_right_02

# ============================================================
# 十八、bob 与新编号系统的完全兼容
# ============================================================
#
# bob 本身等于 _02（上下轻微晃动）
#
# 因此以下旧写法全部兼容：
#
# pose_right_bob
# pose_right_bob_01
# pose_right_bob_01_02
#
# 它们都会自动转换成新系统中的正确效果。
#
# ============================================================


# ------------------------------------------------------------
# bob_01
#
# 旧写法：
# pose_right_bob_01
#
# 等价于：
# pose_right_01_02
# ------------------------------------------------------------



# 袖章使用 character_images.rpy 中的 ji lookback_emblem_*；动作继续使用普通 pose_*。

transform pose_center_bob_01:
    pose_center_01_02

transform pose_left_bob_01:
    pose_left_01_02

transform pose_right_bob_01:
    pose_right_01_02



# ------------------------------------------------------------
# bob_01_02
#
# 有些剧情中可能继续在 bob_01 后面加 _02。
#
# 因为 bob 本身已经等于 _02,
# 所以仍然等价于：
#
# _01 + _02
#
# ------------------------------------------------------------

transform pose_center_bob_01_02:
    pose_center_01_02

transform pose_left_bob_01_02:
    pose_left_01_02

transform pose_right_bob_01_02:
    pose_right_01_02



# ------------------------------------------------------------
# bob_02
#
# bob 本身就是 _02,
# 所以重复写 _02 仍然保持轻微上下晃动。
# ------------------------------------------------------------

transform pose_center_bob_02:
    pose_center_02

transform pose_left_bob_02:
    pose_left_02

transform pose_right_bob_02:
    pose_right_02

transform enter_left:
    zoom CH_ZOOM
    xanchor 0.5
    xpos eotw_dialogue_x(CH_LEFT_X - 120)
    yanchor CH_YANCHOR
    yalign 0.0
    yoffset CH_DOWN
    alpha 0.0
    linear 0.25 xpos eotw_dialogue_x(CH_LEFT_X) alpha 1.0
    alpha 1.0

transform enter_right:
    zoom CH_ZOOM
    xanchor 0.5
    xpos eotw_dialogue_x(CH_RIGHT_X + 120)
    yanchor CH_YANCHOR
    yalign 0.0
    yoffset CH_DOWN
    alpha 0.0
    linear 0.25 xpos eotw_dialogue_x(CH_RIGHT_X) alpha 1.0
    alpha 1.0

transform zhu_exit_left:
    pose_left
    alpha 1.0
    linear 0.25 yoffset (CH_DOWN - 60) alpha 0.0

transform mao_run_to_zhu_left:
    pose_right
    alpha 1.0
    linear 0.30 xpos eotw_dialogue_x(CH_LEFT_X + MEET_GAP)
    alpha 1.0

transform mao_exit_meet_left:
    zoom CH_ZOOM
    xanchor 0.5
    xpos eotw_dialogue_x(CH_LEFT_X + MEET_GAP)
    yanchor CH_YANCHOR
    yalign 0.0
    yoffset CH_DOWN
    alpha 1.0
    linear 0.25 yoffset (CH_DOWN - 60) alpha 0.0

transform sprite_alpha_reset:
    alpha 1.0

# =========================
# 背景图定义
# 路径：game/images/bg/
# =========================

image bg school_gate       = "images/bg/bg_school_gate.png"

image bg cafeteria_day     = "images/bg/cafeteria_day.png"
image bg sky_day     = "images/bg/sky_day.png"
image bg road_day     = "images/bg/road_day.png"
image bg road_night     = "images/bg/road_night.png"

image bg classroom_dark    = "images/bg/classroom_dark.png"
image bg classroom_day     = "images/bg/classroom_day.png"
image bg classroom_night   = "images/bg/classroom_night.png"

image bg corridor_day      = "images/bg/corridor_day.png"
image bg corridor_night    = "images/bg/corridor_night.png"

image bg dorm_dark = Transform("images/bg/dorm_dark.png", xysize=(1920, 1080))
image bg dorm_day = Transform("images/bg/dorm_day.png", xysize=(1920, 1080))
image bg dorm_night = Transform("images/bg/dorm_night.png", xysize=(1920, 1080))

image bg girl_room_day = Transform("images/bg/girl_room_day.png", xysize=(1920, 1080))
image bg girl_room_night = Transform("images/bg/girl_room_night.png", xysize=(1920, 1080))
image bg girl_room_lamplight = Transform("images/bg/girl_room_lamplight.png", xysize=(1920, 1080))

image bg library_dark      = "images/bg/library_dark.png"
image bg library_day       = "images/bg/library_day.png"
image bg library_night     = "images/bg/library_night.png"

image bg mall_day          = "images/bg/mall_day.png"

image bg mc_room_day = Transform("images/bg/mc_room_day.png", xysize=(1920, 1080))
image bg mc_room_night = Transform("images/bg/mc_room_day.png", xysize=(1920, 1080), matrixcolor=eotw_rooms_mc_night_color)

image bg office_day        = "images/bg/office_day.png"
image bg office_night      = "images/bg/office_night.png"

image bg playground_day    = "images/bg/playground_day.png"
image bg playground_night  = "images/bg/playground_night.png"

image bg street_day        = "images/bg/street_day.png"
image bg music_day        = "images/bg/music_day.png"
# =========================
# CG 定义
# 路径：game/images/cg/main/
# =========================
transform cg_default:
    zoom 0.73
    align (0.5, 0.5)

init python:
    config.tag_transform["cg"] = cg_default

image cg 0831mao1  = "images/cg/main/0831mao1.png"
image cg 0831mao2  = "images/cg/main/0831mao2.png"
image cg 0831mao3  = "images/cg/main/0831mao3.png"
image cg 0831mao4  = "images/cg/main/0831mao4.png"
image cg 0831mao5  = "images/cg/main/0831mao5.png"

image cg 0831ming1 = "images/cg/main/0831ming1.png"
image cg 0831ming2 = "images/cg/main/0831ming2.png"
image cg 0831ming3 = "images/cg/main/0831ming3.png"
image cg 0831ming4 = "images/cg/main/0831ming4.png"

image cg 0902mao1  = "images/cg/main/0902mao1.png"
image cg 0902mao2  = "images/cg/main/0902mao2.png"
image cg 0902mao3  = "images/cg/main/0902mao3.png"
image cg 0902mao4  = "images/cg/main/0902mao4.png"
image cg 0902mao5  = "images/cg/main/0902mao5.png"
image cg 0902mao6  = "images/cg/main/0902mao6.png"
image cg 0902mao7  = "images/cg/main/0902mao7.png"
image cg 0902mao8  = "images/cg/main/0902mao8.png"
image cg 0902mao9  = "images/cg/main/0902mao9.png"
image cg 0902mao10  = "images/cg/main/0902mao10.png"
image cg 0902mao11  = "images/cg/main/0902mao11.png"
image cg 0902mao12  = "images/cg/main/0902mao12.png"


image cg 0903ming1 = "images/cg/main/0903ming1.png"
image cg 0903ming2 = "images/cg/main/0903ming2.png"
image cg 0903ming3 = "images/cg/main/0903ming3.png"
image cg 0903ming4 = "images/cg/main/0903ming4.png"
image cg 0903ming5 = "images/cg/main/0903ming5.png"
image cg 0905ming1 = "images/cg/main/0905ming1.png"
image cg 0905ming2 = "images/cg/main/0905ming2.png"





# ch1 角色立绘定义统一见 character_images.rpy；下方另列医院便装。

define eotw_intro_me = Character("我")
define eotw_intro_girl = Character("？？？")

image eotw_hospital ceiling = "images/prologue/hospital_ceiling.png"
image eotw_hospital room = "images/prologue/hospital_room.png"
image eotw_hospital_cg gaming = "images/prologue/mao_gaming.png"
image eotw_hospital_cg panic = "images/prologue/mao_gaming_panic.png"
image eotw_hospital_cg happy = "images/prologue/mao_gaming_happy.png"
image eotw_hospital_mao casual = "images/prologue/mao_casual.png"

transform eotw_intro_cg_frame:
    xysize (1920, 1080)
    fit "cover"
    align (0.5, 0.0)

transform eotw_intro_casual_pose:
 
    xysize (1005, 1800)
    fit "contain"
    xanchor 0.5
    xpos 1120
    yanchor 0.0
    ypos -30
    alpha 1.0

transform eotw_score_quote_exit:
    on hide:
        linear 0.4 alpha 0.0

label eotw_prologue_hospital:
    $ day_label = ""
    hide screen date_badge
    $ bgm_if(None, fadeout=0)
    $ voice_if(None)
    $ eotw_intro_quick_menu_before = quick_menu
    $ quick_menu = False
    window hide
    scene black
    with None

    $ renpy.start_predict(*eotw_intro_frames)
    show text "{size=42}人生须回头理解，\n却须向前生活。{/size}\n\n{size=24}克尔凯郭尔 · 1843年日记（节译）{/size}" as eotw_intro_quote at truecenter, eotw_score_quote_exit zorder 100
    with Dissolve(0.6)
    pause
    $ renpy.music.set_volume(1.0, delay=0, channel="music")
    $ bgm_if("audio/bgm/幽谷钟声.ogg", fadeout=0, fadein=0, restart=True, loop=False)
    hide eotw_intro_quote

    # 10 帧 × 0.2 秒：背景起始，其后每帧新增一层记忆碎片。
    # 原生动画共用一条时间轴，避免十次 pause 的交互开销累积。
    show expression eotw_intro_sequence as eotw_intro_memory
    show eotw_intro_eye at eotw_eye_memory zorder 90
    with None
    $ renpy.pause(EOTW_FLASH_INTERVAL * len(eotw_intro_frames), hard=True)
    $ renpy.stop_predict(*eotw_intro_frames)

    scene eotw_hospital ceiling at bg_cover
    show eotw_intro_eye at eotw_eye_wake zorder 90
    with None
    $ quick_menu = eotw_intro_quick_menu_before
    window auto show

    "——病房的……\n天花板……？"
    "刺眼的光线。\n紧闭的窗户。"
    "宣告早晨来临的鸟鸣声。"
    "身体……动不了。\n全身感觉迟钝。"
    "手背上贴着胶布，透明的管子从被子边绕过去。"
    "我还活着啊。"
    "咦？　我为什么会想到“活着”这种事呢。\n我有质疑过自己的生死吗……。"
    
    "刚才好像梦见了什么。有人在叫我，还有一扇门..."
    "再往下想，就什么也没有了。"
    "我为什么会在这里？我在干什么？"
    "我..."
    "...叫什么来着？"

    eotw_intro_girl "别追了别追了，韩信在偷塔，回来守家啊！"
    "我还没想明白，床边就有人嚷了起来。"
    eotw_intro_girl "哎呀，都说了别追了..."

   
    # 先留出一小段无对白画面，让手机和床边构图完整出现。
    window hide
    scene eotw_hospital_cg focused at eotw_intro_cg_frame
    with Dissolve(0.3)
    pause 0.65
    window auto show
    "我偏过头。"
    "床边坐着一个短头发的女生在打游戏。"

    scene eotw_hospital_cg panic at eotw_intro_cg_frame
    with eotw_intro_expression
    eotw_intro_girl "为什么会有名刀这种赖皮装备啊。"
    "她往椅背上一靠，这才看见我。"
    window hide
    scene eotw_hospital room at bg_cover
    show eotw_hospital_mao surprised at eotw_intro_bedside
    with Dissolve(0.32)
    window auto show
    eotw_intro_girl "诶？"
    
    show eotw_hospital_mao relieved
    with eotw_intro_expression
    eotw_intro_girl "憨子，你醒啦？"
    
    show eotw_hospital_mao gentle
    with eotw_intro_expression
    eotw_intro_girl "有没有哪儿难受？想喝水吗？"
    eotw_intro_me "嗯。"
    "她拿起床头的杯子，把水递给了我，喝了两口后喉咙总算没那么干了。"

    eotw_intro_me "这里是...医院吗？"
    show eotw_hospital_mao worried_talk
    with eotw_intro_expression
    eotw_intro_girl "是啊，早上我去找你玩，刚到你家门口，就看见你趴地上了。"
    eotw_intro_girl "吓得我赶紧打120。"
    eotw_intro_me "...医生怎么说？"
    show eotw_hospital_mao gentle
    with eotw_intro_expression
    eotw_intro_girl "说你送来的时候血糖低。还问我，你是不是老熬夜，还不好好吃饭。"
    show eotw_hospital_mao tease
    with eotw_intro_expression
    eotw_intro_girl "我又不是你妈我怎么知道。快说，你是不是天天熬夜卷学习了。"
    show eotw_hospital_mao neutral
    with eotw_intro_expression
    "她把杯子放回床头，又低头看了看我的输液管。"
    "我应该认识她。"
    "可我看了她好一会儿，还是想不起在哪里见过。"

    eotw_intro_me "我们是不是在哪见过？"
    eotw_intro_me "我有点...记不太清了..."
    show eotw_hospital_mao tease
    with eotw_intro_expression
    eotw_intro_girl "？敢装失忆，打死你打死你。"
    show eotw_hospital_mao tease at eotw_intro_lean
    with eotw_intro_move
    "她凑过来捏住我的脸颊，往两边扯了扯。"
    eotw_intro_girl "这下想起来了没？再装我真生气了啊。"
   
    show eotw_hospital_mao neutral at eotw_intro_return
    with eotw_intro_move
    "我看着她，但还是没想起来眼前的这位少女是谁。"
    show eotw_hospital_mao worried_talk
    with eotw_intro_expression
    mao_name "坏了，你不会真的被格式化了吧。"
    "我试着努力去回忆，得到的却是一团马赛克。"
    eotw_intro_me "给点线索说不定就能想起来？"
    show eotw_hospital_mao surprised
    with eotw_intro_expression
    mao_name "初中就同班了啊！你..."
    show eotw_hospital_mao worried
    with eotw_intro_expression
    "她看着我，没再说下去。"
    mao_name "憨子，别闹。"
    show eotw_hospital_mao worried_talk
    with eotw_intro_expression
    mao_name "你先躺着，别乱动啊。"
    show eotw_hospital_mao worried at eotw_intro_bell
    with eotw_intro_move
    "她伸手按了床头的呼叫铃。"
    show eotw_hospital_mao worried_talk
    with eotw_intro_expression
    mao_name "护士姐姐，他醒了，可是..."
    show eotw_hospital_mao worried
    with eotw_intro_expression
    "说到“可是”，她的声音低了下去。"

    window hide
    scene black
    with fade
    window auto show
    "后来我才知道，她叫茂灿星，大家都叫她猫猫。"

    window hide
    scene eotw_hospital room at bg_cover
    with Dissolve(0.55)
    window auto show
    "接下来的几天，我留在医院做检查。"
    "身体已经没什么不舒服，过去的事却只能想起一些零碎的片段。"

    window hide
    scene eotw_hospital_cg soft_smile at eotw_intro_cg_frame
    with Dissolve(0.45)
    pause 0.55
    window auto show
    "猫猫几乎每天都来，带着手机和暑假作业。"
    "作业往往没写几道，本子就被她拿去垫手机了。"

    window hide
    scene eotw_hospital room at bg_cover
    show eotw_hospital_mao gentle at eotw_intro_bedside
    with Dissolve(0.4)
    window auto show
    "她给我讲了不少以前的事，还说我们是青梅竹马。"

    eotw_intro_me "我们从小就认识？"
    show eotw_hospital_mao tease
    with eotw_intro_expression
    mao_name "初中也算小时候嘛。"

    "她说得理直气壮，我也忍不住笑了。"
    show eotw_hospital_mao neutral
    with eotw_intro_expression
    "可她说起的那些事，我还是没什么印象。"

    window hide
    scene eotw_hospital room at bg_cover
    show eotw_hospital_mao happy at eotw_intro_departure
    with Fade(0.22, 0.08, 0.35)
    window auto show
    "八月三十日，我办了出院手续。猫猫帮我收拾东西，"
    "顺手把自己落在床头的作业本也塞进了书包。"
    mao_name "明天学校见啊，憨子。"
    pro_name "嗯，明天见。"

    window hide
    scene black
    with fade
    jump main_0831



label start:
    jump eotw_prologue_hospital

label main_0831:
    $ day_label = "8月31日"
    show screen date_badge
    # [演出] 背景固定，仅通过淡入建立校门场景。
    window hide eotw_0831_window_out
    $ renpy.music.set_volume(1.0, delay=0, channel="music")
    $ bgm_if("audio/bgm/开端.ogg")
    scene bg school_gate at eotw_0831_bg_fixed
    with eotw_0831_opening
    window auto show eotw_0831_window_in

    "八月底的道口城，阳光还是晒得人睁不开眼，但风吹过来却让我感到有点凉意。"
    "校门口陆续有人往里走。我正想跟上，身后却有人喊我。"
    # 声音先从身后传来，程溯认出她时人物才进入视野。
    $ voice_if("audio/voice/mao1.ogg")
    mao_name "憨子！干嘛呢？再磨蹭的话座位都没了！"
    show mao chinpocket_calling_1 at eotw_gate_enter(1297) zorder 15
    with None
    $ voice_if("audio/voice/cheng1.ogg")
    pro_name "猫猫？"
    show mao chinpocket_happy_2 at eotw_gate_pose(1297) zorder 15
    with eotw_gate_expression
    "在医院陪我坐了那么多天，一到学校，猫猫就又闲不住了。"
    "她今天换上了校服，外套敞着，袖子挽到手肘。"
    "猫猫这个外号倒是挺贴切，她见了什么都想凑过去看看。"

    # 报喜：先前倾，再轻轻一跃；笑起来时靠近一点，随后停稳。
    show mao leanforward_happy_2 at eotw_gate_move(1264, 1.02, 0.32) zorder 15
    with eotw_gate_expression
    $ voice_if("audio/voice/mao2.ogg")
    mao_name "告诉你一个好消息！"
    $ voice_if("audio/voice/mao3.ogg")
    mao_name "分班结果出来喽，咱们还是在一个班诶！"
    show mao leanforward_triumphant_3 at eotw_gate_delight(1264, 1.02) zorder 15
    with eotw_gate_expression
    $ voice_if("audio/voice/mao4.ogg")
    mao_name "咱俩连续三年都在一个班，喜提大满贯！"
    show mao leanforward_triumphant_3 at eotw_gate_move(1177, 1.08, 0.44) zorder 15
    with None
    "她凑到我面前，笑得眼睛都眯了起来。"
    "这下至少有个熟人在。"
    "暑假住院以后，我才发现自己忘了不少知识点。"
    "这也太惨了，都高三了，还得拿以前的课本重新学。"
    "刚才一路上都在想这事，见到她倒也没那么慌了。"

    # 小悠也先在画外说话；随后远处挥手、跑近，形成前后距离。
    $ voice_if("audio/voice/zhu1.ogg")
    strange_name "猫猫～你在干嘛啊，我都快饿死了。"
    show mao leanforward_surprised_1 at eotw_gate_move(1406, 1.0, 0.42) zorder 15
    show zhu wavehip_cheerful_2 at eotw_gate_enter(335, -1, 0.78) zorder 10
    with eotw_gate_expression
    "一个女生在不远处冲猫猫挥手，扎着丸子头。"
    "是叫朱小悠吧，我记得住院的时候她也经常来的。"
    show zhu wavehip_cheerful_2 at eotw_gate_run_to(612) zorder 10
    with None
    "她和猫猫从初中就玩在一起，比猫猫还活泼，打着招呼就往这边跑。"
    show mao leanforward_happy_2 at eotw_gate_pose(1406) zorder 15
    with eotw_gate_expression
    "她看看猫猫，又看看我。"

    # 第一轮调侃只让猫猫收住笑容，把慌张留给后面的抢话。
    show zhu wavehip_teasing_1 at eotw_gate_pose(612) zorder 10
    show mao leanforward_hesitant_1 at eotw_gate_move(1427, 1.0, 0.24) zorder 15
    with eotw_gate_expression
    $ voice_if("audio/voice/zhu2.ogg")
    zhu_name "哦吼？我说呢，一眨眼猫猫就没了，原来在“人机哥”这儿啊。"

    "住院期间猫猫给我讲过她的故事。"
    "她们两个以前在一个班，没少一起惹事，后来校长干脆把她调去了别班。"
    "至于“人机哥”这个外号，主要是因为我不会安慰人。"
    "别人一给我抱怨，我就像人机一样提供解决方案。"
    "其次则是由于..."
    "超忆症..."
    "只要看过一遍，我就能记住，连细节都不会忘。"
    "都说超忆症有什么副作用，但我现在都没有感觉到。"

    # 小悠再近一点起哄；猫猫的抢话用更短的差分切换。
    show zhu handonhip_grin_3 at eotw_gate_move(656, 1.03, 0.30) zorder 10
    with eotw_gate_expression
    $ voice_if("audio/voice/zhu3.ogg")
    zhu_name "真好啊，我也想和“人机哥”这么熟呢，某人是不是要..."
    show mao leanforward_panic_1 at eotw_gate_startle(1427) zorder 20
    with eotw_gate_snap
    $ voice_if("audio/voice/mao5.ogg")
    mao_name "打住打住，我先溜啦！别忘了待会儿教室集合哈！"
    show mao leanforward_panic_1 at eotw_gate_intercept(1014) zorder 20
    show zhu handonhip_comic_pout_3 at eotw_gate_startle(656, 1.03) zorder 10
    with eotw_gate_snap
    pause 0.25
    # 贴近只是短暂动作，马上一起退场，不把重叠立绘留在画面上读长句。
    show mao leanforward_panic_1 at eotw_gate_depart(-420, 0.98) zorder 20
    show zhu handonhip_comic_pout_3 at eotw_gate_depart(-760, 1.0) zorder 10
    with None
    "猫猫眼疾手快地捂住朱小悠的嘴，把人半推半拽地拖进校门。"
    window hide eotw_gate_window_out
    hide mao
    hide zhu
    with None
    pause 0.30
    window auto show eotw_gate_window_in
    "等她们走进人群，我才收回视线，低头看了眼手表。"

    # 热闹过去后只留固定空镜，音乐缓缓转入独处的段落。
    "十二点了。"

    "学校只要求下午到班报到，我也就没急着去那么早。"
    "分班表上午九点就贴出来了，到这个时候公告栏前的人就只有几个。"
 

    "猫猫说我们还是同班，不过其他同学是谁，我还不知道。"

    "我走到公告栏前，在高三（2）班的名单里找到了自己的名字。"
    "同一张表上还有沈照月、纪明烛。名字都有点眼熟，却想不起来长什么样。"

    "真要有人过来打招呼，该怎么办？"

    "我来回看着名单，小声念着上面的名字，看看能不能想起来什么。"
    "看了半天，还是感觉没什么印象..."
    "以后还是不要生病吧，失忆还是太麻烦了。"
    "旁边忽然有人凑了过来。"
    # 初遇：声音先到，抬头才看见她。入画只是视线转向，不演成她又走了一步。
    $ voice_if("audio/voice/ji1.ogg")
    ji_name "你把这张表当小说看呢？"
    $ voice_if("audio/voice/cheng2.ogg")
    pro_name "啊？"
    show ji armscrossed_gentle_1 at eotw_ji_intro_pose(1280) zorder 15
    with eotw_ji_intro_reveal
    "我转过头去。"
    "她校服拉链拉到下巴，扎着高马尾，发梢有些乱。一双红棕色的眼睛正看着我。"
    "听她这语气，我们以前认识？"
    "不会又是我认不出来的熟人吧？"
    "我看了看她，还是没什么印象。"
    "但她好像还在等着我回答，我只好先接她的话。"

    pro_name "没，我就看看班里都有谁。"
    # 这一小段都是同一个轻松的打趣。允许笑口跨过短应答，不逐句开合。
    show ji armscrossed_teasing_1
    with eotw_ji_intro_expression
    $ voice_if("audio/voice/ji2.ogg")
    ji_name "你已经从上往下看了三遍了。"
    $ voice_if("audio/voice/ji3.ogg")
    ji_name "你是高三（2）班的，对吧？"
    $ voice_if("audio/voice/cheng4.ogg")
    pro_name "你怎么知道？"
    show ji armscrossed_laugh_2
    with eotw_ji_intro_expression
    
    $ voice_if("audio/voice/ji4.ogg")
    ji_name "你刚才都把自己的名字念出来了，还怪认真的。"
    "我赶紧闭了嘴。原来刚才念得那么响。"
    show ji armscrossed_teasing_1
    with eotw_ji_intro_expression
    $ voice_if("audio/voice/ji5.ogg")
    ji_name "分班名单而已，有必要那么认真吗，还是说你想背出来？"
    $ voice_if("audio/voice/cheng5.ogg")
    pro_name "就有几个名字没什么印象，多看了一会儿。"

    # 听见“熟人”才收住笑；停顿在语音前，不让将来的配音抢在反应前响。
    show ji armscrossed_talk_worried_1
    with eotw_ji_intro_soft
    pause 0.22
    $ voice_if("audio/voice/ji6.ogg")
    ji_name "这样啊..."
    # 主动接住尴尬。身体姿势只在原位淡化，人物尺度不变。
    show ji chinside_talk_calm_1 at eotw_ji_intro_pose(1280) zorder 15
    with eotw_ji_intro_soft
    $ voice_if("audio/voice/ji7.ogg")
    ji_name "我叫纪明烛，也在（2）班。"
    show ji chinside_happy_1
    with eotw_ji_intro_expression
    $ voice_if("audio/voice/cheng6.ogg")
    pro_name "啊，我是程溯。"
    show ji chinside_talk_closed_smile_1
    with eotw_ji_intro_expression
    $ voice_if("audio/voice/ji8.ogg")
    ji_name "嗯。"

    # 手机交接由文字和短暂的申请卡交代，不拿整张托腮立绘模拟伸手。
    show ji chinside_talk_calm_1
    with eotw_ji_intro_expression
    $ voice_if("audio/voice/ji9.ogg")
    ji_name "手机借我一下。"
    "我还没明白她要干什么，已经把手机递了过去。"
    
    "她低头点了几下，又拿出自己的手机扫了码。"
    show screen eotw_ji_intro_friend
    "我接过她递回来的手机，屏幕上已经多了一条好友申请。"
    show ji chinside_laugh_2
    with eotw_ji_intro_expression
    $ voice_if("audio/voice/ji10.ogg")
    ji_name "加你好友了。"
    $ voice_if("audio/voice/cheng7.ogg")
    pro_name "诶？"
    # 视线从手机回到她。这里留一点余地，让这句话成为第一次关系落点。
    hide screen eotw_ji_intro_friend
    with eotw_ji_intro_phone_out
    show ji chinside_reassuring_1
    with eotw_ji_intro_soft
    pause 0.18


    ji_name "这样就不会再忘掉了吧。"
    show ji chinside_reassuring_1 at eotw_gate_delight(1280) zorder 15
    
    $ voice_if("audio/voice/ji11.ogg")
    ji_name "万一你在学校迷路，或者忘了教室在哪，问我就行。"

    # 谜语仍是平静的一句话，不加压黑、故障或突然逼近。
    show ji chinside_talk_calm_1
    with eotw_ji_intro_soft
    $ voice_if("audio/voice/ji12.ogg")
    ji_name "我们都是迷路的羔羊，可问题是，连牧羊人也不记得回家的路了。"
    show ji chinside_neutral_1
    with eotw_ji_intro_expression
    "没听明白她在说什么，但还是像模像样地回一下吧..."
    $ voice_if("audio/voice/cheng8.ogg")
    pro_name "那太感谢了...不过我得先回班，占个好座位。"
    # 本次只见正面／侧面。背部图案留给后面夜谈的“我才看见”。
    show ji chinside_cheerful_1
    with eotw_ji_intro_expression
    $ voice_if("audio/voice/ji13.ogg")
    ji_name "走吧，我带你回班。"
    show ji at eotw_ji_intro_lead(1160)
    with None
    "她抬抬下巴，让我跟上。"

    window hide eotw_ji_intro_window_out
    scene bg corridor_day at eotw_0831_bg_fixed
    show ji chinside_neutral_1 at eotw_ji_intro_pose(1160) zorder 15
    with eotw_ji_intro_travel
    window auto show eotw_ji_intro_window_in
    "跟着她走进教学楼，我还在想刚才那张名单。"


    "程溯。"

    "我在心里又念了一遍，竟觉得有些陌生。"
    show ji chinside_talk_calm_1
    with eotw_ji_intro_expression

    ji_name "程溯？"

    pro_name "...嗯？"

    "我抬起头。她已经停下脚步，正回头看我。"

    "她张了张嘴，却没有马上说话。"


    pro_name "怎么了？"
    show ji chinside_confident_1_non
    with eotw_ji_intro_expression
    show ji chinside_awkward_1
    with eotw_ji_intro_expression

    ji_name "...没什么。走这边。"

    "我没再问她刚才想说什么，跟着她往前走。"

    "走到楼梯口，她停了下来。"
    show ji chinside_talk_calm_1
    with eotw_ji_intro_soft
    $ voice_if("audio/voice/ji15.ogg")
    ji_name "最里面就是2班，走到头就能看见。"
    show ji chinside_cheerful_1
    with eotw_ji_intro_expression
    $ voice_if("audio/voice/ji16.ogg")
    ji_name "我现在还不想回班上，待会儿见。"
    # 只演离开身边的短短一步，随后省略转身上楼；不把正面图横拖过整幅楼梯。
    show ji chinside_happy_1 at eotw_ji_intro_leave(1160) zorder 15
    with None
    "她摆摆手，转身上了另一边的楼梯。"
    window hide eotw_ji_intro_window_out
    hide ji
    hide screen eotw_ji_intro_friend
    with None
    pause 0.32
    window auto show eotw_ji_intro_window_in
    "我在原地站了一会儿，才沿着走廊走到尽头，看见了“高三（2）班”的门牌。"

    # [演出续接] 固定背景，继续至晚自习结束、准备出门透气。

    window hide eotw_0831_window_out
    scene bg classroom_day at eotw_0831_bg_fixed
    with eotw_0831_scene
    window auto show eotw_0831_window_in
    # 教室：以情绪段落换表情，不在每次停说话时切闭嘴。
    # 普通睁眼图保留高光；笑眼和收作业的漫画惊吓是明确的情绪例外。
    # 2026-10-19 教室初聚：陌生的空教室 → 熟人占座 → 作业危机 → 三人结盟。
    "我吸了口气，走进教室找了个空位坐下。"
    "前后几个同学都有些眼熟。我挑了个最眼熟的，想打声招呼。……他叫什么来着？"
    "旁边的座位是空的，应该能过得很轻松吧。"
    "……我松哪门子气。人还没来齐呢。"
    # 先从旁边听到熟悉的招呼；下一句才把视线转过去。
    $ voice_if("audio/voice/mao6.ogg")
    mao_name "诶，憨子！这么早就来班里报到了？"
    show mao handsonhips_cheerful_1 at eotw_classroom_intro_pose(1320, 1.06) zorder 15
    with eotw_classroom_intro_pose_change
    mao_name "刚刚还在校门口发呆呢，居然比我还快。"
    $ voice_if("audio/voice/cheng10.ogg")
    pro_name "你吃饭去了，我比你早不是正常吗？"
    # 先在原位换前倾姿势；随后并桌，缩短交谈距离。
    show mao leanforward_happy_1 at eotw_classroom_intro_pose(1320) zorder 15
    with eotw_classroom_intro_pose_change
    show mao at eotw_classroom_intro_join_desks
    "她伸手抓住桌沿，把我的课桌和旁边那张并到了一起。"
    show mao leanforward_confident_2
    with eotw_classroom_intro_expression
    $ voice_if("audio/voice/mao8.ogg")
    mao_name "这样就没人能抢走本姑娘的位置了。"
    # 去讲台签名时让视线离开同桌，留出观察全班的空景。
    hide mao
    with eotw_classroom_intro_look
    "我看了眼时间，已经下午一点了。"

    "我和猫猫到讲台前签到时，发现点名册上大多数名字都已经打了勾。"

    "教室里却没坐几个人，估计不少人签完到就出去了。"

    "留下的人三三两两坐在一起，聊得正热闹。"
    # 签到回来，借作业的话是在刚才并好的桌边说的。
    show mao leanforward_hesitant_1 at eotw_classroom_intro_pose(1200) zorder 15
    with eotw_classroom_intro_pose_change 
    $ voice_if("audio/voice/mao9.ogg")
    mao_name "还有个事...你带暑假作业了吗？"
    $ voice_if("audio/voice/cheng11.ogg")
    pro_name "肯定带了啊，难道你...？"
    show mao leanforward_cheerful_2 at eotw_gate_delight(1200) zorder 15
    with eotw_classroom_intro_expression
    $ voice_if("audio/voice/mao10.ogg")
    mao_name "谁让你生病我得天天来医院陪你嘛，一忙就...就来不及写了。借我对答案！快快快！"
    $ voice_if("audio/voice/cheng12.ogg")
    pro_name "对答案...明明是抄作业吧。高三了你还说这种话..."
    pro_name "给你，别被牢班逮着。"
    show mao leanforward_happy_4
    with eotw_classroom_intro_expression
    $ voice_if("audio/voice/mao11.ogg")
    mao_name "谢啦谢啦，明天给你买早餐。"
    # 笑眼落回作业本；小开口配合念公式，不一直挂着大笑。
    show mao leanforward_curious_2
    with eotw_classroom_intro_expression
    "猫猫翻开我的作业本，一边抄一边小声念公式。"
    # 程溯低头做自己的卷子，暂时不盯着同桌。
    hide mao
    with eotw_classroom_intro_look
    "我拿出旧卷子，先从不记得的题做起。"
    # 午后省略一次时间；背景固定，避免把学习演成移动镜头。
    window hide eotw_classroom_intro_window_out
    with eotw_0831_time
    window auto show eotw_classroom_intro_window_in
    "重新学过的东西很快就能记住"
    "我翻了几份卷子，抬头时已经五点半了。"
    show mao leanforward_worried_2 at eotw_classroom_intro_pose(1200) zorder 15
    with eotw_classroom_intro_pose_change
    "门口响起了脚步声。猫猫立刻住了嘴，教室里也安静下来。"
    # 转向讲台，老师单独占据画面；不与近旁同桌并排站立。
    hide mao
    show laoban at eotw_classroom_intro_pose(960) zorder 10
    with eotw_classroom_intro_look
    $ voice_if("audio/voice/ban1.ogg")
    ban_name "说，继续说，我从办公室听到的都是咱班的声音！"
    $ voice_if("audio/voice/ban2.ogg")
    ban_name "高三了，该收收心了，你们还想不想考大学了？"
    $ voice_if("audio/voice/ban3.ogg")
    ban_name "先检查暑假作业，全部放到桌子右上角。"
    # 上一句已经宣布收作业，这时才看到猫猫的漫画惊吓。
    # 老师仍在继续训话，画面留给听话人的反应。
    hide laoban
    show mao leanforward_blank_horrified_4 at eotw_classroom_intro_pose(1200) zorder 15
    with eotw_classroom_intro_reaction

    # 表情切换完成后，开始小幅发抖。
    show mao zorder 15:
        eotw_classroom_intro_pose(1200)
        linear 0.04 xoffset -3
        linear 0.08 xoffset 3
        linear 0.04 xoffset -3
        linear 0.08 xoffset 3
        linear 0.04 xoffset 0

    $ voice_if("audio/voice/ban4.ogg")
    ban_name "至于没写的，全部给我站起来！"

    "教室里立刻响起翻书的声音，没有人敢说话。"

    # 换成求救表情，同时停止发抖、恢复原位。
    show mao leanforward_distressed_1 at eotw_classroom_intro_pose(1200) zorder 15
    with eotw_classroom_intro_expression

    $ voice_if("audio/voice/mao12.ogg")
    mao_name "完了完了，这咋办啊..."
    $ voice_if("audio/voice/cheng13.ogg")
    pro_name "写多少交多少吧，先把牢班这里糊弄过去。"
    # 老师已经走到这一排，两人停止耳语，视线转回收本子的老师。
    hide mao
    show laoban at eotw_classroom_intro_pose(960) zorder 10
    with eotw_classroom_intro_look
    "班主任沿着过道收作业，猫猫看着他越走越近，把本子往桌角挪了挪。"
    "幸好他只翻了几下，皱着眉把本子收走了。"
    $ voice_if("audio/voice/ban6.ogg")
    ban_name "有不会的题就来问，空着不写可不行。"
    $ voice_if("audio/voice/ban7.ogg")
    ban_name "作业没完成的，自己心里有数。"
    $ voice_if("audio/voice/ban8.ogg")
    ban_name "作业我一个个检查，没写完的来我办公室！"
    # 铃响、老师走开，先留一小段松下来的空景，再听猫猫开口。
    window hide eotw_classroom_intro_window_out
    hide laoban
    with eotw_classroom_intro_look
    pause 0.18
    window auto show eotw_classroom_intro_window_in
    "下课铃响了，这才有人小声说起话来。"
    show mao leanforward_worried_1 at eotw_classroom_intro_pose(1200) zorder 15
    with eotw_classroom_intro_pose_change
    $ voice_if("audio/voice/mao13.ogg")
    mao_name "憨子，我是不是凉了？"
    show mao at eotw_classroom_intro_slump
    "猫猫趴在桌上，侧着脸眼巴巴地看着我。"
    $ voice_if("audio/voice/cheng14.ogg")
    pro_name "应该不会...但牢班看起来今天确实心情不太好。"
    show mao leanforward_panic_1
    with eotw_classroom_intro_expression
    $ voice_if("audio/voice/mao14.ogg")
    mao_name "呜呜呜咋办啊，你得帮我想个办法，要是被请家长我就不活了啊。"
    $ voice_if("audio/voice/cheng15.ogg")
    pro_name "你先别急，又不是没办法。"
    show mao leanforward_pleading_2
    with eotw_classroom_intro_expression
    $ voice_if("audio/voice/mao15.ogg")
    mao_name "你说你说，你说啥我都听。"
    # “有办法”才让她坐起来；到达原位后停住，不持续晃动。
    show mao at eotw_classroom_intro_sit_up
    "猫猫一下坐起来，抓住我的手。"
    # 沈照月先在画外开口，下一句才把她纳入三人对话。
    $ voice_if("audio/voice/shen1.ogg")
    shen_name "那个，打扰一下..."
    show shen armholdangle_gentle_1 at eotw_classroom_intro_pose(550) zorder 10
    with eotw_classroom_intro_pose_change
    $ voice_if("audio/voice/shen3.ogg")
    shen_name "我刚刚听见一点...如果有需要的话，我也可以帮忙。"
    show mao leanforward_panic_1
    with eotw_classroom_intro_expression
    $ voice_if("audio/voice/mao17.ogg")
    mao_name "月妈你太好了！但已经要寄了。"
    mao_name "我估计活不过今晚。"
    show shen armholdangle_surprised_1
    with eotw_classroom_intro_expression
    $ voice_if("audio/voice/shen5.ogg")
    shen_name "诶？有那么严重吗..."
    $ voice_if("audio/voice/cheng17.ogg")
    pro_name "哪有那么夸张。"
    pro_name "...其实是暑假作业没写完。"
    # 把话题拉回正事时才收起夸张表情，音乐从这里恢复。
    show mao leanforward_neutral_1
    show shen armholdangle_serious_2
    with eotw_classroom_intro_expression
    $ voice_if("audio/voice/cheng18.ogg")
    pro_name "我有一计。"
    $ voice_if("audio/voice/cheng19.ogg")
    pro_name "一会我找个机会去办公室那边，把牢班从办公室支开。"
    $ voice_if("audio/voice/cheng20.ogg")
    pro_name "趁老师不在，猫猫进去把自己的作业本拿出来，补完再放回去。"
    # 先在原来的前倾姿势上恢复笑容，把起身的干劲留给分工敲定。
    show mao leanforward_confident_2
    with eotw_classroom_intro_expression
    $ voice_if("audio/voice/mao18.ogg")
    mao_name "好主意！我赞同！"
    show shen armholdangle_surprised_1
    with eotw_classroom_intro_expression
    $ voice_if("audio/voice/shen6.ogg")
    shen_name "但万一有其他老师怎么办？"
    shen_name "有什么我能帮忙的吗？"
    $ voice_if("audio/voice/cheng21.ogg")
    pro_name "要不然这样，你和老师熟一点，就假装去问卷子的事，把人引到走廊上聊两句。"
    # 一次眯眼微笑表示答应；保留温和的余韵，不逐句开合嘴。
    show shen armholdangle_relieved_1
    with eotw_classroom_intro_expression
    $ voice_if("audio/voice/shen8.ogg")
    shen_name "如果只是拖一会儿时间，我应该可以做到。"
    # 看向办公室时重新睁眼；保持同一姿势和温和表情。
    show shen armholdangle_gentle_1
    with eotw_classroom_intro_expression
    "她看了看办公室的方向，小声应了下来。"
    # 商量妥当才叉腰恢复精神，原位换姿势后轻轻弹起两下。
    show mao handsonhips_taunting_2 at eotw_classroom_intro_pose(1200, 1.06) zorder 15
    with eotw_classroom_intro_pose_change
    show mao at eotw_classroom_intro_excited
    $ voice_if("audio/voice/mao19.ogg")
    mao_name "那就这么定啦！月妈负责吸引注意，我负责潜入，憨子负责指挥！"
    # 延续最后表情淡出；不在退场瞬间切回旧姿势或无高光版本。
    hide mao
    hide shen
    with eotw_0831_soft

    # 取回作业：先在门外敲门，老师应声后才进入办公室。
    window hide eotw_retrieval_window_out
    $ bgm_if("audio/bgm/猫的游戏.ogg")
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_retrieval_travel
    window auto show eotw_retrieval_window_in
    "到了办公室门口，我在心里把要说的话过了一遍，才抬手敲门。"
    # “进来”从办公室里传出，此时不提前显示室内和老师。
    $ voice_if("audio/voice/ban9.ogg")
   
    ban_name "进来。"

    window hide eotw_retrieval_window_out

    scene bg office_day at eotw_0831_bg_fixed
    show laoban at eotw_retrieval_pose(960) zorder 10

    with MultipleTransition([
        False,
        CropMove(0.2, "wiperight"),
        Solid("#000"),
        Pause(0.12),
        Solid("#000"),
        Dissolve(0.45),
        True
    ])

    window auto show eotw_retrieval_window_in

    "办公室里只有班主任和语文老师，其他老师大概都去吃饭了。"
    $ voice_if("audio/voice/cheng22.ogg")
    pro_name "老师，我要举报！厕所里有人抽烟，熏得我脑袋嗡嗡的。"
    "其实我只是猜的。不过这个点去厕所，多半能撞上抽烟的。"
    "要是老师真逮着了，也算替我出了口气。我一直受不了那股烟味。"
    $ voice_if("audio/voice/ban10.ogg")
    ban_name "又抽？我说了多少回了，这帮小兔崽子把学校当什么了！"
    $ voice_if("audio/voice/ban11.ogg")
    ban_name "走，带我去看看是谁。"
    $ voice_if("audio/voice/cheng24.ogg")
    pro_name "好，老师一定要严查！我这就带路，再晚一会儿他们就散了。"
    "我把声音抬高，又朝走廊看了一眼，希望猫猫听见了。"
    # 老师真的动身时才朝门口退场；不是靠换表情让整张立绘来回晃。
    show laoban at eotw_retrieval_teacher_leave
    "班主任抓起钥匙就往外走，门都没关紧。"
    window hide eotw_retrieval_window_out
    scene bg corridor_day at eotw_0831_bg_fixed
    show laoban at eotw_retrieval_pose(960) zorder 10
    with eotw_retrieval_travel
    window auto show eotw_retrieval_window_in
    "快到厕所时，我放慢脚步，叫住班主任。"
    $ voice_if("audio/voice/cheng25.ogg")
    pro_name "老师，我就不跟进去了吧...要是他们知道是我举报的，我怕会被报复。"
    # 他提到程溯的身体时，收掉行动中的音乐，让关照这几句落下来。
    $ voice_if("audio/voice/ban12.ogg")
    ban_name "放心，老师会保护你的，你身体刚好，有困难就找老师。"
    $ voice_if("audio/voice/ban13.ogg")
    ban_name "记得有不舒服就跟我说，你可是咱班重点保护对象。"
    # 视线离开老师，留走廊空景承接这段私人回想。
    hide laoban
    with eotw_retrieval_soft
    pause 0.18
    "班主任一直很照顾我，住院以后也没少替我操心。"

    "听他这么说，我反倒有点心虚。"

    "可猫猫还在等我。"

    "刚醒来那会儿，我连她的名字都叫不出来。她还是几乎天天来陪我，跟我讲我们以前的事。"

    "她讲了那么多，我到现在却还是想不起来，总觉得有点过意不去。"

    "这回至少得帮她把作业拿回来。"
    # 收住回想，转身返回办公室方向。
    window hide eotw_retrieval_window_out
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_retrieval_turn
    window auto show eotw_retrieval_window_in
    "等班主任进了厕所，我转身往回走。"
    # 先有墙后的声音，再看到从拐角探出来的猫猫。
    $ voice_if("audio/voice/mao20.ogg")
    mao_name "憨子！安全了吗？"
    show eotw_retrieval_corner at eotw_retrieval_corner_position zorder 20
    show mao leanforward_worried_1 at eotw_retrieval_peek zorder 15
    "猫猫从拐角探出头，又往我身后看了看。"
    $ voice_if("audio/voice/cheng26.ogg")
    pro_name "暂时没人，月妈那边拖住别的老师了，我们动作快点。"
    # 进办公室时 scene 同时清理墙角遮挡；猫猫留在桌边找本子。
    window hide eotw_retrieval_window_out

    scene bg office_day at eotw_0831_bg_fixed
    show mao leanforward_worried_2 at eotw_retrieval_pose(1320) zorder 15

    with MultipleTransition([
        False,
        CropMove(0.2, "wiperight"),
        Solid("#000"),
        Pause(0.12),
        Solid("#000"),
        Dissolve(0.45),
        True
    ])

    window auto show eotw_retrieval_window_in
    "她的作业本倒好认，封面涂得花花绿绿。"
    "画了这么多，里面的题怎么就不肯多写两道？"
    # 找到目标才亮起笑容，原姿势轻抬一下，随即停稳。
    show mao leanforward_happy_2
    with eotw_retrieval_expression
    show mao at eotw_retrieval_found
    $ voice_if("audio/voice/mao21.ogg")
    mao_name "找到了找到了！我的作业！"
    $ voice_if("audio/voice/cheng27.ogg")
    pro_name "快快快，先撤！"
    # 上一句“先撤”说完才动；短步淡出后快速切到门外。
    window hide eotw_retrieval_window_out
    show mao at eotw_retrieval_mao_leave
    pause 0.28
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_retrieval_escape
    pause 0.12
    window auto show eotw_retrieval_window_in
    "出了办公室，我才敢好好喘口气。猫猫抱着本子，头也不回地往教室走。"
    # 回到安全的教室，才换回放松的插兜站姿。
    window hide eotw_retrieval_window_out
    scene bg classroom_day at eotw_0831_bg_fixed
    show mao chinpocket_apologetic_2 at eotw_retrieval_pose(1320) zorder 15
    with eotw_retrieval_travel
    window auto show eotw_retrieval_window_in
    $ voice_if("audio/voice/mao22.ogg")
    mao_name "呼，这要是被逮到，肯定得写检讨。"
    # 眉毛松下来，但眼形与瞳孔位置不变。
    show mao chinpocket_happy_2
    with eotw_retrieval_expression
    $ voice_if("audio/voice/mao23.ogg")
    mao_name "差点吓死我，还好潜入行动顺利完成！"
    $ voice_if("audio/voice/cheng28.ogg")
    pro_name "你要是暑假老老实实写完，就不用上演潜入行动了。"
    # 笑着耍赖，正常眯眼笑；不选漫画死鱼眼，也不把整个人放倒。
    show mao chinpocket_laugh_1 at eotw_gate_delight(1320) zorder 15
    with eotw_retrieval_expression
    $ voice_if("audio/voice/mao24.ogg")
    mao_name "略略略，你再说我就当场躺地上装死。"
    "她冲我做了个鬼脸，我也没绷住。"
    $ voice_if("audio/voice/cheng29.ogg")
    pro_name "好好好，说不过你，赶紧补完作业吧。"
    # 旁白说坐回位置时才换前倾，原位淡化，保持脸部大小。
    show mao leanforward_curious_2 at eotw_retrieval_pose(1320) zorder 15
    with eotw_retrieval_pose_change
    "一回座位，猫猫就摊开本子，催我快点。"
    # 上课铃使打闹停下；音乐收住，留教室空景接下一段晚自习。
    hide mao
    with eotw_retrieval_soft
    "上课铃响了，教室里慢慢安静下来。"
    # 晚自习：承接上课铃的空景，先落到安静抄题的状态。
    window hide eotw_earphone_window_out
    scene bg classroom_night at eotw_0831_bg_fixed
    with eotw_earphone_time
    window auto show eotw_earphone_window_in
    "我把自己的本子往前推，帮她抄剩下的题。"
    "这些题我住院的时候就做完了。"
    "那会儿猫猫坐在旁边打游戏，也不知道顺手写两页。"
    # 最初的记忆空缺只停半拍，稍后耳机里的旋律再把它勾起来。
    pause 0.18
    "可再往前想，住院之前的事还是接不上。"
    # 她开口挑字迹，才从本子上抬眼；沿用前段脸部大小。
    show mao leanforward_confident_2 at eotw_earphone_pose() zorder 15
    with eotw_earphone_look
    $ voice_if("audio/voice/mao25.ogg")
    mao_name "咦~憨子你的字能不能写好看一点，一看就不是我写的。"
    $ voice_if("audio/voice/cheng30.ogg")
    pro_name "要求还挺多，你要是嫌丑就自己来抄。"
    # 递出耳机进入完整CG，清掉旧立绘；先让玩家看清两人和耳机。
    window hide eotw_earphone_window_out

    # 沿用晚自习教室，同时清掉之前的立绘。
    scene bg classroom_night at eotw_0831_bg_fixed
    $ bgm_if("audio/bgm/梦幻曲.ogg")
    show cg 0831mao1 at eotw_earphone_cg zorder 10
    with eotw_earphone_cg_reveal

    pause 0.18
    window auto show eotw_earphone_window_in
    $ voice_if("audio/voice/mao26.ogg")
    mao_name "不~行~，不过嘛我有个能让你字好看的方法，来把这个戴上。"
    # 这句已把耳机戴上，不能还举着耳机持续几句。
    show cg 0831mao2 at eotw_earphone_cg zorder 10
    with eotw_earphone_cg_action
    "她从口袋里拿出一只耳机，塞进我耳朵。"
    "猫猫说，第一天晚自习班主任要去开会，只有班长看着。"
    "我往讲台看了看，班长正低头写题，应该没注意这边。"
    # 耳机里的前奏此刻才进入；前面的教室与记忆空缺保持安静。
    pause 0.22
    "前奏刚响，我就觉得熟悉。"
    # 画面停在当下，只压低音乐和留白，表示注意力转向记忆。
    # set_volume只调通道比例，不改变玩家的音乐音量设置，且支持存档/回退。
    pause 0.22
    "我忽然想起一段画面。夜里，一部碎了半边屏幕的手机，有人把一只耳机塞给我。"
    pause 0.18
    "和我一起听歌的是谁呢？……想了半天，倒是把那块碎屏记得更清楚了。"
    # 猫猫的话把思绪带回眼前；相同构图中开口，音乐自然恢复。
    show cg 0831mao3 at eotw_earphone_cg zorder 10
    with eotw_earphone_expression
    $ voice_if("audio/voice/mao27.ogg")
    mao_name "听到了吗？这是咱初中一起追番那会放的片头曲。"
    $ voice_if("audio/voice/mao28.ogg")
    mao_name "现在咱俩意念合一，你写出来的字说不定就像我写的一样好看。"
    $ voice_if("audio/voice/cheng31.ogg")
    pro_name "音乐还能有这功能？"
    $ voice_if("audio/voice/mao29.ogg")
    mao_name "当然！歌好听，心情就好，心情一好字就好看了嘛。"
    $ voice_if("audio/voice/cheng32.ogg")
    pro_name "那我以前字丑，全怪心情不好？行吧，你开心就好。"
    # 玩笑告一段落才低头抄题；CG保持固定位置，不逐句来回切。
    show cg 0831mao4 at eotw_earphone_cg zorder 10
    with eotw_earphone_cg_action
    "耳机里还在放歌，我和猫猫低头接着抄。"
    # 被提到拖延症时，视线仍在本子上，只收起笑容。
    show cg 0831mao5 at eotw_earphone_cg zorder 10
    with eotw_earphone_expression
    $ voice_if("audio/voice/cheng33.ogg")
    pro_name "话说回来，你拖延症什么时候打算治？"
    # 反驳时抬头看程溯，开口差分对应实际说话。
    show cg 0831mao3 at eotw_earphone_cg zorder 10
    with eotw_earphone_cg_action
    $ voice_if("audio/voice/mao30.ogg")
    mao_name "才没有拖延症，是情况所迫！再说了，要不是你住院，我早写完了。"
    $ voice_if("audio/voice/cheng34.ogg")
    pro_name "行行行，我的错，好了吧。"
    # 他替她补漏题，重新低头，接下来的省略仍沿用这张画面。
    show cg 0831mao4 at eotw_earphone_cg zorder 10
    with eotw_earphone_cg_action
    "我没再跟她争，低头把她漏抄的那一行补了上去。"
    window hide eotw_earphone_window_out
    with eotw_earphone_ellipsis
    window auto show eotw_earphone_window_in
    "写到最后几道大题，手腕已经有点酸了。"
    # 下课从两人的小世界回到教室；scene同时清掉CG与底衬。
    window hide eotw_earphone_window_out
    scene bg classroom_night at eotw_0831_bg_fixed
    with eotw_earphone_cg_reveal
    pause 0.12
    window auto show eotw_earphone_window_in
    "刚放下笔，晚自习的下课铃就响了。"
    # 抄完的欢呼只有一次轻抬，下一句便回到固定基准。
    show mao leanforward_happy_4 at eotw_earphone_pose() zorder 15
    with eotw_earphone_look
    show mao at eotw_earphone_relief
    $ voice_if("audio/voice/mao31.ogg")
    mao_name "哦耶，活下来了！手都快抄断了。"
    $ voice_if("audio/voice/cheng35.ogg")
    pro_name "谁不是呢，下次还是老老实实提前写完吧。"
    # “下次”脱口而出后，留一点时间察觉熟悉的相处习惯。
    pause 0.18
    "话一出口，我才反应过来，明年暑假我们都毕业了。"
    "以前大概也没少这么催她吧，刚才想都没想就说了出来。"
    # 她认真接下这句约定才睁眼，保持前倾姿势与固定视线。
    show mao leanforward_happy_2
    with eotw_earphone_expression
    $ voice_if("audio/voice/mao32.ogg")
    mao_name "那必须提前写完，到时候你监督我。"
    $ voice_if("audio/voice/mao33.ogg")
    mao_name "助我一臂之力，改掉拖延症。"
    $ voice_if("audio/voice/cheng36.ogg")
    pro_name "好好好，别第二天拖延症又犯了。"
    # 商量归还：收住上一段的笑意，沿用相同位置、大小与音乐。
    show mao leanforward_hesitant_1 at eotw_return_pose(1320) zorder 15
    with eotw_return_expression
    $ voice_if("audio/voice/cheng37.ogg")
    pro_name "一会儿找个空档，把作业本偷偷塞回牢班办公室就行。"
    $ voice_if("audio/voice/cheng38.ogg")
    pro_name "只是...找啥理由把牢班再支出去一次呢？"
    $ voice_if("audio/voice/cheng39.ogg")
    pro_name "反正我是没招了。"
    # 程溯一时没主意，稍停后让后排的沈照月进入注意中心。
    pause 0.18
    show shen armholdfront_speaking_1 at eotw_return_pose(550) zorder 10
    with eotw_return_look
    "沈照月坐在后排，小心翼翼地开口。"
    $ voice_if("audio/voice/shen9.ogg")
    shen_name "要不...还是我去吧，刚好我有几道题想问老师。"
    # 从试探着开口到主动接下任务，用同一姿势的闭眼微笑。
    show shen armholdfront_speaking_4
    with eotw_return_expression
    $ voice_if("audio/voice/shen10.ogg")
    shen_name "你们趁这个时间放回去就好，我来拖住他。"
    # 兴奋有一次轻抬；后面的感谢不再重复弹动。
    show mao leanforward_happy_4
    with eotw_return_expression
    show mao at eotw_return_thanks
    $ voice_if("audio/voice/mao34.ogg")
    mao_name "月妈你也太靠谱了吧！明天请你吃小蛋糕！"
    # 现有素材没有拥抱动作：短暗场略去接触，落在松手后的反应。
    # 姿势先在原位淡换完成，再让沈照月对应正文轻轻挪开一步。
    window hide eotw_return_window_out
    show mao chinpocket_happy_2 at eotw_return_pose(1320) zorder 15
    show shen armholdangle_apologetic_2 at eotw_return_pose(550) zorder 10
    with eotw_return_hug_gap
    show shen at eotw_return_shy_step
    window auto show eotw_return_window_in
    "猫猫一把抱住沈照月。沈照月愣了一下，等她松手，红着脸往旁边挪了挪。"
    # 分头行动：压低同一首音乐，快速交代走廊上的两人。
    window hide eotw_return_window_out
    scene bg corridor_night at eotw_0831_bg_fixed
    show shen armholdangle_gentle_1 at eotw_return_pose(550) zorder 10
    show laoban at eotw_return_pose(1320) zorder 10
    with eotw_return_cut
    window auto show eotw_return_window_in
    "沈照月抱着练习册去问问题，在走廊上叫住了班主任。"
    # 空办公室的桌面就是归还目标；用短切景交代行动，不摆站姿假装放本子。
    window hide eotw_retrieval_window_out

    scene bg office_day at eotw_0831_bg_fixed


    with MultipleTransition([
        False,
        CropMove(0.2, "wiperight"),
        Solid("#000"),
        Pause(0.12),
        Solid("#000"),
        Dissolve(0.45),
        True
    ])

    window auto show eotw_retrieval_window_in

    "我和猫猫趁机钻进办公室，把那本作业本放回了原处。"
    # 回班才重新松口气；猫猫使用实际开口的小笑，沈照月安静留在一旁。
    window hide eotw_return_window_out
    scene bg classroom_night at eotw_0831_bg_fixed
    show mao chinpocket_apologetic_4 at eotw_return_pose(1320) zorder 15
    show shen armholdangle_gentle_1 at eotw_return_pose(550) zorder 10
    with eotw_return_back
    window auto show eotw_return_window_in
    $ voice_if("audio/voice/mao35.ogg")
    mao_name "呼，总算搞定了，谢天谢地也谢谢你们俩！"
    # 听见提醒才收起大笑，不随说话人轮换机械闭嘴。
    show mao chinpocket_apologetic_1
    with eotw_return_expression
    $ voice_if("audio/voice/cheng40.ogg")
    pro_name "我只求你别再拖延了，这样下去不好。"
    show shen armholdangle_relieved_1
    with eotw_return_expression
    $ voice_if("audio/voice/shen11.ogg")
    shen_name "不过，能顺利结束就太好了。"
    # 正经向她道谢，眼神回到正前方；这句不再加跳动。
    show mao chinpocket_confident_2
    with eotw_return_expression
    $ voice_if("audio/voice/mao36.ogg")
    mao_name "月妈今天立大功！以后你要是有啥事，随时喊我。"
    # 省略几节自习。一次淡暗清掉人物，音乐也在这里收住，留下空教室。
    window hide eotw_return_window_out
    scene bg classroom_night at eotw_0831_bg_fixed
    with eotw_return_time
    pause 0.20
    window auto show eotw_return_window_in
    "我抬头看了眼窗外，天已经黑透了，玻璃上映着自己的侧脸。"
    pause 0.18
    "坐了几节自习，实在有点闷。我合上书，想去走廊吹会儿风。"
    # 走廊夜谈：承接上段停下的音乐，先留空景和一点安静。
    window hide eotw_jic_window_out
    scene bg corridor_night at eotw_0831_bg_fixed
    with eotw_jic_scene
    pause 0.30
    window auto show eotw_jic_window_in
    "走廊上的风把我心中的焦虑给吹散了一些。"
    "我靠着栏杆，往操场那几盏路灯看了一会儿。"
    # 第一声从画外传来，下一句才让程溯看见她。
    $ voice_if("audio/voice/ji17.ogg")
    ji_name "你在这儿啊。"
    show ji armscrossed_gentle_1 at eotw_jic_pose zorder 10
    with eotw_jic_entrance
    "纪明烛的声音忽然从旁边传来。"
    $ voice_if("audio/voice/cheng41.ogg")
    pro_name "吓我一跳，你走路没脚步声的吗？"
    # 本次指定范围从这一句开始全程使用走廊CG；切入同时清除普通立绘。
    window hide eotw_jic_window_out
    scene eotw_jic_matte
    show cg 0831ming2 at eotw_jic_cg zorder 10
    with eotw_jic_cg_reveal
    window auto show eotw_jic_window_in
    $ voice_if("audio/voice/ji18.ogg")
    ji_name "你自己发呆发得太投入了。"
    $ voice_if("audio/voice/ji19.ogg")
    ji_name "来做个小测试，我的学号是多少？"
    show cg 0831ming1 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    "我没来得及想她为什么问，答案已经说了出来。"
    $ voice_if("audio/voice/cheng42.ogg")
    pro_name "12号。"
    pause 0.16
    "说出口的瞬间，我就觉得糟了。"
    show cg 0831ming2 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    ji_name "答对了。"
    $ voice_if("audio/voice/ji21.ogg")
    ji_name "看来传闻属实，你记性确实很好。"
    "上午在公告栏那儿，她可是亲眼看着我把分班表看了三遍。"
    "我好歹也该想一下再答啊。这声“十二号”，听着跟我多在意她似的。"
    # 他解释时保持同一CG构图，换成安静听着的闭口差分。
    show cg 0831ming1 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    $ voice_if("audio/voice/cheng43.ogg")
    pro_name "咳，我不是故意背的，就是看到一次就顺便记住了。"
    $ voice_if("audio/voice/cheng44.ogg")
    pro_name "你要是不舒服我向你道歉..."
    show cg 0831ming2 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    $ voice_if("audio/voice/ji22.ogg")
    ji_name "没事，我只是确认一下。"
    $ voice_if("audio/voice/ji23.ogg")
    ji_name "听说你从小学起，就能记住全班的名字和学号。还真能啊。"
    show cg 0831ming1 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    "她还在看我，看得我有点不自在。"
    $ voice_if("audio/voice/cheng45.ogg")
    pro_name "也就只能记一下做过的题啦，没什么其他用处。"
    show cg 0831ming2 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    $ voice_if("audio/voice/ji24.ogg")
    ji_name "那可不一定。"
    $ voice_if("audio/voice/cheng46.ogg")
    pro_name "啊？"
    pause 0.18
    $ voice_if("audio/voice/ji25.ogg")
    ji_name "要是哪天黑板上的答案自己换了，总得有人记得换之前写的是什么。"
    $ voice_if("audio/voice/ji26.ogg")
    ji_name "而且...我有点想知道，你还记得些什么。"
    "我明白她话里的意思，但不明白她想说什么。总不能从十三号接着往下背吧？"
    # CG已在画面中，注意到校服图案时只换差分，不重新切景。
    show cg 0831ming1 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    pause 0.18
    "她转身要回教室，我才看见她校服背后画着一个深红色的猫爪螺旋。"
    $ voice_if("audio/voice/cheng47.ogg")
    pro_name "你还会画画啊，这么厉害。"
    show cg 0831ming2 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    $ voice_if("audio/voice/ji27.ogg")
    ji_name "你看得还挺仔细。"
    $ voice_if("audio/voice/cheng48.ogg")
    pro_name "这部我也挺喜欢看的。不过画在校服上，教导主任看见不会骂吗？"
    $ voice_if("audio/voice/cheng49.ogg")
    pro_name "说你不好好学习把精力用在这上面之类的话。"
    # 谈校服时眯眼一笑，随后回到睁眼交谈。
    show cg 0831ming3 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    $ voice_if("audio/voice/ji29.ogg")
    ji_name "校服本来就够难看了，不加点东西，我都不愿意站在镜子前。"
    $ voice_if("audio/voice/cheng50.ogg")
    pro_name "所以...你就是单纯喜欢这部动漫？"
    show cg 0831ming2 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    $ voice_if("audio/voice/ji30.ogg")
    ji_name "喜欢啊。总该让我自己选画什么吧。"
    ji_name "你呢？"
    $ voice_if("audio/voice/cheng51.ogg")
    pro_name "我可没在校服上画东西的习惯。"
    $ voice_if("audio/voice/ji32.ogg")
    ji_name "可别人的生日、座位、成绩，你全都记着。"
    # 转过来这一动作由正文承接，继续保留CG，不切回普通立绘。
    show cg 0831ming1 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    "她转过来看着我。"
    show cg 0831ming2 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    ji_name "记性这么好，别人听了都会觉得你厉害。"
    pause 0.30
    ji_name "可对你自己来说，这真的是你想要记住的吗？"
    show cg 0831ming1 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    $ voice_if("audio/voice/cheng52.ogg")
    pro_name "听上去好哲学...我有点听不懂。"
    pause 0.12
    "广播里响起上课铃。我还想问，她已经准备往回走了。"
    # 最后一声打趣仍在CG中，读完后才离开这个画面。
    show cg 0831ming3 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    $ voice_if("audio/voice/ji34.ogg")
    ji_name "上课了，“点名册”同学。"
    # 末句读完后淡回走廊空景，同时清掉CG及夜色底衬。
    window hide eotw_jic_window_out
    scene bg corridor_night at eotw_0831_bg_fixed
    with eotw_jic_departure
    pause 0.20
    window auto show eotw_jic_window_in
    "她抬抬手，跟着人流进了教室。"
    "我站在栏杆旁，又想了一遍她刚才的话。"
    pause 0.30
    "我想要记住的东西吗？"
    # 最后一行读完、回教室时才恢复日常音乐，保留下场原本的音乐状态。
    # 化学课：承接走廊段已恢复的日常音乐；新书落下前先回到座位。
    window hide eotw_chem_window_out
    scene bg classroom_night at eotw_0831_bg_fixed
    with eotw_chem_scene
    window auto show eotw_chem_window_in
    "想不明白。我回座位翻开练习册，刚拔下笔帽，讲台上就放下了一摞新书。"
    # 抬头才看见讲台上的老师，全场保持同一尺度和固定位置。
    show huaxue at eotw_chem_teacher zorder 10
    with eotw_chem_entrance
    "化学老师拿着讲义站在那摞新书旁，正等着大家抬头看他。"
    pause 0.16
    $ voice_if("audio/voice/hua1.ogg")
    chem_name "行了，把你们的小手给我停一停，我来发今天刚到的新练习册。"
    $ voice_if("audio/voice/hua3.ogg")
    chem_name "拿到这本书第一件事就是翻开目录，跟着我把重点给圈出来。"
    $ voice_if("audio/voice/hua4.ogg")
    chem_name "我讲怎么用，不然你们一上来就写，一点条理都没有，最后什么也没学到，那能行吗？"
    # 拿到新书，视线落回封面；老师继续在画外介绍自己的讲义。
    hide huaxue
    with eotw_chem_attention
    "练习册传到我手里时，旁边还有人在小声抱怨。我翻开看了几页。"
    "薄薄的一本，封面摸起来倒挺光滑。"
    $ voice_if("audio/voice/hua5.ogg")
    chem_name "看见书最后面的名字了没？没错，这是我编的。"
    $ voice_if("audio/voice/hua6.ogg")
    chem_name "你们别嫌薄，薄是我给你们压出来的，里面的重点可都塞得满满当当。"
    $ voice_if("audio/voice/hua7.ogg")
    chem_name "丢了别来找我要，我不可能再给你补一本。"
    pause 0.16
    "有人小声“哇”了一声，旁边的同学赶紧用胳膊肘碰了碰他。"
    # 听到放学后的要求，重新看向讲台；不以挪动立绘代替转移注意。
    show huaxue at eotw_chem_teacher zorder 10
    with eotw_chem_entrance
    $ voice_if("audio/voice/hua8.ogg")
    chem_name "就算放学了也别急着塞书包。"
    $ voice_if("audio/voice/hua9.ogg")
    chem_name "你们一塞书包里那就哎呀，丢的丢，忘的忘，这都是往年我带的班出现的情况。"
    # 普通课堂叮嘱，留半拍便于记住，放学时正文自然呼应。
    pause 0.20
    $ voice_if("audio/voice/hua10.ogg")
    chem_name "今晚不能带回家，就把书给我放桌子上，就给我放在右上角。"
    $ voice_if("audio/voice/hua11.ogg")
    chem_name "明天第一节就是我的课，正好给你们讲讲这本讲义有多好。"
    $ voice_if("audio/voice/hua12.ogg")
    chem_name "来把你们的笔给拿出来，跟着我圈重点，明天要是被我发现谁没圈。"
    $ voice_if("audio/voice/hua13.ogg")
    chem_name "哼，等着吧，指定没你好果子吃啊。"
    # 低头逐项圈目录；这两句留给程溯的思绪。
    hide huaxue
    with eotw_chem_attention
    "我照他说的，把目录一行一行扫过去。"
    "有些标题一眼就能对上以前做过的例题，解法也还记得。"
    # 邻座悄悄抱怨：只出现猫猫，老师仍在画外带着全班圈重点。
    show mao leanforward_annoyed_1 at eotw_chem_mao zorder 10
    with eotw_chem_entrance
    $ voice_if("audio/voice/mao37.ogg")
    mao_name "这也太卷了吧...我想玩游戏，刚刚抄作业都把我的手给抄断了。"
    $ voice_if("audio/voice/cheng53.ogg")
    pro_name "先把重点圈了吧，明天被他发现没圈，肯定得挨骂。"
    show mao leanforward_hesitant_1
    with eotw_chem_expression
    mao_name "那确实，这老家伙看着嘻嘻哈哈的，实际上最凶了，上学期还把小悠骂哭过。"
    # 收住话头继续圈，不跟着每一个换人说话机械开合嘴。
    show mao leanforward_neutral_1
    with eotw_chem_expression
    "我低头跟着圈，笔尖在目录旁边划过一道又一道线。"
    hide mao
    with eotw_chem_attention
    pause 0.18
    "圈到最后，目录上已经没剩几行空白。"
    show huaxue at eotw_chem_teacher zorder 10
    with eotw_chem_entrance
    $ voice_if("audio/voice/hua14.ogg")
    chem_name "行了，差不多了。"
    $ voice_if("audio/voice/hua15.ogg")
    chem_name "我还得去三班，你们继续自习。明天谁要是丢了看我不弹烂你们的臭脑袋瓜。"
    # 他真正离开，等画面空下来再接猫猫的抱怨。
    hide huaxue
    with eotw_chem_departure
    "老师夹着讲义出了教室。"
    pause 0.22
    # 没有趴桌专用图，用前倾闭眼表达疲惫，不大幅下移身体冒充趴伏。
    show mao leanforward_annoyed_5 at eotw_chem_mao zorder 10
    with eotw_chem_attention
    "猫猫趴到桌上，等他走远了才小声嘀咕。"
    show mao leanforward_annoyed_1
    with eotw_chem_expression
    $ voice_if("audio/voice/mao38.ogg")
    mao_name "他怎么不去当教导主任，装给谁看呢。"
    # 提醒可能被听见后收声；眉眼变化轻，不加夸张惊跳。
    show mao leanforward_worried_2
    with eotw_chem_expression
    $ voice_if("audio/voice/cheng54.ogg")
    pro_name "他耳朵灵，别被杀个回马枪了..."
    # 程溯重新埋头写题，结束这次邻座对话。
    hide mao
    with eotw_chem_attention
    "我低头接着写题。周围的说话声渐渐大起来，班长“嘘”了一声，教室才又安静下来。"
    # 用一次完整的时间转场压缩自习；铃声由正文交代，不借用无关音效。
    window hide eotw_chem_window_out
    with eotw_chem_time
    window auto show eotw_chem_window_in
    "放学铃响了。我收好卷子，照老师说的把化学练习册留在桌子右上角，跟着大家出了教室。"

    # 夜送宿舍：离开教室的安静，进入猫猫兴致勃勃的招呼。
    window hide eotw_dorm_window_out
    scene bg playground_night at eotw_0831_bg_fixed
    with eotw_dorm_scene
    show mao chinpocket_happy_2 at eotw_dorm_mao zorder 10
    with eotw_dorm_entrance
    window auto show eotw_dorm_window_in
    $ voice_if("audio/voice/mao39.ogg")
    mao_name "月妈～走啦走啦，一起回宿舍！"
    # 招呼后才看见沈；没有拉手专图，不把两张立绘推挤到一起。
    show shen armholdangle_surprised_1 at eotw_dorm_shen zorder 10
    with eotw_dorm_entrance
    "猫猫招呼月妈，伸手去拉她。"
    $ voice_if("audio/voice/shen12.ogg")
    shen_name "啊~胳膊..."
    $ voice_if("audio/voice/shen13.ogg")
    shen_name "现在人挤人，走那么早不好吧。"
    $ voice_if("audio/voice/cheng55.ogg")
    pro_name "那我护送你们到宿舍楼下。"
    show shen armholdangle_gentle_2
    with eotw_dorm_expression
    $ voice_if("audio/voice/shen14.ogg")
    shen_name "不用特意送啦。"
    $ voice_if("audio/voice/cheng56.ogg")
    pro_name "没事，顺路。"
    show mao chinpocket_calling_1
    with eotw_dorm_expression
    $ voice_if("audio/voice/mao40.ogg")
    mao_name "Let's go!"
    # 从操场走进楼间小路，先给夜色一整句；背景本身不平移。
    window hide eotw_dorm_window_out
    scene bg road_night at eotw_0831_bg_fixed
    with eotw_dorm_scene
    pause 0.18
    window auto show eotw_dorm_window_in
    "我们三个沿着楼间的小路往宿舍走，迎面吹来的风有点凉。"
    # 感谢时轻抬一次，后续台词回到固定站位。
    show shen armholdangle_gentle_2 at eotw_dorm_shen zorder 10
    show mao chinpocket_laugh_2 at eotw_dorm_mao zorder 10
    with eotw_dorm_entrance
    show mao at eotw_dorm_thanks
    $ voice_if("audio/voice/mao41.ogg")
    mao_name "月妈，你今天太帅了！要不是你，我坟头草都三丈高了。"
    show mao at eotw_dorm_mao
    show shen armholdangle_laugh_1
    with eotw_dorm_expression
    $ voice_if("audio/voice/shen15.ogg")
    shen_name "噗，你也太夸张了，没事的，能帮上忙就好。"
    show mao chinpocket_happy_2
    with eotw_dorm_expression
    $ voice_if("audio/voice/mao42.ogg")
    mao_name "哎呀～我是真心感激啦。你都不知道，憨子平时只关心他那破题。"
    show mao chinpocket_awkward_1
    with eotw_dorm_expression
    $ voice_if("audio/voice/cheng57.ogg")
    pro_name "今天还不是为了帮你，快把我的手给抄断了。"
    show shen armholdangle_gentle_2
    with eotw_dorm_expression
    $ voice_if("audio/voice/shen16.ogg")
    shen_name "不过嘛猫猫，拖延症也是时候要改一改了吧。"
    show shen armholdangle_questioning_2
    with eotw_dorm_expression
    $ voice_if("audio/voice/shen17.ogg")
    shen_name "下次早点写啊，总不能回回都去支开老师。"
    show mao chinpocket_awkward_3
    with eotw_dorm_expression
    $ voice_if("audio/voice/mao43.ogg")
    mao_name "嘿嘿。"
    # 笑过不再接话，让打趣在这里自然停下。
    pause 0.20
    "猫猫笑了两声，没再接话。"
    # 转向程溯的身体状况：沈正面认真看他，猫猫也收起笑容。
    show mao chinpocket_apologetic_1 at eotw_dorm_mao zorder 10
    show shen armholdfront_confused_1 at eotw_dorm_shen zorder 10
    with eotw_dorm_pose_change
    $ voice_if("audio/voice/shen18.ogg")
    shen_name "还有程溯，别再把自己弄进医院里去了。"
    $ voice_if("audio/voice/cheng58.ogg")
    pro_name "医生说没什么大问题，按时睡觉就行，我..."
    # 承接“我...”直接反问，不插停顿打散打断感。
    show shen armholdfront_questioning_1
    with eotw_dorm_expression
    $ voice_if("audio/voice/shen19.ogg")
    shen_name "问题就在这儿。你能保证按时睡觉超过三天吗？"
    $ voice_if("audio/voice/cheng59.ogg")
    pro_name "我试试看？"
    # 反问后回到关切的神情，给内心话留一点安静。
    show shen armholdfront_worried_1
    with eotw_dorm_expression
    pause 0.18
    "我也不知道那次昏倒跟熬夜到底有没有关系。医生既然这么嘱咐，照做总没错。"
    "听月妈这么说，我以前大概没少熬夜。上次醒来连猫猫都认不出来，我可不想再来一回了。"
    show mao chinpocket_confident_2
    with eotw_dorm_expression
    $ voice_if("audio/voice/mao44.ogg")
    mao_name "一说“试试看”，就是做不到。"
    pro_name "怎么会，我已经改过自新了。"
    # 语气放柔，两句劝说共用开口图，眉眼不来回变化。
    show mao chinpocket_apologetic_1
    show shen armholdfront_speaking_1
    with eotw_dorm_expression
    $ voice_if("audio/voice/shen20.ogg")
    shen_name "那就到点睡，没做完的题留到明天也耽误不了多少事。"
    $ voice_if("audio/voice/shen21.ogg")
    shen_name "考试少一两分没关系，再住一次院才真不划算。"
    pro_name "好，我以后到点就睡。"
    # 到承诺说完才释然。省略最后一小段路，沿用合理的楼间夜景。
    window hide eotw_dorm_window_out
    show mao chinpocket_happy_1 at eotw_dorm_mao zorder 10
    show shen armholdfront_happy_1 at eotw_dorm_shen zorder 10
    with eotw_dorm_arrival
    window auto show eotw_dorm_window_in
    "我们边走边聊，到了女生宿舍门口才停下来。"
    show shen armholdfront_laugh_1
    with eotw_dorm_expression
    $ voice_if("audio/voice/shen22.ogg")
    shen_name "好了，就送到这儿吧。再往前走，宿管阿姨要把你当可疑人员了。"
    # 两人一前一后淡出；目送落在夜景上，原来的日期结算留在此句之后。
    window hide eotw_dorm_window_out
    hide shen
    with eotw_dorm_departure
    pause 0.15
    hide mao
    with eotw_dorm_departure
    pause 0.25
    window auto show eotw_dorm_window_in
    "看着她们一前一后消失在宿舍楼里，我才转身往男生宿舍走去。"
    $ mark_main_time(1)
    # 8 月 31 日收尾；保留原进度结算与次日跳转。
    window hide eotw_0831_window_out
    hide screen date_badge
    scene eotw_0831_day_end
    with eotw_0831_close
    pause 0.20
    window auto True
    jump main_0901


label main_0901:
    $ day_label = "9月1日"
    show screen date_badge
    # 9/1清晨：先留校园空景，再听见猫猫的招呼。
    window hide eotw_morning_window_out
    scene bg school_gate at eotw_0831_bg_fixed
    with eotw_morning_scene
    window auto show eotw_morning_window_in
    $ bgm_if("audio/bgm/某一天.ogg")
    "（...）"
    "太阳已经出来了，风吹在身上还有点凉。"
    show mao handsonhips_cheerful_1 at eotw_morning_mao_hips zorder 15
    with eotw_morning_entrance
    show mao at eotw_morning_greeting
    $ voice_if("audio/voice/mao45.ogg")
    mao_name "憨子！"
    show mao at eotw_morning_mao_hips
    $ voice_if("audio/voice/cheng60.ogg")
    pro_name "你今天怎么回事，怎么起那么早。"
    show mao handsonhips_awkward_1
    with eotw_morning_expression
    $ voice_if("audio/voice/mao46.ogg")
    mao_name "高三这时间表也太吓人了，我怕第一天就迟到嘛。"
    show mao handsonhips_taunting_2
    with eotw_morning_expression
    mao_name "再说月妈昨天都那么说了，我不得争气一天？"
    "她难得这么有干劲，我忍着没拆台，跟她往教学楼走。"
    # 公告在教学楼外；用现有校园小路承接步行，避免提前进入楼上走廊。
    window hide eotw_morning_window_out
    scene bg road_day at eotw_0831_bg_fixed
    with eotw_morning_scene
    window auto show eotw_morning_window_in
    "还没走到门口，就看见前面公告栏那边围了一圈人。"
    "前面的同学压着声音议论。我挤过去，才看清公告栏上新贴的通知。"
    # 同一张纸连读三句，不追加落款、印章、日期，也不自动跳过正文。
    window hide eotw_morning_window_out
    show eotw_memory_paper_shade zorder 30
    show screen eotw_memory_paper("紧急通知", ["因昨晚学校监控系统出现故障，部分区域录像丢失。", "请相关师生配合调查，如有线索，请及时联系校务处。"])
    with eotw_memory_paper_in
    window auto show eotw_morning_window_in
    "【紧急通知】"
    "因昨晚学校监控系统出现故障，部分区域录像丢失。"
    "请相关师生配合调查，如有线索，请及时联系校务处。"
    hide screen eotw_memory_paper
    hide eotw_memory_paper_shade
    show mao handsonhips_curious_2 at eotw_morning_mao_hips zorder 15
    with eotw_memory_paper_in
    $ voice_if("audio/voice/mao47.ogg")
    mao_name "诶？学校里的监控原来真的有用啊？我一直以为那是摆设呢。"
    $ voice_if("audio/voice/mao48.ogg")
    mao_name "你看，正常监控不都是有什么红点点嘛，但咱们学校好像没有。"
    # 从随口议论变为担心昨晚的行动，正文说凑近时才换前倾。
    show mao leanforward_worried_1 at eotw_morning_mao_lean zorder 15
    with eotw_morning_pose_change
    "她凑过来小声问我，语气却没刚才那么轻松了。"
    $ voice_if("audio/voice/mao49.ogg")
    mao_name "坏了...监控有用是不是就说明昨晚那件事被发现了？"
    $ voice_if("audio/voice/cheng61.ogg")
    pro_name "怎么可能。"
    $ voice_if("audio/voice/cheng62.ogg")
    pro_name "在医院的时候你不是都说了，监控被几个嘉豪弄坏了。"
    show mao leanforward_hesitant_1
    with eotw_morning_expression
    mao_name "诶...有这事吗？"
    show mao leanforward_curious_2
    with eotw_morning_expression
    $ voice_if("audio/voice/mao50.ogg")
    mao_name "那这个通知是怎么回事？"
    # 第二遍看通知仍是原纸面；将视线从猫猫转向纸张。
    window hide eotw_morning_window_out
    hide mao
    show eotw_memory_paper_shade zorder 30
    show screen eotw_memory_paper("紧急通知", ["因昨晚学校监控系统出现故障，部分区域录像丢失。", "请相关师生配合调查，如有线索，请及时联系校务处。"])
    with eotw_memory_paper_in
    window auto show eotw_morning_window_in
    "我又把通知从头到尾看了一遍。"
    pause 0.20
    "通知上没盖章，也没署名。我又看了看底下，连日期都没有。"
    hide screen eotw_memory_paper
    hide eotw_memory_paper_shade
    show mao leanforward_worried_2 at eotw_morning_mao_lean zorder 15
    with eotw_memory_paper_in
    $ voice_if("audio/voice/cheng63.ogg")
    pro_name "有人闹着玩的呗，跟恶作剧一样。"
    show mao leanforward_pleading_2
    with eotw_morning_expression
    mao_name "呜哇，我好害怕，憨子你帮我查查呗，要是真的那我就完了。"
    pro_name "行吧行吧。"
    # 询问旁边的同学时转移视线；单张口罩立绘不额外模拟说话动作。
    hide mao
    show lstudentA at eotw_morning_student zorder 10
    with eotw_morning_entrance
    "我拦住旁边一个同学。"
    pro_name "打扰一下，这通知是怎么回事？"
    studenta_name "啊？听说是昨晚有小偷混进学校，把监控搞坏了。具体我也不清楚，反正挺刺激的。"
    $ voice_if("audio/voice/cheng64.ogg")
    pro_name "有目击者吗？"
    studenta_name "我不到啊，他们说的。我就来凑个热闹，你看大家不都图一乐嘛。"
    "录像丢了，是纸上写的。小偷混进学校，是“他们说的”。"
    "我要是再跟人讲一遍，下一位可就能说“程溯说的”了。"
    # 短淡暗省略离开公告栏的一段路，同学不留在接下来的对话里。
    window hide eotw_morning_window_out
    scene bg road_day at eotw_0831_bg_fixed
    with eotw_morning_walk
    show mao leanforward_worried_1 at eotw_morning_mao_lean zorder 15
    with eotw_morning_entrance
    window auto show eotw_morning_window_in
    "走在半路，猫猫还是想再确认一下。"
    mao_name "憨子，这真没事吧？"
    # 只收嘴型，眉眼保持不变，让她听完程溯这一整段解释。
    show mao leanforward_worried_2
    with eotw_morning_expression
    pro_name "怎么可能有事。"
    $ voice_if("audio/voice/cheng65.ogg")
    pro_name "这公告一没有落款，二没有明确地点，怎么可能是真的。"
    $ voice_if("audio/voice/cheng66.ogg")
    pro_name "你就容易想太多，没必要太纠结。"
    show mao leanforward_happy_2
    with eotw_morning_expression
    $ voice_if("audio/voice/mao51.ogg")
    mao_name "哇，有道理诶。"
    # 刚放心又想起办公室：反应落在“又拉住我”这句，不加拉扯动画。
    show mao leanforward_worried_1
    with eotw_morning_expression
    "猫猫刚松了口气，又拉住我。"
    $ voice_if("audio/voice/mao52.ogg")
    mao_name "可万一真拍到我们进办公室了呢？"
    $ voice_if("audio/voice/cheng67.ogg")
    pro_name "通知只说录像丢了，又没说拍到谁。"
    # 推测还不是结论，只有一次短暂思考，不加音效或画面异常。
    pause 0.18
    $ voice_if("audio/voice/cheng68.ogg")
    pro_name "除非有人希望大家以为监控坏了。"
    pro_name "光凭这张纸也看不出什么，别瞎想。"
    # 放心后挺直身子；轻快音乐到这时才回来。
    show mao handsonhips_taunting_2 at eotw_morning_mao_hips zorder 15
    with eotw_morning_pose_change
    $ voice_if("audio/voice/mao53.ogg")
    mao_name "说的也是诶，哼哼，看来咱们的作战计划很完美呢。"
    $ voice_if("audio/voice/cheng69.ogg")
    pro_name "好了，难得你起早一次，早点去教室吧。"
    show mao handsonhips_laugh_1
    with eotw_morning_pose_change
    show mao at eotw_morning_dash
    $ voice_if("audio/voice/mao54.ogg")
    mao_name "哦啊，冲刺！"
    # 跑开时收住动作再淡出，最后一句留在校园空景，后续课堂入口保持原样。
    window hide eotw_morning_window_out
    show mao at eotw_morning_mao_hips
    hide mao
    with eotw_morning_departure
    window auto show eotw_morning_window_in
    "猫猫举起手，蹦蹦跳跳地跑向教学楼，我也只好加快脚步跟在她后面。"
    # 从上一场的校园小路进入教室；沿用已经播放的日常音乐，不重启曲目。
    window hide eotw_workbook_window_out
    scene bg classroom_day at eotw_0831_bg_fixed
    with eotw_workbook_scene
    show mao leanforward_hesitant_1 at eotw_workbook_mao zorder 15
    with eotw_workbook_entrance
    window auto show eotw_workbook_window_in
    "第一节课是化学，化学老师让拿出复习册来回顾知识点。茂灿星悄悄凑到我耳边。"
    show mao leanforward_apologetic_1
    with eotw_workbook_expression
    $ voice_if("audio/voice/mao55.ogg")
    mao_name "坏了憨子，我的复习册好像找不到了，你的拿过来咱俩看看呗。"
    $ voice_if("audio/voice/cheng70.ogg")
    pro_name "唉...你真是，什么都能丢。我的应该在..."
    # 低头找自己的书，视线暂时离开猫猫；两次寻找都留在空景。
    hide mao
    with eotw_workbook_attention
    "我翻了翻桌面右上角的那摞书，没找到化学复习册。"
    "以为是压在底下了，我把课本和卷子挪开，又仔细找了一遍。"
    "还是没有。我低头翻了半天桌斗，最后连书包也翻了一遍。"


    # 从普通忘带东西转为两人都缺书，音乐在程溯确认时收住。
    pause 0.18
    $ voice_if("audio/voice/cheng71.ogg")
    pro_name "等等...我的也不见了？"
    show mao leanforward_curious_2 at eotw_workbook_mao zorder 15
    with eotw_workbook_entrance
    $ voice_if("audio/voice/mao56.ogg")
    mao_name "诶？真是奇了怪了，憨子居然也会忘拿东西。"
    show shen armholdfront_confused_1 at eotw_workbook_shen zorder 10
    with eotw_workbook_entrance
    $ voice_if("audio/voice/shen23.ogg")
    shen_name "我的复习册也找不到了，怎么回事呀？"
    # 转向讲台，只保留当前注意的人；老师使用现有单张立绘。
    hide mao
    hide shen
    show huaxue at eotw_workbook_teacher zorder 10
    with eotw_workbook_attention
    "身后的月妈也在翻书包。讲台上，化学老师敲了敲桌子。"
    $ voice_if("audio/voice/hua16.ogg")
    chem_name "怎么回事？我叫大家拿复习册，怎么一个个的都没动静？"
    pause 0.18
    "教室里一下子安静下来，只剩下翻书包的窸窣声。"
    chem_name "我一个一个问，你，起来，你练习册呢？"
    "化学老师的手正好拍在了纪明烛的桌子上。"
    # 纪平静提醒老师；两句共用小开口表情，不加得意或阴险的暗示。
    hide huaxue
    show ji armscrossed_talk_calm_1 at eotw_workbook_ji zorder 10
    with eotw_workbook_attention
    "纪明烛站了起来。"
    $ voice_if("audio/voice/ji35.ogg")
    ji_name "老师，是不是您忘了发了。"
    show ji armscrossed_questioning_3 at eotw_workbook_ji zorder 10
    with eotw_workbook_attention
    $ voice_if("audio/voice/ji36.ogg")
    ji_name "你看，大家没有一个人拿出来本子的，是不是还在教务处？"
    hide ji
    show lstudentA at eotw_workbook_student_left zorder 10
    with eotw_workbook_attention
    studenta_name "对对对，好像确实没发过。"
    show lstudentB at eotw_workbook_student_right zorder 10
    with eotw_workbook_entrance
    studentb_name "是啊，要是发了我肯定早拿回去了。"
    studenta_name "那不就是还没发嘛！"
    "刚才还在找书的人，也跟着说没发过。"
    # 从同学的附和退回程溯自己的回忆，不用旧画面替他证明记忆。
    hide lstudentA
    hide lstudentB
    with eotw_workbook_quiet
    "可昨晚，我明明拿到过那本书。"
    "我还记得封面摸起来滑滑的，自己翻到目录，照着老师说的圈了好几处。"
    "猫猫还在旁边抱怨，抄作业已经快把手抄断了。"
    "住院前有些事我想不起来，可出院以后，只要发生过的事情我都记得清清楚楚。"
    pause 0.22
    "我张了张嘴，又闭上。"
    "可大家都说没发过，我手里又没有那本书。光凭一句“我记得”，谁会信呢？"
    # 老师将话题拉回上课，保持单图，不用晃动模拟训话。
    show huaxue at eotw_workbook_teacher zorder 10
    with eotw_workbook_entrance
    $ voice_if("audio/voice/hua17.ogg")
    chem_name "好了好了，都给我收回来，一个个的，少个书都这么兴奋。"
    chem_name "我看一会你们上我课有没有那么兴奋。"
    chem_name "快上来俩男的，跟我一起下去教务处问问领一批上来，快点。"
    chem_name "一会书发下来，要是谁敢给我在课上打瞌睡，看我的粉笔砸你砸的准不准吧。"
    hide huaxue
    with eotw_workbook_attention
    "两个男生应了一声，推门跑了出去，门砰的一声合上，教室里立刻又闹起来。"
    # 同学去领书后，注意力回到邻座的低声确认。
    show mao leanforward_curious_2 at eotw_workbook_mao zorder 15
    with eotw_workbook_entrance
    "猫猫转头看我，小声问道。"
    $ voice_if("audio/voice/mao57.ogg")
    mao_name "真的假的，昨天确定发书了？"
    show mao leanforward_neutral_1
    with eotw_workbook_expression
    $ voice_if("audio/voice/cheng72.ogg")
    pro_name "我确定发了。"
    # 点头落在叙述动作上，下一句信任才带出笑容。
    show mao at eotw_workbook_nod
    "她看着我的眼睛，突然重重地一点头。"
    show mao at eotw_workbook_mao
    show mao leanforward_confident_2
    with eotw_workbook_attention
    $ voice_if("audio/voice/mao58.ogg")
    mao_name "好，那我选相信人机。"
    $ voice_if("audio/voice/cheng73.ogg")
    "我差点笑出来，总算没刚才那么憋闷了。"
    pro_name "信我就信我，怎么还不忘叫我人机啊。"
    # 沈先承认事情奇怪，再轻声提到住院；两种嘴型共用同一组担心的眉眼。
    show shen armholdfront_confused_1 at eotw_workbook_shen zorder 10
    with eotw_workbook_entrance
    $ voice_if("audio/voice/shen24.ogg")
    shen_name "我也感觉怪怪的。"
    show shen armholdfront_upset_1
    show mao leanforward_worried_2
    with eotw_workbook_expression
    $ voice_if("audio/voice/shen25.ogg")
    shen_name "你的记性我知道。可你才出院没多久，我也不敢说...是不是把哪天的事记混了。"
    # 程溯低头翻题，转为空景；这里不是两位朋友离开座位。
    hide mao
    hide shen
    with eotw_workbook_quiet
    "我知道她是在担心我，可这件事我自己也解释不清。"
    "我低头翻开课本，却怎么也看不进去。"
    # 省略领书的几分钟，保留同一间教室的构图。
    window hide eotw_workbook_window_out
    with eotw_workbook_time
    window auto show eotw_workbook_window_in
    "几分钟后，那两个男生抱着两摞崭新的复习册气喘吁吁地冲进来。"
    show huaxue at eotw_workbook_teacher zorder 10
    with eotw_workbook_entrance
    $ voice_if("audio/voice/hua18.ogg")
    chem_name "好了，把书发下去，赶紧跟上进度。"
    chem_name "已经耽误10分钟了，10个人就是100分钟，50个人就是500分钟。"
    chem_name "把你们的复习册都给我翻开。"
    # 书落到桌上，老师还在说课；音乐渐收，为目录上的空白留出安静。
    "崭新的书册刷刷落在每个人桌上，像什么都没发生过。"
    # 注意力落到新书，收掉老师但不演成老师离开；不虚构目录内容。
    hide huaxue
    with eotw_workbook_quiet
    "我翻开目录，昨天圈过的位置干干净净。"
    pause 0.30
    "如果这才是第一次发书，那我昨晚圈的是哪一本？"
    # 省略这一节课的时间，保留同一幅日间教室空景。
    window hide eotw_0831_window_out
    with eotw_0831_time
    window auto show eotw_0831_window_in
    # 接住上一场目录的空白；下课时仍安静，给走神留出半拍。
    pause 0.18
    "下课铃响了，我还盯着那页目录。"
    # 猫猫仍在邻座，不用换动作或横移表示凑近。
    show mao leanforward_curious_2 at eotw_agreement_mao zorder 15
    with eotw_agreement_entrance
    $ voice_if("audio/voice/mao59.ogg")
    mao_name "憨子，你刚刚整节课都在发呆欸。"
    $ voice_if("audio/voice/cheng75.ogg")
    pro_name "哪有，我想题呢。"
    show mao leanforward_annoyed_1
    with eotw_agreement_expression
    $ voice_if("audio/voice/mao60.ogg")
    mao_name "鬼才信你，你心里肯定有事，对不对？"
    # 敲书角与等待由原文表达，停一下再说出她的主意。
    pause 0.18
    "她用笔敲了敲我的书角，等我抬头。"
    show mao leanforward_confident_2
    with eotw_agreement_expression
    show mao at eotw_agreement_excited
    $ voice_if("audio/voice/mao61.ogg")
    mao_name "应该是复习册的事吧，这次就让我来当侦探好了，我来解决谜团！"
    show mao at eotw_agreement_mao
    $ voice_if("audio/voice/cheng76.ogg")
    pro_name "没必要吧...只要有练习册用就行了，又不影响我们做题。"
    "话是这么说，我刚才一道题也没看进去。"
    show mao leanforward_annoyed_1
    with eotw_agreement_expression
    $ voice_if("audio/voice/mao62.ogg")
    mao_name "你看，又是这样。"
    show mao leanforward_curious_2
    with eotw_agreement_expression
    $ voice_if("audio/voice/mao63.ogg")
    mao_name "昨天发一批，今天又发一批，昨天那批总不能自己长腿跑了吧？"
    $ voice_if("audio/voice/mao64.ogg")
    mao_name "你就一点都不好奇？"
    # 沈的顾虑是课业时间，先温和地提出；开眼差分保留高光。
    show shen armholdfront_confused_1 at eotw_agreement_shen zorder 10
    with eotw_agreement_entrance
    $ voice_if("audio/voice/shen26.ogg")
    shen_name "但高三的时间本来就不太够..."
    show mao leanforward_confident_2
    with eotw_agreement_expression
    mao_name "而且憨子都说记得了。我信他，咱们去问问又不亏。"
    "这倒也确实。"
    show mao leanforward_awkward_1
    with eotw_agreement_expression
    mao_name "就查这一次，查完我就好好学习，行不行？"
    "昨晚补作业时，可没见她这么有干劲。"
    "其实我也想弄清楚，昨天还翻过的那本书到底去哪儿了。"
    # 主角看向沈时，她无奈地笑；这是情绪转折，不按说话人机械闭嘴。
    show shen armholdfront_apologetic_2
    with eotw_agreement_expression
    "我扭头看了看沈照月，沈照月也一脸无奈。"
    pro_name "行吧行吧，也是拿你没办法。"
    show shen armholdfront_speaking_4
    with eotw_agreement_expression
    $ voice_if("audio/voice/shen28.ogg")
    shen_name "反正也是刚刚开学..."
    show shen armholdfront_speaking_2
    with eotw_agreement_expression
    shen_name "那就这一次哦，调查完后你要好好学习，程溯也要好好休息。"
    show mao leanforward_happy_1
    with eotw_agreement_expression
    pro_name "听见没猫猫，调查完后要好好学习。"
    # 笑意收成认真提醒，开口保持到短短一声“猫猫”。
    show shen armholdfront_questioning_1
    with eotw_agreement_expression
    pause 0.12
    "沈照月看向猫猫，脸上的笑慢慢收了些。"
    "猫猫也把脸转了过来，仍旧笑眯眯的，等着她开口。"
    $ voice_if("audio/voice/shen29.ogg")
    shen_name "猫猫。"
    # 只有请示指令时才站直叉腰，沿用1.06倍率并原地淡变，不横移。
    show mao handsonhips_cheerful_1 at eotw_agreement_mao_standing zorder 15
    with eotw_agreement_pose
    $ voice_if("audio/voice/mao65.ogg")
    mao_name "请月妈下达指令！"
    show shen armholdfront_speaking_2
    with eotw_agreement_expression
    $ voice_if("audio/voice/shen30.ogg")
    shen_name "先说好，中午别光顾着查，午饭还是要吃的。"
    show mao handsonhips_cheerful_1 at eotw_gate_delight(1200) zorder 15
    $ voice_if("audio/voice/mao66.ogg")
    mao_name "收到～月妈发话了，憨子，你也一起来，三个人行动更帅。"
    # 决定已定，注意力回到程溯的疑问；朋友仍在身边，不演成离场。
    hide mao
    hide shen
    with eotw_agreement_quiet
    "我点了点头，又想起纪明烛早上那句“是不是您忘了发了”。"
    # 不插纪的回忆立绘、不替她预先暗示动机。
    pause 0.28
    "她怎么说得那么肯定？"
    # 接住上一场的安静空景，再把注意力转向搬书的同学。
    pause 0.16
    "我先找到今天早上搬书的两个同学，打算打听一下情况。"
    # 两人各只有一张现成立绘，同框静置；接话靠台词节奏，不用抖动假装口型。
    show lstudentA at eotw_inquiry_student_left zorder 10
    show lstudentB at eotw_inquiry_student_right zorder 10
    with eotw_inquiry_entrance
    $ voice_if("audio/voice/cheng78.ogg")
    pro_name "哥几个，问你俩两句。"
    studenta_name "哟，人机哥？今天怎么有空搭理我们这种凡人。"
    studentb_name "是不是想我们了？"
    $ voice_if("audio/voice/cheng79.ogg")
    pro_name "...别闹。就问点事，你们早上搬书，有没有发生什么？"
    studenta_name "哦，你说那事儿啊。"
    # 笑话稍留起势，下一句的辩解直接接上。
    pause 0.12
    studenta_name "今天这货非要装一下，搞什么基尼太美，脚一滑差点当场给地板磕个头。"
    studentb_name "多少遍了，是鞋垫问题，不是我腿没劲。"
    # 从互相拆台转回领书经过，不为每次换说话人重排画面。
    pause 0.18
    studentb_name "反正书是从教务处一次性搬出来的，就咱们班那一摞，整整齐齐。"
    $ voice_if("audio/voice/cheng80.ogg")
    pro_name "搬出来的时候，桌上有没有剩书、或者另一个班的也在那儿？"
    studentb_name "没啊，就那一摞，抱起来刚刚好。"
    studenta_name "对对，教务处桌上空得比我脸都干净。"
    # 登记表是第一次出现的新线索，轻收音乐，让这句话落清楚。
    pause 0.20
    studenta_name "哦对了，我看那桌上有一张表，老师拿笔勾了几下，应该就是登记谁来领书。"
    # 问完后视线离开两人；回座位仍在同一间教室，不额外切背景。
    hide lstudentA
    hide lstudentB
    with eotw_inquiry_attention
    show mao leanforward_happy_1 at eotw_inquiry_mao zorder 15
    with eotw_inquiry_entrance
    "我刚回到座位，猫猫连水杯都没放下就凑了过来。"
    # 同眉眼只换开口；兴奋的小幅上弹只落在追问这一句。
    show mao leanforward_happy_2
    with eotw_inquiry_expression
    show mao at eotw_inquiry_excited
    $ voice_if("audio/voice/mao67.ogg")
    mao_name "怎么样怎么样，有没有惊天大秘密？"
    show mao at eotw_inquiry_mao
    show mao leanforward_curious_1
    with eotw_inquiry_expression
    $ voice_if("audio/voice/cheng81.ogg")
    pro_name "书就是今天早上才从教务处搬出来的，但只有我们班这一摞。"
    # 沈提出能核对的办法，保持平和开口，不抢走猫猫刚才的兴奋。
    show shen armholdfront_speaking_1 at eotw_inquiry_shen zorder 10
    with eotw_inquiry_entrance
    $ voice_if("audio/voice/shen31.ogg")
    shen_name "领书要登记的话，昨天有没有领过，应该也能查到吧？"
    $ voice_if("audio/voice/cheng83.ogg")
    pro_name "可以去问问。他们只看见老师在表上打勾，没看具体写了什么。"
    # 有了去处才站直叉腰；保持同一横坐标，按既有1.06倍率对齐头脸大小。
    show mao handsonhips_taunting_2 at eotw_inquiry_mao_standing zorder 15
    with eotw_inquiry_pose
    $ voice_if("audio/voice/mao68.ogg")
    mao_name "那还等什么，去看表啊！"
    show shen armholdfront_speaking_2
    with eotw_inquiry_expression
    $ voice_if("audio/voice/shen32.ogg")
    shen_name "现在快上课了，中午再去吧。"
    show mao handsonhips_pout_2
    with eotw_inquiry_expression
    $ voice_if("audio/voice/cheng84.ogg")
    pro_name "嗯，中午去教务处，看看昨天那一批有没有登记。"
    # 程溯的念头短暂打断轻松感，保留朋友在场，只收音乐和节奏。
    pause 0.22
    "我又想起课代表沿着过道发书的样子。"
    # 她们听到自我怀疑才露出关切，均用有高光的睁眼差分。
    show mao handsonhips_worried_3
    show shen armholdfront_worried_1
    with eotw_inquiry_expression
    $ voice_if("audio/voice/cheng86.ogg")
    pro_name "总不能...真是我脑子坏了。"
    # 猫猫回答干脆，笑意回来；这一句不再弹跳，区别于先前玩闹。
    show mao handsonhips_taunting_2
    with eotw_inquiry_expression
    $ voice_if("audio/voice/mao69.ogg")
    mao_name "那必不可能。"
    $ voice_if("audio/voice/mao70.ogg")
    mao_name "超级计算机怎么可能出错呢，无脑信憨子就完事了。"
    show shen armholdfront_speaking_1
    with eotw_inquiry_expression
    $ voice_if("audio/voice/shen34.ogg")
    shen_name "要是真查不到昨天的记录，再听听老师怎么说。"
    # 说到像小孩子探险才无奈地眯眼笑，保留开口嘴型。
    show shen armholdfront_speaking_4
    with eotw_inquiry_expression
    $ voice_if("audio/voice/shen35.ogg")
    shen_name "虽然我感觉咱们这样有点像小孩子探险..."
    # 听见熟悉的吐槽，猫猫闭眼得意一下；不为主角说话机械切换闭嘴。
    show mao handsonhips_smug_1
    with eotw_inquiry_expression
    $ voice_if("audio/voice/cheng87.ogg")
    pro_name "没办法，猫猫精力用不完，咱俩不跟着她能把学校翻个底朝天。"
    # 午休的时间省略沿用原演出；读完收尾才淡去本场音乐。

    # 淡暗省略等到午休的时间；重新出现时仍沿用相同站位。
    window hide eotw_0831_window_out
    hide mao
    hide shen
    with eotw_office_ellipsis
    window auto show eotw_0831_window_in
    # 午休的时间省略沿用前场。铃响后才让出发的轻松感回来。
    "午休铃一响，教室里的人就像被解除了控制，成片地涌向门口。"
    # 猫猫的兴奋只轻弹一次；沈在旁边听，不随着她一起晃动。
    show mao handsonhips_cheerful_1 at eotw_registration_mao_standing zorder 15
    show shen armholdfront_apologetic_2 at eotw_registration_shen zorder 10
    with eotw_registration_entrance
    show mao at eotw_registration_excited
    $ voice_if("audio/voice/mao71.ogg")
    mao_name "gogogo！大冒险第二回！"
    show mao at eotw_registration_mao_standing
    show shen armholdfront_speaking_2
    with eotw_registration_expression
    $ voice_if("audio/voice/shen36.ogg")
    shen_name "慢一点，别跑那么快。"
    $ voice_if("audio/voice/cheng88.ogg")
    pro_name "先去教务处问问，问完再吃饭。中午就四十分钟，咱们得抓紧点。"
    # 还未得到允许，先停在教务处门外；背景固定，不用横移模拟走路。
    window hide eotw_registration_window_out
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_registration_scene
    window auto show eotw_registration_window_in
    "我敲了敲教务处的门。"
    # “进来”从门后传出，老师到真正进门时才出现。
    pause 0.18
    jiao_name "进来。"
    window hide eotw_retrieval_window_out

    scene bg office_day at eotw_0831_bg_fixed
    show lwoman as jiao at eotw_registration_teacher zorder 10

    with MultipleTransition([
        False,
        CropMove(0.2, "wiperight"),
        Solid("#000"),
        Pause(0.12),
        Solid("#000"),
        Dissolve(0.45),
        True
    ])

    window auto show eotw_retrieval_window_in

    "空调冷气扑面而来，办公室里只有这位戴着眼镜的中年女老师。"
    jiao_name "怎么还不去吃午饭啊？"
    $ voice_if("audio/voice/cheng89.ogg")
    pro_name "老师，我们是高三（2）班的，有个领书的问题想确认一下。"
    jiao_name "哦，是早上的化学复习册吧？"
    # 老师随口否认昨天领书，音乐先收低，不替她加诡异表情或震屏。
    pause 0.18
    jiao_name "你们昨天怎么不来领？非要今天早晨再把老师喊过去一趟。"
    $ voice_if("audio/voice/cheng90.ogg")
    pro_name "对不起，昨天是我们疏忽了。"
    $ voice_if("audio/voice/cheng91.ogg")
    pro_name "我们想问一下，化学复习册是只在今天早上领过一次吗？"
    jiao_name "当然啊。"
    jiao_name "登记表在这儿，你自己看吧。"
    "她随手把一份薄薄的表格推到我面前。"
    # 视线落向纸面：完整保留原来的日期、书名、份数和班级，只有一条记录。
    window hide eotw_registration_window_out
    hide jiao
    show eotw_memory_paper_shade zorder 30
    show screen eotw_registration_ledger
    with eotw_registration_paper_in
    window auto show eotw_registration_window_in
    "日期：9月1日 化学复习册 份数：40 备注：高三（2）班。"
    # 同一张表继续留在画面上，空白行本身就是这一句的落点。
    pause 0.35
    "除此之外，再没有第二行。"
    # 离开前清掉纸张和底衬；安静延续到走廊，不急着恢复日常音乐。
    window hide eotw_registration_window_out
    hide screen eotw_registration_ledger
    hide eotw_memory_paper_shade
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_registration_scene
    window auto show eotw_registration_window_in
    "我们走出了办公室。"
    show mao chinpocket_hesitant_1 at eotw_registration_mao zorder 15
    show shen armholdangle_questioning_2 at eotw_registration_shen zorder 10
    with eotw_registration_entrance
    $ voice_if("audio/voice/shen37.ogg")
    shen_name "确实只有一条。"
    show shen armholdangle_surprised_1
    with eotw_registration_expression
    $ voice_if("audio/voice/shen38.ogg")
    shen_name "登记表上也只写了今天..."
    shen_name "程溯，会不会真是记岔了？"
    # 这组担心、开口和安慰差分只换嘴部，内心回想时保持同一视线。
    show shen armholdangle_worried_4
    with eotw_registration_expression
    "下楼时，我又想起化学老师站在讲台上，让我们看书后面的编者姓名。"
    pause 0.22
    "连他那副得意的表情我都记得。怎么偏偏没有那本书？"
    $ voice_if("audio/voice/cheng93.ogg")
    pro_name "可我连他昨晚说了什么都记得，怎么会整件事都记错？"
    show shen armholdangle_surprised_1
    with eotw_registration_expression
    $ voice_if("audio/voice/shen39.ogg")
    shen_name "我也说不准。只是你刚出院，我有点担心..."
    # 试着劝他休息，才放缓神色；猫猫安静听着，不加新的玩闹动作。
    show shen armholdangle_apologetic_3
    show mao chinpocket_apologetic_1
    with eotw_registration_expression
    $ voice_if("audio/voice/shen40.ogg")
    shen_name "今天已经想了这么久，要不先歇一会儿？"
    # 用一句轻松的提议缓下来，保持开口差分；选项继续使用原来的两个分支。
    show shen armholdangle_relieved_1
    with eotw_registration_expression
    $ voice_if("audio/voice/shen41.ogg")
    shen_name "吃点好吃的，或者打两局游戏？先缓缓。"
    menu:
        "我还是感觉我的记忆没错":
            jump main_0901_memory_truth

        "也是，记忆这东西谁也说不准":
            jump shen_route_0901


label main_0901_memory_truth:

    # 选择坚持记忆后，先接住两人的反应，不沿用上一句安慰的闭眼笑。
    show mao chinpocket_hesitant_1 at eotw_lunch_corridor_mao zorder 15
    show shen armholdangle_worried_4 at eotw_lunch_corridor_shen zorder 10
    with eotw_lunch_expression
    $ bgm_if("audio/bgm/萨蒂《琐碎》三首.ogg")
    $ voice_if("audio/voice/cheng94.ogg")
    pro_name "我还是感觉我的记忆没错。"
    "我有些固执，我的记忆一直以来是我依赖的东西，如今却被人质疑。"
    # 两人保持视线，短停顿留给沉默；不加镜头晃动或循环动作。
    pause 0.40
    "一时间，谁都没有说话。"
    show mao chinpocket_apologetic_2
    with eotw_lunch_expression
    "但猫猫打破了沉默。"
    $ voice_if("audio/voice/mao72.ogg")
    mao_name "先吃饭吧。"
    show mao chinpocket_confident_2
    with eotw_lunch_expression
    $ voice_if("audio/voice/mao73.ogg")
    mao_name "我有预感，饿着肚子是想不出真相的。"
    show shen armholdangle_apologetic_3
    with eotw_lunch_expression
    $ voice_if("audio/voice/shen42.ogg")
    shen_name "...也好，先去吃饭，复习册的事咱们边吃边聊。"
    # 人物先淡出，承接离开门口的叙述；不让立绘横滑代替走路。
    hide mao
    hide shen
    with eotw_lunch_entrance
    "我们折回教学楼，下楼往食堂走。"
    window hide eotw_lunch_window_out
    scene bg cafeteria_day at eotw_0831_bg_fixed
    with eotw_lunch_scene
    window auto show eotw_lunch_window_in
    "食堂门口已经排起长龙，人声鼎沸。"
    # 坐定后才出现两人。猫猫先保持插兜姿势，前倾留给后面的喂辣条。
    show mao chinpocket_happy_2 at eotw_lunch_table_mao zorder 15
    show shen armholdangle_confident_1 at eotw_lunch_table_shen zorder 10
    with eotw_lunch_entrance
    "好不容易打到饭，三个人端着餐盘在角落里挤出一张小桌。"
    $ voice_if("audio/voice/mao74.ogg")
    mao_name "呜——大鸡腿售罄，不过嘛卤肉饭还在，好吃。"
    # 热闹仍在继续，程溯却没听进去：只收低音乐，不另造回忆画面。
    show shen armholdangle_worried_4
    with eotw_lunch_expression
    "我扒了两口饭，还是在想发书的事。"
    # 开心、疑问、呼唤使用同眉眼差分，避免眼珠突然换方向。
    show mao chinpocket_curious_1
    with eotw_lunch_expression
    pause 0.24
    "昨晚的事，我明明记得那么清楚。"
    "可如果这也能记错，我还能相信自己的记忆吗？"
    show mao chinpocket_speaking_1
    with eotw_lunch_expression
    show mao at eotw_lunch_call
    $ voice_if("audio/voice/mao75.ogg")
    mao_name "憨子！"
    show mao at eotw_lunch_table_mao
    $ voice_if("audio/voice/cheng95.ogg")
    pro_name "啊？"
    # 喂食才前倾。现有图没有递食物的手，借姿势和正文交代，不硬做冲屏。
    show mao leanforward_confident_1
    with eotw_lunch_pose
    "我下意识应了一声，下一秒一根辣条精准塞进我嘴里。"
    show mao leanforward_confident_2
    with eotw_lunch_expression
    $ voice_if("audio/voice/mao76.ogg")
    mao_name "憨——哦不，人机！补充你的高能燃料。"
    $ voice_if("audio/voice/cheng96.ogg")
    pro_name "哇，糖油香辛料混合物。"
    # 程溯终于接了玩笑，猫猫才笑开；身体仍停在原处。
    show mao leanforward_happy_4
    with eotw_lunch_expression
    $ voice_if("audio/voice/mao77.ogg")
    mao_name "你吃零食还能做数据分析啊，你干脆去当食品测评UP主呗。"
    show shen armholdangle_relieved_1
    with eotw_lunch_expression
    $ voice_if("audio/voice/shen43.ogg")
    shen_name "总算肯吃东西了，刚才喊你都没反应。"
    show shen armholdangle_surprised_3
    with eotw_lunch_expression
    $ voice_if("audio/voice/shen44.ogg")
    shen_name "诶猫猫，别用嘴巴去舔手指头啦，纸巾在这。"
    show mao leanforward_wry_1
    with eotw_lunch_expression
    "猫猫吐了吐舌头，接过纸巾。我把剩下半截辣条咽下去，辣得喝了口水。"

    # 声音先从身后传来，沿用前场双人画面；朱小悠到回头时才出现。
    pause 0.12
    "我嘴里还辣着，就听见朱小悠在身后笑着喊猫猫。"
    show mao leanforward_curious_1
    with eotw_zhu_lunch_expression
    $ voice_if("audio/voice/zhu4.ogg")
    zhu_name "哟——猫猫！抓到你了。又在跟人机哥偷偷腻歪啊？"
    # 回头时先淡出原双人构图，再在固定三人站位淡入，避免立绘横滑。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    with eotw_zhu_lunch_reframe_out
    show mao leanforward_curious_1 at eotw_zhu_lunch_mao zorder 15
    show shen armholdangle_attentive_2 at eotw_zhu_lunch_shen zorder 10
    show zhu wavehip_teasing_1 at eotw_zhu_lunch_zhu zorder 10
    with eotw_zhu_lunch_reframe_in
    window auto show eotw_zhu_lunch_window_in
    "我回头，看见朱小悠端着餐盘，脸上满是打趣的意思。"
    show mao leanforward_protest_1
    with eotw_zhu_lunch_expression
    $ voice_if("audio/voice/mao78.ogg")
    mao_name "什么叫腻歪，我们在开作战会议！"
    # 玩笑式拖长反问仍保持笑意，不突然做成惊吓。
    pause 0.16
    show zhu wavehip_awkward_1 at eotw_zhu_lunch_zhu zorder 10
    with eotw_zhu_lunch_reframe_in
    
    $ voice_if("audio/voice/zhu5.ogg")
    zhu_name "作——战——？"
    $ voice_if("audio/voice/zhu6.ogg")
    "朱小悠故意拖长声音，在我和猫猫之间来回看。"
    show zhu wavehip_cheerful_2 at eotw_zhu_lunch_zhu zorder 10
    with eotw_zhu_lunch_reframe_in
    zhu_name "猫猫的幸福生活大作战吗？"
    # 调侃的落点：朱笑开，猫猫心虚，沈在一旁浅笑。
    show zhu wavehip_laugh_1
    show mao leanforward_hesitant_1
    show shen armholdangle_gentle_1
    with eotw_zhu_lunch_expression
    $ voice_if("audio/voice/zhu7.ogg")
    zhu_name "我看你刚刚喂人机哥辣条的时候，手都要伸到人机哥嘴巴里了。"
    show zhu wavehip_happy_1
    with eotw_zhu_lunch_expression
    $ voice_if("audio/voice/cheng97.ogg")
    pro_name "咳咳，其实我们在讨论昨天的化学复习册，我记得昨天发了。"
    $ voice_if("audio/voice/cheng98.ogg")
    pro_name "但今天上课的时候全班都像没见过那本书一样。"
    # 听解释到接话只换嘴形，保持相同眉眼。
    show zhu wavehip_cheerful_1
    with eotw_zhu_lunch_expression
    $ voice_if("audio/voice/zhu9.ogg")
    zhu_name "哦？有点意思。"
    # 开始郑重其事地编推理，才把招手姿势换成叉腰；位置和大小不变。
    show zhu handonhip_defiant_4
    show mao leanforward_curious_1
    with eotw_zhu_lunch_pose
    $ voice_if("audio/voice/zhu10.ogg")
    zhu_name "那我宣布，案件升级！"
    $ voice_if("audio/voice/zhu11.ogg")
    zhu_name "这件事一定和那本会让人变成没有灵魂的诅咒之书有关！"
    show shen armholdangle_attentive_2
    with eotw_zhu_lunch_expression
    "朱小悠开始讲图书馆里的诅咒之书。"
    show mao leanforward_worried_1
    with eotw_zhu_lunch_expression
    "谁碰过它，身边的东西就会不见，名字也会被擦掉。"
    "讲到后来，她连人的记忆、监控录像都算了进去。"
    show mao leanforward_surprised_1
    with eotw_zhu_lunch_expression
    pause 0.20
    "我听着越来越像现编的，猫猫吃惊地却连筷子都停了。"
    # 怪谈始终是餐桌闲聊，沿用日常音乐；猫猫的兴趣在这一句转成兴奋。
    show mao leanforward_happy_2
    show zhu handonhip_confident_4
    with eotw_zhu_lunch_expression
    $ voice_if("audio/voice/mao79.ogg")
    mao_name "憨子！"
    show mao at eotw_zhu_lunch_excited
    $ voice_if("audio/voice/mao80.ogg")
    mao_name "咱们有空去图书馆探险一下吧，说不定就能解决谜团了吧。"
    show mao at eotw_zhu_lunch_mao
    show shen armholdangle_teasing_3
    with eotw_zhu_lunch_expression
    $ voice_if("audio/voice/shen45.ogg")
    shen_name "我看你只是想玩吧，真拿你没办法。"

    # 程溯的目光离开餐桌：先退去三人，再切到纪明烛的家徽镜头。
    window hide eotw_cafeteria_gossip_window_out
    hide mao
    hide zhu
    hide shen
    with eotw_cafeteria_gossip_out
    show ji lookback_emblem_angry_3 at eotw_cafeteria_gossip_ji zorder 10
    with eotw_cafeteria_gossip_cut
    window auto show eotw_cafeteria_gossip_window_in
    "我正想吐槽，看见一个女生端着餐盘从墙边经过。"
    # 保持同一张背身图，让家徽有完整的辨认时间。
    pause 0.16
    "校服后背那团红色的螺旋猫爪，是纪明烛。"
    # 猫猫戳我，注意力回到餐桌。先退后入，人物不横移。
    window hide eotw_cafeteria_gossip_window_out
    hide ji
    with eotw_cafeteria_gossip_out
    show mao leanforward_curious_2 at eotw_cafeteria_gossip_mao zorder 15
    show zhu handonhip_confident_4 at eotw_cafeteria_gossip_zhu zorder 10
    show shen armholdangle_gentle_1 at eotw_cafeteria_gossip_shen zorder 10
    with eotw_cafeteria_gossip_cut
    window auto show eotw_cafeteria_gossip_window_in
    "猫猫也看见了，戳了戳我。"
    mao_name "诶，憨子，你看看那个女生，后面画小猫忍者家徽的那个。"
    show zhu handonhip_defiant_4
    with eotw_cafeteria_gossip_expression
    zhu_name "哦？那个女生嘛，我有个关于她的八卦诶..."
    pro_name "她？看着挺老实的，能有什么八卦？"
    # 到卖关子的反问才换表情；程溯插话时不机械收嘴。
    show zhu handonhip_questioning_1
    with eotw_cafeteria_gossip_expression
    zhu_name "不一定哦，昨天我和猫猫出去透气的时候，看见她在卫生间洗脸。嘿，您猜怎么着？"
    show zhu handonhip_awkward_4
    with eotw_cafeteria_gossip_expression
    zhu_name "水龙头突然喷了她一身，领口全湿了。"
    show mao leanforward_happy_2
    show zhu handonhip_gentle_1
    with eotw_cafeteria_gossip_expression
    mao_name "对对，然后我就看见她校服下面好像还穿着jk，就是那种水手服你知道吗。"
    # 同一双眼睛保持兴奋，身体仅轻弹一次。
    show mao at eotw_cafeteria_gossip_excited
    mao_name "这也太酷了，等这周回家后我也要买，也要那样穿。"
    show mao at eotw_cafeteria_gossip_mao
    show zhu handonhip_happy_5
    with eotw_cafeteria_gossip_expression
    zhu_name "就是，校服老老实实穿着多没劲。你看我，外套系腰上，是不是好看多了？"
    show mao leanforward_confident_2
    with eotw_cafeteria_gossip_expression
    mao_name "月妈也会穿啊，袖口卷起来一点，领口也不拉满。你看，超级可爱的。"
    show zhu handonhip_laugh_2
    with eotw_cafeteria_gossip_expression
    zhu_name "哦吼吼，月妈这样穿，是不是有喜欢的..."
    # 玩笑落到沈照月身上，先给她一个反应，再让她小声否认。
    show shen armholdangle_hesitant_1
    show mao leanforward_confident_1
    with eotw_cafeteria_gossip_expression
    pause 0.22
    "一瞬间，沈照月憋红了脸。"
    shen_name "哪有...别拿我开涮了，快吃饭。"
    show zhu handonhip_questioning_1
    with eotw_cafeteria_gossip_expression
    pause 0.12
    zhu_name "那就是有了？"
    # 餐桌上的玩笑还在继续，给一次笑闹的收尾表情。
    show mao leanforward_happy_4
    show zhu handonhip_laugh_2
    show shen armholdangle_huff_1
    with eotw_cafeteria_gossip_expression
    "她们在餐桌上嘻嘻哈哈，而我的思绪又慢慢转到了纪明烛身上。"
    # 注意力转入内心：人物缓慢淡去，日常音乐轻压，背景保持不动。
    hide mao
    hide zhu
    hide shen
    with eotw_cafeteria_gossip_thought
    pause 0.18
    "牧羊人，黑板上的答案..."
    "到底是什么意思呢..."
    pause 0.16
    "得找机会问问她。"
    # 本场音乐压低只用于内心独白；图书馆转场前恢复。

    # 空景先行，轻压音乐；前四句让读者看清图书馆的空间。
    window hide eotw_library_intro_window_out
    scene bg library_day at eotw_0831_bg_fixed
    with eotw_library_intro_arrival
    pause 0.22
    window auto show eotw_library_intro_window_in
    "吃完饭，猫猫嚷着要去图书馆踩点，朱小悠也跟着起哄。"
    "我看了眼时间，催她们快去快回。"
    "图书馆里倒比外面凉快。"
    pause 0.16
    "大厅足有五六间教室那么大，却只看见我们四个。她们一说话，远处都能听到回声。"
    # 朱小悠开口提出点子时才让三人入画；恢复日常对话的音乐音量。
    show mao leanforward_curious_2 at eotw_library_intro_mao zorder 15
    show zhu handonhip_defiant_4 at eotw_library_intro_zhu zorder 10
    show shen armholdangle_attentive_2 at eotw_library_intro_shen zorder 10
    with eotw_library_intro_enter
    $ voice_if("audio/voice/zhu12.ogg")
    zhu_name "人机哥，我有一个点子。"
    # 同一姿势和视线说完整个猜想。
    pause 0.12
    $ voice_if("audio/voice/zhu13.ogg")
    zhu_name "你说有没有可能就是..."
    zhu_name "你的记忆是正确的，但我们的记忆被某些人篡改了呢？"
    $ voice_if("audio/voice/cheng99.ogg")
    pro_name "你这话...有点像中二病，还是注重现实的好。"
    # 被吐槽后才转为不满，两句抱怨保持同一张睁眼开口表情。
    show zhu handonhip_complain_3
    with eotw_library_intro_expression
    $ voice_if("audio/voice/zhu14.ogg")
    zhu_name "呜哇，典型的人机发言出现了。"
    $ voice_if("audio/voice/zhu15.ogg")
    zhu_name "“现实”两个字从你嘴里说出来就像判决书，给我美好的想象力宣判了死刑。"
    # 沈照月把话题接回日常；朱小悠收住抱怨，转为倾听。
    show zhu handonhip_confident_4
    show shen armholdangle_confident_1
    with eotw_library_intro_expression
    $ voice_if("audio/voice/shen46.ogg")
    shen_name "明明都是学习资料，大家却宁愿挤在教室里刷题。"
    show shen armholdangle_confident_1 at eotw_gate_delight(1560) zorder 15
    $ voice_if("audio/voice/shen47.ogg")
    shen_name "这里又凉快又安静，下次可以带卷子过来写。"
    show mao leanforward_teasing_2
    with eotw_library_intro_expression
    $ voice_if("audio/voice/mao81.ogg")
    mao_name "哎呀月妈，你连下次写卷子的地方都挑好了啊。"
    # 从打趣到兴奋：只在这一句给猫猫一次小幅弹动。
    show mao leanforward_happy_2
    with eotw_library_intro_expression
    show mao at eotw_library_intro_excited
    $ voice_if("audio/voice/mao82.ogg")
    mao_name "人家刷题是为了高考，我们来图书馆是为了破案，多帅！"
    show mao at eotw_library_intro_mao
    show zhu handonhip_happy_5
    with eotw_library_intro_expression
    $ voice_if("audio/voice/zhu16.ogg")
    zhu_name "对对对，我们是“校园未解之谜特别调查小组”，简称——特调组。"
    # 起名之后留半拍，沈照月笑着收住，接原有拿饮料的下一段。
    pause 0.20
    show shen armholdangle_laugh_1
    with eotw_library_intro_expression
    $ voice_if("audio/voice/shen48.ogg")
    shen_name "真是...起名鬼才啊。"
    # 接住上一句笑意，猫猫换姿势递饮料，三人的位置和大小不变。
    $ renpy.music.stop(channel="eotw_bottle_fx", fadeout=0.0)
    show mao chinpocket_happy_2 at eotw_library_bottle_mao zorder 15
    show shen armholdangle_apologetic_1 at eotw_library_bottle_shen zorder 10
    with eotw_library_bottle_pose
    "猫猫从包里掏出一瓶饮料，冲我晃了晃。"
    show mao chinpocket_confident_2
    with eotw_library_bottle_expression
    $ voice_if("audio/voice/mao83.ogg")
    mao_name "憨子，补给时间到！来，喝口水提提神，不然你的CPU就该烧坏了。"
    $ voice_if("audio/voice/cheng100.ogg")
    pro_name "我就不了，比起饮料我其实更喜欢喝矿泉水。"
    show mao leanforward_triumphant_3
    with eotw_library_bottle_expression
    $ voice_if("audio/voice/mao84.ogg")
    mao_name "我知道的，我知道的，所以才让你尝尝鲜，来一口。"
    show zhu handonhip_laugh_2 at eotw_library_bottle_zhu zorder 10
    with eotw_library_bottle_expression
    $ voice_if("audio/voice/zhu17.ogg")
    zhu_name "哎呀别光给他，友情平分一下嘛。"
    show zhu handonhip_defiant_4
    with eotw_library_bottle_expression
    $ voice_if("audio/voice/zhu18.ogg")
    zhu_name "来，我替你测试一下间接接吻的心动程度。"
    pro_name "这不对吧，你这晃来晃去的，一打开饮料不就该喷出来了。"
    "但好像没人听到我的吐槽，朱小悠一边起哄，一边伸手去抢饮料。"
    # 只在手滑这一拍集中反应；落地声不占用原有语音通道。
    show mao leanforward_panic_1 at eotw_library_bottle_mao zorder 15
    show zhu handonhip_surprised_1
    show shen armholdangle_surprised_3
    with eotw_library_bottle_reaction
    show mao at eotw_library_bottle_startled
    #$ eotw_bottle_play_drop()
    "结果手滑，瓶子直接从猫猫指间弹出去，落在地上。"
    show mao at eotw_library_bottle_mao
    $ voice_if("audio/voice/mao85.ogg")
    mao_name "哇——我的水！"
    # 惊慌落下后看着瓶子滚；不用摇屏或移人去模拟不存在的道具。
    show mao leanforward_surprised_1
    with eotw_library_bottle_expression
    #$ eotw_bottle_play_roll()
    "瓶子咕噜噜地滚了出去，转眼就到了几步开外。"

    pause 0.16
    "我以为它很快就会停下，可它越滚越远，丝毫没有要停的意思。"
    $ voice_if("audio/voice/zhu19.ogg")
    zhu_name "诶诶诶？这也太诡异了吧，我刚才没有用这么大力气啊。"
    $ voice_if("audio/voice/cheng101.ogg")
    pro_name "可能刚才抢的时候又推了一把，你没注意。"
    # 一起吐槽时用自然闭眼的开口差分，留住两人的默契。
    show mao leanforward_teasing_2
    show zhu handonhip_complain_1
    with eotw_library_bottle_expression
    duo_name "呜哇，典型的人机发言出现了。"
    pro_name "..."
    # 追过去用空景过渡，瓶子停下便结束滚动声。
    window hide eotw_library_bottle_window_out
    #$ renpy.music.stop(channel="eotw_bottle_fx", fadeout=0.25)
    scene bg library_day at eotw_0831_bg_fixed
    with eotw_library_bottle_empty
    pause 0.18
    window auto show eotw_library_bottle_window_in
    "我们沿着过道追了过去。瓶子从几排书架旁一路滚过，最后才慢慢停下。"
    show mao chinpocket_curious_1 at eotw_library_bottle_mao zorder 15
    show zhu wavehip_surprised_1 at eotw_library_bottle_zhu zorder 10
    show shen armholdangle_attentive_2 at eotw_library_bottle_shen zorder 10
    with eotw_library_bottle_pose
    $ voice_if("audio/voice/zhu20.ogg")
    zhu_name "哎？不会就是传说中的诅咒之角落吧。"
    show zhu wavehip_awkward_4
    with eotw_library_bottle_expression
    $ voice_if("audio/voice/cheng103.ogg")
    pro_name "刚刚还诅咒之书，现在又诅咒之角落，其实就是你一拍脑袋瞎想出来的吧?"
    show mao chinpocket_speaking_1
    with eotw_library_bottle_expression
    $ voice_if("audio/voice/mao86.ogg")
    mao_name "你就不能偶尔配合一下气氛嘛。"
    # 弯腰检查时退回空景；给后面的管理员画外音留下空间。
    window hide eotw_library_bottle_window_out
    $ renpy.music.stop(channel="eotw_bottle_fx", fadeout=0.0)
    hide mao
    hide shen
    hide zhu
    with eotw_library_bottle_empty
    window auto show eotw_library_bottle_window_in
    "瓶子停在一排旧书架旁。我弯腰捡起来，顺着过道往回看了一眼。"
    "一排，两排，三排……我们刚才站的地方还在那头。"
    pause 0.18
    "我把瓶子横过来。小悠要是真只推了那么一下，那我从这边轻轻往回一推——"
    # 结束本段的音量处理，再交还原有管理员剧情。

    # 管理员先在画外打断，前两句保持捡瓶后的空景。
    tu_name "你们几个不好好学习，在图书馆里打闹，很好玩是吗？哪个班的？"
    pause 0.12
    "这声音冷不丁从背后传来，我们几个都吓了一跳。"
    # 回头才看见管理员，之后完整听完这一段提醒。
    window hide eotw_library_permission_window_out
    show lwoman as tu at eotw_library_permission_librarian zorder 10
    with eotw_library_permission_pose
    window auto show eotw_library_permission_window_in
    "回头一看，图书馆管理员阿姨不知什么时候站到了我们身后。"
    $ voice_if("audio/voice/cheng104.ogg")
    pro_name "对不起，刚才不小心把水掉了。已经捡起来了，我们不闹了。"
    tu_name "这里是图书馆，不是游乐场。"
    tu_name "别在这里影响别人看书，上个高中还跟小孩一样。"
    "我把瓶子塞回猫猫手里，看见阿姨胸牌上的字。"
    # 胸牌信息由原旁白交代；稍留时间让这条线索落下来。
    pause 0.18
    "图书馆管理员 / 监控室管理员"
    "原来监控也是她管。"
    # 同学们接话的完整一组镜头；管理员的短问留在画外。
    hide tu
    show mao chinpocket_apologetic_2 at eotw_gate_delight(360) zorder 15
    show zhu wavehip_apologetic_1 at eotw_library_permission_zhu zorder 10
    show shen armholdangle_glance_neutral_1 at eotw_library_permission_shen zorder 10
    with eotw_library_permission_pose
    $ voice_if("audio/voice/mao87.ogg")
    mao_name "阿姨，我们知道错了啦。"
    show mao chinpocket_speaking_1
    with eotw_library_permission_expression
    $ voice_if("audio/voice/mao88.ogg")
    mao_name "不过我们今天来，其实是有正事要问您。"
    tu_name "正事？你们几个？"
    show zhu wavehip_confident_3
    with eotw_library_permission_expression
    $ voice_if("audio/voice/zhu21.ogg")
    zhu_name "特调组正在调查校园未解之谜——"
    # 被程溯打断时朱小悠收住话，猫猫也跟着认真听。
    show zhu wavehip_apologetic_1
    show mao chinpocket_hesitant_1
    with eotw_library_permission_expression
    "怕朱小悠又说什么奇怪的话，我赶紧打断。"
    $ voice_if("audio/voice/cheng105.ogg")
    pro_name "咳咳，我们班的化学复习册莫名其妙少过一批，可能被偷了。"
    $ voice_if("audio/voice/cheng106.ogg")
    pro_name "我们想确认一下，昨晚的监控有没有坏过。"
    $ voice_if("audio/voice/cheng107.ogg")
    pro_name "或者说，学校有没有出现过领书记录对不上的情况?"
    # 问题说完再切回管理员，整个规定与申请条件都留在这一镜。
    hide mao
    hide zhu
    hide shen
    show lwoman as tu at eotw_library_permission_librarian zorder 10
    with eotw_library_permission_pose
    "管理员阿姨推了推眼镜，无奈地看着我们。"
    tu_name "监控坏没坏，轮得到你们几个学生操心吗？"
    tu_name "谁让你们来看监控了？"
    tu_name "你们这些孩子，一天到晚脑子里都在想些什么怪东西。"
    pause 0.14
    tu_name "监控录像属于学校重要资料，没有老师的书面批示，任何人都不能看。"
    tu_name "这是规定，听懂了吗？"
    $ voice_if("audio/voice/cheng109.ogg")
    pro_name "明白了。"
    $ voice_if("audio/voice/cheng110.ogg")
    pro_name "也就是说，如果我们拿到班主任或者年级组的书面说明，就可以申请调阅？"
    pause 0.18
    tu_name "...对。"
    tu_name "但我劝你们，别把精力浪费在这些乱七八糟的事上。"
    tu_name "高中了，好好学习才是正事。"
    # 出门先给走廊空景，让被训后的停顿与地点变化连在一起。
    window hide eotw_library_permission_window_out
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_library_permission_scene
    pause 0.16
    window auto show eotw_library_permission_window_in
    "阿姨说完，朝门口摆了摆手。"
    "我们几个互相看了一眼，谁也没再接话，灰溜溜地退到了走廊上。"
    show mao chinpocket_upset_2 at eotw_library_permission_mao zorder 15
    show zhu handonhip_questioning_1 at eotw_library_permission_zhu zorder 10
    show shen armholdangle_neutral_1 at eotw_library_permission_shen zorder 10
    with eotw_library_permission_pose
    $ voice_if("audio/voice/mao89.ogg")
    mao_name "呜——好凶。"
    # 话题回到登记记录时，猫猫收住抱怨。
    show mao chinpocket_hesitant_1
    with eotw_library_permission_expression
    $ voice_if("audio/voice/cheng111.ogg")
    pro_name "登记表上只有一次领书记录。"
    $ voice_if("audio/voice/cheng112.ogg")
    pro_name "而且还是今天早上登记的，难道是昨晚忘记登记了？"
    show shen armholdfront_confused_2
    with eotw_library_permission_expression
    $ voice_if("audio/voice/shen49.ogg")
    shen_name "教务处那边每发一次书都会登记下来。"
    $ voice_if("audio/voice/shen50.ogg")
    shen_name "如果昨天发了，那么应该登记上了才对吧..."
    show shen armholdfront_skeptical_1 at eotw_gate_delight(1560) zorder 15
    shen_name "难道说有人修改了登记表？"
    show zhu handonhip_happy_5
    with eotw_library_permission_expression
    $ voice_if("audio/voice/zhu22.ogg")
    zhu_name "哇，听起来好像侦探漫画里那种内部犯罪。"
    show zhu handonhip_questioning_1
    with eotw_library_permission_expression
    $ voice_if("audio/voice/zhu23.ogg")
    zhu_name "但感觉没什么动机诶。"
    show shen armholdangle_glance_questioning_1
    with eotw_library_permission_expression
    shen_name "是啊，好端端的偷练习册干嘛..."
    # 诅咒猜想一口气说完，不逐句改眼神。
    show zhu handonhip_defiant_4
    with eotw_library_permission_expression
    $ voice_if("audio/voice/zhu24.ogg")
    zhu_name "会不会就是那个传说中的诅咒之书搞的鬼。"
    zhu_name "把登记修改了然后删除了大家的记忆？"
    show zhu handonhip_awkward_4
    with eotw_library_permission_expression
    $ voice_if("audio/voice/cheng114.ogg")
    pro_name "所以说诅咒之书什么的就是你编的吧?"
    $ voice_if("audio/voice/cheng115.ogg")
    pro_name "但如果有人真改过登记，要不去查查监控？"
    # 找老师申请批示成为可行办法，猫猫重新提起精神。
    show mao chinpocket_confident_2 at eotw_gate_delight(360) zorder 15
    show zhu handonhip_confident_4
    with eotw_library_permission_expression
    $ voice_if("audio/voice/mao91.ogg")
    mao_name "对呀对呀！所以我们要去看监控！"
    show mao leanforward_confident_2
    with eotw_library_permission_expression
    $ voice_if("audio/voice/mao92.ogg")
    mao_name "憨子，你不是最会和牢班说话的吗？"
    show mao leanforward_triumphant_3
    $ voice_if("audio/voice/mao93.ogg")
    mao_name "晚上咱俩去找牢班开个批示！有这个就能看了吧？"
    show shen armholdfront_speaking_4
    with eotw_library_permission_expression
    $ voice_if("audio/voice/shen51.ogg")
    shen_name "别一去就跟老师说什么潜入计划，好好讲丢书的事。"
    # 沈照月转正说明期限，三人的位置和尺寸保持不变。
    pause 0.16
    show shen armholdfront_speaking_1 at eotw_library_permission_shen zorder 10
    show mao chinpocket_curious_1
    show zhu handonhip_questioning_1
    with eotw_library_permission_pose
    $ voice_if("audio/voice/shen52.ogg")
    shen_name "还有，真要查的话得今晚去。"
    shen_name "那台机器周二零点会清理上一周的录像，昨天正好是周日。"
    pause 0.18
    show shen armholdfront_skeptical_1
    $ voice_if("audio/voice/shen53.ogg")
    shen_name "之前帮老师导过录像，我记得这个设置。拖到明天，可能就找不到昨天那段了。"
    # 有了拷贝录像的办法，音乐缓慢回到日常音量。
    shen_name "我还有带U盘，拷完过几天再一起看。"
    pro_name "你居然还有U盘，帮大忙了。"
    show shen armholdfront_speaking_4
    with eotw_library_permission_expression
    shen_name "能帮上忙就行。"
    $ voice_if("audio/voice/cheng116.ogg")
    pro_name "那我放学就去找班主任，把情况说清楚。"
    $ voice_if("audio/voice/cheng117.ogg")
    pro_name "而且，如果这件事真有人在背后动手脚，早一点弄清楚比较好。"
    show zhu handonhip_happy_5
    show shen armholdfront_gentle_1
    with eotw_library_permission_expression
    $ voice_if("audio/voice/zhu25.ogg")
    zhu_name "我支持！"
    show zhu handonhip_defiant_4
    with eotw_library_permission_expression
    $ voice_if("audio/voice/zhu26.ogg")
    zhu_name "不然哪天真出现诅咒之书，把你们一个个都洗脑成僵尸。"
    pro_name "怎么又加了僵尸这个设定..."
    pro_name "你就是想到什么说什么吧。"
    # 计划确定后用轻松反应收尾，口号才给猫猫一次小动作。
    show mao chinpocket_happy_2
    show zhu handonhip_awkward_4
    with eotw_library_permission_expression
    $ voice_if("audio/voice/mao94.ogg")
    mao_name "行，那就这么说定啦。"
    $ voice_if("audio/voice/mao95.ogg")
    mao_name "今晚晚自习之后，我们去围堵牢班申请批示！"
    show mao chinpocket_calling_1
    with eotw_library_permission_expression
    show mao at eotw_library_permission_excited
    mao_name "特调组行动！"
    pro_name "围堵又是什么鬼..."
    show mao at eotw_library_permission_mao
    "她喊着口号，还像模像样地举了举拳头。"
    # 口号过后，留两句空景给程溯盘算晚上的时间。
    window hide eotw_library_permission_window_out
    hide mao
    hide shen
    hide zhu
    with eotw_library_permission_empty
    pause 0.12
    window auto show eotw_library_permission_window_in
    "我在心里算了算，晚自习后拿到批示，再去拷录像，应该还来得及。"
    "还不知道有没有拍到那批书，不过有沈照月的话应该没问题。"
    "她好像很有经验的样子..."
    # 回到教室结束这一段；夜间的原有切景和配乐留给下一场。
    window hide eotw_library_permission_window_out
    scene bg classroom_day at eotw_0831_bg_fixed
    with eotw_library_permission_scene
    window auto show eotw_library_permission_window_in
    "预备铃声响起，我们赶紧回了教室。"
    window hide eotw_0831_window_out
    scene bg classroom_night at eotw_0831_bg_fixed
    with eotw_0831_scene
    window auto show eotw_0831_window_in
    # 夜间切景沿用上一段；前四句留空景，先建立自习课的安静。
    "第一节晚自习开始了。"
    "刚吃完晚饭，空气里还有饭菜的味道。"
    "前排有人在补作业，后排有人趴在桌上睡觉。"
    "我把数学卷子摊开，刚写完第一道选择题，就听见旁边传来一阵细碎的声音。"
    # 顺着桌斗里的动静看过去，猫猫才进入画面。
    show mao chinpocket_confident_1 at eotw_sushi_mao zorder 15
    with eotw_sushi_pose
    "猫猫在桌斗里捏一包薯片，咔咔响了半天。"
    pro_name "你又在搞什么奇怪的东西？"
    show mao chinpocket_confident_2
    with eotw_sushi_expression
    mao_name "哼哼，我在做猫猫独家神秘料理。"
    pro_name "怎么，捏碎薯片就是制作料理？"
    show mao chinpocket_smug_2
    with eotw_sushi_expression
    mao_name "略略略，外行不要干扰主厨。"
    "她撕开薯片袋，又拿出一袋白米饭。"
    show mao chinpocket_speaking_1
    with eotw_sushi_expression
    mao_name "这是我花两块钱问食堂阿姨买的熟米饭。"
    pro_name "你也是真够闲的。"
    mao_name "等一下你就知道了。"
    "我低头继续做题，还是忍不住往她那边瞟。"
    # 猫猫开始向两个人卖关子，沈照月自然加入双人构图。
    show shen armholdangle_attentive_2 at eotw_sushi_shen zorder 10
    show mao chinpocket_confident_2
    with eotw_sushi_pose
    mao_name "这可是我在滴滴答答网站上学的。"
    mao_name "你们绝对猜不到我要做什么料理。"
    "她把米饭和揉碎的海苔倒进薯片袋，收紧袋口揉了起来。"
    pro_name "莫非你要做饭团？"
    show mao chinpocket_smug_2
    with eotw_sushi_expression
    mao_name "嘿嘿，猜对一半。"
    mao_name "其实是猫猫特制薯片海苔寿司啦。"
    pause 0.16
    show shen armholdangle_apologetic_1
    with eotw_sushi_expression
    shen_name "...你开心就好。"
    # 捏制的几句保持同一个构图，视线由旁白引向手里的料理。
    show mao chinpocket_confident_1
    with eotw_sushi_expression
    "猫猫又拿出一个干净的塑料托，戴好手套，把拌好的米饭填进去压实。"
    "她把米饭倒扣出来，勉强成了形，虽然边上还掉了几粒米吧。"
    show mao chinpocket_happy_2
    with eotw_sushi_expression
    mao_name "看见没有，成型了。"
    pro_name "...还挺有模有样的。"
    pro_name "还真让你做出来了...班主任看见怎么办？"
    show mao chinpocket_smug_2
    with eotw_sushi_expression
    mao_name "没事的，我做的超快，就算看见了我也吃完了，哼哼~"
    "她在饭团外裹上一层海苔，再用塑料小刀切成几块。"
    # 完成时才给一次轻弹；后面的夸奖与起哄都用表情收住。
    show mao chinpocket_cheerful_1
    with eotw_sushi_expression
    show mao at eotw_sushi_finished
    mao_name "完成！"
    # 推来试吃时原地转为前倾，不另外平移或放大。
    show mao at eotw_sushi_mao
    show mao leanforward_happy_2 at eotw_sushi_mao zorder 15
    with eotw_sushi_pose
    "猫猫挑出两块，分别推到我和月妈面前，眼巴巴地等着。"
    mao_name "来来来，你们快尝尝。"
    # 两个人都没有动，猫猫先停下来等；不是每次别人说话都闭嘴。
    show mao leanforward_happy_1
    show shen armholdangle_attentive_2
    with eotw_sushi_expression
    "唉！ 不管了，吃吧！"
    "我给自己鼓完劲，一抬眼，正好跟月妈对上了视线。"
    "……你看我干嘛？我还等着看你呢。"
    pause 0.22
    show mao leanforward_curious_1
    with eotw_sushi_expression
    mao_name "尝尝嘛，你们怎么不吃啊？"
    show mao leanforward_pleading_2
    with eotw_sushi_expression
    mao_name "是不是嫌弃我？"
    pro_name "才吃完饭啊..."
    pro_name "而且现在是学习时间，总感觉吃这个有点怪怪的..."
    show shen armholdangle_gentle_2
    with eotw_sushi_expression
    shen_name "我先尝一口吧。"
    # 嚼了两下才停住：只收住嘴型，保留正常眼睛的高光。
    show shen armholdangle_attentive_2
    with eotw_sushi_expression
    "沈照月拿起一块，放进嘴里。嚼了两下后，她停住了。"
    pause 0.16
    show mao leanforward_curious_1
    with eotw_sushi_expression
    "茂灿星马上凑过去。"
    mao_name "怎么样怎么样？"
    show shen armholdangle_questioning_2
    with eotw_sushi_expression
    shen_name "还可以..."
    show shen armholdangle_gentle_2
    with eotw_sushi_expression
    shen_name "有点咸，配着米饭倒还好。海苔也挺香的。"
    show shen armholdangle_happy_1
    with eotw_sushi_expression
    shen_name "我再拿一块。"
    show mao leanforward_confident_2
    with eotw_sushi_expression
    mao_name "听见没有！专业评价！"
    # 对应挺直腰的动作，原地淡化回插兜姿势。
    show mao chinpocket_confident_1 at eotw_sushi_mao zorder 15
    with eotw_sushi_pose
    "茂灿星立刻挺直腰，一脸得意地看着我。"
    pro_name "还是你们吃吧，我感觉学习的时候就要学习，吃饭的时候..."
    # 程溯没说完就被打断，直接接动作，不插入长停顿或摇屏。
    show mao chinpocket_angry_1
    with eotw_sushi_expression
    "我话还没说完，猫猫就拿起一块寿司，塞进了我嘴里。"
    mao_name "我不管，你就要吃。"
    show mao chinpocket_curious_1
    with eotw_sushi_expression
    "米饭还是温的，嚼得到薯片碎。居然还挺好吃。"
    mao_name "怎么样怎么样，好吃吗？"
    pro_name "咸度刚刚好，海苔也挺脆的。"
    show mao chinpocket_upset_2
    with eotw_sushi_expression
    mao_name "你就不能直接说好吃吗？"
    pause 0.12
    pro_name "好吃。"
    # 终于听到直白的夸奖，只用闭眼满足的笑容回应。
    show mao chinpocket_smug_1
    with eotw_sushi_expression
    "她这才满意，把剩下的几块往中间一推，我们三个分着吃完了。"
    # 沈照月是温和提醒，连续两句保持同一个关切表情。
    show shen armholdangle_glance_curious_2
    with eotw_sushi_expression
    shen_name "不过下次不要在自习课做这个了，我真怕班主任过来。"
    shen_name "要是他看见你做这个肯定会叫家长的吧。"
    show mao chinpocket_speaking_1
    with eotw_sushi_expression
    mao_name "那下次在课间做。"
    pro_name "课间的话米饭都凉了。"
    show mao chinpocket_confident_2
    with eotw_sushi_expression
    mao_name "你这就不懂了吧，寿司要凉凉的才好吃。"
    show shen armholdangle_laugh_1
    with eotw_sushi_expression
    shen_name "好啦好啦~先把桌面收干净吧。"
    show mao chinpocket_happy_1
    with eotw_sushi_expression
    "猫猫把桌上的碎屑拢进塑料袋。我把卷子挪回来，准备接着往下做。"
    show mao chinpocket_happy_2
    with eotw_sushi_expression
    mao_name "明天我准备升级一下，加火腿肠。"
    show shen armholdangle_gentle_2
    with eotw_sushi_expression
    shen_name "那明天在食堂做吧，米饭也不用拎回教室了。"
    show mao chinpocket_cheerful_1
    with eotw_sushi_expression
    mao_name "哇，月妈你简直是天才！"
    pro_name "行，明天再研究寿司，我先接着做题了。"
    # 回到自己的卷子，结束本场；下一句下课旁白及之后的走廊谈话保持原样。
    hide mao
    hide shen
    with eotw_sushi_empty
    # 第一节下课，沿用前场清场后的教室空景。
    "第一节晚自习下课，教室里一下热闹起来，椅子拖得吱吱响。"
    # 同一首BGM连续播放，走出教室时只缓慢降低音量。
    window hide eotw_ji_anchor_window_out
    scene bg corridor_night at eotw_0831_bg_fixed
    with eotw_ji_anchor_scene
    window auto show eotw_ji_anchor_window_in
    "我绕开人群出了教室，趴在走廊的栏杆上。"
    "我想找纪明烛问问那批书的事，又不想当着全班的面提。"
    "等走廊上的人散了些，她才出来。"
    # 等到走廊人少了，她才自然进入视野；站位和大小固定。
    show ji chinfront_teasing_2 at eotw_ji_anchor_ji zorder 10
    with eotw_ji_anchor_pose
    $ voice_if("audio/voice/ji37.ogg")
    ji_name "不卷了？在这站着有事？"
    $ voice_if("audio/voice/cheng118.ogg")
    pro_name "我在等你。"
    $ voice_if("audio/voice/cheng119.ogg")
    pro_name "你每次都会等人群差不多散了才出来。"
    # 被说中习惯时短暂收住玩笑，沉默使用闭嘴差分。
    pause 0.16
    show ji chinfront_neutral_1
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji38.ogg")
    ji_name "..."
    show ji chinfront_speaking_3
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji39.ogg")
    ji_name "说吧，怎么回事？"
    show ji chinfront_neutral_1
    with eotw_ji_anchor_expression
    "她在我旁边靠上栏杆，脸上还带着点笑。"
    $ voice_if("audio/voice/cheng120.ogg")
    pro_name "我想问问早上那批化学复习册的事。"
    show ji chinfront_teasing_2
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji40.ogg")
    ji_name "那批“没发过”的书？我还以为你不打算问了。"
    $ voice_if("audio/voice/cheng121.ogg")
    pro_name "早上是你先说，书可能还没发的。"
    $ voice_if("audio/voice/cheng122.ogg")
    pro_name "真的只是随口一说？"
    show ji chinside_awkward_2
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji41.ogg")
    ji_name "你都记得这么清楚了，还来问我？"
    # 念台词时短暂闭眼自得，保持调侃的语气。
    show ji chinfront_confident_4
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji42.ogg")
    ji_name "天空呢，其实是无色的，它并没有欺骗你，而是你的眼睛欺骗了你自己。"
    pro_name "先别念台词了。我在认真问你。"
    show ji chinfront_questioning_2
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji43.ogg")
    ji_name "你是想问，昨天到底有没有发书？"
    show ji chinfront_neutral_1
    with eotw_ji_anchor_expression
    "她看向操场，没有立刻回答。"
    pause 0.22
    show ji chinfront_questioning_2
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji44.ogg")
    ji_name "你明明记得发过。"
    show ji chinfront_speaking_3
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji45.ogg")
    ji_name "怎么还非得听我说，才能放心？"
    $ voice_if("audio/voice/cheng123.ogg")
    pro_name "我想知道，你记得的是不是跟我一样。"
    show ji armscrossed_awkward_1
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji46.ogg")
    ji_name "我倒想先问问，你有没有怀疑过自己？"
    $ voice_if("audio/voice/cheng124.ogg")
    pro_name "当然想过。可昨晚的事，我记得清清楚楚。"
    $ voice_if("audio/voice/cheng125.ogg")
    pro_name "你就不能先回答我的问题？"
    show ji armscrossed_awkward_4
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji47.ogg")
    ji_name "别急，就再问一句。"
    # 反问程溯相信什么时，交叉手臂转入认真谈话；原地淡换。
    show ji armscrossed_questioning_2 at eotw_ji_anchor_ji zorder 10
    with eotw_ji_anchor_pose
    $ voice_if("audio/voice/ji49.ogg")
    ji_name "要是我也说没发过，你还会接着查吗？"
    "又绕回来了。我就是想问，她到底记不记得发过书。"
    show ji armscrossed_serious_1
    with eotw_ji_anchor_expression
    "她顿了顿，往我这边凑近了些。"
    show ji armscrossed_talk_calm_1
    with eotw_ji_anchor_expression
    ji_name "先别急，我不是说你记错了。"
    show ji armscrossed_talk_serious_1
    with eotw_ji_anchor_expression
    ji_name "我只是想知道，你会不会跟着他们改口。"
    ji_name "哪怕有一天，连我也说你记错了。"
    $ voice_if("audio/voice/ji50.ogg")
    "我有些不耐烦，正想回教室。"
    show ji armscrossed_reassuring_1
    with eotw_ji_anchor_expression
    ji_name "好吧，有件事我可以告诉你。"
    $ voice_if("audio/voice/ji51.ogg")
    ji_name "昨天发书的事，我也记得。"
    # 确认她也记得之后才进入调查曲；这一段承诺保持同一基准。
    $ voice_if("audio/voice/cheng126.ogg")
    pro_name "你也记得？那我得去跟猫猫她们说..."
    # 紧接程溯未说完的话，不在“嘘”前加停顿。
    show ji armscrossed_talk_serious_1
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji52.ogg")
    ji_name "嘘。"
    $ voice_if("audio/voice/ji54.ogg")
    ji_name "先别跟别人说我也记得。"
    $ voice_if("audio/voice/ji55.ogg")
    ji_name "我怕大家又都说“没发过”，到最后，连我自己都跟着信了。"
    # 从提醒程溯转为说自己的需要，第二次也是最后一次换身体姿势。
    show ji chinside_talk_hesitant_1 at eotw_ji_anchor_ji zorder 10
    with eotw_ji_anchor_pose
    $ voice_if("audio/voice/ji56.ogg")
    ji_name "所以，我想请你帮个忙。"
    $ voice_if("audio/voice/cheng127.ogg")
    pro_name "什么忙？"
    show ji chinside_reassuring_1
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji58.ogg")
    ji_name "替我记住今天这段话。"
    show ji chinside_talk_worried_1
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji59.ogg")
    ji_name "我要是哪天也说，昨天根本没发过书..."
    $ voice_if("audio/voice/ji60.ogg")
    ji_name "你就拿今天的话来问我，看看我还能不能想起来。"
    show ji chinside_teasing_1
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji61.ogg")
    ji_name "就当帮我留个备份吧。"
    ji_name "总得有人记着，我原先说的是什么。"
    $ voice_if("audio/voice/cheng128.ogg")
    pro_name "所以，你是看中了我的记性？"
    show ji chinside_talk_serious_1
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji62.ogg")
    ji_name "不光是这个。"
    # 肯定的是程溯愿意帮忙，只稍微放柔，不做告白式的重转场。
    pause 0.12
    show ji chinside_reassuring_1
    with eotw_ji_anchor_expression
    ji_name "别人都不问了，你还专门来找我。"
    ji_name "我想，你应该也不愿意就这么算了吧。"
    ji_name "这件事就叫“观测者之门计划”好了。"
    $ voice_if("audio/voice/ji63.ogg")
    ji_name "怎么样，听着还不错吧？"
    show ji chinside_talk_serious_1
    with eotw_ji_anchor_expression
    ji_name "不过，刚才拜托你的事，我是认真的。"
    # 望向操场后保持同一视线，沉默和压低的音乐承接后面的担忧。
    show ji chinside_thoughtful_1
    with eotw_ji_anchor_expression
    "她说到这里停了下来，望着操场，好一会儿没有再接话。"
    pause 0.38
    "这个计划的名字还是那么中二。不过，她也觉得那批书不对劲，我想听听她还知道些什么。"
    show ji chinside_talk_worried_4
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji66.ogg")
    ji_name "还有，如果哪天...我也不见了。"
    ji_name "连身边的人都说，不记得有我这个人。"
    # 只在强调“你记得我”时回看程溯，之后连续说完，不反复换眼神。
    show ji chinside_talk_worried_1
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/ji72.ogg")
    ji_name "只要你还记得我，就别当我从来没存在过。"
    $ voice_if("audio/voice/ji73.ogg")
    ji_name "以后要是跟人说起我，记得把我讲得厉害一点。"
    pause 0.20
    show ji chinside_worried_1
    with eotw_ji_anchor_expression
    $ voice_if("audio/voice/cheng130.ogg")
    pro_name "..."
    "“我怎么可能忘记呢……”这句话，我差点就说出口了。"
    "那天在医院，我都把猫猫给忘掉了..."
    $ voice_if("audio/voice/cheng131.ogg")
    pro_name "等等，你为什么会觉得自己会..."
    # 上课铃直接打断提问，调查曲保持低位，不在她离开前突然抬升。
    "我还没问完，上课铃就响了。"
    show ji chinside_thoughtful_1
    with eotw_ji_anchor_expression
    "纪明烛移开了目光，没有回答。"
    # 把认真藏回笑容后离开，留最后一句空景给程溯。
    show ji chinside_gentle_3
    with eotw_ji_anchor_expression
    "她轻轻一笑，转身推开教室门。"
    hide ji
    with eotw_ji_anchor_empty
    "我还站在栏杆边，她已经走进了教室。"
    window hide eotw_0831_window_out
    scene bg classroom_night at eotw_0831_bg_fixed
    with eotw_0831_scene
    window auto show eotw_0831_window_in
    # 延续走廊谈话后的原教室切景，以一条空景旁白开始。
    "第二节晚自习没人盯着，班里的说话声又多了起来。"
    show mao chinpocket_speaking_1 at eotw_classroom_care_mao zorder 15
    with eotw_classroom_care_pose
    $ voice_if("audio/voice/mao96.ogg")
    mao_name "憨子，门口帮我看一眼啊。"
    $ voice_if("audio/voice/cheng132.ogg")
    pro_name "你又想干嘛？"
    show mao chinpocket_confident_2
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/mao97.ogg")
    mao_name "还能干嘛，学习太伤身了，适当娱乐有益身心健康。"
    # 摸出掌机后收住嘴型，抽屉和桌下的动作交给原旁白。
    show mao chinpocket_confident_1
    with eotw_classroom_care_expression
    "她从抽屉里摸出一台掌机，往门口瞄了一眼，才把它藏到桌沿下面，按亮屏幕。"
    $ voice_if("audio/voice/cheng133.ogg")
    pro_name "...你怎么会有这个？学校不是早就明令禁止了吗？"
    show mao chinpocket_happy_2
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/mao98.ogg")
    mao_name "当然不是我的啦，这是月妈的。"
    $ voice_if("audio/voice/cheng134.ogg")
    pro_name "啊？"
    # 沈照月抬头才进入双人画面，视线自然落到被供出来的人身上。
    mao_name "再说了校规就是摆设而已，你看校规还说不能带手机呢。"
    mao_name "但全班上所有人都带手机了。"
    show shen armholdangle_attentive_1 at eotw_classroom_care_shen zorder 10
    with eotw_classroom_care_pose
    "沈照月停下笔，抬头看了猫猫一眼。"
    show shen armholdangle_apologetic_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen54.ogg")
    shen_name "怎么那么快就把我给供出去了？"
    show mao chinpocket_laugh_2
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/mao99.ogg")
    mao_name "憨子是自己人，没事的，我给你讲，月妈书包里违禁物品可多了。"
    show shen armholdangle_sigh_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen55.ogg")
    shen_name "唉...还不是你求我给你看的。"
    show mao chinpocket_happy_1
    show shen armholdangle_attentive_1
    with eotw_classroom_care_expression
    "她从后排探过身，看了看猫猫手里的掌机。"
    show shen armholdangle_questioning_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen56.ogg")
    shen_name "而且那是我初中时买的旧机器了，被你这么一说好像是什么新奇东西一样。"
    show mao chinpocket_speaking_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/mao100.ogg")
    mao_name "但就是好玩啊，昨天看你玩，真是太强了，大神级别啊！"
    $ voice_if("audio/voice/cheng135.ogg")
    pro_name "看不出来，你给人的第一印象是语文卷子写得很好。"
    pause 0.16
    show shen armholdangle_glance_gentle_2
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen57.ogg")
    shen_name "...这种评价听起来好微妙。"
    "沈照月轻咳了两声，看着有些不好意思。"
    show shen armholdangle_wry_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen58.ogg")
    shen_name "以前我堂哥经常带我打游戏啦，打多了自然就会了。"
    show shen armholdangle_gentle_2
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen59.ogg")
    shen_name "不过现在主要任务还是学习，游戏只是偶尔放松一下。"
    show mao chinpocket_smug_2
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/mao101.ogg")
    mao_name "听见没，憨子，这才是张弛有度的典范。"
    show mao chinpocket_happy_2
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/mao102.ogg")
    mao_name "周末去月妈家开黑怎么样？我带小悠，你带你自己就行了。"
    # 第一次组队宣言轻弹一次；不把普通说话都处理成身体运动。
    show mao chinpocket_confident_2
    with eotw_classroom_care_expression
    show mao at eotw_classroom_care_excited
    $ voice_if("audio/voice/mao103.ogg")
    mao_name "到时候四人小队一出场，谁都挡不住！"
    show mao at eotw_classroom_care_mao
    show shen armholdangle_glance_questioning_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen60.ogg")
    shen_name "啊？周末的话..."
    $ voice_if("audio/voice/cheng136.ogg")
    pro_name "周末...我想想看啊。"
    "周末还有两套卷子要做。要真去的话估计就没时间写卷子了。"
    show mao chinpocket_curious_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/mao104.ogg")
    mao_name "你那是什么眼神，难道说...你想偷偷卷？"
    $ voice_if("audio/voice/cheng137.ogg")
    pro_name "我只是单纯觉得，我们都高三了，周末还是好好学习的好。"
    show mao chinpocket_angry_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/mao105.ogg")
    mao_name "你听听你说的还是人话吗，周末还要卷，我都快焦虑死了。"
    show shen armholdangle_questioning_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen61.ogg")
    shen_name "焦虑你还要打游戏...那不就更焦虑了吗？"
    show mao chinpocket_calling_1
    with eotw_classroom_care_expression
    mao_name "阿巴阿巴我听不见喵。"
    # 玩笑自然收住；猫猫继续玩掌机，直到第76句转头才再换表情。
    show mao chinpocket_happy_1
    show shen armholdangle_worried_1
    with eotw_classroom_care_expression
    "沈照月叹了口气，又看向我。"
    pause 0.20
    show shen armholdangle_questioning_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen62.ogg")
    shen_name "其实...我想问一下，你真的打算把书的事情查下去吗？"
    $ voice_if("audio/voice/cheng138.ogg")
    pro_name "为什么这么问？"
    show shen armholdangle_questioning_3
    with eotw_classroom_care_expression
    shen_name "可登记表上确实只有今天那一次。"
    shen_name "老师也说昨天没领。我还是觉得，忘了发的可能大一些。"
    # 等程溯回答时才闭嘴，下一句放轻声音不另换姿势。
    show shen armholdangle_worried_1
    with eotw_classroom_care_expression
    "但纪明烛也记得,那就说明我的记忆没有问题。"
    "不过月妈也是好心，耐心听完吧..."
    show shen armholdangle_apologetic_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen63.ogg")
    shen_name "小悠说的那些诅咒之书、循环之类的...我觉得她更多是想到什么就说什么。"
    # 真正介意的是程溯的身体；停顿放在两条原语音调用之前。
    pause 0.16
    show shen armholdangle_hesitant_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen64.ogg")
    $ voice_if("audio/voice/shen65.ogg")
    shen_name "嗯...我的意思是...你现在身体刚好没多久。"
    $ voice_if("audio/voice/shen66.ogg")
    shen_name "住院那段时间，其实大家都挺担心你的。"
    $ voice_if("audio/voice/shen67.ogg")
    shen_name "那几天我和猫猫轮着去医院。"
    $ voice_if("audio/voice/shen68.ogg")
    shen_name "你躺在病床上，一句话都不说，眼睛却睁得很亮，好像在盯着天花板上的某个点。"
    show shen armholdangle_surprised_1
    with eotw_classroom_care_expression
    $ voice_if(None)  # 本句已改写，旧 shen69.ogg 待重录。
    show shen armholdangle_glance_questioning_2
    with eotw_classroom_care_expression
    shen_name "猫猫说，你刚醒时连她的名字都想不起来。我听了真的很害怕。"
    $ voice_if(None)  # 本句已改写，旧 shen70.ogg 待重录。
    show shen armholdangle_glance_hesitant_1
    shen_name "我在想，要是你一直记不起我们怎么办。"
    # 这次笑还带着后怕，不使用开怀或闭眼大笑。
    pause 0.18
    show shen armholdangle_wry_1
    with eotw_classroom_care_expression
    "她勉强笑了笑。"
    show shen armholdangle_gentle_2
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen71.ogg")
    shen_name "后来你能坐起来看书了，不记得的地方，就一点点重新补。"
    $ voice_if("audio/voice/shen72.ogg")
    shen_name "甚至比住院前还认真。"
    show shen armholdangle_glance_happy_2
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen73.ogg")
    shen_name "我那时候就想，你留在我们这种学校，实在有点可惜。"
    $ voice_if("audio/voice/cheng139.ogg")
    pro_name "这种学校？"
    show shen armholdangle_questioning_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen74.ogg")
    shen_name "我们学校在市里都快排到最后了。老师平时说得最多的，也是先让大家考上大学。"
    # 前排的动静引走目光；回忆的四句保持同一画面。
    show shen armholdangle_glance_neutral_1
    with eotw_classroom_care_expression
    "前排又有人闹起来，月妈往那边看了一眼。"
    "说起来，我当初为什么会来这所学校？"
    "是中考没考好？"
    "可我住院时翻过以前的成绩单，成绩一直不错。"
    "我努力回想，只隐约想起一个小卖部，还有灰蒙蒙的天...其他的，怎么也想不起来。"
    # 程溯想不起小卖部之后，留一小拍，再由沈照月的肯定拉回眼前。
    pause 0.24
    show shen armholdangle_gentle_2
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen77.ogg")
    shen_name "可你不一样。"
    $ voice_if("audio/voice/shen78.ogg")
    shen_name "你从高一开始就一直是年级第一，老师讨论升学率的时候，都会单独提到你的名字。"
    show shen armholdangle_confident_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen79.ogg")
    shen_name "说“这就是985的好苗子”，“说不定努努力还能上清北”。"
    $ voice_if("audio/voice/shen80.ogg")
    shen_name "我也这么觉得。"
    # 提到出院后的作息，笑意收回；连续几句避免反复换视线。
    show shen armholdangle_hesitant_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen81.ogg")
    shen_name "可你刚出院就这么赶，我看着心疼。"
    $ voice_if("audio/voice/shen83.ogg")
    shen_name "我们学校还没出过考上985的，老师都盼着你呢。"
    show shen armholdangle_questioning_3
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen84.ogg")
    shen_name "但也不能把每天都排满吧？"
    $ voice_if("audio/voice/shen85.ogg")
    shen_name "今天中午你就没好好吃饭，晚上还打算查到几点？"
    show shen armholdangle_hesitant_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen86.ogg")
    shen_name "要是回去还一直想，觉也睡不好..."
    $ voice_if("audio/voice/shen87.ogg")
    shen_name "那我真的会很担心。"
    # 从劝休息转为答应陪同，唯一一次换沈照月的身体姿势，原地淡化。
    pause 0.16
    show shen armholdfront_speaking_1 at eotw_classroom_care_shen zorder 10
    with eotw_classroom_care_pose
    $ voice_if("audio/voice/shen88.ogg")
    shen_name "你真想查，我就陪你去。"
    show shen armholdfront_annoyed_1
    $ voice_if("audio/voice/shen89.ogg")
    shen_name "不过今天拿到录像就回来，别再熬夜怎么样？"
    # 完整听完程溯的回应，不跟着七句台词机械变脸。
    show shen armholdfront_gentle_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/cheng140.ogg")
    pro_name "老实说，我也想像你说的那样，按部就班过完这一年。"
    $ voice_if("audio/voice/cheng141.ogg")
    pro_name "但是猫猫的精力太旺盛了。"
    $ voice_if("audio/voice/cheng142.ogg")
    pro_name "不把她拽在我视线范围内，我反而更不安心。"
    $ voice_if("audio/voice/cheng143.ogg")
    pro_name "再说了，我对自己的记忆很有自信。"
    $ voice_if("audio/voice/cheng144.ogg")
    pro_name "如果真有什么不对劲，我也想知道答案。"
    $ voice_if("audio/voice/cheng145.ogg")
    pro_name "今天先把录像拿到手。查完这件事，咱们就一起努力学习。"
    
    $ voice_if("audio/voice/cheng146.ogg")
    pro_name "还想一起考同一所大学呢，总不能光我一个人卷吧。"
    # 原文到这里猫猫才从掌机转过头；保留这一明确的重新加入。
    pause 0.12
    show mao chinpocket_confident_1
    with eotw_classroom_care_expression
    "猫猫停下手里的游戏，转过头来，得意地看着我。"
    show mao chinpocket_speaking_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/mao106.ogg")
    mao_name "哇，我居然听到了来自人机的热血台词！"
    show mao chinpocket_confident_2
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/mao107.ogg")
    mao_name "放心啦月妈，他嘴上这么说，其实就是想陪我玩啦。"
    show shen armholdfront_speaking_4
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen90.ogg")
    shen_name "...你就不能让这句话听起来体面一点吗？"
    show shen armholdfront_laugh_1
    with eotw_classroom_care_expression
    "沈照月先是无奈地叹气，随即又笑了起来。"
    $ voice_if("audio/voice/shen91.ogg")
    shen_name "好吧。"
    show shen armholdfront_speaking_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/shen92.ogg")
    shen_name "那就先把录像拿回来吧。"
    $ voice_if("audio/voice/shen93.ogg")
    shen_name "我和你们一起去，设备我熟一点。"
    $ voice_if("audio/voice/shen94.ogg")
    shen_name "老师问起来，我也能帮忙解释。"
    # 猫猫接过组队话题才前倾，第二次轻弹与前半场呼应。
    show mao leanforward_confident_2 at eotw_classroom_care_mao zorder 15
    with eotw_classroom_care_pose
    show mao at eotw_classroom_care_excited
    $ voice_if("audio/voice/mao108.ogg")
    mao_name "太好了！传说中的 985 人机、温柔战术指挥官月妈、以及我——队伍的灵魂猫猫。"
    show mao at eotw_classroom_care_mao
    $ voice_if("audio/voice/cheng147.ogg")
    pro_name "等等，为什么你给自己的职位永远是“灵魂”，是因为什么都做不到吗？"
    show mao leanforward_protest_1
    with eotw_classroom_care_expression
    $ voice_if("audio/voice/mao109.ogg")
    mao_name "你又在说什么扫人兴致的话！我可要负责点燃队伍士气！这是很重要的！"
    # 下课直接打断争辩；收住两人的嘴型等到下一句才离场。
    show mao leanforward_happy_1
    show shen armholdfront_gentle_1
    with eotw_classroom_care_expression
    "正说着，第二节晚自习的下课铃响了。"
    hide mao
    hide shen
    with eotw_classroom_care_empty
    window hide eotw_0831_window_out
    scene bg corridor_night at eotw_0831_bg_fixed
    with eotw_0831_scene
    window auto show eotw_0831_window_in
    "我们一起去办公室找班主任。"
    # 先看见空办公室，再听见两人的疑问；班主任此时尚未入场。
    window hide eotw_night_copy_window_out
    scene bg office_night at eotw_0831_bg_fixed
    with eotw_night_copy_scene
    window auto show eotw_night_copy_window_in
    "办公室亮着灯，班主任却不在，椅背上还挂着他的外套。"
    show mao chinpocket_curious_1 at eotw_night_copy_mao zorder 15
    with eotw_night_copy_pose
    $ voice_if("audio/voice/mao110.ogg")
    mao_name "咦？牢班跑哪去了？"
    show shen armholdfront_speaking_1 at eotw_night_copy_shen zorder 10
    with eotw_night_copy_pose
    $ voice_if("audio/voice/shen95.ogg")
    shen_name "可能去别的班巡查了吧。"
    $ voice_if("audio/voice/cheng148.ogg")
    pro_name "那就先回去吧，下节课下课再来。"
    window hide eotw_night_copy_window_out
    scene bg corridor_night at eotw_0831_bg_fixed
    show mao chinpocket_curious_1 at eotw_night_copy_mao zorder 15
    show shen armholdfront_speaking_1 at eotw_night_copy_shen zorder 10
    with eotw_night_copy_scene
    window auto show eotw_night_copy_window_in
    "路过隔壁班时，我们停了一下。里面的人还都坐在座位上，没人出来。"
    show shen armholdfront_speaking_2
    with eotw_night_copy_expression
    $ voice_if("audio/voice/shen96.ogg")
    shen_name "诶？他们班在考试？"
    show shen armholdfront_gentle_1
    with eotw_night_copy_expression
    "同学们都在低头写卷子。监考老师坐在讲台后，抬头往门外看了一眼。"
    show mao chinpocket_confident_2
    with eotw_night_copy_expression
    $ voice_if("audio/voice/mao111.ogg")
    mao_name "嘿嘿，我有一个超棒的点子。"
    $ voice_if("audio/voice/cheng149.ogg")
    pro_name "先说明，我拒绝参与所有违反校规的行为。"
    show mao chinpocket_smug_2
    with eotw_night_copy_expression
    $ voice_if("audio/voice/mao112.ogg")
    mao_name "放心，不违反校规，只是小小的精神攻击。"
    # 先收声吸气，再喊出来；不在每句对白前停顿。
    show mao chinpocket_confident_1
    with eotw_night_copy_expression
    pause 0.18
    "猫猫贴着墙探头看了一眼，深吸一口气。"
    show mao chinpocket_calling_1
    with eotw_night_copy_expression
    show mao at eotw_night_copy_excited
    $ voice_if("audio/voice/mao113.ogg")
    mao_name "朱小悠大笨蛋——！全靠蒙——！蒙的全错——！！"
    show mao at eotw_night_copy_mao
    "她这一嗓子，整层楼都听见了。"
    show mao chinpocket_confident_1
    with eotw_night_copy_expression
    "靠窗的几个学生抬起头，有人没忍住笑了。"
    # 得意在老师起身时卡住；沈照月的反应晚于猫猫喊话。
    show mao chinpocket_surprised_1
    show shen armholdfront_worried_2
    with eotw_night_copy_expression
    "监考老师把手里的卷子一放，站了起来。"
    pause 0.24
    $ voice_if("audio/voice/shen97.ogg")
    shen_name "..."
    $ voice_if("audio/voice/cheng150.ogg")
    pro_name "..."
    show mao chinpocket_panic_1
    with eotw_night_copy_expression
    "我还没反应过来，猫猫已经转过身，拔腿往楼梯口跑。"
    # 这句真正跑向楼梯；只有离场使用位移，惊慌表情不换成笑脸。
    show mao at eotw_night_copy_flee
    $ voice_if("audio/voice/mao114.ogg")
    mao_name "啊——开溜啦！"
    hide mao
    pause 0.16
    "我和月妈还站在原地，她已经跑远了。"
    show shen armholdfront_speaking_4
    with eotw_night_copy_expression
    $ voice_if("audio/voice/shen98.ogg")
    shen_name "我们是不是应该...装作不认识她？"
    $ voice_if("audio/voice/cheng151.ogg")
    pro_name "确实。"
    hide shen
    with eotw_night_copy_empty
    "我和月妈装作只是路过，径直往自己班里走。"
    window hide eotw_night_copy_window_out
    scene bg classroom_night at eotw_0831_bg_fixed
    with eotw_night_copy_scene
    window auto show eotw_night_copy_window_in
    "进了教室，我才松了口气。刚才一路上，总觉得老师还在背后盯着我们。"
    # 同一教室淡出再淡入，明确等到放学的时间省略。
    window hide eotw_night_copy_window_out
    scene bg classroom_night at eotw_0831_bg_fixed
    with eotw_night_copy_time
    window auto show eotw_night_copy_window_in
    "放学铃终于响了，教室里的人一窝蜂往外冲。"
    # 办公室批示仍是同一次取证行程，延续日常曲，不因换房间重放。
    window hide eotw_night_copy_window_out
    scene bg office_night at eotw_0831_bg_fixed
    with eotw_night_copy_scene
    window auto show eotw_night_copy_window_in
    "和猫猫、沈照月约好碰头的地方后，我先一个人来了办公室。"
    show laoban at pose_center zorder 10
    with eotw_night_copy_pose
    "班主任正坐在台灯底下改卷子，听见声音才抬起头。"
    $ voice_if("audio/voice/cheng152.ogg")
    pro_name "老师，我这边有点事，想麻烦您开一张去图书馆调监控的批示。"
    $ voice_if("audio/voice/ban14.ogg")
    ban_name "监控？你们碰上什么情况了？"
    $ voice_if("audio/voice/cheng153.ogg")
    pro_name "我们想查一下昨晚教室那边的录像。"
    pro_name "沈照月说今晚零点会清理旧录像，怕明天再去就没了。"
    # 没说出口的那部分留一小拍；老师的单张立绘不重复淡入。
    pause 0.16
    "我简单说了书找不到的事，没提自己的记忆和大家的说法对不上。"
    $ voice_if("audio/voice/ban15.ogg")
    ban_name "东西贵重吗？要不要老师一起去看看？"
    $ voice_if("audio/voice/cheng154.ogg")
    pro_name "不贵，就是一本书，老师不用操心，我们自己去就可以。"
    $ voice_if("audio/voice/ban16.ogg")
    ban_name "以后丢东西早点跟我说，别拖到快清录像了才着急。"
    pause 0.22
    "他写好批示，签了名，又盖上章。"
    $ voice_if("audio/voice/ban17.ogg")
    ban_name "批示给你，遇到情况第一时间给老师打电话。"
    $ voice_if("audio/voice/ban18.ogg")
    ban_name "这是我手机号码，监控室的那个老师脾气不好，她要是不让你过，你就给我打电话。"
    ban_name "那就今晚去，拷完早点回宿舍。"
    ban_name "我给值班老师打个电话，你们去值班室领备用钥匙，用完还回去。"
    $ voice_if("audio/voice/cheng155.ogg")
    pro_name "明白，谢谢老师。"
    "学校不让带手机，不过班主任对我这事一直睁只眼闭只眼，大概也是看在成绩的份上。"
    hide laoban
    with eotw_night_copy_empty
    "我记下号码，收好批示，出去和猫猫、月妈会合。"
    window hide eotw_night_copy_window_out
    scene bg corridor_night at eotw_0831_bg_fixed
    show mao leanforward_confident_2 at eotw_night_copy_mao zorder 15
    with eotw_night_copy_scene
    window auto show eotw_night_copy_window_in
    show mao at eotw_night_copy_excited
    $ voice_if("audio/voice/mao115.ogg")
    mao_name "嘿嘿，正式探险开始！"
    show mao at eotw_night_copy_mao
    show shen armholdfront_speaking_4 at eotw_night_copy_shen zorder 10
    with eotw_night_copy_pose
    $ voice_if("audio/voice/shen99.ogg")
    shen_name "先抓紧去拿钥匙。"
    # 离开热闹教学楼，用操场空景过渡到夜间图书馆。
    window hide eotw_night_copy_window_out
    scene bg playground_night at eotw_0831_bg_fixed
    with eotw_night_copy_scene
    window auto show eotw_night_copy_window_in
    "操场上没什么人了，图书馆的灯还亮着。"
    window hide eotw_night_copy_window_out
    scene bg library_night at eotw_0831_bg_fixed
    with eotw_night_copy_scene
    window auto show eotw_night_copy_window_in
    "月妈拿着批示领到钥匙，我们便进了图书馆。大厅里一个人也没有。"
    pause 0.22
    "灯全开着，空调却停了。"
    show mao chinpocket_curious_1 at eotw_night_copy_mao zorder 15
    with eotw_night_copy_pose
    $ voice_if("audio/voice/mao116.ogg")
    mao_name "哇哦，真人密室逃脱现场。管理员阿姨去哪了？"
    show shen armholdfront_speaking_1 at eotw_night_copy_shen zorder 10
    with eotw_night_copy_pose
    $ voice_if("audio/voice/shen100.ogg")
    shen_name "钥匙都借到了，应该还没关门。"
    $ voice_if("audio/voice/shen101.ogg")
    shen_name "可能去别处了吧。我们拷完就走。"
    show shen armholdfront_speaking_2
    with eotw_night_copy_expression
    $ voice_if("audio/voice/shen102.ogg")
    shen_name "刚才说的零点清理，别忘了。先找昨天那段。"
    $ voice_if("audio/voice/cheng157.ogg")
    "我看了一眼手机上的时间。"
    pro_name "嗯，先拷出来，回头再找地方看。"
    show mao chinpocket_speaking_1
    with eotw_night_copy_expression
    $ voice_if("audio/voice/mao117.ogg")
    mao_name "那还等啥，速战速决！"
    hide mao
    hide shen
    with eotw_night_copy_empty
    "月妈领着我们找到走廊尽头的监控室，用刚借来的钥匙开了门。"
    # 显示器空镜交代新房间；只有地点改变才换背景。
    window hide eotw_night_copy_window_out
    scene bg eotw_night_copy_monitor at eotw_0831_bg_fixed
    with eotw_night_copy_scene
    window auto show eotw_night_copy_window_in
    "监控室不大，桌上摆着几台旧显示器，机箱嗡嗡地响。"
    show shen armholdangle_attentive_1 at eotw_night_copy_shen zorder 10
    with eotw_night_copy_pose
    "沈照月把批示放在桌上，坐到电脑前。"
    show shen armholdangle_gentle_2
    with eotw_night_copy_expression
    $ voice_if("audio/voice/shen104.ogg")
    shen_name "批示放这里，免得老师回来找不到。"
    $ voice_if("audio/voice/cheng159.ogg")
    pro_name "你负责操作，我来记时间点。猫猫你..."
    show mao leanforward_confident_2 at eotw_night_copy_mao zorder 15
    with eotw_night_copy_pose
    $ voice_if("audio/voice/mao119.ogg")
    mao_name "我当安保！呼呼呼，有风吹草动立刻发出警报。"
    # 安保玩笑说完就安静听门外，动作由旁白表达。
    show mao leanforward_confident_1
    with eotw_night_copy_expression
    "猫猫把耳朵贴在门上，听了一会儿。"
    show shen armholdangle_attentive_1
    with eotw_night_copy_expression
    "沈照月插上U盘，熟练地打开录像目录，按日期往下找。"
    show mao leanforward_happy_2
    with eotw_night_copy_expression
    $ voice_if("audio/voice/cheng160.ogg")
    mao_name "月妈你这也太专业了，像电影里黑进系统的那种角色。"
    show shen armholdangle_gentle_2
    with eotw_night_copy_expression
    shen_name "之前帮老师导过，照着日期找就行。"
    $ voice_if("audio/voice/shen105.ogg")
    shen_name "我大概知道哪一块是教学楼那边的摄像头。"
    show shen armholdangle_questioning_3
    with eotw_night_copy_expression
    $ voice_if("audio/voice/shen106.ogg")
    shen_name "不过一次拷太多可能会卡，我先把昨天下午到今天早上这一段复制出来。"
    $ voice_if("audio/voice/cheng161.ogg")
    pro_name "够用了，有问题大概也在这段时间里。"
    pro_name "太靠谱了，我能理解为什么都叫你月妈了。"
    # 等复制时收住音乐和表情，连续四句保持同一构图。
    show mao leanforward_happy_1
    show shen armholdangle_attentive_1
    with eotw_night_copy_expression
    "进度条一点点往前挪，屋里只剩机箱的风扇声。"
    "我在本子上记下昨晚发书的时间，又写下今早看到那张监控故障通知的时间。"
    "回头先找教室门口那段。要是能找到昨晚搬书进来的画面，就有证据能拿给他们看了。"
    pause 0.28
    "大约过了十分钟，进度条终于走完了。"
    show shen armholdangle_laugh_1
    with eotw_night_copy_expression
    $ voice_if("audio/voice/shen107.ogg")
    shen_name "好了，拷完了。"
    show shen armholdangle_gentle_2
    with eotw_night_copy_expression
    $ voice_if("audio/voice/shen108.ogg")
    shen_name "U盘先放我这里，等找台电脑再一起看。"
    show mao leanforward_confident_2
    with eotw_night_copy_expression
    $ voice_if("audio/voice/mao120.ogg")
    mao_name "任务完成！撤退！"
    # 停电打断配乐；黑暗中的回声、手帕和求助都不以悼念曲预先定性。
    # 先交代走出监控室；空馆亮一下，顶灯随即熄灭。
    window hide eotw_blackout_window_out
    scene bg library_night at eotw_0831_bg_fixed
    with eotw_blackout_empty
    pause 0.18
    $ bgm_if("audio/bgm/回声.ogg")
    scene bg eotw_blackout_hall_dark at eotw_0831_bg_fixed
    with eotw_blackout_cut
    pause 0.20
    window auto show eotw_blackout_window_in
    "月妈拔下U盘，我们锁好监控室的门，刚往外走了几步，头顶的灯突然全灭了。"
    show mao leanforward_panic_1 at eotw_blackout_pose(520, "dark") zorder 15
    with eotw_blackout_pose_change
    $ voice_if("audio/voice/mao121.ogg")
    mao_name "啊啊啊啊——！！"
    show mao at eotw_blackout_startle
    "猫猫猛地撞到我背后，我扶住墙才站稳。"
    show mao at eotw_blackout_pose(520, "dark")
    $ voice_if("audio/voice/cheng162.ogg")
    pro_name "小声点，声音太大只会让自己更紧张。"
    show shen armholdangle_surprised_1 at eotw_blackout_pose(1400, "dark") zorder 10
    with eotw_blackout_pose_change
    $ voice_if("audio/voice/shen109.ogg")
    shen_name "停电？但图书馆一般有应急灯，没事的，啊，灯呢？"
    pause 0.18
    "门边的应急灯也没亮。窗外透进来一点路灯光，只能勉强看清近处书架的轮廓。"
    # 手机光只揭开前方一小块；人脸随近处反光略亮，四周仍暗。
    show bg eotw_blackout_hall_phone at eotw_0831_bg_fixed
    show mao at eotw_blackout_pose(520)
    show shen at eotw_blackout_pose(1400)
    with eotw_blackout_light
    "我打开手机手电，先照了照前面的路。"
    show mao leanforward_worried_3
    with eotw_blackout_expression
    $ voice_if("audio/voice/mao122.ogg")
    mao_name "憨子，这画面好恐怖，我鸡皮疙瘩都起来了。"
    $ voice_if("audio/voice/cheng163.ogg")
    pro_name "目前已知信息有，突然断电，暂时没人回应，手机还有电。"
    $ voice_if("audio/voice/cheng164.ogg")
    pro_name "优先目标是离开这里，其次再讨论恐怖不恐怖。"
    show shen armholdangle_questioning_3
    with eotw_blackout_expression
    $ voice_if("audio/voice/shen110.ogg")
    shen_name "先沿着墙走，门就在那一头。"
    "月妈拉住猫猫。我举着手机，用空着的那只手摸到了墙，跟她们一起往前走。"
    "我记得走迷宫也有这么个办法。只要这只手一直扶着墙，迟早能摸到出口。"
    window hide eotw_blackout_window_out
    scene bg eotw_blackout_shelf at eotw_0831_bg_fixed
    with eotw_blackout_empty
    pause 0.18
    window auto show eotw_blackout_window_in
    "走了一会儿，手电光扫过旁边的书架，我停下了脚步。"
    pause 0.16
    "架子侧面的破洞、凸出来的书脊，还有斜着的标签，都和刚才看见的一样。"
    pause 0.24
    $ voice_if("audio/voice/cheng165.ogg")
    pro_name "等等，这个书架我们刚刚路过了。"
    window hide eotw_blackout_window_out
    scene bg eotw_blackout_hall_phone at eotw_0831_bg_fixed
    show mao leanforward_hesitant_1 at eotw_blackout_pose(520, "phone") zorder 15
    show shen armholdangle_worried_1 at eotw_blackout_pose(1400, "phone") zorder 10
    with eotw_blackout_empty
    window auto show eotw_blackout_window_in
    $ voice_if("audio/voice/mao123.ogg")
    mao_name "所以是...鬼打墙？憨子你别吓我啊。"
    show shen armholdangle_hesitant_1
    with eotw_blackout_expression
    $ voice_if("audio/voice/shen111.ogg")
    shen_name "不要着急，我们应该马上就能走出来了，再坚持一下。"
    $ voice_if("audio/voice/cheng166.ogg")
    pro_name "更像是我们在黑暗中失去了方向感。"
    $ voice_if("audio/voice/cheng167.ogg")
    pro_name "手电照不到多远，可能有个拐角没看清。"
    $ voice_if("audio/voice/cheng168.ogg")
    pro_name "所以先别自己吓自己。"
    window hide eotw_blackout_window_out
    scene bg eotw_blackout_shelf at eotw_0831_bg_fixed
    with eotw_blackout_empty
    pause 0.28
    window auto show eotw_blackout_window_in
    "我又照了照那个标签。连翘起来的角都一样。"
    window hide eotw_blackout_window_out
    scene bg eotw_blackout_hall_phone at eotw_0831_bg_fixed
    show mao leanforward_worried_2 at eotw_blackout_pose(520, "phone") zorder 15
    show shen armholdangle_questioning_3 at eotw_blackout_pose(1400, "phone") zorder 10
    with eotw_blackout_empty
    window auto show eotw_blackout_window_in
    $ voice_if("audio/voice/shen112.ogg")
    shen_name "用标记法试试。"
    $ voice_if("audio/voice/shen113.ogg")
    shen_name "我们回到那排书架，我把我的手帕放在这里，当作参照物。"
    $ voice_if("audio/voice/shen114.ogg")
    shen_name "然后我们一直往同一个方向走，看看会不会再次回到这张手帕旁边。"
    # 相同书架、相同灯光、相同手帕落点；第二次原样复现。
    window hide eotw_blackout_window_out
    scene bg eotw_blackout_floor at eotw_0831_bg_fixed
    show eotw_blackout_marker at eotw_blackout_marker_place zorder 5
    with eotw_blackout_empty
    pause 0.22
    window auto show eotw_blackout_window_in
    "月妈把手帕放在书架旁边的地上，指给我们看。"
    window hide eotw_blackout_window_out
    scene bg eotw_blackout_hall_phone at eotw_0831_bg_fixed
    with eotw_blackout_walk
    pause 0.16
    window auto show eotw_blackout_window_in
    "我们沿着刚才的方向，继续贴着墙往前走。"
    window hide eotw_blackout_window_out
    scene bg eotw_blackout_floor at eotw_0831_bg_fixed
    show eotw_blackout_marker at eotw_blackout_marker_place zorder 5
    with eotw_blackout_empty
    pause 0.45
    window auto show eotw_blackout_window_in
    "没走多久，手电又照到了那张手帕，就在书架旁边的地上。"
    window hide eotw_blackout_window_out
    scene bg eotw_blackout_hall_phone at eotw_0831_bg_fixed
    show mao leanforward_worried_2 at eotw_blackout_pose(520, "phone") zorder 15
    show shen armholdangle_worried_4 at eotw_blackout_pose(1400, "phone") zorder 10
    with eotw_blackout_empty
    window auto show eotw_blackout_window_in
    $ voice_if("audio/voice/mao124.ogg")
    mao_name "..."
    pause 0.20
    $ voice_if("audio/voice/cheng169.ogg")
    pro_name "可我们一直沿着这面墙，没往回走啊。"
    show shen armholdangle_hesitant_1
    with eotw_blackout_expression
    $ voice_if("audio/voice/shen115.ogg")
    shen_name "没事的，可能是太黑我们不小心走回来了，很快就会到的。"
    show shen at eotw_blackout_tremble
    "她一手攥着我的袖子，一手拉着猫猫，手还在抖。"
    show shen at eotw_blackout_pose(1400)
    show shen armholdangle_surprised_1
    with eotw_blackout_expression
    $ voice_if("audio/voice/shen116.ogg")
    shen_name "不管是为什么，我们一定要先出去。"
    "我把扶墙的那只手收回来，轻轻握了握月妈的手。"
    show shen armholdangle_questioning_3
    with eotw_blackout_expression
    $ voice_if("audio/voice/shen117.ogg")
    shen_name "打个电话让别人来救我们吧。"
    $ voice_if("audio/voice/cheng170.ogg")
    pro_name "我正有此意。"
    show shen armholdangle_worried_1
    with eotw_blackout_expression
    "我还记得班主任留下的号码，直接拨了过去。"
    pause 0.28
    "“嘟——嘟——”的等待音在安静的图书馆里格外清晰。"
    $ voice_if("audio/voice/cheng171.ogg")
    pro_name "老师，是我。我们在图书馆这边，好像停电了，人出不去。"
    # 班主任此时仅在电话里说话；不在图书馆显示立绘。
    $ voice_if("audio/voice/ban19.ogg")
    ban_name "停电？你们待在原地别乱跑，我马上过来。"
    $ voice_if("audio/voice/cheng172.ogg")
    pro_name "好的，我们在监控室附近的走廊。"
    show mao leanforward_worried_1
    with eotw_blackout_expression
    "挂断电话后，猫猫松了口气，靠着墙慢慢滑坐到地上。"
    show mao leanforward_hesitant_1
    with eotw_blackout_expression
    $ voice_if("audio/voice/mao125.ogg")
    mao_name "幸好你记得老师电话，不然我刚刚就哭了。"
    show shen armholdangle_relieved_1
    with eotw_blackout_expression
    $ voice_if("audio/voice/shen118.ogg")
    shen_name "还好电话打通了...我们先在这里等老师。"
    window hide eotw_blackout_window_out
    scene bg eotw_blackout_hall_phone at eotw_0831_bg_fixed
    with eotw_blackout_empty
    pause 0.3
    window auto show eotw_blackout_window_in
    "只等了几分钟，却像熬了半节晚自习。"
    pause 0.22
    "远处终于传来开门声，接着响起了脚步声。"
    # 呼喊仍从远处传来；光束到来前，空走廊不出现教师。
    $ voice_if("audio/voice/ban20.ogg")
    ban_name "你们在哪儿？"
    $ voice_if("audio/voice/cheng173.ogg")
    pro_name "老师，在这边！"
    window hide eotw_blackout_window_out
    scene bg eotw_blackout_hall_rescue at eotw_0831_bg_fixed
    show laoban at eotw_blackout_teacher zorder 10
    with eotw_blackout_light
    pause 0.12
    window auto show eotw_blackout_window_in
    "灯光扫了过来。班主任拎着应急灯，皱着眉朝我们走近。"
    "灯光照亮了前面的书架，总算能看清路了。"
    $ voice_if("audio/voice/ban23.ogg")
    ban_name "你们三个，先出去再说，安全最重要。"
    window hide eotw_blackout_window_out
    scene bg corridor_night at eotw_0831_bg_fixed
    with eotw_blackout_scene
    window auto show eotw_blackout_window_in
    "刚才怎么也走不出去，这回跟着老师，没多久就到了门口。"
    "班主任一路叮嘱我们别乱跑，又说学校的线路早该修了。"
    window hide eotw_blackout_window_out
    scene bg road_night at eotw_0831_bg_fixed
    with eotw_blackout_scene
    pause 0.22
    window auto show eotw_blackout_window_in
    "走出图书馆，被风一吹，我才发现后背已经汗湿了。"
    "路过值班室时，月妈还了钥匙。班主任把我们送到宿舍楼下，才转身离开。"
    pause 0.26
    "老师那盏灯比我的手机亮多了。刚才黑灯瞎火的，也许我真把两排书架认成了同一排。"
    "可第二回照见那张手帕，它就在我脚边。离得那么近，难道也是我看错了？"
    show shen armholdangle_surprised_1 at eotw_blackout_outdoor(1400) zorder 10
    with eotw_blackout_pose_change
    $ voice_if("audio/voice/shen120.ogg")
    shen_name "刚才那张手帕...我也看见了。"
    # 从怕到决定弄清楚：只在这个转折换一次正面姿势，原地淡化。
    show shen armholdfront_speaking_2 at eotw_blackout_outdoor(1400) zorder 10
    with eotw_blackout_pose_change
    $ voice_if("audio/voice/shen121.ogg")
    shen_name "我现在也想弄清楚。看录像的时候，叫上我。"
    show mao leanforward_confident_2 at eotw_blackout_outdoor(520) zorder 15
    with eotw_blackout_pose_change
    show mao at eotw_blackout_boast
    $ voice_if("audio/voice/mao128.ogg")
    mao_name "明天等小悠考完，我要把今晚的伟大冒险全讲给她听！"
    show mao at eotw_blackout_outdoor(520)
    $ voice_if("audio/voice/cheng178.ogg")
    pro_name "...明明刚刚还吓得不敢动。"
    # 归还音乐音量；之后的宿舍短信与 9/2 内容保持原样。
    # 9/1：回到宿舍。让走廊的紧张感停下来，再接枕边来信。
    window auto hide eotw_aftercare_window_out
    scene bg dorm_dark at eotw_aftercare_night
    with eotw_aftercare_time
    pause 0.25
    window auto show eotw_aftercare_window_in
    "回宿舍躺下，我一闭眼，就想起手帕又出现在脚边的样子。"

    "枕边的手机震了一下。"

    show screen eotw_aftercare_notice
    "屏幕亮起，跳出来的是茂灿星的头像。"

    hide screen eotw_aftercare_notice
    window hide eotw_aftercare_window_out
    $ voice_if("audio/voice/mao129.ogg")
    mao_name "憨子你睡了吗...？" (screen="eotw_aftercare_sms", show_previous=None)

    $ voice_if("audio/voice/cheng179.ogg")
    pro_name "刚躺下，你呢？" (screen="eotw_aftercare_sms", show_previous=('茂灿星', '憨子你睡了吗...？'))

    $ voice_if("audio/voice/mao130.ogg")
    mao_name "睡不着QAQ，一闭眼就觉得自己还在图书馆里。" (screen="eotw_aftercare_sms", show_previous=('程溯', '刚躺下，你呢？'))

    $ voice_if("audio/voice/cheng180.ogg")
    pro_name "咱们已经出来了，现在都在宿舍。" (screen="eotw_aftercare_sms", show_previous=('茂灿星', '睡不着QAQ，一闭眼就觉得自己还在图书馆里。'))

    $ voice_if("audio/voice/cheng181.ogg")
    pro_name "老师刚才还念叨了一路，说学校的线路早该修了。" (screen="eotw_aftercare_sms", show_previous=('程溯', '咱们已经出来了，现在都在宿舍。'))

    $ voice_if("audio/voice/mao131.ogg")
    mao_name "...你这人机式安慰法。" (screen="eotw_aftercare_sms", show_previous=('程溯', '老师刚才还念叨了一路，说学校的线路早该修了。'))

    $ voice_if("audio/voice/mao132.ogg")
    mao_name "不过跟你说了两句，好像没刚才那么怕了。" (screen="eotw_aftercare_sms", show_previous=('茂灿星', '...你这人机式安慰法。'))

    $ voice_if("audio/voice/cheng182.ogg")
    pro_name "那就好。刚才那种情况谁不怕？" (screen="eotw_aftercare_sms", show_previous=('茂灿星', '不过跟你说了两句，好像没刚才那么怕了。'))

    $ voice_if("audio/voice/cheng183.ogg")
    pro_name "先闭眼歇会儿吧，猫猫也得充电。" (screen="eotw_aftercare_sms", show_previous=('程溯', '那就好。刚才那种情况谁不怕？'))

    $ voice_if("audio/voice/mao133.ogg")
    mao_name "那我再试试。你也早点睡，明天教室见。" (screen="eotw_aftercare_sms", show_previous=('程溯', '先闭眼歇会儿吧，猫猫也得充电。'))

    $ voice_if("audio/voice/cheng184.ogg")
    pro_name "收到，晚安。" (screen="eotw_aftercare_sms", show_previous=('茂灿星', '那我再试试。你也早点睡，明天教室见。'))

    $ voice_if("audio/voice/mao134.ogg")
    mao_name "(=･ω･=)" (screen="eotw_aftercare_sms", show_previous=('程溯', '收到，晚安。'))

    # 完整通关9/1的原解锁点保留；日期到次日教室出现才改变。
    $ mark_main_time(2)
    jump main_0902

label main_0902:
    $ day_label = "9月1日"
    show screen date_badge
    hide screen eotw_aftercare_notice
    hide screen eotw_aftercare_sms
    window auto hide eotw_aftercare_window_out
    scene bg dorm_dark at eotw_aftercare_night
    with eotw_aftercare_cut
    pause 0.20
    window auto show eotw_aftercare_window_in
    "过了一会儿，我又点开猫猫的头像，打了句“睡着没”。"
    "……还是算了。万一她刚睡着呢。我把那三个字删掉，把手机放回枕边。"

    "停电也许是线路的问题，可我们明明没往回走，怎么又看见了那张手帕？"

    "还有那批复习册。"
    "越来越诡异了..."

    "明天趁着天亮，再去图书馆看看。"

    # 清晨换日：夜里的疑问留在暗场，新的日期随教室一起出现。
    window auto hide eotw_aftercare_window_out
    hide screen date_badge
    scene black
    with eotw_aftercare_cut
    pause 0.25
    $ day_label = "9月2日"
    $ bgm_if("audio/bgm/月落荒寺.ogg")
    scene bg classroom_day at eotw_aftercare_early
    with eotw_aftercare_reveal
    show screen date_badge
    window auto show eotw_aftercare_window_in
    "天还没亮透，我就到了教室。"

    "教室里还没几个人，头顶的风扇吱呀作响。"

    "我翻开书，同一行看了两遍，才发现自己根本没读进去。"

    # 先从门口听见声音，下一拍才看到她；早晨不使用开心的循环晃动。
    $ voice_if("audio/voice/mao135.ogg")
    mao_name "憨子——"

    "猫猫的声音从门口传来，听着没什么精神。"

    show mao chinpocket_apologetic_1 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_reveal
    "猫猫抱着书包走过来，头发还翘着，眼下有些发青。她勉强冲我笑了笑。"

    $ voice_if("audio/voice/cheng185.ogg")
    pro_name "你今天怎么来这么早？"

    show mao chinpocket_apologetic_2 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    $ voice_if("audio/voice/mao136.ogg")
    mao_name "欸嘿...我不是说了嘛，我要克服拖延症。"

    "她一边笑，一边揪着书包带，不肯看我。"

    show mao chinpocket_apologetic_1 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    "她嘴上说得轻松，人却困得眼睛都快睁不开了。"

    $ voice_if("audio/voice/cheng186.ogg")
    pro_name "猫猫，别硬撑了。"

    $ voice_if("audio/voice/cheng187.ogg")
    pro_name "昨晚吓成那样，后来没睡好吧？"

    show mao leanforward_hesitant_1 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_pose_change
    $ voice_if("audio/voice/mao137.ogg")
    mao_name "我..."

    show mao leanforward_sad_1 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    "她张了张嘴，刚才的笑也没了。"

    pause 0.18
    show mao leanforward_apologetic_3 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    $ voice_if("audio/voice/mao138.ogg")
    mao_name "我做噩梦了。"

    $ voice_if("audio/voice/mao139.ogg")
    mao_name "梦见我还在图书馆里，你们都走了，就剩我一个人。"

    show mao leanforward_worried_3 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    $ voice_if("audio/voice/mao140.ogg")
    mao_name "灯一盏一盏地灭，我怎么跑都出不去，电话也打不通。"

    $ voice_if("audio/voice/mao141.ogg")
    mao_name "然后我听见后面有脚步声，回头一看，什么人都没有..."

    show mao leanforward_apologetic_3 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    $ voice_if("audio/voice/mao142.ogg")
    mao_name "醒过来一看，都两点多了。后来怎么也睡不着。"

    show mao leanforward_sad_1 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    "她吸了口气，声音越来越低。"

    show mao leanforward_apologetic_3 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    $ voice_if("audio/voice/mao143.ogg")
    mao_name "我一闭上眼，就又想起那条走廊。"

    $ voice_if("audio/voice/cheng188.ogg")
    pro_name "怎么没再给我发消息？"

    show mao leanforward_worried_3 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    $ voice_if("audio/voice/mao144.ogg")
    mao_name "半夜两点诶，吵醒你怎么办？"

    show mao leanforward_apologetic_3 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    $ voice_if("audio/voice/mao145.ogg")
    mao_name "而且...想想还有你在，就没那么怕了。"

    show mao leanforward_sad_1 at eotw_aftercare_lower zorder 15
    with eotw_aftercare_expression
    pause 0.16
    "“吵醒就吵醒呗”也好，“下回直接打给我”也好，哪句都不难说。"
    "可我要是只答这个，她会不会以为我没听见后面那句？我还在想，猫猫已经低下了头。"

    show mao leanforward_apologetic_2 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    "她抬手揉了揉眼角，坐回位置上。"

    show mao leanforward_hesitant_1 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    $ voice_if("audio/voice/mao148.ogg")
    mao_name "我先趴一会儿，牢班来了叫我啊。我可不想一大早就挨批。"

    show mao leanforward_wry_1 at eotw_aftercare_pose(1320) zorder 15
    with eotw_aftercare_expression
    $ voice_if("audio/voice/cheng189.ogg")
    pro_name "睡吧，老师来了我叫你。"

    # 趴桌CG完整覆盖补眠段，不叠站姿，也不反复推拉或闪回噩梦。
    window auto hide eotw_aftercare_window_out
    scene cg 0902mao4 at eotw_aftercare_cg
    with eotw_aftercare_cg_reveal
    pause 0.30
    window auto show eotw_aftercare_window_in
    "她把外套一盖，呼吸很快就平缓了下来。"

    "晨光落在她侧脸上。我看了一会儿，把翻书的动作放轻了些。"

    "走廊里响起脚步声。我伸手要叫猫猫，那脚步声却从我们班门口过去了。"
    "再睡一会儿吧……我把手收回来，按住了快要翻回去的那页书。"

    # 早读渐起仍停留在睡颜；同学的到来由原文交代。
    "同学们陆续来了，早读声渐渐大起来。"

    "第一节课的铃声响了，班主任抱着练习册走进教室。我赶紧轻轻推了推猫猫。"

    # 没有睡醒CG差分：在“抬起头”前切出睡颜，视线转回教室前方。
    window auto hide eotw_aftercare_window_out
    scene bg classroom_day at eotw_0831_bg_fixed
    with eotw_aftercare_cut
    window auto show eotw_aftercare_window_in
    "她迷迷糊糊地抬起头，一看见讲台上的人，立刻把书立了起来。"

    show laoban at eotw_aftercare_pose(960) zorder 15
    with eotw_aftercare_pose_change
    $ voice_if("audio/voice/ban28.ogg")
    ban_name "昨晚去趟图书馆，把你们几个折腾得够呛吧？"

    $ voice_if("audio/voice/ban29.ogg")
    ban_name "偏偏赶上电路出毛病，黑得连路都看不清。"

    pause 0.16
    $ voice_if("audio/voice/ban30.ogg")
    ban_name "这不就变成“瞎猫”了吗？"

    "班主任板着脸，前排已经有人笑出了声。"

    "我也没忍住。"

    # 班主任一张立绘即可；包袱之后靠留拍与台词接回来，不额外抖屏。
    pause 0.12
    $ voice_if("audio/voice/ban31.ogg")
    ban_name "还笑，笑得挺开心。"

    $ voice_if("audio/voice/ban32.ogg")
    ban_name "昨晚在图书馆怎么不笑？"

    $ voice_if("audio/voice/ban33.ogg")
    ban_name "行了行了，都清醒了吧？上课！"

    window auto hide eotw_aftercare_window_out
    scene bg classroom_day at eotw_0831_bg_fixed
    with eotw_aftercare_time
    window auto show eotw_aftercare_window_in
    "猫猫一直举着书挡脸，等班主任低头翻教案，才悄悄把书放下。"
    "一上午的课上完，她总算恢复了精神。"

    # 午间精力回来：双人构图沿用之前的尺寸，兴奋只在此处轻弹一次。
    window auto hide eotw_aftercare_window_out
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_aftercare_time
    show mao chinpocket_happy_2 at eotw_aftercare_pose(520) zorder 15
    with eotw_aftercare_reveal
    window auto show eotw_aftercare_window_in
    show mao at eotw_aftercare_bright
    $ voice_if("audio/voice/mao149.ogg")
    mao_name "走走走，叫小悠去吃好吃的！"

    show mao at eotw_aftercare_pose(520)
    show zhu handonhip_surprised_1 at eotw_aftercare_pose(1400) zorder 14
    with eotw_aftercare_reveal
    "她攥着饭卡往前跑，差点撞上迎面过来的朱小悠。"

    $ voice_if("audio/voice/zhu27.ogg")
    zhu_name "哎哟，猫猫，你赶着投胎啊？"

    show zhu handonhip_complain_3 at eotw_aftercare_pose(1400) zorder 14
    with eotw_aftercare_expression
    $ voice_if("audio/voice/zhu28.ogg")
    zhu_name "昨晚那场考试快把我考傻了，中午必须吃点好的！"

    window auto hide eotw_aftercare_window_out
    show mao at eotw_aftercare_depart(520)
    show zhu at eotw_aftercare_depart(1400, 0.10)
    pause 0.62
    hide mao
    hide zhu
    with None
    window auto show eotw_aftercare_window_in
    "两人斗着嘴往楼梯口挤。"

    pause 0.16
    "我跟了几步，又停下来。"

    "登记表上的记录和我的记忆对不上，昨晚怎么会迷路也没想明白。再去趟图书馆吧。"

    $ voice_if("audio/voice/cheng190.ogg")
    pro_name "你们先去吃吧。"

    $ voice_if("audio/voice/cheng191.ogg")
    pro_name "我有点事，等会去找你们。"
    # 此场结束：空走廊承接下一场，恢复公共音乐音量，不遗留短信界面。
    hide screen eotw_aftercare_notice
    hide screen eotw_aftercare_sms
    # 午休重返图书馆：先看门内，纪明烛的第一句从画外传来。
    window auto hide eotw_observer_window_out
    stop eotw_bottle_fx
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_observer_scene
    window auto show eotw_observer_window_in
    "我走到图书馆门口，隔着玻璃往里看。里面没什么人，灯倒是亮着。"


    $ voice_if("audio/voice/ji76.ogg")
    ji_name "你果然会来。"


    show ji lookback_emblem_smirk_1 at eotw_observer_ji(1280) zorder 15
    with eotw_observer_pose_change
    "我回过头，纪明烛正从走廊那头过来。"


    "她侧身走到门边，校服背后那团红色图案也跟着露了出来。"


    $ voice_if("audio/voice/cheng192.ogg")
    pro_name "吃饭时间跑这儿来，你不饿啊？"


    show ji lookback_emblem_speaking_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji77.ogg")
    ji_name "肯定啊，你不也没吃饭。"


    show ji lookback_emblem_teasing_1
    with eotw_observer_expression
    $ voice_if("audio/voice/ji78.ogg")
    ji_name "顺便找你。"


    "昨晚还是我在教室外等她，今天倒换她来找我了。"


    $ voice_if("audio/voice/cheng193.ogg")
    pro_name "你怎么知道我会来这儿？"


    show ji lookback_emblem_speaking_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji79.ogg")
    ji_name "课间听见茂灿星说，你们昨晚在这里出不去了。我猜你会回来看看。"


    show ji lookback_emblem_teasing_1
    with eotw_observer_expression
    $ voice_if("audio/voice/ji80.ogg")
    ji_name "那批书的事，别人一句“没发过”就算了，你可不会。"


    "她还真说中了。"


    show ji lookback_emblem_neutral_1
    with eotw_observer_expression
    "住院以前的事，我是忘了不少。可这两天发生的事情我却记得清清楚楚。"
    "我的记忆可不会出问题"


    $ voice_if("audio/voice/cheng194.ogg")
    pro_name "那你呢？你来这儿干嘛？"


    $ voice_if("audio/voice/cheng195.ogg")
    pro_name "也想变成老班说的瞎猫？"


    show ji chinfront_confident_3
    with eotw_observer_pose_change
    $ voice_if("audio/voice/ji81.ogg")
    ji_name "我来确认一件事。不过嘛..."

    # 她不再开玩笑。只收音乐与表情，不靠人物突然放大制造紧张。
    pause 0.18
    show ji chinfront_speaking_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji82.ogg")
    ji_name "进去之前，我还有件事想跟你说。"


    $ voice_if("audio/voice/cheng196.ogg")
    pro_name "什么事？"


    $ voice_if("audio/voice/ji83.ogg")
    ji_name "学校里这些怪事，先别到处说。"


    show ji chinfront_questioning_2
    with eotw_observer_expression
    $ voice_if("audio/voice/ji84.ogg")
    ji_name "要是真有人在动手脚，我不想让他们知道我们还记得。"


    $ voice_if("audio/voice/cheng197.ogg")
    pro_name "你是说，有人在改大家的记忆？"


    show ji chinfront_speaking_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji85.ogg")
    ji_name "我怀疑是这样。可还不知道是谁，也不知道他们怎么做到的。"

    pause 0.18
    show ji chinfront_serious_1
    with eotw_observer_expression
    "她压低了声音，又朝走廊那头看了一眼。"


    $ voice_if("audio/voice/cheng198.ogg")
    pro_name "所以，发现不对也得装作不知道？听着跟规则怪谈似的。"


    show ji chinfront_questioning_2
    with eotw_observer_expression
    $ voice_if("audio/voice/ji87.ogg")
    ji_name "明明发过书，登记表却没记，大家也都不认。这我可我不敢当成巧合。"


    show ji chinfront_sigh_1
    with eotw_observer_expression
    $ voice_if("audio/voice/ji88.ogg")
    ji_name "校服上乱画、开口就念台词...你也觉得我挺奇怪的吧？"


    $ voice_if("audio/voice/cheng199.ogg")
    pro_name "..."

    pause 0.22
    show ji chinfront_speaking_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji89.ogg")
    ji_name "有些话套进台词里，就算被人听见，也只会当我在犯中二。"


    show ji chinfront_serious_1
    with eotw_observer_expression
    "我看着她，一时没分清她是在解释，还是又在开玩笑。"


    $ voice_if("audio/voice/cheng200.ogg")
    pro_name "所以你平时那样，是故意的？"

    show ji chinfront_teasing_2
    with eotw_observer_expression
    $ voice_if("audio/voice/ji91.ogg")
    ji_name "你猜？"


    show ji chinfront_speaking_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji92.ogg")
    ji_name "平时规规矩矩的人，突然说全班的记忆都有问题，老师肯定要找她谈话吧。"


    show ji chinfront_questioning_2
    with eotw_observer_expression
    $ voice_if("audio/voice/ji93.ogg")
    ji_name "换成一个整天说动漫台词的人呢？"


    show ji chinfront_confident_4
    with eotw_observer_expression
    $ voice_if("audio/voice/ji94.ogg")
    ji_name "大概只会说一句，又犯中二了。"


    show ji chinfront_speaking_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji95.ogg")
    ji_name "我再问什么怪问题，也就没人太当回事了。"


    $ voice_if("audio/voice/ji96.ogg")
    ji_name "真有人问，就说我在编故事。"


    show ji chinfront_neutral_1
    with eotw_observer_expression
    $ voice_if("audio/voice/cheng201.ogg")
    pro_name "..."


    $ voice_if("audio/voice/cheng202.ogg")
    pro_name "所以，中二病还成你的掩护了？"


    show ji chinfront_sigh_1
    with eotw_observer_expression
    $ voice_if("audio/voice/ji97.ogg")
    ji_name "勉强可以这么理解。"

    window auto hide eotw_observer_window_out
    scene bg library_day at eotw_0831_bg_fixed
    with eotw_observer_scene
    window auto show eotw_observer_window_in
    "她按下门把，先走了进去。"


    show ji chinfront_serious_1 at eotw_observer_ji(1280) zorder 15
    with eotw_observer_pose_change
    "馆里没人。我跟在她后面，往昨晚困住我们的那几排书架看。"


    $ voice_if("audio/voice/cheng203.ogg")
    pro_name "那你准备怎么破案？"

    # 切到她手离开之后的地面；不用站姿立绘假装蹲下。
    window auto hide eotw_observer_window_out
    scene bg eotw_observer_floor at eotw_0831_bg_fixed
    show eotw_observer_bottle still at eotw_observer_bottle_place zorder 10
    with eotw_observer_soft
    window auto show eotw_observer_window_in
    "纪明烛蹲下来，把带来的水瓶横放在地上，松开手。"


    $ voice_if("audio/voice/cheng204.ogg")
    pro_name "你这是要试什么？"

    # 画面展示瓶子自行滚动；音效不循环，快进也不会残留。
    show eotw_observer_bottle rolling at eotw_observer_bottle_roll zorder 10
    $ eotw_observer_roll_sound()
    "话音未落，瓶子就滚了起来。"


    "瓶子朝大厅中央滚去，滚出好远才停下来。"

    show eotw_observer_bottle settled at eotw_observer_bottle_settled zorder 10
    stop eotw_bottle_fx fadeout 0.15
    $ voice_if("audio/voice/ji99.ogg")
    ji_name "刚才看清楚了吧？我可没推它。"


    $ voice_if("audio/voice/cheng205.ogg")
    pro_name "嗯...昨天那个瓶子也是，滚出去老远才停。"


    $ voice_if("audio/voice/ji100.ogg")
    ji_name "那你说，它怎么自己滚起来了？"



    window auto hide eotw_observer_window_out
    scene bg eotw_observer_floor_close at eotw_0831_bg_fixed
    with eotw_observer_scene
    window auto show eotw_observer_window_in
    "我走过去，在瓶子旁边蹲下，侧着头看了看地面。"




    $ voice_if("audio/voice/cheng206.ogg")
    pro_name "这地是不是有点斜？"


    $ voice_if("audio/voice/ji102.ogg")
    ji_name "什么？"


    $ voice_if("audio/voice/cheng207.ogg")
    pro_name "也许中间有点下凹，站着看不出来，瓶子才会往那边滚。"


    $ voice_if("audio/voice/cheng208.ogg")
    pro_name "昨晚手电照不了多远，我们也可能在哪儿走岔了。"


    $ voice_if("audio/voice/cheng209.ogg")
    pro_name "要是绕过书架时弄错方向，就有可能走回原处。"


    "这么想，至少瓶子滚动的事能说通。"

    # 抬头观察书架的短插入镜头，下一轮交谈再回到纪明烛。
    scene bg eotw_observer_shelf at eotw_0831_bg_fixed
    with eotw_observer_soft
    "我抬头看了一圈。周围的书架弯成一段段弧形，绕着大厅中央排了几圈。"


    $ voice_if("audio/voice/cheng211.ogg")
    pro_name "你看，书架这么绕着排，黑灯瞎火的，走错也不容易发现。"


    $ voice_if("audio/voice/cheng213.ogg")
    pro_name "可我们后来都贴着墙走了，还在地上放了手帕。没走多久，又看见了那张手帕。"

    scene bg library_day at eotw_0831_bg_fixed
    show ji armscrossed_skeptical_1 at eotw_observer_ji(1280) zorder 15
    with eotw_observer_pose_change
    "说到这里，我自己也有些迟疑。纪明烛看了看墙边，又转过头来。"


    show ji armscrossed_questioning_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji105.ogg")
    ji_name "那你觉得，贴着墙也会走错，是因为地面和书架？"


    $ voice_if("audio/voice/cheng214.ogg")
    pro_name "我也没想明白。总得先看看这些地方有没有问题吧。"


    show ji armscrossed_serious_1
    with eotw_observer_expression
    pro_name "比如地面是不是真有坡，沿着墙又能不能走到出口。"


    pro_name "说不定只是哪个拐角没看清，总不能一上来就说闹鬼。"


    "纪明烛沿着书架看了一圈，还是摇头。"


    show ji armscrossed_speaking_2
    with eotw_observer_expression
    $ voice_if("audio/voice/ji106.ogg")
    ji_name "可你刚才说的手帕，还是解释不通啊。"


    $ voice_if("audio/voice/cheng216.ogg")
    pro_name "可我能想到的，也就这些了。"


    show ji armscrossed_questioning_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji107.ogg")
    ji_name "你们是在沿着墙走，又没钻进书架之间。"


    $ voice_if("audio/voice/ji108.ogg")
    ji_name "认错书架还说得过去。"


    show ji armscrossed_speaking_2
    with eotw_observer_expression
    $ voice_if("audio/voice/ji109.ogg")
    ji_name "可总不会连自己放下的手帕也认错了吧？"

    pause 0.22
    show ji armscrossed_serious_1
    with eotw_observer_expression
    "那张手帕被手电照出来的样子我还记得。"
    "为什么会这样呢..."


    $ voice_if("audio/voice/cheng217.ogg")
    pro_name "那你觉得，昨晚到底是怎么回事？"


    show ji armscrossed_speaking_2
    with eotw_observer_expression
    $ voice_if("audio/voice/ji110.ogg")
    ji_name "我还不知道。所以才来试。"


    $ voice_if("audio/voice/ji111.ogg")
    ji_name "至少得看看，有人留在门口指路，会不会不一样。"

    show ji chinfront_speaking_3
    with eotw_observer_pose_change
    $ voice_if("audio/voice/ji113.ogg")
    ji_name "来试一下。我拉窗帘、关灯。你站到大厅中间，我留在门边。"


    show ji chinfront_confident_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji115.ogg")
    ji_name "我们都开手电。我一直照着你，你面朝我，听我指路，走到门口来。"


    $ voice_if("audio/voice/cheng218.ogg")
    pro_name "你这是又要搞什么？"


    show ji chinfront_teasing_2
    with eotw_observer_expression
    ji_name "观测者之门计划。"


    show ji chinfront_speaking_3
    with eotw_observer_expression
    ji_name "一个人走，一个人看。"

    # 程溯走到大厅中央，下一镜从他的方向望回门边。
    window auto hide eotw_observer_window_out
    hide ji
    with eotw_observer_soft
    window auto show eotw_observer_window_in
    "我叹了口气，拿出手机，走到她指的位置。"

    "她带上门，拉好窗帘，再回到门边关灯。"

    window auto hide eotw_observer_window_out
    scene bg eotw_observer_dark at eotw_0831_bg_fixed
    with eotw_observer_soft
    pause 0.25
    window auto show eotw_observer_window_in
    "灯一灭，四周黑了下来。关灯前还从窗帘边透进来的光，这会儿也看不见了。"

    scene bg eotw_observer_flashlight at eotw_0831_bg_fixed
    with eotw_observer_soft
    "我赶紧打开手电。光照到眼前的地砖，更远处还是看不清。"


    "昨晚那几排反复出现的书架又浮现在脑子里。"

    pause 0.22
    $ voice_if("audio/voice/ji117.ogg")
    "我握紧手机，站着没动。"


    ji_name "往我这边走。"

    # 门边的人作为方向参照；她的站位不横移，只有观察距离会变化。
    show ji armscrossed_neutral_1 at eotw_observer_ji_far zorder 15
    with eotw_observer_soft
    "纪明烛站在门边，手电正照着我。"

    show bg eotw_observer_flashlight at eotw_observer_view_approach
    show ji armscrossed_neutral_1 at eotw_observer_ji_approach zorder 15
    "我照着脚下，朝她走过去。"

    show bg eotw_observer_flashlight at eotw_observer_view_arrived
    show ji armscrossed_neutral_1 at eotw_observer_ji_arrived zorder 15
    with eotw_observer_soft
    "走了几步，我又抬头看她。她仍站在门边，手电光一直跟着我。"


    "前面的门一点点近了，没再绕回书架旁边。"

    # 到了门边才让开；短淡出省略没有素材的侧身动作。
    window auto hide eotw_observer_window_out
    hide ji
    with eotw_observer_pose_change
    window auto show eotw_observer_window_in
    "到了门边，她往旁边让开。我摸到门把，拧开了门。"

    window auto hide eotw_observer_window_out
    scene bg eotw_observer_doorlight at eotw_0831_bg_fixed
    with eotw_observer_soft
    pause 0.18
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_observer_soft
    window auto show eotw_observer_window_in
    "我跨出门，站到走廊的亮处，这才松了口气。"


    $ voice_if("audio/voice/cheng219.ogg")
    pro_name "呼...出来了。"

    # 开灯恢复同一张白天背景，明确空间没有改变。
    window auto hide eotw_observer_window_out
    scene bg library_day at eotw_0831_bg_fixed
    with eotw_observer_soft
    pause 0.20
    window auto show eotw_observer_window_in
    "我回过头，纪明烛已经开了灯。刚才看不清的书架和通道，又清清楚楚地摆在眼前。"


    show ji armscrossed_speaking_2 at eotw_observer_ji(1280) zorder 15
    with eotw_observer_pose_change
    $ voice_if("audio/voice/ji118.ogg")
    ji_name "这次倒是很顺利。"


    $ voice_if("audio/voice/ji119.ogg")
    ji_name "但只走了这一趟，还说不清昨晚为什么会那样。"


    show ji armscrossed_neutral_1
    with eotw_observer_expression
    $ voice_if("audio/voice/cheng220.ogg")
    pro_name "那你怎么想？总不会真是诅咒吧？"


    "我又想起朱小悠说的那本书。"


    show ji armscrossed_questioning_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji120.ogg")
    ji_name "我也说不准。不过，刚才我一直在门口看着你，会不会跟这个有关？"


    $ voice_if("audio/voice/ji121.ogg")
    ji_name "昨晚你们往外走的时候，有没有谁留在原地，看着其他人？"


    $ voice_if("audio/voice/cheng221.ogg")
    pro_name "没有，灯一直照着前面的路。我们都在走。"


    show ji armscrossed_speaking_2
    with eotw_observer_expression
    $ voice_if("audio/voice/ji122.ogg")
    ji_name "刚才我就没跟着你走，一直站在门口看着你。"


    $ voice_if("audio/voice/ji123.ogg")
    ji_name "这就是我说的“观测者”。你走到哪儿，我都能看见。"


    show ji armscrossed_questioning_3
    with eotw_observer_expression
    $ voice_if("audio/voice/ji124.ogg")
    ji_name "你说，会不会只要有人看着，这里的路就变不了了？"


    show ji armscrossed_serious_1
    with eotw_observer_expression
    "我回头看了眼门口。刚才纪明烛就站在那里，拿着手机给我照路。"


    $ voice_if("audio/voice/cheng223.ogg")
    pro_name "昨晚也有手电。"
    pro_name "只不过这次多了你在门口指路，走的又不是同一条路，还不能说明是“观测”起了作用吧。"

    pause 0.18
    show ji armscrossed_worried_4
    with eotw_observer_expression
    $ voice_if("audio/voice/ji127.ogg")
    ji_name "嗯。要只是有人指路就能出去，那最好。"


    show ji armscrossed_speaking_2
    with eotw_observer_expression
    $ voice_if("audio/voice/ji128.ogg")
    ji_name "不过，有件事你得记住。"


    $ voice_if("audio/voice/ji129.ogg")
    ji_name "以后要是又走不出去，先看看外面还有没有人在看着你。"
    ji_name "有的话...让他留在那儿。别让他也跟着你走。"

    window auto hide eotw_observer_window_out
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_observer_scene
    window auto show eotw_observer_window_in
    "纪明烛跟着出来，顺手带上了门。"


    show ji lookback_emblem_explaining_1 at eotw_observer_ji(1280) zorder 15
    with eotw_observer_pose_change
    $ voice_if("audio/voice/ji130.ogg")
    ji_name "走吧，午休快结束了。要是被班主任逮到，我们两个都得写检讨。"


    show ji lookback_emblem_gentle_1
    with eotw_observer_expression
    "我跟着她往教室走，忍不住又回头看了一眼图书馆的门。"

    hide ji
    with eotw_observer_soft
    pause 0.18
    "这次明明没走几步就出来了，那么昨晚到底是怎么回事？"

    # 收尾后恢复公共音量；所有局部照明与道具均属于已清空的master场景。
    stop eotw_bottle_fx
    # 从图书馆回到日常声场；进门先见教室，再见桌边的小悠。
    window auto hide eotw_classlunch_window_out
    scene bg classroom_day at eotw_0831_bg_fixed
    with eotw_classlunch_scene
    window auto show eotw_classlunch_window_in
    "我回到教室时，已经有不少人吃完饭回来了，正凑在一起聊天。"

    show zhu wavehip_teasing_1 at eotw_classlunch_pose(1320) zorder 15
    with eotw_classlunch_pose_change
    $ voice_if("audio/voice/zhu29.ogg")
    zhu_name "哎呦，人机哥哥回来了？果然没去吃饭欸。"


    $ voice_if("audio/voice/cheng224.ogg")
    pro_name "...你怎么又跑我们班来了？不怕被老师逮着啊？"


    "她大大方方地站在我的桌边，手里还提着食堂的袋子。"

    show zhu wavehip_cheerful_2
    with eotw_classlunch_expression
    $ voice_if("audio/voice/zhu30.ogg")
    zhu_name "你猜我给你带了什么——"


    "她笑嘻嘻地提起袋子，在我面前晃了晃。"

    show zhu wavehip_teasing_4
    with eotw_classlunch_expression
    $ voice_if("audio/voice/zhu31.ogg")
    zhu_name "两个大包子，一盒鸡块，豪华午餐！"


    $ voice_if("audio/voice/cheng225.ogg")
    pro_name "我可不信你有那么好心给我带饭。"

    show zhu wavehip_cheerful_2
    with eotw_classlunch_reaction
    $ voice_if("audio/voice/mao150.ogg")
    mao_name "朱！小！悠！"

    show mao handsonhips_angry_2 at eotw_classlunch_enter zorder 16
    with eotw_classlunch_reaction
    "猫猫追进来，伸手把袋子拿了过去。"

    show mao handsonhips_angry_1 at eotw_classlunch_pose(520, 1.06) zorder 16
    with eotw_classlunch_expression
    $ voice_if("audio/voice/mao151.ogg")
    mao_name "你跑这么快干嘛，我都追不上你了！"

    show zhu wavehip_wink_teasing_1
    with eotw_classlunch_expression
    $ voice_if("audio/voice/zhu32.ogg")
    zhu_name "怎么，哈气了？怕他只谢我，不谢你啊？"



    show zhu wavehip_teasing_1
    with eotw_classlunch_expression
    $ voice_if("audio/voice/zhu34.ogg")
    zhu_name "我和猫猫刚才可看见了，你跟一个可爱的女孩子站在图书馆门口。"

    show zhu wavehip_laugh_1
    with eotw_classlunch_expression
    $ voice_if("audio/voice/zhu35.ogg")
    zhu_name "猫猫当时就说，渣男！哈哈哈哈。"

    show mao handsonhips_angry_2
    with eotw_classlunch_reaction
    $ voice_if("audio/voice/mao152.ogg")
    mao_name "朱小悠！我哪有这么说！"

    show mao handsonhips_pout_2
    with eotw_classlunch_expression
    "猫猫朝她瞪眼，又偷偷看了我一下。"


    $ voice_if("audio/voice/cheng226.ogg")
    pro_name "朱小悠，你差不多得了。"


    $ voice_if("audio/voice/cheng227.ogg")
    pro_name "是在门口碰到纪明烛了。她也想查昨天的事，我们就一起看了看。"

    show mao chinpocket_awkward_2 at eotw_classlunch_pose(520) zorder 16
    with eotw_classlunch_pose_change
    $ voice_if("audio/voice/mao153.ogg")
    mao_name "哦。反正我猜你顾不上吃饭，顺便给你带了一份。"

    show mao chinpocket_confident_2
    with eotw_classlunch_expression
    $ voice_if("audio/voice/mao154.ogg")
    mao_name "谁叫我是人见人爱的好同桌呢。"


    "她把袋子放到我桌上，朝我推了推。"

    show mao chinpocket_happy_1
    show zhu wavehip_confident_2
    with eotw_classlunch_expression
    $ voice_if("audio/voice/cheng228.ogg")
    pro_name "谢谢，确实有点饿了。"


    $ voice_if("audio/voice/cheng229.ogg")
    pro_name "对了，昨晚出不去的事，我想到一种可能。"

    show zhu handonhip_defiant_4 at eotw_classlunch_pose(1320) zorder 15
    with eotw_classlunch_pose_change
    $ voice_if("audio/voice/zhu36.ogg")
    zhu_name "哟，约完会还得回来汇报啊？"

    show mao chinpocket_angry_1
    with eotw_classlunch_reaction
    $ voice_if("audio/voice/mao155.ogg")
    mao_name "他都说是去查事情了，哪来的约会！"


    $ voice_if("audio/voice/cheng230.ogg")
    pro_name "...能不能让我把话说完。"

    # 玩笑暂止，听的人停在同一表情；连续内心独白不再切眼向。
    show mao chinpocket_curious_1
    show zhu handonhip_surprised_1
    with eotw_classlunch_expression
    $ voice_if("audio/voice/cheng231.ogg")
    pro_name "也许是地面有点斜，书架又绕来绕去，黑着灯容易走错。"


    "我在桌面上比画了几下，把书架的排法讲给她们听。"

    pause 0.22
    "纪明烛刚提醒过，别到处讲异常的事。"


    "手帕的事还说不通。可猫猫昨晚已经吓得没睡好，我也不想再拿没证实的猜测吓她。"

    $ voice_if("audio/voice/cheng235.ogg")
    pro_name "所以，咱们也可能只是走错了路，又越想越怕。"


    $ voice_if("audio/voice/mao156.ogg")
    mao_name "唔...当时一黑，我确实连走到哪儿都分不清了。"

    show mao chinpocket_hesitant_1
    with eotw_classlunch_expression
    $ voice_if("audio/voice/mao157.ogg")
    mao_name "那...应该没有什么鬼吧？"


    $ voice_if("audio/voice/cheng236.ogg")
    pro_name "鬼我没看见，倒是有人差点把我撞翻了。"

    show mao chinpocket_huff_1
    show zhu handonhip_smug_1
    with eotw_classlunch_expression
    "猫猫撇了撇嘴，没再追问。朱小悠在旁边偷笑。"


    "我拆开袋子，咬了口包子，又想起昨晚拷出来的录像。"

    pause 0.18
    "U盘还在月妈那里。不知道拷出来的录像里有没有拍到那批书。"


    $ voice_if("audio/voice/shen122.ogg")
    pro_name "对了，昨晚拷的录像还没看。要是借不到电脑那就只能等周末了。"

    # 月妈从画外接过话题；“我抬起头”才展开身边的三人构图。
    shen_name "不用等周末。我那台MP4改过，能接U盘。不过还在宿舍里呢，明天拿来试试。"


    $ voice_if("audio/voice/shen123.ogg")
    shen_name "明天午休，找个安静点的地方一起看。"

    window auto hide eotw_classlunch_window_out
    hide mao
    hide zhu
    with eotw_classlunch_out
    show mao chinpocket_happy_1 at eotw_classlunch_pose(360) zorder 16
    show zhu handonhip_surprised_1 at eotw_classlunch_pose(960) zorder 15
    show shen armholdangle_gentle_1 at eotw_classlunch_pose(1560) zorder 14
    with eotw_classlunch_in
    window auto show eotw_classlunch_window_in
    "我抬起头，看向桌边的沈照月。"


    $ voice_if("audio/voice/cheng237.ogg")
    pro_name "MP4还能这么用？你怎么改的？"

    show mao leanforward_happy_4 at eotw_classlunch_pose(360) zorder 16
    with eotw_classlunch_pose_change
    $ voice_if("audio/voice/mao158.ogg")
    mao_name "我就说月妈有办法吧！那我明天带零食。"

    show mao leanforward_confident_2
    with eotw_classlunch_expression
    $ voice_if("audio/voice/mao159.ogg")
    mao_name "憨子负责锁定凶手，月妈负责技术支持。"

    # 宣布小队名称才轻弹一次；音量、眼向与其它人物保持稳定。
    show mao leanforward_confident_2 at eotw_classlunch_excited zorder 16
    $ voice_if("audio/voice/mao160.ogg")
    mao_name "我们就叫三人调查小队！听起来是不是超帅！"

    show mao leanforward_confident_1 at eotw_classlunch_pose(360) zorder 16
    show zhu handonhip_happy_1
    with eotw_classlunch_expression
    $ voice_if("audio/voice/zhu38.ogg")
    zhu_name "带我一个！我要跟人机哥哥并肩作战～"

    show mao leanforward_annoyed_1
    with eotw_classlunch_expression
    $ voice_if("audio/voice/mao161.ogg")
    mao_name "你就算了，你那动静会把牢班引过来的吧。"

    show zhu handonhip_complain_1
    with eotw_classlunch_expression
    $ voice_if("audio/voice/zhu39.ogg")
    zhu_name "真是过分。"

    show zhu handonhip_laugh_1
    with eotw_classlunch_expression
    $ voice_if("audio/voice/zhu40.ogg")
    zhu_name "那我明天就跟踪你们，嘻嘻嘻～"


    "她说得出来就做得出来。我也懒得跟她争了。"

    # 无抓手/端杯专用图，用三人的反应收尾，不让整组人物左右滑动。
    show mao leanforward_angry_1
    show shen armholdangle_relieved_1
    with eotw_classlunch_expression
    "猫猫伸手去拽她，朱小悠笑着往旁边一躲，胳膊差点扫到桌上的水杯。月妈赶紧把杯子挪开。"


    "我趁她们打闹，把剩下的包子吃完。"

    # 场尾恢复公共音乐音量；下一场 scene 自然清空人物。

    # 午饭后的时间省略：先给安静教室，让下一句猫猫的画外开机声打破它。
    window auto hide eotw_ghost_window_out
    scene bg classroom_night at eotw_0831_bg_fixed
    with eotw_ghost_scene
    window auto show eotw_ghost_window_in
    "晚自习开始，我还对着下午那道物理题。"


    "受力图画了一半，但怎么列式子我还不明白..."
    "算了还是趴在桌子上歇会吧。"


    $ voice_if("audio/voice/mao162.ogg")
    mao_name "噔噔噔噔噔~"

    show mao leanforward_confident_2 at eotw_ghost_pose(360, dark=False) zorder 16
    with eotw_ghost_pose_change
    "猫猫凑到我耳边，拖着调子哼了几声。"


    $ voice_if("audio/voice/cheng238.ogg")
    pro_name "这又是什么仪式？"

    show mao leanforward_happy_2
    with eotw_ghost_expression
    $ voice_if("audio/voice/mao163.ogg")
    mao_name "开机声啊！人机同学，别趴着了，该启动啦！"


    $ voice_if("audio/voice/cheng239.ogg")
    pro_name "..."

    show mao chinpocket_curious_2 at eotw_ghost_pose(360, dark=False) zorder 16
    with eotw_ghost_pose_change
    $ voice_if("audio/voice/mao164.ogg")
    mao_name "不是吧，憨子，这题连你也不会？"

    show mao chinpocket_angry_1
    with eotw_ghost_expression
    $ voice_if("audio/voice/cheng240.ogg")
    mao_name "这题也太会折腾人了。光看这个图，我就已经晕了。"


    "我揉了揉太阳穴，朝她点头。"

    show mao leanforward_happy_4 at eotw_ghost_pose(360, dark=False) zorder 16
    with eotw_ghost_pose_change
    $ voice_if("audio/voice/mao165.ogg")
    mao_name "那我就放心了！你也不会，我也不会，看来咱俩一个水平！"


    "我刚才还以为她要安慰我，原来在这儿等着。"

    # 熄灯是一次短切：人物位置不变，同时变暗；不做长黑场或白闪。
    scene bg classroom_dark at eotw_0831_bg_fixed
    show mao leanforward_surprised_1 at eotw_ghost_pose(360) zorder 16
    with eotw_ghost_cut
    pause 0.18
    "正想回她一句，灯忽然灭了。"


    "教室里先是一静，后排很快有人喊了起来。"

    show mao leanforward_happy_2
    with eotw_ghost_expression
    "猫猫往我这边靠了靠，听着后排的起哄声，又跟着笑了起来。"

    show mao leanforward_happy_4 at eotw_ghost_cheer zorder 16
    with eotw_ghost_reaction
    $ voice_if("audio/voice/mao166.ogg")
    mao_name "哇——停电了！停电了！"

    show mao leanforward_confident_2 at eotw_ghost_pose(360) zorder 16
    with eotw_ghost_expression
    $ voice_if("audio/voice/mao167.ogg")
    mao_name "月妈，反正也看不了书，要不咱们讲点鬼故事？"

    show shen armholdangle_happy_1 at eotw_ghost_pose(1560) zorder 14
    with eotw_ghost_pose_change
    $ voice_if("audio/voice/shen124.ogg")
    shen_name "啊？鬼故事的话，我以前听过一点。"

    show shen armholdangle_teasing_3
    with eotw_ghost_expression
    $ voice_if("audio/voice/shen125.ogg")
    shen_name "昨晚还怕成那样，今天又想听鬼故事了？"


    $ voice_if("audio/voice/zhu41.ogg")
    zhu_name "好欸，我也要听！"

    # 小悠先从画外插话，再从桌边探入；三人仍用上一场的固定尺度。
    show zhu wavehip_cheerful_2 at eotw_ghost_pose(960) zorder 15
    show mao leanforward_surprised_1 at eotw_ghost_startle zorder 16
    with eotw_ghost_reaction
    "朱小悠从旁边探过头，猫猫吓得一缩。"

    show mao leanforward_hesitant_1 at eotw_ghost_pose(360) zorder 16
    with eotw_ghost_expression
    $ voice_if("audio/voice/mao168.ogg")
    mao_name "你什么时候来的啊！我刚觉得人多没那么怕了，你又吓我！"

    show zhu wavehip_laugh_1
    with eotw_ghost_expression
    $ voice_if("audio/voice/zhu42.ogg")
    zhu_name "一停电就来了啊。你们这边多热闹。"


    $ voice_if("audio/voice/cheng241.ogg")
    pro_name "你们讲吧，我歇会儿。别一会儿又吓得不敢回宿舍。"

    # 后排安静下来，先收住笑；下一句才揭示站在门口的人。
    show zhu wavehip_surprised_1
    show mao leanforward_surprised_1
    show shen armholdangle_gentle_1
    with eotw_ghost_expression
    pause 0.18
    "话刚说完，后排的声音低了下去。"

    window auto hide eotw_ghost_window_out
    scene bg classroom_dark at eotw_0831_bg_fixed
    show laoban at eotw_ghost_teacher zorder 10
    with eotw_ghost_in
    window auto show eotw_ghost_window_in
    "我转头一看，班主任站在后门口。"


    $ voice_if("audio/voice/ban34.ogg")
    ban_name "看看你们，停个电就高兴成这样。都高三了，还不知道自己来干什么的？"


    $ voice_if("audio/voice/ban35.ogg")
    ban_name "看不了书，就把今天上课讲的东西在脑子里过一遍，听见了吗！"


    $ voice_if("audio/voice/ban36.ogg")
    ban_name "有些同学上课瞪着个眼不知道想啥呢，一停电倒精神得很。"


    $ voice_if("audio/voice/ban37.ogg")
    ban_name "也不看看现在都什么时候了。"


    "身边没人再接话。朱小悠蹲到猫猫的椅子旁，借着桌子挡住自己。"

    pause 0.15
    "班主任说到一半，掏出手机看了看，眉头就皱了起来。"




    "他没再多说，只丢下一句“都安静点”，就快步出了门。"

    hide laoban
    with eotw_ghost_out
    pause 0.18
    "他一走，旁边又有人压低声音说话。"

    show mao leanforward_confident_2 at eotw_ghost_pose(520) zorder 16
    with eotw_ghost_pose_change
    $ voice_if("audio/voice/mao169.ogg")
    mao_name "牢班走了，咱们小声点讲。先说好，不许突然吓人啊。"


    $ voice_if("audio/voice/ji131.ogg")
    ji_name "鬼故事吗，我也想听听看。"

    show ji chinfront_smirk_2 at eotw_ghost_pose(1400) zorder 14
    with eotw_ghost_pose_change
    "纪明烛在后排坐下，朝我看了一眼。"

    show mao leanforward_happy_2
    with eotw_ghost_expression
    $ voice_if("audio/voice/mao170.ogg")
    mao_name "那我先来！我这儿可攒了不少。"

    show mao leanforward_confident_2
    with eotw_ghost_expression
    $ voice_if("audio/voice/mao171.ogg")
    mao_name "道口三高七大不可思议，听过没有？"

    pause 0.18
    "猫猫往桌边凑了凑，故意压低声音。"


    $ voice_if("audio/voice/mao172.ogg")
    mao_name "先说第一条，你们可听好了。"

    # 手电亮起才进入Q版；scene一次清掉普通立绘，之后连续保留CG。
    window auto hide eotw_ghost_window_out
    scene bg classroom_dark at eotw_0831_bg_fixed
    show cg 0902mao5 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_reveal
    window auto show eotw_ghost_window_in
    "她掏出手机，打开了手电。"


    $ voice_if("audio/voice/mao173.ogg")
    mao_name "第一条，图书馆里有一本诅咒之书。"


    $ voice_if("audio/voice/mao174.ogg")
    mao_name "谁碰过那本书，谁就会变成没有思想、没有灵魂的刷题丧尸~"

    show cg 0902mao7 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/zhu43.ogg")
    zhu_name "哎，这说的不就是我们年级第一吗？"


    $ voice_if("audio/voice/cheng242.ogg")
    "朱小悠说着，还拍了拍我的肩膀。"


    pro_name "喂，我可不会只刷题不思考。"

    show cg 0902mao8 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/mao175.ogg")
    mao_name "你看，某人不就不打自招了。"

    show cg 0902mao9 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/zhu44.ogg")
    zhu_name "嘿嘿，这条可是我的点子哦。"

    show cg 0902mao10 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/cheng243.ogg")
    pro_name "合着这第一条就是你编的啊？"


    $ voice_if("audio/voice/shen126.ogg")
    shen_name "那本书长得是不是跟数学卷子差不多？"

    show cg 0902mao7 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/zhu45.ogg")
    zhu_name "哇，那还真是恐怖的鬼故事啊。"

    show cg 0902mao6 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/mao176.ogg")
    mao_name "打住打住，听我讲，第二条。"


    $ voice_if("audio/voice/mao177.ogg")
    mao_name "听说音乐室里没人，钢琴也会自己响。"


    $ voice_if("audio/voice/mao178.ogg")
    mao_name "有时候晚上，灯都关了，里面还会传出琴声。"

    show cg 0902mao8 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/mao179.ogg")
    mao_name "据说这个时候要是敢推门进去..."

    pause 0.18
    show cg 0902mao9 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/mao180.ogg")
    mao_name "智商立刻暴涨，以后做选择题，蒙都能蒙对！"


    $ voice_if("audio/voice/zhu46.ogg")
    zhu_name "六六六，这是直接开挂啊。"

    show cg 0902mao8 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/mao181.ogg")
    mao_name "第三条，顶楼的楼梯。"


    $ voice_if("audio/voice/mao182.ogg")
    mao_name "平时只有十二级台阶，可一到周日，就会多出第十三级。"


    $ voice_if("audio/voice/shen127.ogg")
    shen_name "踩上多出来那一级会怎么样？"

    show cg 0902mao9 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/mao183.ogg")
    mao_name "不知道啊，说不定一上去，就被牢班抓去叫家长了。"


    $ voice_if("audio/voice/mao184.ogg")
    mao_name "家长一来，周末不就只能在家写作业了嘛。"

    show cg 0902mao10 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    "朱小悠先笑了，沈照月也低下头笑了一下。"

    # 前三条是玩笑；第四条才略收音乐。整幅CG仍不摇晃、变焦。
    show cg 0902mao6 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/mao185.ogg")
    mao_name "第四条——操场。"


    $ voice_if("audio/voice/mao186.ogg")
    mao_name "听说以前有个很厉害的体育生，体考前一天训练时摔断了腿，没能参加考试。"

    show cg 0902mao7 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    pause 0.25
    "讲到这里，猫猫停了一下。"

    show cg 0902mao8 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/mao187.ogg")
    mao_name "后来，点名册上就再也找不到她的名字了。"


    $ voice_if("audio/voice/mao188.ogg")
    mao_name "可晚上有人路过操场，看到有个影子绕着跑道飞快地跑。"


    $ voice_if("audio/voice/mao189.ogg")
    mao_name "明明周围一点风都没有，却能听见“呼呼”的风声。"

    show cg 0902mao7 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/zhu47.ogg")
    zhu_name "那也可能是体育生夜跑减肥吧。"

    show cg 0902mao8 at eotw_ghost_cg zorder 10
    with eotw_ghost_cg_change
    $ voice_if("audio/voice/mao190.ogg")
    mao_name "可听说那影子的脚离地有这么高，哪像正常跑步啊！"

    # 结束连续Q版，回到桌边；“抬起头”下一句才让纪明烛出现。
    window auto hide eotw_ghost_window_out
    scene bg classroom_dark at eotw_0831_bg_fixed
    show mao chinpocket_speaking_1 at eotw_ghost_pose(520) zorder 16
    with eotw_ghost_cg_reveal
    window auto show eotw_ghost_window_in
    "猫猫伸手比划了一下离地的距离。"

    show ji chinfront_uneasy_2 at eotw_ghost_pose(1400) zorder 14
    with eotw_ghost_pose_change
    pause 0.28
    "纪明烛抬起头，看了猫猫一会儿。"


    $ voice_if("audio/voice/cheng244.ogg")
    pro_name "人家夜跑可能只是加练，怎么就成减肥了？"

    show mao chinpocket_angry_1
    with eotw_ghost_expression
    $ voice_if("audio/voice/mao191.ogg")
    mao_name "哼，你们俩就知道打岔！"

    # 第五条重回身边人的玩笑，换构图前先收掉上一组，避免横滑换位。
    window auto hide eotw_ghost_window_out
    hide mao
    hide ji
    with eotw_ghost_out
    show mao chinpocket_confident_2 at eotw_ghost_pose(360) zorder 16
    show shen armholdangle_gentle_1 at eotw_ghost_pose(1560) zorder 14
    with eotw_ghost_in
    window auto show eotw_ghost_window_in
    $ voice_if("audio/voice/mao192.ogg")
    mao_name "第五条——学校后面那个小湖你们知道吧？"

    show shen armholdangle_teasing_3
    with eotw_ghost_expression
    $ voice_if("audio/voice/shen128.ogg")
    shen_name "就是小情侣扎堆的那个？"

    show mao chinpocket_happy_2
    with eotw_ghost_expression
    $ voice_if("audio/voice/mao193.ogg")
    mao_name "对。传说湖里的月亮永远是圆的，只要两个人晚上一起去看月亮——"

    show zhu wavehip_teasing_1 at eotw_ghost_pose(960) zorder 15
    with eotw_ghost_pose_change
    $ voice_if("audio/voice/zhu48.ogg")
    zhu_name "等等等！我知道这个！一起去的人最后都会处成对象，对吧！"

    show zhu wavehip_laugh_1
    show shen armholdangle_relieved_1
    with eotw_ghost_expression
    "旁边有人拖长声音“哟”了一声，几个人都跟着笑了。"

    show mao handsonhips_angry_2 at eotw_ghost_pose(360, 1.06) zorder 16
    with eotw_ghost_pose_change
    $ voice_if("audio/voice/mao194.ogg")
    mao_name "喂！你别抢我台词，我还没讲完呢！"

    show zhu wavehip_wink_teasing_1
    with eotw_ghost_expression
    $ voice_if("audio/voice/zhu49.ogg")
    zhu_name "有什么关系嘛。以后谁往湖边跑，我可得问清楚是跟谁去的。"

    show shen armholdangle_laugh_1
    with eotw_ghost_expression
    $ voice_if("audio/voice/shen129.ogg")
    shen_name "你问归问，可别把人吓跑了。"

    show zhu wavehip_surprised_1
    with eotw_ghost_reaction
    pause 0.20
    "猫猫还想接着讲，朱小悠忽然把手指竖到嘴边。"

    show mao handsonhips_surprised_2
    show shen armholdangle_gentle_1
    with eotw_ghost_reaction
    $ voice_if("audio/voice/zhu50.ogg")
    zhu_name "嘘，有脚步声！完了，牢班好像回来了！"

    # 真正跑向门口才移动一次；不先切到画面另一侧再抖动。
    show zhu at eotw_ghost_zhu_exit(960)
    pause 0.30
    hide zhu
    "朱小悠站起来就往门口跑。"

    show mao handsonhips_angry_2
    with eotw_ghost_expression
    $ voice_if("audio/voice/mao195.ogg")
    mao_name "喂！我七大不可思议才讲到第五条啊！"

    window auto hide eotw_ghost_window_out
    scene bg classroom_dark at eotw_0831_bg_fixed
    with eotw_ghost_out
    window auto show eotw_ghost_window_in
    "小悠顾不上回她，几步就蹿到了门边。"

    # 门口对切：老师挡住去路，小悠留在右侧，不从右边瞬移到左边。
    show laoban at eotw_ghost_teacher zorder 10
    show zhu wavehip_surprised_1 at eotw_ghost_pose(1480) zorder 15
    with eotw_ghost_cut
    pause 0.20
    "班主任正从外面进来，差点和她撞个正着。"


    $ voice_if("audio/voice/zhu51.ogg")
    zhu_name "呜哇，老师您好，老师再见。"

    show zhu at eotw_ghost_zhu_exit(1480)
    pause 0.30
    hide zhu
    "小悠从他身边溜了出去。班主任看着她跑远，转回来时脸又沉了几分。"


    $ voice_if("audio/voice/ban40.ogg")
    ban_name "哎哟，停个电都能把别的班的人引过来。"


    $ voice_if("audio/voice/ban41.ogg")
    ban_name "我看你们心思都不在学习上。玩吧，等成绩下来了就知道着急了。"

    # 老师继续留在画面，猫猫收手电发生在画外，不来回切立绘抢对白。
    pause 0.18
    "猫猫赶紧关掉手机手电，把手机扣在桌上，没再出声。"


    $ voice_if("audio/voice/ban42.ogg")
    ban_name "还有，这周学校要开运动会，咱们班也要参加。"


    $ voice_if("audio/voice/ban43.ogg")
    ban_name "等来电了，班长统计一下报名的人。"


    $ voice_if("audio/voice/ban44.ogg")
    ban_name "想参加的就报个项目，活动活动也好。但别把心玩散了，学习还是第一位。"


    $ voice_if("audio/voice/ban45.ogg")
    ban_name "班长维持一下纪律。"

    pause 0.12

    # 老师离场后留空教室，再让后续讨论接进来；恢复公共音乐音量。
    hide laoban
    with eotw_ghost_out
    # 接老师退场后的空教室。班长从门口喊话，小悠下一句仍在画外。
    "他刚出门，旁边就有人开始商量报什么项目。"


    studentb_name "哥几个，小声点。再把牢班招回来，指定没你们好果汁吃嗷。"


    studentb_name "我出去望风，你们看见我回来，就赶紧安静啊。"


    $ voice_if("audio/voice/zhu52.ogg")
    zhu_name "好的，班长。"

    show zhu wavehip_cheerful_2 at eotw_lake_pose(1400) zorder 14
    with eotw_lake_pose_change
    "我抬头一看，朱小悠又回来了。"


    $ voice_if("audio/voice/zhu53.ogg")
    zhu_name "嘻嘻，我又回来啦。"

    show zhu handonhip_happy_1 at eotw_lake_pose(1400) zorder 14
    with eotw_lake_pose_change
    $ voice_if("audio/voice/zhu54.ogg")
    zhu_name "怎么样，你们要不要报个项目？"


    $ voice_if("audio/voice/zhu55.ogg")
    zhu_name "我想报800米，猫猫，你也来呗。"

    show mao leanforward_hesitant_1 at eotw_lake_pose(520) zorder 16
    with eotw_lake_pose_change
    $ voice_if("audio/voice/mao196.ogg")
    mao_name "可我作业都还没写完呢，哪有空练啊。"


    "猫猫低头看了眼桌上还没写完的卷子。"


    $ voice_if("audio/voice/cheng245.ogg")
    pro_name "想跑就报呗。题不会做就来问我，我给你讲。"

    show mao leanforward_surprised_1
    with eotw_lake_expression
    "她立刻抬起头。"


    "刚才那点犹豫已经没了。"

    # 只有得到程溯承诺的这一下弹起；动作自行收稳，不循环。
    show mao leanforward_happy_2 at eotw_lake_cheer(520) zorder 16
    with eotw_lake_reaction
    $ voice_if("audio/voice/mao197.ogg")
    mao_name "真的吗？！"

    show mao leanforward_confident_2 at eotw_lake_pose(520) zorder 16
    with eotw_lake_expression
    $ voice_if("audio/voice/mao198.ogg")
    mao_name "这可是你说的啊，可别反悔。"

    show mao handsonhips_awkward_3 at eotw_lake_pose(520, 1.06) zorder 16
    with eotw_lake_pose_change
    $ voice_if("audio/voice/mao199.ogg")
    mao_name "哼，朱小悠，你等着！让你见识一下什么叫 Running Woman！"

    show mao handsonhips_confident_2
    with eotw_lake_expression
    "她叉着腰看朱小悠，等着对方接招。"


    "朱小悠却朝我这边看了一眼。"

    show zhu handonhip_confident_1
    with eotw_lake_expression
    $ voice_if("audio/voice/zhu56.ogg")
    zhu_name "哇哦，一有人辅导，底气都不一样了嘛。"

    show zhu wavehip_teasing_1 at eotw_lake_pose(1400) zorder 14
    with eotw_lake_pose_change
    $ voice_if("audio/voice/zhu57.ogg")
    zhu_name "那就比比看喽，不过嘛——"

    # 凑到耳边是实际走近：只小幅靠近，不改变人物大小。
    show zhu at eotw_lake_conspire
    pause 0.22
    "她凑到猫猫耳边，拖长了声音。"

    show zhu wavehip_wink_teasing_1
    with eotw_lake_expression
    $ voice_if("audio/voice/zhu58.ogg")
    zhu_name "你俩可别补着补着课，就成小情侣了哦。"

    show mao handsonhips_bashful_1
    with eotw_lake_expression
    "猫猫脸一下子红了。"

    show mao handsonhips_angry_2
    with eotw_lake_expression
    $ voice_if("audio/voice/mao200.ogg")
    mao_name "你就是过来串我的是吧！"

    # 用笑脸接住这一拍，不把没有画出的捂嘴动作做成撞击抖屏。
    show zhu wavehip_laugh_1
    with eotw_lake_expression
    "猫猫伸手去捂她的嘴，旁边几个同学转头看过来。"

    show zhu at eotw_lake_retreat
    pause 0.26
    "朱小悠笑着躲开，一路退到了门口。"


    $ voice_if("audio/voice/zhu59.ogg")
    zhu_name "我先撤了，别再被牢班抓现行了。"

    show zhu wavehip_wink_teasing_1
    with eotw_lake_expression
    $ voice_if("audio/voice/zhu60.ogg")
    zhu_name "人机哥哥，可别当渣男哦～"

    show zhu at eotw_lake_exit(1400)
    pause 0.30
    hide zhu
    "我刚想回她一句，朱小悠已经笑着溜出了门。"

    # 放学换到教室全景，留住停电后的暗背景，不凭空恢复照明。
    window auto hide eotw_lake_window_out
    hide mao
    with eotw_lake_out
    window auto show eotw_lake_window_in
    $ bgm_if("audio/bgm/月光.ogg")
    "放学铃响时，班主任还没回来，大家赶紧收拾东西。"


    studentb_name "收拾东西吧，牢班说了，他没回来就正常放学。"


    studentb_name "今天总算不用拖堂了，赶紧走吧，别挤啊。"

    pause 0.22
    "教室里的人走得差不多了，我还在收拾书包，明天要用的书就留在桌上。"



    show screen eotw_aftercare_notice
    "手机忽然震了一下。"

    hide screen eotw_aftercare_notice
    window hide eotw_lake_window_out
    $ voice_if("audio/voice/mao201.ogg")
    mao_name "老地方集合～给你看个好玩的，别问，快点！" (screen="eotw_aftercare_sms", show_previous=None)


    $ voice_if("audio/voice/cheng246.ogg")
    pro_name "现在？" (screen="eotw_aftercare_sms", show_previous=('茂灿星', '老地方集合～给你看个好玩的，别问，快点！'))


    $ voice_if("audio/voice/mao202.ogg")
    mao_name "对，现在。" (screen="eotw_aftercare_sms", show_previous=('程溯', '现在？'))

    hide screen eotw_aftercare_sms
    hide screen eotw_aftercare_notice
    window auto show eotw_lake_window_in
    "她说的老地方，就在教学楼后面。"

    # 先抵达教学楼后的小路，再看到等在那里的人。
    window auto hide eotw_lake_window_out
    scene bg road_night at eotw_0831_bg_fixed
    with eotw_lake_scene
    window auto show eotw_lake_window_in
    "我绕过去时，她已经等在那儿了。"

    show mao chinpocket_happy_2 at eotw_lake_pose(1320) zorder 16
    with eotw_lake_pose_change
    "猫猫看见我，举起手朝这边挥。"

    show mao chinpocket_laugh_1
    with eotw_lake_expression
    $ voice_if("audio/voice/mao203.ogg")
    mao_name "走啦走啦，去湖边！今晚有大场面！"


    $ voice_if("audio/voice/cheng247.ogg")
    pro_name "什么场面？"

    show mao chinpocket_confident_2
    with eotw_lake_expression
    $ voice_if("audio/voice/mao204.ogg")
    mao_name "去了你就知道啦。"

    # 完整湖边CG接管画面：清掉立绘，固定全幅，不继承公共CG缩放。
    window auto hide eotw_lake_window_out
    scene expression Solid("#080d18")
    show cg 0902mao1 at eotw_lake_cg zorder 10
    with eotw_lake_cg_reveal
    pause 0.30
    window auto show eotw_lake_window_in
    "学校后面的小湖围着一圈护栏。刚走到水边，猫猫就指了指湖面。"

    show cg 0902mao3 at eotw_lake_cg zorder 10
    with eotw_lake_cg_change
    $ voice_if("audio/voice/mao205.ogg")
    mao_name "看！满月！跟我说的一样吧，湖里的月亮是圆的！"


    $ voice_if("audio/voice/cheng248.ogg")
    pro_name "都农历二十了，怎么还这么圆..."

    # 主角关注水面时取原CG左侧无人物区域；只切一次静态观察镜头。
    hide cg
    show eotw_lake_reflection at eotw_lake_cg zorder 10
    with eotw_lake_cg_change
    pause 0.20
    "一片云遮住月亮，水里那团光却还亮着。"


    $ voice_if("audio/voice/cheng249.ogg")
    pro_name "你看，天上的月亮都被云挡住了，水里这个还亮着。应该不是月亮吧？"

    hide eotw_lake_reflection
    show cg 0902mao1 at eotw_lake_cg zorder 10
    with eotw_lake_cg_change
    $ voice_if("audio/voice/mao206.ogg")
    mao_name "你就不能浪漫点嘛，人机！不过...它怎么那么亮啊？"

    # 灯在画外，操场仅交代朝向，不把窗户或月亮冒充灯具。
    window auto hide eotw_lake_window_out
    scene bg playground_night at eotw_0831_bg_fixed
    with eotw_lake_scene
    window auto show eotw_lake_window_in
    "我抬头往湖对面看，体育场边有盏大灯还亮着，正朝着这边照。"


    $ voice_if("audio/voice/cheng250.ogg")
    pro_name "八成是那盏灯。走，过去看看。"

    show mao chinpocket_happy_2 at eotw_lake_pose(1320) zorder 16
    with eotw_lake_pose_change
    $ voice_if("audio/voice/mao207.ogg")
    mao_name "走！"

    hide mao
    with eotw_lake_out
    pause 0.18
    "我们沿小道走到坡上。我打开手机相机，朝着大灯的方向放大画面。"


    $ voice_if("audio/voice/cheng251.ogg")
    pro_name "看着像是这盏，方向也对得上。不过太亮了，拍出来糊成一团。"

    show mao chinpocket_curious_1 at eotw_lake_pose(1320) zorder 16
    with eotw_lake_pose_change
    $ voice_if("audio/voice/mao208.ogg")
    mao_name "所以...咱们刚才看的，其实是灯的倒影？"


    $ voice_if("audio/voice/cheng252.ogg")
    pro_name "我猜是。真要确认，得把那盏灯关掉看看。"

    show mao chinpocket_huff_1
    with eotw_lake_expression
    $ voice_if("audio/voice/mao209.ogg")
    mao_name "哼，就算是灯照的，那也好看啊。"

    show mao chinpocket_angry_1
    with eotw_lake_expression
    $ voice_if("audio/voice/mao210.ogg")
    mao_name "不行，你得陪我回去！我还没看够呢。"


    $ voice_if("audio/voice/cheng253.ogg")
    pro_name "行行行，再回去看会儿。"

    # 再回湖边后，许愿、合照与告别前的对话连续保留湖景。
    window auto hide eotw_lake_window_out
    scene expression Solid("#080d18")
    show cg 0902mao1 at eotw_lake_cg zorder 10
    with eotw_lake_cg_reveal
    pause 0.25
    window auto show eotw_lake_window_in
    "我们又沿小道回到湖边。风一吹，水里那团光也跟着散开。"


    "猫猫从旁边捡起一片槐叶，摊在掌心。"

    show cg 0902mao3 at eotw_lake_cg zorder 10
    with eotw_lake_cg_change
    $ voice_if("audio/voice/mao211.ogg")
    mao_name "照规矩，第一次来看满月，得用一片叶子当门票。"


    $ voice_if("audio/voice/cheng254.ogg")
    pro_name "谁定的规矩啊？"

    # 合掌是许愿动作，等说到许愿才切CG2；停一下再让对白出现。
    window auto hide eotw_lake_window_out
    show cg 0902mao2 at eotw_lake_cg zorder 10
    with eotw_lake_cg_reveal
    pause 0.40
    window auto show eotw_lake_window_in
    $ voice_if("audio/voice/mao212.ogg")
    mao_name "我！快许愿！愿望不许说出来。"

    # 叶子落下后看水面，避免许愿动作一直停留到合照。
    hide cg
    show eotw_lake_reflection at eotw_lake_cg zorder 10
    with eotw_lake_cg_change
    pause 0.25
    "她把叶子抛过护栏，看着它落到水面上。"

    # 合照没有举手机的差分：停在她回头的神情，不伪造动作或用白闪代替。
    hide eotw_lake_reflection
    show cg 0902mao1 at eotw_lake_cg zorder 10
    with eotw_lake_cg_reveal
    "她拿出手机，往我身边凑了凑。"

    pause 0.30
    "我一时没动。靠得这么近，她倒像没觉得有什么。"

    show cg 0902mao3 at eotw_lake_cg zorder 10
    with eotw_lake_cg_change
    $ voice_if("audio/voice/mao213.ogg")
    mao_name "好了，拍到了。走吧，再晚宿管阿姨要关门了。"


    $ voice_if("audio/voice/cheng255.ogg")
    pro_name "等会儿，已经拍好了？"


    pro_name "你把我也拍进去了？"

    show cg 0902mao1 at eotw_lake_cg zorder 10
    with eotw_lake_cg_change
    "刚才光顾着愣神了，也不知道拍出来是什么样。我犹豫了一下，没让她删。"

    pause 0.25
    "留张照片也好，就当是今晚的纪念。"


    "她把手机收回去，笑着往后退了一步。"

    show cg 0902mao3 at eotw_lake_cg zorder 10
    with eotw_lake_cg_change
    mao_name "嘿嘿，月色真美啊。"


    $ voice_if("audio/voice/cheng256.ogg")
    pro_name "可水里那个，没准是灯照出来的。"

    show cg 0902mao1 at eotw_lake_cg zorder 10
    with eotw_lake_cg_change
    $ voice_if("audio/voice/mao214.ogg")
    mao_name "行行行，人机同学你赢了。就不能说点好听的嘛？"

    pause 0.18
    $ voice_if("audio/voice/cheng257.ogg")
    pro_name "那就当我们今晚撞见了个奇迹吧。"

    show cg 0902mao3 at eotw_lake_cg zorder 10
    with eotw_lake_cg_change
    $ voice_if("audio/voice/mao215.ogg")
    mao_name "这还差不多，比大灯好听多了。"

    # 直到离开湖边才转场。校园路作为宿舍楼外的过渡，室内留到85句。
    window auto hide eotw_lake_window_out
    scene bg road_night at eotw_0831_bg_fixed
    with eotw_lake_scene
    window auto show eotw_lake_window_in
    "送她到宿舍楼下时，还有几个女生在往里走。"

    show mao chinpocket_happy_2 at eotw_lake_pose(1320) zorder 16
    with eotw_lake_pose_change
    "她跑上台阶，又回头朝我比了个耶。"

    show mao chinpocket_laugh_2
    with eotw_lake_expression
    $ voice_if("audio/voice/mao216.ogg")
    mao_name "晚安——我先溜啦。"


    $ voice_if("audio/voice/cheng258.ogg")
    pro_name "晚安。"

    show mao at eotw_lake_exit(1320, seconds=0.42)
    pause 0.42
    hide mao

    window auto hide eotw_lake_window_out
    scene bg dorm_night at eotw_0831_bg_fixed
    with eotw_lake_scene
    pause 0.20
    window auto show eotw_lake_window_in
    "回到宿舍，我在床边坐了下来。"

    "湖里的光也许是那盏灯照出来的，图书馆的事却还是说不通。"

    pause 0.22
    "纪明烛说的“观测者”，到底是怎么回事？"

    "我还想再理一遍，眼皮却突然沉了。连衣服都没来得及换，就倒在了枕头上。"

    # 睡意落到黑场后再交回原有时间循环入口，清掉本场画面和音乐。
    window auto hide eotw_lake_window_out
    hide screen eotw_aftercare_notice
    hide screen eotw_aftercare_sms
    hide screen date_badge
    scene black
    with eotw_lake_sleep
    window auto show eotw_lake_window_in
    $ mark_main_time(3)
    jump main_0902re

label main_0902re:
    # 第二次清晨沿用上一次的晨色、机位和音乐，先让熟悉感成立。
    $ day_label = "{s}9月2日{/s}"
    show screen date_badge
    hide screen eotw_repeat_date
    window auto hide eotw_repeat_window_out
    scene dorm_day at eotw_aftercare_early
    with eotw_repeat_reveal
    window auto show eotw_repeat_window_in
    "我睁开眼睛，瞥了眼手机。6:39。"
    "洗漱完，我收拾好东西，出了宿舍。"


    "出门时还好好的，到了教学楼下，腿却有些发沉。才走了这么点路，怎么就累了？"

    scene classroom_day at eotw_aftercare_early
    with eotw_repeat_reveal


    "教室还没人，风扇也没开。"


    "我把书摊在桌上，翻到昨天读过的地方。"


    $ voice_if("audio/voice/mao217.ogg")
    mao_name "憨子——你怎么来那么早！"

    show mao chinpocket_apologetic_1 at eotw_aftercare_pose(1320) zorder 15
    with eotw_repeat_pose_change
    "声音突然从背后传来。我回过头，猫猫抱着书包站在旁边，头发还乱着。"


    $ voice_if("audio/voice/cheng259.ogg")
    pro_name "你才是...怎么来这么早？"


    "她眼睛有点红，一看就没睡好。"


    $ voice_if("audio/voice/cheng260.ogg")
    pro_name "又没睡好？咱老师一开讲，你还不得直接睡过去。"

    show mao chinpocket_apologetic_2
    with eotw_repeat_expression
    $ voice_if("audio/voice/mao218.ogg")
    mao_name "啊？我哪有！"


    $ voice_if("audio/voice/mao219.ogg")
    mao_name "欸嘿...我不是说了嘛，我要克服拖延症。"

    show mao chinpocket_apologetic_1
    with eotw_repeat_expression
    "她又揪住了书包带。连刚才那句“欸嘿”，都和昨天一样。"

    pause 0.20
    "我正想再问，忽然愣住了。"

    # 低头查日期时转到手机；没有系统弹窗、故障闪烁或额外解说文字。
    window auto hide eotw_repeat_window_out
    hide mao
    with eotw_repeat_out
    show screen eotw_repeat_date
    with eotw_repeat_screen_reveal
    pause 0.25
    window auto show eotw_repeat_window_in
    "我低头看了看手机。"


    "9月2日，星期二。"

    pause 0.30
    "又是星期二？"

    "可我明明记得，昨天就是9月2日。"


    "我还记得猫猫接下来会说什么。"

    window auto hide eotw_repeat_window_out
    hide screen eotw_repeat_date
    with eotw_repeat_screen_out
    show mao chinpocket_apologetic_1 at eotw_aftercare_pose(1320) zorder 15
    with eotw_repeat_reveal
    window auto show eotw_repeat_window_in
    "先照着昨天的话再问一遍，看看她怎么答。"


    $ voice_if("audio/voice/cheng262.ogg")
    pro_name "猫猫，别硬撑了。昨晚吓成那样，后来没睡好吧？"

    show mao leanforward_hesitant_1 at eotw_aftercare_pose(1320) zorder 15
    with eotw_repeat_pose_change
    $ voice_if("audio/voice/mao221.ogg")
    mao_name "我..."


    "她低着头，手指在书包带上搓来搓去。"

    show mao leanforward_apologetic_3
    with eotw_repeat_expression
    $ voice_if("audio/voice/mao222.ogg")
    mao_name "我做噩梦了。"


    mao_name "梦见我还在图书馆里，你们都走了，就剩我一个人。"

    show mao leanforward_worried_3
    with eotw_repeat_expression
    mao_name "灯一盏一盏地灭，我怎么跑都出不去，电话也打不通。"


    mao_name "然后我听见后面有脚步声，回头一看，什么人都没有..."

    show mao leanforward_apologetic_3
    with eotw_repeat_expression
    mao_name "醒过来一看，都两点多了。后来怎么也睡不着。"

    show mao leanforward_sad_1
    with eotw_repeat_expression
    "她吸了口气，声音越来越低。"

    show mao leanforward_apologetic_3
    with eotw_repeat_expression
    mao_name "我一闭上眼，就又想起那条走廊。"

    "她还没说完，我已经想起了后面几个字。"

    pause 0.32
    "一句都没差。"

    show mao leanforward_sad_1
    with eotw_repeat_expression
    "我握着手机，半天没动。猫猫还在等我说话。"

    show mao leanforward_wry_1
    with eotw_repeat_expression
    $ voice_if("audio/voice/cheng263.ogg")
    pro_name "没事，下次醒了就发我消息，打电话也行，别一个人躺着害怕。"


    pro_name "先睡会儿吧，老班来了我叫你。"

    show mao leanforward_hesitant_1
    with eotw_repeat_expression
    $ voice_if("audio/voice/mao225.ogg")
    mao_name "嗯，我都快睁不开眼了。那我先眯会儿。"

    # 使用同一张睡颜、同一构图，但保留这次的疑问配乐。
    window auto hide eotw_repeat_window_out
    scene cg 0902mao4 at eotw_aftercare_cg
    with eotw_repeat_cg_reveal
    pause 0.30
    window auto show eotw_repeat_window_in
    "她趴下来，把外套往身上一盖，呼吸很快就平缓了。"

    pause 0.22
    "昨天她也是这样睡着的。"


    "我又看了一眼手机上的日期，把它扣在桌上。"


    "等到午休，去图书馆找纪明烛。她昨天也在那里。"

    # 午休时间省略：先离开教室，下一镜才到图书馆门边。
    window auto hide eotw_repeat_window_out
    hide screen eotw_repeat_date
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_repeat_time
    window auto show eotw_repeat_window_in
    "午休铃一响，我就往图书馆走。"


    "她今天还会来图书馆吗？"

    # ji1-6为没有家徽的回头立绘；本场不调用lookback_emblem或水手服。
    window auto hide eotw_repeat_window_out
    scene bg library_day at eotw_0831_bg_fixed
    show ji lookback_neutral_1 at eotw_repeat_ji(1280) zorder 15
    with eotw_repeat_reveal
    window auto show eotw_repeat_window_in
    "纪明烛站在图书馆门边，背对着我。"


    pro_name "纪明烛。"

    show ji lookback_curious_1
    with eotw_repeat_expression
    "她闻声回头。我这才看清，她校服背后没有那个图案了。"


    $ voice_if("audio/voice/cheng264.ogg")
    pro_name "你换校服了？"


    "我脱口而出。"


    "昨天那件校服上，明明还画着动漫里的家徽。"

    show ji lookback_confused_2
    with eotw_repeat_expression
    $ voice_if("audio/voice/ji132.ogg")
    ji_name "...换校服？"


    "她皱起眉看着我。"

    show ji lookback_speaking_1
    with eotw_repeat_expression
    $ voice_if("audio/voice/ji133.ogg")
    ji_name "什么意思？"


    $ voice_if("audio/voice/cheng265.ogg")
    pro_name "你不是在校服上画了动漫里的家徽嘛。昨..."

    show ji lookback_neutral_1
    with eotw_repeat_expression
    "我没再说下去。她看着我，像是根本不知道我在说什么。"

    show ji armscrossed_speaking_1 at eotw_repeat_ji(1280) zorder 15
    with eotw_repeat_pose_change
    $ voice_if("audio/voice/ji134.ogg")
    ji_name "我不会在校服上乱画。"


    $ voice_if("audio/voice/ji135.ogg")
    ji_name "我没事画那个干什么？又不是小孩子。"


    $ voice_if("audio/voice/cheng266.ogg")
    pro_name "可我记得很清楚。"

    show ji armscrossed_annoyed_1
    with eotw_repeat_expression
    "她往自己肩后摸了摸，把手放下来时，又捏住了袖口。"


    "我正想再问，她先开了口。"

    show ji armscrossed_questioning_1
    with eotw_repeat_expression
    $ voice_if("audio/voice/ji136.ogg")
    ji_name "那我问你。"


    $ voice_if("audio/voice/ji137.ogg")
    ji_name "你什么时候见过那件校服？"


    "光说校服还不够。昨天那件更要紧的事，她总该记得吧。"

    pause 0.15
    $ voice_if("audio/voice/cheng268.ogg")
    pro_name "等一下，你知道观测者吗？"

    show ji chinfront_surprised_1 at eotw_repeat_ji(1280) zorder 15
    with eotw_repeat_pose_change
    "她捏着袖口的手忽然收紧了。"

    show ji chinfront_questioning_1
    with eotw_repeat_expression
    ji_name "观测者...？"

    # 文本中的半步靠近才移动一次，尺寸不变；之后固定在这个落点。
    show ji at eotw_repeat_step
    pause 0.28
    show ji at eotw_repeat_ji(1216)
    "她往前走了半步，等着我回答。"


    ji_name "这个词是谁跟你说的？还是你自己碰到了什么？"


    pro_name "是你告诉我的。"

    # “不认识你”留在近处，先收住音乐，再让这句话落下。
    show ji chinfront_upset_4
    with eotw_repeat_expression
    pause 0.28
    ji_name "可我...不认识你啊。"

    show ji chinfront_uneasy_2
    with eotw_repeat_expression
    "说到“不认识”，她又迟疑了。"

    show ji chinfront_questioning_1
    with eotw_repeat_expression
    ji_name "我是不是忘记了什么？"


    ji_name "你先按顺序讲，从我们第一次说话开始。"


    pro_name "行，我从头说。"

    show ji chinfront_neutral_1
    with eotw_repeat_expression
    "我先报了自己的名字，再从开学那天说起。"
    "她看过分班表就来找我，晚上又特意确认我还记不记得她的学号。"


    pro_name "12号。我当时就答出来了，你说只是确认一下。"


    "我又大致讲了复习册和昨天图书馆的事，最后告诉她，昨天明明已经是9月2日，今天却还是同一天。"

    show ji chinfront_questioning_3
    with eotw_repeat_expression
    pause 0.20
    ji_name "...好。"

    show ji chinfront_upset_4
    with eotw_repeat_expression
    ji_name "如果你说的都是真的...我的记忆难道被删掉了？"


    pro_name "删掉？"


    "我想起那本丢失的复习册。"


    pro_name "你以前也遇到过这种事？"

    show ji chinside_speaking_1 at eotw_repeat_ji(1216) zorder 15
    with eotw_repeat_pose_change
    ji_name "最近总觉得自己忘了什么..."
    ji_name "我也想弄清楚，可连忘的是哪件事都说不上来。"


    ji_name "刚才看见你，也觉得熟悉。可我连你叫什么名字都不知道。"

    show ji chinside_sigh_3
    with eotw_repeat_expression
    ji_name "..."

    show ji chinside_speaking_1
    with eotw_repeat_expression
    ji_name "要是真有人动了手脚...连我们认识过这件事，也要一起抹掉吗？"

    show ji chinside_gentle_1
    with eotw_repeat_expression
    "她说到这里，勉强朝我笑了笑。"

    show ji chinside_questioning_1
    with eotw_repeat_expression
    ji_name "再确认一下。这是你第几次过9月2日了？"


    pro_name "...第二次。"

    show ji chinside_speaking_1
    with eotw_repeat_expression
    ji_name "那你怎么还记得这么清楚？"


    pro_name "也许跟我的超忆症有关吧。"


    pro_name "哪天做了什么、跟谁说过话，我一般都记得很清楚。"

    show ji chinside_serious_1
    with eotw_repeat_expression
    "她抬起头，仔细看了看我。"

    show ji chinside_questioning_1
    with eotw_repeat_expression
    ji_name "那你以前就没忘过什么？"


    pro_name "...也不是。"


    pro_name "暑假昏倒住过一次院，之前很多事都想不起来了。"


    pro_name "不过，出院以后发生的事，到现在都还记得。"

    show ji chinside_sigh_3
    with eotw_repeat_expression
    ji_name "...离谱。"


    ji_name "我还想过，是不是自己疑神疑鬼。"

    show ji chinside_speaking_1
    with eotw_repeat_expression
    ji_name "可你说得这么具体，我又没法当你是在胡说。"


    pro_name "..."

    # 从失忆的冲击转到整理办法，推理段保持同一机位，不连跳身体姿势。
    ji_name "那就先假定，有东西改过我的记忆。"


    ji_name "照你刚才说的，那套伪装也没能保住记忆。得换个办法。"

    show ji lookback_neutral_1 at eotw_repeat_ji(1216) zorder 15
    with eotw_repeat_pose_change
    "她朝走廊尽头看了一眼，声音低了下来。"

    show ji lookback_speaking_1
    with eotw_repeat_expression
    pause 0.20
    ji_name "这个世界会不会是假的？"


    ji_name "要是真有什么东西在改我们的记忆，会不会就是不想让我们继续查？"


    ji_name "你这次还记得，那么其他人的记忆呢，是不是也被修改了。"

    show ji lookback_uneasy_2
    with eotw_repeat_expression
    ji_name "要是明天又回到9月2日，我可能还会忘。"

    show ji armscrossed_speaking_1 at eotw_repeat_ji(1216) zorder 15
    with eotw_repeat_pose_change
    ji_name "那这样好了，接下来先照你记得的昨天过，尽量少改。"


    ji_name "尤其别突然把这件事告诉其他人。"

    show ji armscrossed_questioning_1
    with eotw_repeat_expression
    ji_name "日期为什么重复，记忆又是怎么没的，我们都还不知道。"
    ji_name "一下改得太多，明天就算有变化，也不好对照。"


    pro_name "那你呢？"

    show ji chinside_reassuring_1 at eotw_repeat_ji(1216) zorder 15
    with eotw_repeat_pose_change
    ji_name "哼，我还能怎么办。先看看今天有没有别的线索。"

    show ji chinside_gentle_1
    with eotw_repeat_expression
    "她笑了一下，又把脸转向我。"

    show ji chinside_speaking_1
    with eotw_repeat_expression
    ji_name "对了，明早先给我一张纸条。"


    ji_name "要是到了9月3日，就写个暗号。"

    pause 0.18
    ji_name "上面写四个字母，WNRE。"

    show ji chinside_questioning_1
    with eotw_repeat_expression
    ji_name "要是还是9月2日，就别写这四个字母，随便写点别的。"


    pro_name "可你要是忘了，连字母什么意思也想不起来吧？"

    show ji chinside_reassuring_1
    with eotw_repeat_expression
    ji_name "我还记得的话，就能核对你看到的日期。忘了也没关系。"


    ji_name "你当面递给我。我看不懂，应该会问你写的是什么。"


    ji_name "你就趁那时候，再把这些事告诉我。"

    # 约定的重量用停顿和放轻配乐表现，不再推近或晃动人物。
    pause 0.28
    ji_name "以后我要是又忘了，你可别嫌麻烦啊。"

    show ji chinside_speaking_1
    with eotw_repeat_expression
    ji_name "我就不信，每次查到点什么，都得从头再来。"


    pro_name "...行。"

    show ji armscrossed_questioning_1 at eotw_repeat_ji(1216) zorder 15
    with eotw_repeat_pose_change
    ji_name "还有，上一次9月2日，你见我做了哪些事？"

    show ji armscrossed_smirk_1
    with eotw_repeat_expression
    ji_name "这么说有点不客气...先借你当一下外置硬盘。"

    show ji armscrossed_speaking_1
    with eotw_repeat_expression
    ji_name "只说你亲眼见过的，越具体越好。"

    show ji armscrossed_neutral_1
    with eotw_repeat_expression
    "我按她的要求，从中午的实验讲到晚上教室停电，把记得的细节一件件补上。"


    "至于分开以后她做过什么，我就说不知道。她一边听，一边问。"

    show ji armscrossed_speaking_1
    with eotw_repeat_expression
    $ voice_if("audio/voice/ji178.ogg")
    ji_name "...是我会做的事。"

    show ji armscrossed_worried_1
    with eotw_repeat_expression
    "她像是松了口气，很快又皱起眉。"

    show ji armscrossed_speaking_1
    with eotw_repeat_expression
    $ voice_if("audio/voice/ji179.ogg")
    ji_name "今晚放学，假山那边见。我们再对一遍今天的事。"

    show ji chinside_reassuring_1 at eotw_repeat_ji(1216) zorder 15
    with eotw_repeat_pose_change
    pause 0.25
    $ voice_if("audio/voice/ji182.ogg")
    ji_name "程溯，哪天我又不认得你了，记得再来找我。"


    ji_name "我今天说过什么，你都帮我记着。"

    show ji at eotw_repeat_exit
    pause 0.45
    hide ji
    "我点点头。她先从门边走开，往教室去了。"

    pause 0.22
    "她那些猜测，我一时还理不清。"
    "只是想到下次见面，她可能又要问我是谁，心里就有些不是滋味。"

    # 本批收在图书馆的空镜；下午切教室与bgm4继续沿用原脚本。
    hide screen eotw_repeat_date
    window auto show eotw_repeat_window_in
    # 沿用前一次来信的教室与短信样式；这次从拒约开始走向另一条夜路。
    window auto hide eotw_repeat_night_window_out
    hide screen eotw_aftercare_notice
    hide screen eotw_aftercare_sms
    scene bg classroom_night at eotw_0831_bg_fixed
    with eotw_repeat_night_scene
    window auto show eotw_repeat_night_window_in
    "从下午到晚自习，我都没再找人问记忆的事。"

    show screen eotw_aftercare_notice
    "放学时，手机又在记忆中的那个时间震了起来。"

    hide screen eotw_aftercare_notice
    window hide eotw_repeat_night_window_out
    $ voice_if("audio/voice/mao226.ogg")
    mao_name "老地方集合～给你看个好玩的，别问，快点！" (screen="eotw_aftercare_sms", show_previous=None)

    $ voice_if("audio/voice/cheng280.ogg")
    pro_name "现在？" (screen="eotw_aftercare_sms", show_previous=('茂灿星', '老地方集合～给你看个好玩的，别问，快点！'))

    $ voice_if("audio/voice/mao227.ogg")
    mao_name "对，现在。" (screen="eotw_aftercare_sms", show_previous=('程溯', '现在？'))

    pause 0.25
    $ voice_if("audio/voice/cheng281.ogg")
    pro_name "抱歉啊，今晚有点事。明天可以吗？" (screen="eotw_aftercare_sms", show_previous=('茂灿星', '对，现在。'))

    $ voice_if("audio/voice/mao228.ogg")
    mao_name "啊～好吧。那明天不许忘了！" (screen="eotw_aftercare_sms", show_previous=('程溯', '抱歉啊，今晚有点事。明天可以吗？'))

    hide screen eotw_aftercare_sms
    hide screen eotw_aftercare_notice
    window auto show eotw_repeat_night_window_in
    pause 0.18
    "她答应得很快。我却又看了一遍那条消息。"

    pause 0.22
    "昨天这时候，我已经去找她了。今天还得去见纪明烛。"

    # 现有庭院小路更接近教学楼后方；假山、石阶保留在画外。
    window auto hide eotw_repeat_night_window_out
    hide screen eotw_aftercare_sms
    hide screen eotw_aftercare_notice
    scene bg road_night at eotw_0831_bg_fixed
    with eotw_repeat_night_scene
    window auto show eotw_repeat_night_window_in
    "我绕到教学楼后面，沿石阶走到假山旁。"

    show ji armscrossed_speaking_1 at eotw_repeat_night_wait zorder 15
    with eotw_repeat_night_pose_change
    $ voice_if("audio/voice/ji183.ogg")
    ji_name "你来了。"

    # 只走这一步：位置与窗光一起变化，尺寸始终和午休段一致。
    show ji at eotw_repeat_night_step
    pause 0.32
    show ji at eotw_repeat_night_ji(1280)
    "纪明烛靠在假山边，看见我，往亮处走了一步。"

    $ voice_if("audio/voice/cheng282.ogg")
    pro_name "今天的事，从哪儿说起？"

    show ji armscrossed_questioning_1
    with eotw_repeat_night_expression
    ji_name "现在9点50分。和上一次9月2日比，今天多做了什么，少做了什么？"

    show ji armscrossed_neutral_1
    with eotw_repeat_night_expression
    $ voice_if("audio/voice/cheng283.ogg")
    pro_name "上一次放学后，我陪猫猫去了湖边，看完月亮就回宿舍了。今晚没去，来见你了。"

    pro_name "中午也不一样。上一次我们在图书馆做了实验，这次一直在说记忆的事。"

    pro_name "其他时候，我尽量照着昨天过了。"

    show ji armscrossed_speaking_1
    with eotw_repeat_night_expression
    $ voice_if("audio/voice/ji187.ogg")
    ji_name "行，那就先这样。看看明早还会不会是9月2日。"

    ji_name "你先回宿舍，今晚别再去别的地方。"

    show ji armscrossed_questioning_1
    with eotw_repeat_night_expression
    $ voice_if("audio/voice/ji188.ogg")
    ji_name "明早先看日期。要是到了9月3日，也先别认定就是因为没去湖边。"

    show ji armscrossed_speaking_1
    with eotw_repeat_night_expression
    ji_name "要是还在重复...就照约定，先来找我。"

    show ji armscrossed_neutral_1
    with eotw_repeat_night_expression
    pro_name "好。"

    "最开始，我只是想知道那批复习册到底去了哪儿。"

    pause 0.20
    "现在却连睡醒后会是哪一天，都说不准了。"

    "我也想不出别的办法。先照她说的试试吧。"

    # 对账结束才松开抱臂姿势；原地淡化，不再推近或晃动。
    show ji chinside_reassuring_1 at eotw_repeat_night_ji(1280) zorder 15
    with eotw_repeat_night_pose_change
    ji_name "幸好你还记得。不然我连自己忘了些什么都不知道。"

    pause 0.35
    ji_name "我相信你。"

    show ji chinside_gentle_1
    with eotw_repeat_night_expression
    pause 0.16
    "她这句话说得认真，我反倒不知道该怎么答了。"

    # 无挥手专用图，保留告别神情后离场，让空镜承接石阶上的停留。
    show ji at eotw_repeat_night_exit
    pause 0.45
    hide ji
    pause 0.20
    "她朝我挥了挥手，往校门走去。我在石阶上站了一会儿，才转身回宿舍。"

    window auto hide eotw_repeat_night_window_out
    scene bg dorm_night at eotw_0831_bg_fixed
    with eotw_repeat_night_scene
    pause 0.20
    window auto show eotw_repeat_night_window_in
    "回到宿舍，我坐在床边，拿出手机。"

    pause 0.25
    "要是明天又是9月2日呢？"

    "我想再把今天的事理一遍，眼皮却越来越沉。手机还握在手里，人已经躺了下去。"

    # 入睡后清场，再交回原 mark_main_time(4) 与 main_0903；不提前改日期。
    window auto hide eotw_repeat_night_window_out
    hide screen eotw_aftercare_sms
    hide screen eotw_aftercare_notice
    hide screen date_badge
    scene black
    with eotw_repeat_night_sleep
    window auto show eotw_repeat_night_window_in
    $ mark_main_time(4)
    jump main_0903

label main_0903:
    # 9/3：保留前场入睡后的正常清晨，先让日期真正往前走一天。
    $ day_label = "9月3日"
    show screen date_badge
    hide screen eotw_wed_date
    hide screen eotw_wed_note
    window auto hide eotw_wed_window_out
    scene bg dorm_day at eotw_0831_bg_fixed
    with eotw_wed_scene
    window auto show eotw_wed_window_in
    "..."

    $ bgm_if("audio/bgm/水之戏.ogg")
    "闹钟一响，我就坐了起来，摸过枕边的手机。"

    show screen eotw_wed_date
    with eotw_wed_screen_in
    pause 0.20
    "9月3日，星期三。"

    "我又看了一遍，才关掉闹钟。总算不是周二了。"

    hide screen eotw_wed_date
    with eotw_wed_screen_out
    "洗漱完，我拿上书包出了门。"

    window auto hide eotw_wed_window_out
    scene bg classroom_day at eotw_aftercare_early
    with eotw_wed_scene
    window auto show eotw_wed_window_in
    "教室里只来了几个人，猫猫的座位还空着。"

    "昨天这时候，她已经和我说上话了。"

    pause 0.20
    "我站在桌边看了一会儿，又拿出手机。明明刚才在宿舍看过，还是想再确认一次。"

    # 洗漱、到教室后再看手机，日期仍是同一天。
    show screen eotw_wed_date("7:00")
    with eotw_wed_screen_in
    $ voice_if("audio/voice/cheng288.ogg")
    pro_name "星期三。"

    "日期没变。我这才把手机收起来。"

    window auto hide eotw_wed_window_out
    hide screen eotw_wed_date
    with eotw_wed_screen_out
    show ji lookback_neutral_1 at eotw_wed_ji(1360) zorder 15
    with eotw_wed_reveal
    window auto show eotw_wed_window_in
    "纪明烛从门口进来，朝我这边看了一眼。"

    show ji at eotw_wed_ji_step
    pause 0.32
    show ji at eotw_wed_ji(1280)
    show screen eotw_wed_note
    with eotw_wed_screen_in
    "我照着昨天的约定，在纸上写下WNRE，等她走近时递了过去。"

    hide screen eotw_wed_note
    with eotw_wed_screen_out
    show ji lookback_serious_1
    with eotw_wed_expression
    pause 0.18
    "她看了一眼纸条就收进了口袋。"

    hide ji
    with eotw_wed_out
    "她回座位看书去了，我也没再叫她。"

    # 人陆续到齐，用同一教室从晨色淡到日光，不移动背景。
    scene bg classroom_day at eotw_0831_bg_fixed
    with eotw_wed_reveal
    "同学们陆续进来，猫猫也来了。"

    "早读开始了，我还停在刚翻开的那一页。"

    $ voice_if("audio/voice/mao229.ogg")
    mao_name "憨子！你又卡机了？看个屈原都能看出神来。"

    show mao chinpocket_confident_2 at eotw_wed_pose(520) zorder 15
    with eotw_wed_reveal
    "我抬起头，这才发现她正指着我的课本。"

    $ voice_if("audio/voice/cheng289.ogg")
    pro_name "啊？...没事。就是有点困。"

    show mao chinpocket_happy_2
    with eotw_wed_expression
    $ voice_if("audio/voice/mao230.ogg")
    mao_name "困没关系，我来给你装个补丁。"

    show mao chinpocket_happy_2 at eotw_wed_mao_cheer
    mao_name "中午别走！小悠说今天食堂有大鸡腿！可不要低估了我们的情报网！"

    show mao chinpocket_confident_2 at eotw_wed_pose(520) zorder 15
    with eotw_wed_expression
    $ voice_if("audio/voice/mao231.ogg")
    mao_name "哼哼~我请你和月妈。"

    show mao chinpocket_happy_1
    with eotw_wed_expression
    "提到月妈，我才想起U盘还在沈照月那里。"


    show mao chinpocket_curious_1
    with eotw_wed_expression
    $ voice_if("audio/voice/cheng290.ogg")
    pro_name "对了，月妈不是说今天带MP4来吗？中午试试能不能放那段监控。"

    show mao leanforward_happy_2 at eotw_wed_pose(520) zorder 15
    with eotw_wed_pose_change
    $ voice_if("audio/voice/mao232.ogg")
    mao_name "什么MP4？说起来月妈可猛了，她还有游戏机呢！"

    show mao leanforward_happy_4
    with eotw_wed_expression
    $ voice_if("audio/voice/mao233.ogg")
    mao_name "我要是高一就跟她一个宿舍，不得玩爽了！"

    "我还惦记着监控，她已经聊起游戏机了。"

    "一提游戏，这家伙就来劲。"

    show mao leanforward_annoyed_2
    with eotw_wed_expression
    $ voice_if("audio/voice/cheng291.ogg")
    pro_name "要是真这样，你那成绩神仙来了也救不回来。"

    show mao leanforward_annoyed_1
    with eotw_wed_expression
    $ voice_if("audio/voice/mao234.ogg")
    mao_name "啊对对对，你说的都对。今晚别鸽我！"

    show mao leanforward_confident_2
    with eotw_wed_expression
    mao_name "昨晚湖边可好看了，你没去真是亏大了。"

    # 铃声由原文交代，撤下猫猫，留空教室承接转头找沈照月。
    window auto hide eotw_wed_window_out
    hide mao
    with eotw_wed_out
    window auto show eotw_wed_window_in
    "她还想往下说，早读结束的铃声响了。"
    "教室里一下闹了起来。后排有人扯着嗓子喊同伴，几个同学转过身聊起天，还有人拖开椅子往外跑。"

    show shen armholdangle_gentle_1 at eotw_wed_pose(1320) zorder 15
    with eotw_wed_reveal
    "我转头去找沈照月。"

    $ voice_if("audio/voice/cheng292.ogg")
    pro_name "早。MP4带了吗？还有U盘。"

    $ voice_if("audio/voice/cheng293.ogg")
    pro_name "中午一起看看监控？"

    show shen armholdangle_surprised_3
    with eotw_wed_expression
    pause 0.20
    $ voice_if("audio/voice/shen130.ogg")
    shen_name "...什么U盘？怎么突然问我带没带MP4？"

    show shen armholdangle_neutral_1
    with eotw_wed_expression
    $ voice_if("audio/voice/cheng294.ogg")
    pro_name "化学复习册丢了，咱们去拷监控的那次啊。"

    pro_name "昨天你不是说，今天带MP4来试试看吗？"

    # 她只是觉得奇怪；真正不安的是程溯。眼睛仍有高光，不做恐怖化变脸。
    show shen armholdangle_happy_1
    with eotw_wed_expression
    pause 0.25
    $ voice_if("audio/voice/shen131.ogg")
    shen_name "化学复习册...没丢过呀。你是不是梦见的？"

    show shen armholdangle_neutral_1
    with eotw_wed_expression
    "我等着她接着说，她却只看着我。"

    "怎么会没丢过？监控还是我们一起去拷的。"

    "图书馆停电后，我们在里面绕了那么久，最后还是跟着老师才走出来。"

    pause 0.25
    "这些事我都记得。可她为什么说，复习册根本没丢过？"

    show lstudentA at eotw_wed_pose(520) zorder 14
    with eotw_wed_reveal
    studenta_name "丢复习册？人机哥，你做题做魔怔了吧，哪来的事儿。"

    "旁边有人笑了起来。我想说那不是梦，可话到嘴边又咽了回去。"

    # 视线落向门口，用空镜转换注意力；不把纪明烛与桌边的沈照月挤在一起。
    window auto hide eotw_wed_window_out
    hide lstudentA
    hide shen
    with eotw_wed_out
    show ji armscrossed_neutral_1 at eotw_wed_ji(1280) zorder 15
    with eotw_wed_reveal
    window auto show eotw_wed_window_in
    "纪明烛站在门口，正看着我们。"

    "她早上收下了那张纸条。先去问她。"

    window auto hide eotw_wed_window_out
    hide ji
    with eotw_wed_out
    show shen armholdangle_gentle_1 at eotw_wed_pose(1320) zorder 15
    with eotw_wed_reveal
    window auto show eotw_wed_window_in
    $ voice_if("audio/voice/cheng295.ogg")
    pro_name "哦...那可能是我睡糊涂了。做梦还惦记着复习册，真够离谱的。"

    show shen armholdangle_teasing_1
    with eotw_wed_expression
    # 沈照月仍当作普通晨间闲聊，配乐淡入并恢复公共音量，交接下一场。
    $ voice_if("audio/voice/shen132.ogg")
    shen_name "你昨晚没睡好吧？中午补个觉，别再梦见做题了。"

    hide shen
    with eotw_wed_out
    "我应了一声，起身往门口走。"

    # 交回原走廊段：清除局部插入镜头，保留9/3日期与原剧情进度。
    hide screen eotw_wed_date
    hide screen eotw_wed_note
    hide mao
    hide shen
    hide ji
    hide lstudentA
    window auto

    # 接上教室离场：同一日、同一配乐，换到走廊后降低配乐留出私下谈话。
    window auto hide eotw_rooftop_window_out
    scene bg corridor_day at eotw_0831_bg_fixed
    show ji armscrossed_neutral_1 at eotw_rooftop_ji(1280) zorder 15
    with eotw_rooftop_scene
    window auto show eotw_rooftop_window_in
    "纪明烛站在走廊边，见我出来，便往楼梯那边偏了偏头。"

    show ji armscrossed_speaking_1
    with eotw_rooftop_expression
    $ voice_if("audio/voice/ji201.ogg")
    ji_name "上去说。"

    # 她确实先走，换回头姿势后才短暂向楼梯方向离场。
    window auto hide eotw_rooftop_window_out
    show ji lookback_neutral_1 at eotw_rooftop_ji(1280) zorder 15
    with eotw_rooftop_pose_change
    show ji at eotw_rooftop_depart(1280)
    pause 0.42
    hide ji
    window auto show eotw_rooftop_window_in
    "我跟她上楼，到了没人的天台门边才停下。"

    pause 0.20

    # 私下交谈完整留在天台CG中；底层黑色只填原图极窄的宽高比空隙。
    window auto hide eotw_rooftop_window_out
    scene black
    show cg 0903ming3 at eotw_rooftop_cg
    with eotw_rooftop_cg_in
    pause 0.22
    window auto show eotw_rooftop_window_in
    $ voice_if("audio/voice/ji202.ogg")
    ji_name "这次总算到周三了。"

    $ voice_if("audio/voice/ji203.ogg")
    ji_name "WNRE。你看的日期也和我一样。"

    $ voice_if("audio/voice/cheng296.ogg")
    pro_name "嗯。"

    $ voice_if("audio/voice/ji204.ogg")
    ji_name "还好，你记得给我纸条。"

    show cg 0903ming1 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    $ voice_if("audio/voice/ji205.ogg")
    ji_name "可为什么这次能到周三，我还没想明白。"

    ji_name "你去湖边那晚，睡醒还是周二。昨晚没去，今天就成周三了。"
    ji_name "说不定真跟那儿有关。我还是想去看看。"

    show cg 0903ming4 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    $ voice_if("audio/voice/cheng297.ogg")
    pro_name "嗯。可昨天中午也不一样，还不能确定就是湖边吧？"

    show cg 0903ming3 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    $ voice_if("audio/voice/ji206.ogg")
    ji_name "嗯，还不能确定。今晚先去看看，弄清那里有什么。"

    show cg 0903ming2 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    $ voice_if("audio/voice/cheng298.ogg")
    pro_name "正好...猫猫刚才还叫我今晚别鸽她。"

    show cg 0903ming3 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    $ voice_if("audio/voice/ji207.ogg")
    ji_name "三个人啊...那就一起去。"

    $ voice_if("audio/voice/ji208.ogg")
    ji_name "至少今天不用再过一遍周二了。别的慢慢查。"

    show cg 0903ming1 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    $ voice_if("audio/voice/ji209.ogg")
    ji_name "刚才你问沈照月的事，我听见了。她也不记得复习册丢过？"

    $ voice_if("audio/voice/ji210.ogg")
    ji_name "看来记忆有问题的，可能不只我一个。"

    # 呼声先从画外传来，仍保留CG；第二句说完后才看楼梯口。
    show cg 0903ming2 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    familiar_name "你、你、你们在这干嘛呢？！"

    familiar_name "成双成对地跑天台，想当小说主角啊！"

    window auto hide eotw_rooftop_window_out
    scene bg corridor_day at eotw_0831_bg_fixed
    with eotw_rooftop_cut
    show mao handsonhips_angry_2 at eotw_rooftop_mao_enter zorder 16
    pause 0.26
    show mao handsonhips_angry_2 at eotw_rooftop_pose(520, 1.06) zorder 16
    window auto show eotw_rooftop_window_in
    "茂灿星从楼梯口探出头，气势汹汹地瞪着我们。"

    show mao leanforward_annoyed_1 at eotw_rooftop_pose(520) zorder 16
    with eotw_rooftop_pose_change
    "她大概一路追着我们上了楼，话说完了，还在喘气。"

    show ji chinfront_surprised_1 at eotw_rooftop_ji(1360) zorder 15
    with eotw_rooftop_reveal
    $ voice_if("audio/voice/ji211.ogg")
    ji_name "...什么小说主角？"

    show ji chinfront_speaking_3
    with eotw_rooftop_expression
    $ voice_if("audio/voice/ji212.ogg")
    ji_name "我们在讨论实验，今晚还要去湖边看看。"

    show ji chinfront_neutral_1
    show mao leanforward_curious_1 at eotw_rooftop_mao_interest
    with eotw_rooftop_expression
    $ voice_if("audio/voice/mao235.ogg")
    mao_name "啥？你们要去湖边？"

    show mao leanforward_curious_1 at eotw_rooftop_pose(520) zorder 16
    "猫猫看看纪明烛，又看了看我。"

    "她刚才那股气势倒是消了些。"

    "再说下去，她非得把实验问个明白。"

    show ji chinfront_speaking_3
    with eotw_rooftop_expression
    "纪明烛张了张嘴，还打算解释。我赶紧看了眼时间。"

    show ji chinfront_neutral_1
    with eotw_rooftop_expression
    $ voice_if("audio/voice/cheng300.ogg")
    pro_name "快上课了，咱们先回去吧。"

    $ voice_if("audio/voice/cheng301.ogg")
    pro_name "周三前两节都是牢班的课，迟到了可不好解释。"

    pause 0.18
    "话音刚落，教学楼里便响起了预备铃。"

    show mao handsonhips_annoyed_2 at eotw_rooftop_pose(520, 1.06) zorder 16
    with eotw_rooftop_pose_change
    "猫猫苦着脸，没再追问湖边的事。"

    show mao handsonhips_complain_2
    with eotw_rooftop_expression
    $ voice_if("audio/voice/mao245.ogg")
    mao_name "补药啊～连堂课最磨人。尤其是牢班的课，我昨晚还没睡好，今天估计凶多吉少了。"

    show mao at eotw_rooftop_depart(520, 1.06, down=True)
    pause 0.42
    hide mao
    "她一边抱怨，一边转身往楼下走。"

    show ji lookback_neutral_1 at eotw_rooftop_ji(1360) zorder 15
    with eotw_rooftop_pose_change
    pause 0.18
    show ji at eotw_rooftop_depart(1360, down=True)
    pause 0.42
    hide ji
    "纪明烛跟在她身后，回头看了我一眼。我点点头，抬脚跟上。"

    # 两人走下去后镜头只剩楼梯环境，不再突然召回立绘。
    "本来还指望今天能看上那段监控，沈照月却说，复习册根本没丢过。"

    "只好等晚上，去湖边看看再说。"

    pause 0.20
    "我还想着沈照月刚才的话，没留意天台门边那片水。"

    show bg corridor_day at eotw_rooftop_stumble
    pause 0.16
    show bg corridor_day at eotw_rooftop_unsteady
    "脚下一滑，我伸手想扶栏杆，却没抓住。"

    show bg corridor_day at eotw_rooftop_fall
    pause 0.20
    show bg corridor_day at eotw_rooftop_fallen
    "眼前的台阶猛地翻了过来。"

    # 失去意识的文字出现时已经是黑场；不在黑场后再抖动字幕。
    hide screen date_badge
    scene black
    with eotw_rooftop_blackout
    pause 0.22
    "随后，什么都看不见了。"

    # 黑场收尾后交回原mark_main_time(5)/jump；翌次醒来由原脚本设置日期。
    window auto hide eotw_rooftop_window_out
    pause 0.30
    window auto show eotw_rooftop_window_in
    $ mark_main_time(5)
    jump main_0903re

label main_0903re:
    # 接上失足黑场：尚未看清时不提前揭示日期。main_time仍由原跳转设置。
    $ day_label = "{s}9月3日{/s}"
    hide screen date_badge
    hide screen eotw_reawake_date
    hide screen eotw_reawake_note
    window auto hide eotw_reawake_window_out
    scene black
    pause 0.22
    window auto show eotw_reawake_window_in
    "..."

    # 从新宿舍图中取顶灯与风扇，先辨认头顶；坐起时再回到床铺全景。
    window auto hide eotw_reawake_window_out
    scene bg eotw_rooms_dorm_ceiling_day at eotw_reawake_unfocused
    with eotw_reawake_wake_in
    window auto show eotw_reawake_window_in
    "...是天花板。"

    show bg dorm_day at eotw_reawake_clear
    with eotw_reawake_focus
    "我猛地坐起来，伸手抓住床沿。"

    "刚才还在往楼下摔，怎么又回到床上了？我摸到手机，按亮屏幕。"

    $ voice_if("audio/voice/cheng302.ogg")
    pro_name "...我刚才是在做梦？"

    show screen date_badge
    show screen eotw_reawake_date
    with eotw_reawake_screen_in
    pause 0.18
    "9月3日，6:39，星期三。"

    pause 0.20
    "我盯着日期，胃里一阵恶心。又回来了。"

    hide screen eotw_reawake_date
    with eotw_reawake_screen_out
    "上一次还没等到晚上，就又重来了。难道是因为在楼梯上摔了那一下？"

    "纪明烛说过，先照着上一次过，尽量少改。"

    pause 0.16
    "我下了床，照常洗漱、出门。一路都在想着那几级台阶。"

    window auto hide eotw_reawake_window_out
    hide screen eotw_reawake_date
    scene bg classroom_day at eotw_aftercare_early
    with eotw_reawake_scene
    window auto show eotw_reawake_window_in
    "教室里还是只来了几个人，猫猫还没到。"

    # 停笔时保留空教室和短暂停顿，写好“出来”以后再给纸条特写。
    pause 0.20
    "我拿出纸，笔尖停在上面。"

    "上一次写WNRE，是告诉她日期往后走了。这回周三又重来，得写点别的。"

    "纪明烛从我身边走过，等我回过神，她已经坐下了。"

    # 素材没有扶人专用姿势，用同向缓慢到场交代两人同行。
    window auto hide eotw_reawake_window_out
    show mao chinpocket_hesitant_1 at eotw_reawake_arrive(520) zorder 16
    show zhu handonhip_gentle_1 at eotw_reawake_arrive(1360) zorder 15
    pause 0.65
    show mao chinpocket_hesitant_1 at eotw_reawake_pose(520) zorder 16
    show zhu handonhip_gentle_1 at eotw_reawake_pose(1360) zorder 15
    window auto show eotw_reawake_window_in
    "门口又进来两个人。朱小悠扶着猫猫，走得很慢。"

    "猫猫一条腿不敢使劲，挪到桌边才松开小悠的胳膊。"

    pause 0.18
    "上一次这个时候，她明明还好好的。我放下笔，盯着她的膝盖。"

    show zhu wavehip_teasing_1 at eotw_reawake_pose(1360) zorder 15
    with eotw_reawake_pose_change
    $ voice_if("audio/voice/zhu61.ogg")
    zhu_name "人机哥哥～你的女人为了见你摔了一跤呢。"

    "猫猫鼓起腮帮子。膝盖外侧红肿着，还擦破了一块皮。"

    show mao chinpocket_angry_2
    with eotw_reawake_expression
    $ voice_if("audio/voice/mao249.ogg")
    mao_name "你可别瞎说！"

    show zhu wavehip_wink_teasing_1
    with eotw_reawake_expression
    $ voice_if("audio/voice/zhu62.ogg")
    zhu_name "嘻嘻，那你就让人机哥哥好好照顾你呀。"

    show zhu wavehip_cheerful_2
    with eotw_reawake_expression
    $ voice_if("audio/voice/zhu63.ogg")
    zhu_name "要不然周五运动会你可就上不了场喽～"

    show zhu at eotw_reawake_zhu_exit
    pause 0.28
    hide zhu
    "她说完就跑，没等猫猫回嘴。"

    show mao chinpocket_hesitant_1
    with eotw_reawake_expression
    $ voice_if("audio/voice/cheng303.ogg")
    pro_name "你没事吧？怎么摔的？"

    # 坐稳仅下沉一次；猫猫此后不使用bob或上下弹跳。
    show mao at eotw_reawake_settle
    pause 0.30
    show mao at eotw_reawake_seated
    "我扶住椅背，让她慢慢坐下。"

    show mao chinpocket_happy_2
    with eotw_reawake_expression
    $ voice_if("audio/voice/mao250.ogg")
    mao_name "没事啦，就脚滑了一下。嘿嘿，哪有那么娇气。"

    # 留住她逞强的笑，让程溯的担心与眼前的表情形成落差。
    "听见“脚滑”，我又想起自己摔下楼梯的那一下。"

    pause 0.20
    "这两件事会有关系吗？"

    window auto hide eotw_reawake_window_out
    hide mao
    with eotw_reawake_out
    show screen eotw_reawake_note("出来")
    with eotw_reawake_screen_in
    window auto show eotw_reawake_window_in
    "先找纪明烛。我在纸上写了“出来”，揉成团，往她桌上扔过去。"

    show ji armscrossed_neutral_1 at eotw_reawake_ji(1280) zorder 15
    with eotw_reawake_reveal
    "纸团落在她桌边。她抬头看了看我，捡起来展开。"

    hide screen eotw_reawake_note
    with eotw_reawake_screen_out
    "我朝门口偏了偏头。她没说话，把纸条折好，夹进书里。"

    # 早读的时间略过，回到无人物的教室，保留他分神的停顿。
    window auto hide eotw_reawake_window_out
    scene bg classroom_day at eotw_reawake_clear
    with eotw_reawake_time
    window auto show eotw_reawake_window_in
    "早读开始了。我捧着书，听了半天，也没跟上旁边读到了哪句。"

    pause 0.25
    "一低头，就看见猫猫伸在桌子外面的那条腿。"

    window auto hide eotw_reawake_window_out
    hide screen eotw_reawake_date
    hide screen eotw_reawake_note
    scene bg corridor_day at eotw_reawake_clear
    with eotw_reawake_scene
    window auto show eotw_reawake_window_in
    "早读一结束，我就往门口走。这次没再找沈照月问监控。"

    show ji armscrossed_neutral_1 at eotw_reawake_ji(1280) zorder 15
    with eotw_reawake_reveal
    "纪明烛站在栏杆边。我走近时，她转过头，看了我一会儿。"

    $ voice_if("audio/voice/cheng304.ogg")
    pro_name "纪明烛..."

    show ji armscrossed_questioning_2
    with eotw_reawake_expression
    show ji at eotw_reawake_ji_retreat
    pause 0.28
    show ji at eotw_reawake_ji(1344)
    "她往后退了半步。"

    # 失忆揭示时收掉配乐，让这句陌生的问话独自落下。
    pause 0.28
    $ voice_if("audio/voice/ji221.ogg")
    ji_name "你...是？"

    ji_name "叫我出来做什么？"

    show ji armscrossed_neutral_1
    with eotw_reawake_expression
    pause 0.20
    "她看着我，等我开口。"
    "我却突然不知道该怎么重新介绍自己。"

    show ji armscrossed_talk_serious_1
    with eotw_reawake_expression
    $ voice_if("audio/voice/ji222.ogg")
    ji_name "我总觉得你挺面熟的，可又想不起来。"

    show ji armscrossed_worried_1
    with eotw_reawake_expression
    "上一次还跟我商量对策，现在连我是谁都不记得了。"

    "我只能告诉她自己叫程溯，又从复习册丢失说起，讲到图书馆和那两次周二。"

    "我把WNRE的约定也重新讲了一遍，连她那句“先借你当一下外置硬盘”也告诉了她。"

    show ji armscrossed_annoyed_1
    with eotw_reawake_expression
    "可这一次，她听到这些却只是皱着眉。"

    show ji armscrossed_upset_1
    with eotw_reawake_expression
    "她几次想开口但又忍住了，直到我停下来。"

    # 听完整段复述，才松开抱臂、转为思考；不提前表现熟悉或亲近。
    show ji chinside_talk_closed_thoughtful_1 at eotw_reawake_ji(1344) zorder 15
    with eotw_reawake_pose_change
    pause 0.15
    $ voice_if("audio/voice/ji223.ogg")
    ji_name "...你是说，我之前就把这些事忘过一次？"

    show ji chinside_talk_worried_1
    with eotw_reawake_expression
    $ voice_if("audio/voice/ji224.ogg")
    ji_name "可你说的这些，我一点印象也没有。"

    $ voice_if("audio/voice/cheng307.ogg")
    pro_name "和上次一样。你忘了但我还记得。"

    $ voice_if("audio/voice/cheng308.ogg")
    pro_name "那WNRE呢？是你让我记住的。真的一点印象都没有？"

    show ji chinside_talk_closed_thoughtful_1
    with eotw_reawake_expression
    $ voice_if("audio/voice/ji225.ogg")
    ji_name "想不起来。照你刚才说的，日期往后走了，就给我写这几个字母，对吧？"

    show ji chinside_questioning_2
    with eotw_reawake_expression
    $ voice_if("audio/voice/ji226.ogg")
    ji_name "你说你有超忆症。这几次重来，每一回的事都还记得？"

    show ji chinside_neutral_1
    with eotw_reawake_expression
  

    # 她开始继续追问，配乐才低声回来；神情仍认真，不变成庆祝。
    pause 0.15
   

    $ voice_if("audio/voice/cheng309.ogg")
    pro_name "对..."

    show ji chinside_neutral_1
    with eotw_reawake_expression
    $ voice_if("audio/voice/cheng311.ogg")
    pro_name "周二是过去了，可现在周三又开始重复。"

    $ voice_if("audio/voice/cheng312.ogg")
    pro_name "我们还没弄清湖边到底有什么，原本约好今晚再去看看。"

    pause 0.18
    $ voice_if("audio/voice/cheng313.ogg")
    pro_name "可还没等到晚上..."

    $ voice_if("audio/voice/cheng314.ogg")
    pro_name "我从天台往下走，脚下一滑。再睁眼，就回到今天早上了。"

    show ji chinside_worried_1
    with eotw_reawake_expression
    $ voice_if("audio/voice/cheng315.ogg")
    pro_name "上一次这个时候，猫猫还好好的。这回她进教室时，膝盖已经摔破了。"

    pro_name "会不会有什么东西不想让我们去湖边？"

    show ji chinside_questioning_2
    with eotw_reawake_expression
    $ voice_if("audio/voice/ji229.ogg")
    ji_name "她也是摔的？"

    show ji chinside_thoughtful_1
    with eotw_reawake_expression
    "她看了一眼教室，又转回来。"

    show ji chinside_talk_serious_1
    with eotw_reawake_expression
    $ voice_if("audio/voice/ji230.ogg")
    ji_name "上一轮摔的是你，这一轮她先受伤了。会不会连出事的人也会被换掉？"

    show ji chinside_talk_closed_thoughtful_1
    with eotw_reawake_expression
    $ voice_if("audio/voice/ji231.ogg")
    ji_name "可还没到你上次摔倒的时间，先别认定是同一件事。"

    ji_name "要是真有什么在“修正”我们做过的事，会不会每次用的办法也不一样？"

    # “修正”仍是两人的推测，不用故障或超自然画面替它下结论。
    show ji chinside_serious_1
    with eotw_reawake_expression
    "我想起猫猫刚才逞强的样子。"

    pause 0.20
    "要是她的伤真跟我们有关呢？再查下去，还会不会连累别人？"

    $ voice_if("audio/voice/cheng316.ogg")
    pro_name "那猫猫的伤...也可能是因为我们？"

    show ji chinside_talk_serious_1
    with eotw_reawake_expression
    ji_name "现在还不能确定。先别再上天台，看看过了那个时间会怎样。"

    show ji armscrossed_talk_serious_1 at eotw_reawake_ji(1344) zorder 15
    with eotw_reawake_pose_change
    ji_name "要是真有东西在盯着我们，刚才这些话也可能被听见。"

    $ voice_if("audio/voice/ji232.ogg")
    ji_name "这里也别待太久。"

    show ji armscrossed_speaking_1
    with eotw_reawake_expression
    $ voice_if("audio/voice/ji233.ogg")
    ji_name "今晚还是去湖边。你先照顾好猫猫，要是又有什么不对劲，就告诉我。"

    $ voice_if("audio/voice/ji234.ogg")
    ji_name "先回教室吧。"

    window auto hide eotw_reawake_window_out
    show ji lookback_neutral_1 at eotw_reawake_ji(1344) zorder 15
    with eotw_reawake_pose_change
    show ji at eotw_reawake_ji_exit
    pause 0.42
    hide ji
    window auto show eotw_reawake_window_in
    "她先往教室走。我跟在后面，还是忍不住看了眼楼梯。"

    # 空镜中保留左侧楼梯，与前一轮同一地点形成对照，不重播跌倒。
    pause 0.30
    "上一次，就是从那里上去的。"

    # 场末只撤插入镜头；同曲连续进入课堂，不以短暂停播重新起头。
    window auto hide eotw_reawake_window_out
    hide screen eotw_reawake_date
    hide screen eotw_reawake_note
    pause 0.25
    window auto show eotw_reawake_window_in
    # 过了上轮的危险时刻，先用平稳教室空镜确认仍在上课。
    window auto hide eotw_lunch_redo_window_out
    scene bg classroom_day at eotw_lunch_redo_bg
    with eotw_lunch_redo_scene
    window auto show eotw_lunch_redo_window_in
    "预备铃响了，后排的说笑声还没停。我坐在座位上，忍不住看了一眼时间。"

    pause 0.20
    "老师已经讲了一会儿，早就过了我上次摔倒的时间。我还好好坐在座位上。"

    # 看向邻座时她已经坐在那里，不再从画外滑进教室。
    show mao chinpocket_happy_1 at eotw_lunch_redo_pose(520, True) zorder 16
    with eotw_lunch_redo_reveal
    "这一上午，我都听得心不在焉，隔一会儿就看一眼猫猫。快到午休，她已经开始收书了。"

    pro_name "猫猫，下课我先去食堂抢鸡腿。你和月妈慢慢过来，我给你们留座。"

    show mao chinpocket_surprised_3
    with eotw_lunch_redo_expression
    mao_name "哇，憨子你怎么知道今天有大鸡腿！"

    show mao chinpocket_curious_1
    with eotw_lunch_redo_expression
    mao_name "你提前看菜单了？还是昨天就打听过了？"

    show mao chinpocket_smug_2
    with eotw_lunch_redo_expression
    mao_name "哼哼，还记得我爱吃什么。不错嘛～"

    # 保留她得意的笑，只让程溯这一侧的音乐短暂收低。
    "这消息是她上一次告诉我的。这回她还没提，我倒先说出来了。"

    pause 0.18
    "我张了张嘴，还是没提循环。"

    show mao chinpocket_happy_1
    with eotw_lunch_redo_expression
    pro_name "听别人说的。"

    pro_name "你不是爱吃吗？我就记下了。"

    show mao chinpocket_happy_2
    with eotw_lunch_redo_expression
    mao_name "哦～那就拜托你啦，帮我挑个大的。"

    # 程溯离开座位，视线从猫猫身上移开；不让伤腿的她跟着跑。
    window auto hide eotw_lunch_redo_window_out
    hide mao
    with eotw_lunch_redo_out
    window auto show eotw_lunch_redo_window_in
    $ bgm_if("audio/bgm/梦幻曲.ogg")
    "下课铃一响，我就往食堂跑。再晚，鸡腿真要卖完了。"

    window auto hide eotw_lunch_redo_window_out
    scene bg cafeteria_day at eotw_lunch_redo_bg
    with eotw_lunch_redo_scene
    window auto show eotw_lunch_redo_window_in
    $ voice_if("audio/voice/cheng320.ogg")
    pro_name "阿姨，来四个大鸡腿。"

    "我又打了四份饭菜，把鸡腿分好，找了张靠窗的空桌坐下。"

    pause 0.14
    "我、猫猫、月妈，还有纪明烛。她要是没来，再给她送过去。"

    # 先听见她的追问，到“我一抬头”才看见人，配合正文视点。
    $ voice_if("audio/voice/ji235.ogg")
    ji_name "你跑得挺快。"

    $ voice_if("audio/voice/ji236.ogg")
    ji_name "有线索？"

    show ji chinfront_questioning_1 at eotw_lunch_redo_pose(1400) zorder 15
    with eotw_lunch_redo_reveal
    "我一抬头，才发现她追过来了，说完话还在喘。"

    $ voice_if("audio/voice/cheng321.ogg")
    pro_name "没。猫猫想吃鸡腿，我先来抢几个。"

    show ji chinfront_questioning_2
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/ji237.ogg")
    ji_name "...就这？"

    show ji chinfront_sigh_2
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/ji238.ogg")
    ji_name "我还以为你跑这么急，是发现什么了。"

    show ji chinfront_neutral_1
    with eotw_lunch_redo_expression
    "她看着桌上的鸡腿，一时没再说话。"

    $ voice_if("audio/voice/cheng322.ogg")
    pro_name "给你也买了一个，尝尝。"

    show ji chinfront_surprised_1
    with eotw_lunch_redo_expression
    pause 0.14
    $ voice_if("audio/voice/ji239.ogg")
    ji_name "...给我的？"

    $ voice_if("audio/voice/cheng323.ogg")
    pro_name "四个。我、你、猫猫、沈照月，一人一个。"

    $ voice_if("audio/voice/cheng324.ogg")
    pro_name "猫猫再馋，也吃不了四个吧。"

    show ji chinfront_confident_4
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/ji240.ogg")
    ji_name "那...谢谢。"

    show ji chinfront_questioning_1
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/ji241.ogg")
    ji_name "等等，你怎么连我的份都买好了？"

    $ voice_if("audio/voice/ji242.ogg")
    ji_name "你知道我会跟过来？"

    $ voice_if("audio/voice/cheng325.ogg")
    pro_name "没有。我想着你也得吃饭，就多买了一份。"

    show ji chinfront_sigh_2
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/ji243.ogg")
    ji_name "...是我想多了。"

    # 回请是接受这份心意，给一个小张口的笑，不直接变成大笑。
    show ji chinfront_confident_3
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/ji244.ogg")
    ji_name "那这份我收下了。下次换我请。"

    show ji chinfront_happy_2
    with eotw_lunch_redo_expression
    show ji at eotw_lunch_redo_settle(1400)
    pause 0.28
    show ji at eotw_lunch_redo_pose(1400, True)
    "她也坐了下来。"

    show ji chinfront_speaking_3
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/ji245.ogg")
    ji_name "话说回来。"

    $ voice_if("audio/voice/ji246.ogg")
    ji_name "她们来了以后，循环的事，你打算说吗？"

    show ji chinfront_neutral_1
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/cheng326.ogg")
    pro_name "先不说了。猫猫听见了肯定要跟着查，腿都这样了。"

    pause 0.18
    $ voice_if("audio/voice/cheng327.ogg")
    pro_name "至少让她安心吃顿饭。"

    # 猫猫的声音先进入；此刻仍看见原桌边的纪明烛。
    "食堂门口传来猫猫的声音。"

    $ voice_if("audio/voice/mao254.ogg")
    familiar_name "憨子！俺来也。"

    # 抬眼迎接来人，一次切成三人全景。纪明烛仍在同一桌，没有离席。
    # 先淡掉旧机位人物再建立新构图，不让她横滑到中间。
    window auto hide eotw_lunch_redo_window_out
    hide ji
    with eotw_lunch_redo_out
    show ji chinfront_neutral_1 at eotw_lunch_redo_pose(960, True) zorder 14
    show mao chinpocket_hesitant_1 at eotw_lunch_redo_arrive(360) zorder 16
    show shen armholdfront_worried_1 at eotw_lunch_redo_arrive(1560) zorder 15
    with eotw_lunch_redo_reveal
    pause 0.65
    show mao at eotw_lunch_redo_pose(360)
    show shen at eotw_lunch_redo_pose(1560)
    window auto show eotw_lunch_redo_window_in
    "猫猫一瘸一拐地走来。"

    "沈照月在旁边扶着她。"

    show shen armholdfront_speaking_2
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/shen133.ogg")
    shen_name "慢点，你腿还疼着呢。"

    show mao chinpocket_happy_2
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/mao255.ogg")
    mao_name "我恢复得可快了！"

    # 只换正常高光惊讶，停一下再叫“小明”；不借伤腿做弹跳笑料。
    show mao chinpocket_surprised_1
    with eotw_lunch_redo_expression
    pause 0.16
    "看见纪明烛也坐在这里，猫猫停了一下。"

    $ voice_if("audio/voice/mao256.ogg")
    mao_name "呜哇，小明！"

    $ voice_if("audio/voice/mao257.ogg")
    mao_name "憨子怎么会跟小明坐一块？！"

    show mao chinpocket_hesitant_1
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/mao258.ogg")
    mao_name "惹啊，理科怪物加人机，这压迫感也太强了。"

    show ji chinfront_questioning_2
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/ji247.ogg")
    ji_name "小明？叫我吗？"

    show ji chinfront_worried_2
    with eotw_lunch_redo_expression
    "纪明烛放下筷子，先看了眼她的膝盖。"

    show ji chinfront_confident_3
    show shen armholdfront_gentle_1
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/ji248.ogg")
    ji_name "刚好碰上，就一起吃了。"

    show ji chinfront_questioning_2
    with eotw_lunch_redo_expression
    $ voice_if("audio/voice/ji249.ogg")
    ji_name "茂灿星同学，你早上摔的那一下..."

    $ voice_if("audio/voice/ji250.ogg")
    ji_name "腿好点了吗？"

    $ voice_if("audio/voice/mao259.ogg")
    mao_name "啊...没、没事啦！"

    $ voice_if("audio/voice/mao260.ogg")
    mao_name "就是...没想到你俩坐一块儿。"

    # 午饭递过来，两人才坐稳；幅度仅20像素，之后固定座位。
    show mao chinpocket_happy_1
    show ji chinfront_neutral_1
    with eotw_lunch_redo_expression
    show mao at eotw_lunch_redo_settle(360)
    show shen at eotw_lunch_redo_settle(1560)
    pause 0.28
    show mao at eotw_lunch_redo_pose(360, True)
    show shen at eotw_lunch_redo_pose(1560, True)
    $ voice_if("audio/voice/cheng328.ogg")
    pro_name "猫猫，给，你的鸡腿。"

    $ voice_if("audio/voice/cheng329.ogg")
    pro_name "月妈，这个给你。辛苦你扶她过来。"

    show mao leanforward_happy_4 at eotw_lunch_redo_pose(360, True) zorder 16
    with eotw_lunch_redo_pose_change
    $ voice_if("audio/voice/mao261.ogg")
    mao_name "哇，真抢到了！憨子，帅！"

    show shen armholdfront_speaking_4
    with eotw_lunch_redo_expression
    "她举着鸡腿给沈照月看。月妈笑着让她赶紧吃，别掉地上。"

    # 留一点饭桌上的安静。纪明烛先前已经收住笑，旁白期间不反复开闭嘴。
    pause 0.16
    "纪明烛低下头，用筷子拨了拨饭里的青菜。"

    show mao leanforward_happy_2
    show shen armholdfront_gentle_1
    with eotw_lunch_redo_expression
    "我本来还有些担心她坐在这里不自在，猫猫已经又找她说起了话。"

    show ji chinfront_confident_3
    with eotw_lunch_redo_expression
    "纪明烛抬头答了一句，猫猫就接着往下说。"

    # 三人都留在桌边，最后一段内心话不撤走热闹的日常画面。
    pause 0.22
    "我拿起筷子。今天总算有一会儿，脑子里不全是重来的事了。"

    # 晚自习与赴湖边沿用同曲；共同的愿望出现后再进入记忆母题。
    # 晚自习后先留一拍空教室，清掉午饭三人和原来的日光。
    window auto hide eotw_gather_window_out
    scene bg classroom_night at eotw_gather_bg
    with eotw_gather_scene
    window auto show eotw_gather_window_in
    "晚自习终于结束，大家纷纷合上书。"

    pause 0.18
    "我收拾好书包，朝窗外看了一眼。操场那边的大灯还亮着。"

    show mao chinpocket_happy_2 at eotw_gather_pose(360, False, False) zorder 16
    with eotw_gather_reveal
    $ voice_if("audio/voice/mao262.ogg")
    mao_name "憨子，今晚去湖边吗？我准备了零食！全是好吃的！"

    $ voice_if("audio/voice/cheng330.ogg")
    pro_name "你腿还没好，走过去吃得消吗？"

    show mao chinpocket_confident_2
    with eotw_gather_expression
    $ voice_if("audio/voice/mao263.ogg")
    mao_name "这点小伤算什么！饼干、薯片、果冻、辣条，我都备齐了！"

    show mao chinpocket_smug_2
    with eotw_gather_expression
    mao_name "没准混一混，还能研究出一道新菜呢。"

    $ voice_if("audio/voice/cheng331.ogg")
    pro_name "你到底准备了多少零食..."

    show mao chinpocket_happy_2
    with eotw_gather_expression
    $ voice_if("audio/voice/mao264.ogg")
    mao_name "嘿嘿，我亲自挑的！大家都得尝尝，小明你也来。"

    show ji chinfront_questioning_2 at eotw_gather_pose(960, False, False) zorder 14
    with eotw_gather_reveal
    $ voice_if("audio/voice/ji251.ogg")
    ji_name "...我？"

    $ voice_if("audio/voice/mao265.ogg")
    mao_name "来嘛，一起才热闹。可惜小悠她们班又考试、又拖堂，等她有空咱们再聚一次。"

    show mao chinpocket_happy_1
    show ji chinfront_neutral_1
    show shen armholdfront_happy_3 at eotw_gather_pose(1560, False, False) zorder 15
    with eotw_gather_reveal
    "猫猫说着，已经把纪明烛也算进了人数里。月妈在旁边笑。"

    # 校园楼下的集合点；不是寝室内部，也不是湖边。
    window auto hide eotw_gather_window_out
    scene bg road_night at eotw_gather_bg
    with eotw_gather_scene
    window auto show eotw_gather_window_in
    "等猫猫和沈照月拿好零食，我们在宿舍楼下会合。"

    show mao chinpocket_happy_1 at eotw_gather_arrive(520) zorder 16
    pause 0.70
    show mao at eotw_gather_pose(520)
    "猫猫抱着满满一袋零食，走得慢，嘴上倒一直催我们。"

    $ voice_if("audio/voice/cheng332.ogg")
    pro_name "你这是要去野餐啊？"

    show mao chinpocket_smug_2
    with eotw_gather_expression
    $ voice_if("audio/voice/mao266.ogg")
    mao_name "那当然，气氛要到位嘛。"

    pro_name "都高三了，还整这么齐全..."

    show mao chinpocket_happy_2
    with eotw_gather_expression
    mao_name "就坐一会儿嘛，又不耽误！"

    # 抵达湖岸：第一次给完整无人全景，同时建立天空和水面的方向。
    window auto hide eotw_gather_window_out
    scene bg lake_gathering_night at eotw_gather_bg
    with eotw_gather_scene
    pause 0.25
    window auto show eotw_gather_window_in
    "我们沿着操场边的小道走到湖边。"

    # 保留缺月与圆月同框，不让人物挡住异常，也不增加闪光。
    pause 0.28
    "天上的月亮缺着一块，湖里那轮却是圆的，看着还要亮些。"

    # 猫猫介绍熟悉的怪谈，复用原湖边CG；scene清掉背景与全部立绘。
    window auto hide eotw_gather_window_out
    scene black
    show cg 0902mao3 at eotw_lake_cg zorder 10
    with eotw_gather_reveal
    window auto show eotw_gather_window_in
    $ voice_if("audio/voice/mao267.ogg")
    mao_name "这就是咱们学校七大不可思议之一哦。"

    $ voice_if("audio/voice/mao268.ogg")
    mao_name "湖里的月亮，永远是满月。"

    # 纪明烛低声核对；镜头回到湖景，她站右侧，左侧水月仍完整可见。
    window auto hide eotw_gather_window_out
    scene bg lake_gathering_night at eotw_gather_bg
    show ji chinfront_speaking_3 at eotw_gather_pose(1400) zorder 14
    with eotw_gather_pose_change
    window auto show eotw_gather_window_in
    $ voice_if("audio/voice/ji252.ogg")
    ji_name "我查过日历，今晚不该是满月。"

    show ji chinfront_serious_3
    with eotw_gather_expression
    "她的声音很小，猫猫正忙着把零食袋放到草地上。"

    # 坐下时切成稳定三人中景；使用相同基准尺度，不把站姿向下滑来冒充蹲坐。
    window auto hide eotw_gather_window_out
    hide ji
    with eotw_gather_out
    show mao chinpocket_happy_1 at eotw_gather_pose(360, True) zorder 16
    show ji chinfront_neutral_1 at eotw_gather_pose(960, True) zorder 14
    show shen armholdfront_gentle_1 at eotw_gather_pose(1560, True) zorder 15
    with eotw_gather_reveal
    window auto show eotw_gather_window_in
    "我们在草地上坐下，沈照月帮着拆开几袋零食。"

    show mao chinpocket_happy_2
    with eotw_gather_expression
    $ voice_if("audio/voice/mao269.ogg")
    mao_name "等我们毕业了...还能这样聚就好了。"
    # 愿望说出口之后才进入相聚的记忆母题，后面的举证会再次响起。

    $ voice_if("audio/voice/cheng333.ogg")
    pro_name "到时候放假再约呗。你在群里喊一声。"

    show shen armholdfront_speaking_2
    with eotw_gather_expression
    $ voice_if("audio/voice/shen134.ogg")
    shen_name "你们都想到毕业了，我还在愁能不能考个好大学。"

    show shen armholdfront_speaking_1
    with eotw_gather_expression
    $ voice_if("audio/voice/shen135.ogg")
    shen_name "人机哥应该不用愁吧？你记性那么好。"

    $ voice_if("audio/voice/cheng334.ogg")
    pro_name "也就记性好一点。题型一变我就露馅。"

    pause 0.16
    $ voice_if("audio/voice/cheng335.ogg")
    pro_name "早知道选文科了...也不至于天天被物理题折腾。"

    show mao leanforward_confident_2 at eotw_gather_pose(360, True) zorder 16
    with eotw_gather_pose_change
    $ voice_if("audio/voice/mao270.ogg")
    mao_name "憨子你可得加油！咱们学校从建校到现在还没出过一个考上985的。"

    show mao leanforward_happy_4
    with eotw_gather_expression
    $ voice_if("audio/voice/mao271.ogg")
    mao_name "你可是年级第一，全村的希望！"

    $ voice_if("audio/voice/cheng336.ogg")
    pro_name "...这也太抬举我了。"

    show mao leanforward_happy_3
    show shen armholdfront_speaking_4
    with eotw_gather_expression
    $ voice_if("audio/voice/shen136.ogg")
    shen_name "我记得小明同学成绩也很好吧？"

    show ji chinfront_confident_3
    with eotw_gather_expression
    $ voice_if("audio/voice/ji253.ogg")
    ji_name "还行，我跟他正好反过来。"

    show ji chinfront_sigh_2
    with eotw_gather_expression
    $ voice_if("audio/voice/ji254.ogg")
    ji_name "数学理综还能看，语文英语就算了。"

    show ji chinfront_happy_2
    show shen armholdfront_speaking_1
    with eotw_gather_expression
    $ voice_if("audio/voice/shen137.ogg")
    shen_name "那也年级前十了啊。下次我得找你问问理综。"

    show mao leanforward_happy_2
    with eotw_gather_expression
    $ voice_if("audio/voice/mao272.ogg")
    mao_name "是啊是啊，数学理综都快满分了，你管这叫还能看？"

    # 闲聊渐歇，用小停顿收住热闹；不再逐句轮换全部听众的嘴。
    show mao leanforward_happy_3
    show shen armholdfront_gentle_1
    with eotw_gather_expression
    pause 0.25
    "我们一边吃一边聊，拆开的零食袋渐渐空了。"

    show ji chinfront_serious_3
    with eotw_gather_expression
    pause 0.16
    "猫猫又提起湖里的怪谈，纪明烛听着，往水面看了一眼。"

    # 跟随三人的视线再看同一湖面，两个时间点的圆月完全一致。
    window auto hide eotw_gather_window_out
    scene bg lake_gathering_night at eotw_gather_bg
    with eotw_gather_reveal
    pause 0.30
    window auto show eotw_gather_window_in
    "我们也跟着看。湖里的圆月还在那里。"

    # 转身跟猫猫和沈照月离开；纪明烛留在画外，不替她演出回家。
    show mao chinpocket_happy_2 at eotw_gather_pose(520, True) zorder 16
    show shen armholdfront_gentle_1 at eotw_gather_pose(1400, True) zorder 15
    with eotw_gather_reveal
    $ voice_if("audio/voice/mao273.ogg")
    mao_name "不早了，撤了撤了。月妈咱俩一块回去，我还想看看你的游戏机。"

    mao_name "小明要回家，那我们就先走啦。"

    # 镜头已经随程溯回到楼门外；两人慢慢进门，不快跑、不弹跳。
    window auto hide eotw_gather_window_out
    scene bg road_night at eotw_gather_bg
    show mao chinpocket_happy_1 at eotw_gather_pose(520) zorder 16
    show shen armholdfront_gentle_1 at eotw_gather_pose(1400) zorder 15
    with eotw_gather_scene
    show mao at eotw_gather_leave(520)
    show shen at eotw_gather_leave(1400)
    pause 0.80
    hide mao
    hide shen
    window auto show eotw_gather_window_in
    "我把猫猫和沈照月送到宿舍门口。猫猫还在问游戏机的事，月妈扶着她进了门。"

    # 第44句读完才离开楼门；恢复湖景并清场，接后文原有纪明烛独留湖边。
    window auto hide eotw_gather_window_out
    scene bg lake_gathering_night at eotw_gather_bg
    show ji chinfront_serious_4 at eotw_gather_pose(1400) zorder 14
    with eotw_gather_scene
    window auto show eotw_gather_window_in
    # 上一场footer已经回到湖边；直接承接这一机位，避免再次黑场进人。
    hide mao
    hide shen
    show bg lake_gathering_night at eotw_moon_bg_clean
    show ji chinfront_serious_3 at eotw_moon_pose(1400) zorder 14
    with eotw_moon_expression
    "回来时，纪明烛还在湖边看着水面。"


    pause 0.24
    "我在她旁边站了一会儿，她才发现我回来了。"

    $ voice_if("audio/voice/cheng337.ogg")
    pro_name "还没看完？那我先回了，再晚宿舍要锁门。"

    show ji chinfront_speaking_3
    with eotw_moon_expression
    $ voice_if("audio/voice/ji255.ogg")
    ji_name "嗯。"

    # 视点随程溯离开，纪明烛留在身后；“等等”先从画外传来。
    window auto hide eotw_moon_window_out
    scene bg road_night at eotw_moon_bg_clean
    with eotw_moon_scene
    window auto show eotw_moon_window_in
    "我转身往宿舍走，风里飘来一点桂花香。"

    pause 0.25
    "花香里却混着一股焦味。我吸了吸鼻子，没看见哪里有烟。"

    $ voice_if("audio/voice/ji256.ogg")
    ji_name "等等。"

    show ji chinfront_questioning_2 at eotw_moon_arrive(1400) zorder 14
    pause 0.42
    show ji at eotw_moon_pose(1400)
    "我回过头。纪明烛已经追了上来。"

    $ voice_if("audio/voice/ji257.ogg")
    ji_name "那轮月亮，你不觉得奇怪吗？"

    $ voice_if("audio/voice/cheng338.ogg")
    pro_name "湖里那个？我上次来就怀疑是体育场那盏大灯照出来的。"

    show ji chinside_talk_serious_1 at eotw_moon_pose(1400) zorder 14
    with eotw_moon_pose_change
    $ voice_if("audio/voice/ji258.ogg")
    ji_name "我看着不太像，角度好像对不上。"

    $ voice_if("audio/voice/cheng339.ogg")
    pro_name "那你觉得是什么？"

    show ji chinside_talk_closed_thoughtful_2
    with eotw_moon_expression
    $ voice_if("audio/voice/ji259.ogg")
    ji_name "我也不知道。"

    show ji chinside_talk_serious_1
    with eotw_moon_expression
    $ voice_if("audio/voice/ji260.ogg")
    ji_name "不过可以试试。把灯关了，看水里还亮不亮。"

    show ji lookback_neutral_1 at eotw_moon_pose(1400) zorder 14
    with eotw_moon_pose_change
    show ji at eotw_moon_depart(1400)
    pause 0.38
    hide ji
    "她转身往体育场走。我只好跟上。"

    $ voice_if("audio/voice/ji261.ogg")
    ji_name "来。我想确认一件事。"

    window auto hide eotw_moon_window_out
    scene bg playground_night at eotw_moon_bg_clean
    show ji lookback_neutral_1 at eotw_moon_pose(1400) zorder 14
    with eotw_moon_scene
    window auto show eotw_moon_window_in
    "体育场的铁门没锁，她推门进去。"

    show ji lookback_speaking_1
    with eotw_moon_expression
    $ voice_if("audio/voice/ji262.ogg")
    ji_name "你在这等一下。"

    # 配电箱在画外，让她离开镜头，保留球场原本的亮度作对照。
    show ji at eotw_moon_depart(1400)
    pause 0.38
    hide ji
    "她跑到看台侧面，打开了那里的配电箱。"

    # 关的是球场大灯：只熄球场地面照明，不连带关掉楼窗与天空。
    window auto hide eotw_moon_window_out
    show bg playground_night at eotw_moon_field_off
    pause 0.20
    show bg playground_night at eotw_moon_field_dark
    window auto show eotw_moon_window_in
    "随后，体育场的大灯灭了。"

    pause 0.35
    "我站在原地，等眼睛适应黑暗。旗杆那边传来几声金属碰撞的轻响。"

    $ voice_if("audio/voice/cheng340.ogg")
    pro_name "你还真敢关啊..."

    show ji chinside_talk_serious_1 at eotw_moon_arrive(1400, True) zorder 14
    pause 0.42
    show ji at eotw_moon_pose(1400, True)
    $ voice_if("audio/voice/ji263.ogg")
    ji_name "走，再去湖边看看。"

    # 同一湖景、同一亮度。球场关灯不改变这轮水月，这是本场的证据。
    window auto hide eotw_moon_window_out
    scene bg lake_gathering_night at eotw_moon_bg_clean
    with eotw_moon_scene
    pause 0.25
    window auto show eotw_moon_window_in
    "我们折回湖边。体育场黑着，天上的月亮仍缺着一块。"

    pause 0.28
    "水面上，那轮完整的圆月却还在。"

    $ voice_if("audio/voice/cheng341.ogg")
    pro_name "灯都关了...它还在。"

    $ voice_if("audio/voice/ji264.ogg")
    ji_name "嗯。"

    # 她蹲下时镜头留在水面，不用站姿立绘向下滑来代替下蹲。
    # 读完这句再播放拨水过程，避免长旁白尚未读到“波纹”时动画已经结束。
    pause 0.18
    "她在护栏边蹲下，从栏杆间伸手拨了拨水。"
    "水里的圆月随着波纹散开，等水面平静，又恢复了原样。"

    window auto hide eotw_moon_window_out
    show bg lake_gathering_night at eotw_moon_water_once
    pause 1.25
    show bg lake_gathering_night at eotw_moon_bg_clean
    pause 0.22
    # 复原之后再看球场，灯始终没重新亮起。
    scene bg playground_night at eotw_moon_field_dark
    with eotw_moon_reveal
    window auto show eotw_moon_window_in
    "我往体育场看了一眼，灯确实没再亮。"

    window auto hide eotw_moon_window_out
    scene bg lake_gathering_night at eotw_moon_bg_clean
    with eotw_moon_reveal
    window auto show eotw_moon_window_in
    "那这团光到底是哪来的？"

    pause 0.24
    "风大起来，湖面起了细波，光也跟着晃动。纪明烛还蹲在那里看。"

    $ voice_if("audio/voice/cheng342.ogg")
    pro_name "先回去吧...再晚宿管真要锁门了。"

    show ji lookback_neutral_1 at eotw_moon_pose(1400) zorder 14
    with eotw_moon_reveal
    "她这才站起来，和我一起沿着小路往回走。"

    # 走路时低看步石；已熄灯教学楼和远处红灯由画外旁白交代。
    window auto hide eotw_moon_window_out
    scene eotw_moon_night_path at eotw_moon_path_view
    with eotw_moon_scene
    window auto show eotw_moon_window_in
    "教学楼已经熄灯，实验楼顶还有红灯在闪。"

    # 回到宿舍区与校门方向的岔路；与前场护送的楼下机位一致。
    window auto hide eotw_moon_window_out
    scene bg road_night at eotw_moon_bg_clean
    show ji lookback_neutral_1 at eotw_moon_pose(1400) zorder 14
    with eotw_moon_scene
    window auto show eotw_moon_window_in
    "走到通往校门的岔路口，她停下来。"

    show ji lookback_speaking_1
    with eotw_moon_expression
    $ voice_if("audio/voice/ji265.ogg")
    ji_name "明早先看日期。到了9月4日，就给我写WNRE；要是还在重复，换点别的，来找我。"

    $ voice_if("audio/voice/cheng343.ogg")
    pro_name "嗯，记住了。"

    show ji lookback_speaking_2
    with eotw_moon_expression
    $ voice_if("audio/voice/ji266.ogg")
    ji_name "晚安。"

    # 晚安后离开同一位置，进入宿舍亮灯内景；不让湖水shader跟进室内。
    window auto hide eotw_moon_window_out
    scene bg dorm_night at eotw_moon_bg_clean
    with eotw_moon_scene
    window auto show eotw_moon_window_in
    "我赶回宿舍，室友们还在打游戏。"

    pause 0.24
    "躺下以后，我又看了一眼手机。明早会到周四吗？"

    # 顶灯熄灭后保留桌边的小灯；同机位淡化，房间不再额外压成全黑。
    window auto hide eotw_moon_window_out
    scene bg dorm_dark at eotw_moon_bg_clean
    with eotw_moon_sleep
    window auto show eotw_moon_window_in
    "游戏声过了好一会儿才停，风扇还在头顶转着。"

    # 收夜后清掉仍可能存在的淡出尾音，恢复音量，保留原mark/jump到9月4日。
    $ mark_main_time(6)
    jump main_0904

label main_0904:
    # 承接上场真正的mark6/jump，日期只在原来的位置更新。
    $ day_label = "9月4日"
    show screen date_badge
    hide screen eotw_picnic_date
    hide screen eotw_wed_note
    window auto hide eotw_picnic_window_out
    scene bg dorm_day at eotw_picnic_bg
    with eotw_picnic_scene
    window auto show eotw_picnic_window_in
    "（...）"

    "闹钟响了。我摸到手机，先看日期。"

    show screen eotw_picnic_date
    with eotw_picnic_screen_in
    pause 0.24
    "9月4日，星期四。"

    "总算到周四了。可昨晚也去了湖边，到底是哪一步和之前不同？"

    hide screen eotw_picnic_date
    with eotw_picnic_screen_out
    "先把日期告诉纪明烛。她交代过，到了下一天就写WNRE。"

    window auto hide eotw_picnic_window_out
    scene bg corridor_day at eotw_picnic_early
    with eotw_picnic_scene
    window auto show eotw_picnic_window_in
    "我洗漱完，背上书包往教学楼走。走廊的灯还亮着。"

    window auto hide eotw_picnic_window_out
    scene bg classroom_day at eotw_picnic_early
    with eotw_picnic_scene
    show screen eotw_wed_note
    with eotw_picnic_screen_in
    window auto show eotw_picnic_window_in
    "教室里还没人。我放下书包，拿出纸，写上WNRE。"

    hide screen eotw_wed_note
    with eotw_picnic_screen_out
    pause 0.18
    "我把纸折好，先放进她的抽屉，想着等她来了再当面说。"

    pause 0.20
    "我回到座位上，翻了几页书，门口就传来猫猫的哈欠声。"

    # 哈欠先从画外传来，抬头时她已经见到我、露出笑脸。
    show mao handsonhips_cheerful_1 at eotw_picnic_arrive(520, 1.06) zorder 15
    pause 0.42
    show mao at eotw_picnic_pose(520, 1.06)
    "她头发还乱着，一看见我，倒先笑了。"

    $ voice_if("audio/voice/mao274.ogg")
    mao_name "憨子！中午陪我练练跑步呗！明天运动会了，我得找找感觉。你帮我计个时，怎么样？"

    $ voice_if("audio/voice/cheng344.ogg")
    pro_name "今天这么积极？你腿不疼了？"

    show mao handsonhips_relaxed_1
    with eotw_picnic_expression
    mao_name "走路没事啦。就试一圈，疼了我就停。"

    "她冲我比了个耶。我低头看了眼她的膝盖，擦破的地方结了痂，周围还红着。"

    "她又催了一遍我才点头。真跑起来我还得看着她点。"

    hide mao
    with eotw_picnic_out
    pause 0.22
    "要是今天又出事呢？猫猫昨天摔伤，到底跟我们查的事有没有关系？"

    # 上课已过一阵，晨色转成日光；她只是翻笔记本，尚未进入楼梯口的失态。
    window auto hide eotw_picnic_window_out
    scene bg classroom_day at eotw_picnic_bg
    show ji chinfront_serious_3 at eotw_picnic_pose(1400) zorder 14
    with eotw_picnic_elapsed
    window auto show eotw_picnic_window_in
    "上课时，我几次朝纪明烛那边看。她翻着笔记本，不时停下来，重新翻看前面的几页。"

    "她应该看到纸条了吧。我总想着下个课间再去问，结果一直拖到了午休。"

    window auto hide eotw_picnic_window_out
    scene bg classroom_day at eotw_picnic_bg
    show mao leanforward_confident_2 at eotw_picnic_pose(520) zorder 15
    with eotw_picnic_elapsed
    window auto show eotw_picnic_window_in
    "我趴在桌上，刚闭上眼，猫猫就拍了拍我的肩。"

    $ voice_if("audio/voice/mao275.ogg")
    mao_name "憨子，别装死啦，走啦走啦。"

    $ voice_if("audio/voice/cheng345.ogg")
    pro_name "...谁让我答应你了呢。"

    window auto hide eotw_picnic_window_out
    scene bg playground_day at eotw_picnic_bg
    with eotw_picnic_scene
    window auto show eotw_picnic_window_in
    $ bgm_if("audio/bgm/萨蒂《琐碎》三首.ogg")
    "操场热得反常，空气里有股焦草味。"

    show mao handsonhips_confident_2 at eotw_picnic_pose(520, 1.06) zorder 15
    with eotw_picnic_reveal
    "猫猫蹲下系紧鞋带，站起来活动了几下。她没喊疼，额头上已经出了汗。"

    $ voice_if("audio/voice/cheng346.ogg")
    pro_name "慢点跑，疼了就停啊。准备，一、二、三！"

    # 读完口令才起跑，离画后保留空跑道让视线跟着她走。
    window auto hide eotw_picnic_window_out
    show mao at eotw_picnic_run_out
    pause 0.26
    hide mao
    pause 0.24
    window auto show eotw_picnic_window_in
    "她跑了出去。我按下计时，看着她转过弯道。"

    # 一圈的时间用短淡出省略，回来是前倾扶膝姿态，不做伤腿弹跳。
    window auto hide eotw_picnic_window_out
    scene bg playground_day at eotw_picnic_bg
    show mao leanforward_protest_1 at eotw_picnic_pose(520) zorder 15
    with eotw_picnic_elapsed
    pause 0.20
    window auto show eotw_picnic_window_in
    "跑完四百米，她又往前慢跑了几步，才停下来，撑着大腿喘气。"

    show mao leanforward_nervous_laugh_4
    with eotw_picnic_expression
    $ voice_if("audio/voice/mao276.ogg")
    mao_name "呼——憨子！成绩怎么样，破世界纪录没？"

    $ voice_if("audio/voice/cheng347.ogg")
    pro_name "你要真破了，那只能说明校长修跑道的时候少修了几百米。"

    show mao leanforward_protest_1
    with eotw_picnic_expression
    $ voice_if("audio/voice/mao277.ogg")
    mao_name "你就会扫兴！"

    # 树在镜头外，操场保持日照；固定坐聊构图只给近处人物轻微阴影。
    window auto hide eotw_picnic_window_out
    scene bg playground_day at eotw_picnic_bg
    show mao leanforward_happy_3 at eotw_picnic_pose(520, 1.0, True, True) zorder 15
    with eotw_picnic_elapsed
    window auto show eotw_picnic_window_in
    "她笑着抹了把汗，跟我挪到树荫下坐着。"

    "我低头看了眼计时结果，她已经拉开书包，倒出一堆零食。"

    show mao leanforward_happy_4
    with eotw_picnic_expression
    $ voice_if("audio/voice/mao278.ogg")
    mao_name "午饭时间到！今天的主菜有薯片、果冻、还有辣条！"

    $ voice_if("audio/voice/cheng348.ogg")
    pro_name "中午就吃这？我还想吃口热饭呢..."

    show mao leanforward_happy_2
    with eotw_picnic_expression
    $ voice_if("audio/voice/mao279.ogg")
    mao_name "我都背过来了，你就陪我吃点嘛。喏，先尝尝这个。"

    "她把薯片递过来。我叹了口气，还是接了。"

    pause 0.18
    "跑道那边传来哨声。我往树荫深处挪了挪。"

    show zhu wavehip_teasing_1 at eotw_picnic_arrive(1400, 1.0, True) zorder 14
    pause 0.42
    show zhu at eotw_picnic_pose(1400, 1.0, False, True)
    $ voice_if("audio/voice/zhu64.ogg")
    zhu_name "哟，你俩还在这儿野餐呢。人机哥哥～这就被拿下啦？"

    "这话怎么接都是给她递话柄。我低头拆薯片，装没听见。"

    show zhu wavehip_laugh_1
    with eotw_picnic_expression
    $ voice_if("audio/voice/zhu65.ogg")
    zhu_name "猫猫，为了跑过我，连爱情的力量都用上啦？"

    show mao leanforward_annoyed_1
    with eotw_picnic_expression
    $ voice_if("audio/voice/mao280.ogg")
    mao_name "好啦好啦，刚来就损我。想吃什么自己挑。"

    show zhu handonhip_complain_2 at eotw_picnic_pose(1400, 1.0, False, True) zorder 14
    with eotw_picnic_pose_change
    $ voice_if("audio/voice/zhu66.ogg")
    zhu_name "你俩甜得我牙疼，我找包酸的。"

    # 放下招呼的手后只坐稳一次，后面换脸不再重新触发下坐。
    show zhu at eotw_picnic_sit(1400)
    pause 0.28
    show zhu at eotw_picnic_pose(1400, 1.0, True, True)
    "小悠挨着猫猫坐下，顺手拿走了她手里的一包梅干。"

    $ voice_if("audio/voice/zhu67.ogg")
    zhu_name "这几天吃饭都不叫我了，猫猫，你好狠的心啊。"

    show mao leanforward_hesitant_1
    with eotw_picnic_expression
    $ voice_if("audio/voice/mao281.ogg")
    mao_name "谁让你老瞎说！"

    show zhu handonhip_questioning_1
    with eotw_picnic_expression
    $ voice_if("audio/voice/zhu68.ogg")
    zhu_name "哦？哪句啊？"

    pause 0.18
    "猫猫瞬间红了脸。"

    show mao leanforward_angry_1
    with eotw_picnic_expression
    $ voice_if("audio/voice/mao282.ogg")
    mao_name "不给你吃了，还我。"

    show zhu handonhip_happy_1
    with eotw_picnic_expression
    $ voice_if("audio/voice/zhu69.ogg")
    zhu_name "哎，脸红了！让我看看。"

    # 抢梅干时小悠只轻微后躲一次；手部具体动作由原文交代。
    show zhu at eotw_picnic_dodge
    pause 0.42
    show zhu at eotw_picnic_pose(1400, 1.0, True, True)
    "猫猫伸手去抢梅干，小悠举着袋子往后躲，差点碰翻我手里的薯片。"

    show mao leanforward_happy_3
    show zhu handonhip_gentle_1
    with eotw_picnic_expression
    "我把薯片往旁边挪了挪，忍不住笑了。"

    # 想起词句时日常仍在眼前，放缓音乐与阅读节拍，保留两个人。
    pause 0.30
    "“林花谢了春红，太匆匆。”"

    "明天，她们还会记得这顿午饭吗？"

    show mao leanforward_happy_2
    with eotw_picnic_expression
    "猫猫笑着回过头来，问我在乐什么。"
    "我没接话，只摇了摇头，把手里的薯片递了过去。"

    pause 0.22
    "先别想那些了。"

    # 交还原走廊段：纸条/日期插图撤净，音乐沿用原BGM1并平缓恢复公共音量。
    hide screen eotw_picnic_date
    hide screen eotw_wed_note
    # 承接树荫午饭：沿用9月4日及原BGM，纸条/日期插图已由上段撤下。
    window auto hide eotw_exam_window_out
    scene bg corridor_day at eotw_exam_bg
    with eotw_exam_scene
    window auto show eotw_exam_window_in
    "回教学楼后，我拿着水杯去接水。"

    pause 0.25
    "经过楼梯口时，听见有人低声说话。"

    show ji armscrossed_worried_2 at eotw_exam_ji_detail zorder 15
    with eotw_exam_reveal
    "纪明烛靠着墙蹲在那里。"

    "她手里攥着几张折过的纸。"

    pause 0.18
    "最上面那张展开着，纸边随着她的手微微发抖。"

    show ji armscrossed_talk_worried_3
    with eotw_exam_expression
    $ voice_if("audio/voice/ji_new01.ogg")
    ji_name "怎么会..."

    show ji armscrossed_worried_4
    with eotw_exam_expression
    "她低着头，手一松，几张纸便滑落到脚边。"

    pause 0.25
    "我张了张嘴，却不知道该说什么。"

    show ji armscrossed_worried_2
    with eotw_exam_expression
    "她没有发现我。"

    pause 0.30
    "我也没有走过去。"

    # 视线落到纸张和捡纸动作，下身与手部留给原文，不展示错误站姿。
    hide ji
    with eotw_exam_out
    pause 0.20
    "我停在楼梯口，看着她一张张捡起那些纸。"

    "早上还想着找她对一遍昨天的事。这会儿，我却怕她又说出什么让我应付不了的事。"

    "猫猫昨天才摔伤，纪明烛今天又变成这样。"

    "这些事真跟调查有关吗？我连她为什么难受都不知道。"

    pause 0.25
    "要不先让她静一静，晚点再问？"

    window auto hide eotw_exam_window_out
    scene bg classroom_day at eotw_exam_bg
    with eotw_exam_scene
    window auto show eotw_exam_window_in
    "我拿着空水杯回了教室。"

    "坐下以后，我还在想她手里的那几张纸。"

    show ji armscrossed_worried_2 at eotw_exam_pose(1400) zorder 14
    with eotw_exam_reveal
    "过了一会儿，纪明烛也回来了。"
    "我本想叫她一声，问问刚才怎么了。可她一直没抬头，我也就没开口。"

    # 上课时间省略；老师进来才截断上一刻的心事。
    window auto hide eotw_exam_window_out
    scene bg classroom_day at eotw_exam_bg
    show laoban at eotw_exam_pose(960) zorder 14
    with eotw_exam_elapsed
    window auto show eotw_exam_window_in
    "下午第一节课刚开始，班主任就抱着一摞试卷进来了。"

    $ voice_if("audio/voice/ban46.ogg")
    ban_name "临时考个数学。连着考两节，课间不休息。班长，发卷子。"

    hide laoban
    with eotw_exam_out
    "底下立刻有人叫苦。卷子传下来，大家还是低头看了起来。"

    show mao chinpocket_sigh_2 at eotw_exam_pose(520, True) zorder 15
    with eotw_exam_reveal
    $ voice_if("audio/voice/mao283.ogg")
    mao_name "憨子，我预感今天要完蛋..."

    show mao chinpocket_upset_2
    with eotw_exam_expression
    mao_name "怎么全是字母啊？这到底考数学还是考英语？"

    "我笑了一下，翻到后面的题。"

    pause 0.18
    "中午没接到水，嗓子还是有点干。我下意识地看向了眼纪明烛的座位，又把目光收回来。"

    "班主任在讲桌后坐下，底下的说话声还没停。"
    hide mao
    with eotw_exam_out
    ban_name "卷子都发下来了，还聊？赶紧写。"

    hide laoban
    with eotw_exam_out


    hide mao
    with eotw_exam_out
    pause 0.16
    "先把这张卷子做完。"

    window auto hide eotw_exam_window_out
    scene bg classroom_day at eotw_exam_bg
    with eotw_exam_elapsed
    window auto show eotw_exam_window_in
    "..."

    show mao leanforward_hesitant_1 at eotw_exam_pose(520, True) zorder 15
    with eotw_exam_reveal
    $ voice_if("audio/voice/mao284.ogg")
    mao_name "憨子，选择题最后一题，让我看一眼。"

    $ voice_if("audio/voice/cheng349.ogg")
    pro_name "考完我给你讲，现在不行。"

    show mao leanforward_worried_1
    with eotw_exam_expression
    $ voice_if("audio/voice/mao_new01.ogg")
    mao_name "可是...我真的不会啊..."

    show mao leanforward_worried_2
    with eotw_exam_expression
    "她说着不会，眼睛已经往我这边瞟了。"

    "我把卷子往自己这边挪了一点，却没伸手挡住她要看的那道题。"

    "她自己看见的，总不能怪我吧。"

    "她飞快地涂了答题卡，我假装没看见。"

    # 她埋头答题，程溯的注意力离开同桌；不把想起纪明烛当她又走来了。
    hide mao
    with eotw_exam_out
    pause 0.20
    "猫猫总算肯埋头写了。我盯着题干，却又想起纪明烛蹲在墙边的样子。"

    "她现在还有心思做题吗？"

    window auto hide eotw_exam_window_out
    scene bg classroom_day at eotw_exam_bg
    with eotw_exam_elapsed
    window auto show eotw_exam_window_in
    "又过了半个小时，班主任打了个呵欠。"

    show mao chinpocket_happy_1 at eotw_exam_pose(520, True) zorder 15
    with eotw_exam_reveal
    "我正算一道大题，猫猫轻轻碰了我一下。"

    show mao chinpocket_happy_2
    with eotw_exam_expression
    $ voice_if("audio/voice/mao285.ogg")
    mao_name "大题第一题...是不是用万能公式？我好像想起来了。"

    $ voice_if("audio/voice/cheng349.ogg")
    pro_name "你猜？"

    show mao chinpocket_hesitant_1
    with eotw_exam_expression
    $ voice_if("audio/voice/mao286.ogg")
    mao_name "真记不清了，救一下，求你了。"

    $ voice_if("audio/voice/cheng349.ogg")
    pro_name "嗯，对。"

    show mao chinpocket_happy_1
    with eotw_exam_expression
    "她松了口气，赶紧往下写。"

    "说好考完再讲，我还是给了她提示。"

    "看她又埋头做起了题，我竟有点羡慕。"
    "要是我也能只惦记着这场考试就好了。"

    # 视线抬向黑板与挂钟所在方向，宽幅取景不制造可读的假钟点。
    window auto hide eotw_exam_window_out
    scene bg eotw_exam_board at eotw_exam_bg
    with eotw_exam_cut
    pause 0.20
    window auto show eotw_exam_window_in
    "我看了眼黑板上方的钟，还剩不少时间，最后一题却怎么也算不下去。"

    "那些纸上到底写了什么？"

    pause 0.20
    "我刚想再看看纪明烛，又忍住了。"

    "今晚就别去湖边了。"

    pause 0.24
    "可上次还没等到晚上，我就从楼梯上摔了下去。再睁眼，又是周三早上。"
    "不去湖边，就真的能没事吗？"

    # 收卷把视线拉回身边；松气是一次表情变化，不循环弹跳。
    window auto hide eotw_exam_window_out
    scene bg classroom_day at eotw_exam_bg
    show mao chinpocket_sigh_2 at eotw_exam_pose(520, True) zorder 15
    with eotw_exam_cut
    window auto show eotw_exam_window_in
    "铃声一响，班主任让我们把答题卡往前传。猫猫长出一口气，靠回椅背。"

    $ voice_if("audio/voice/mao287.ogg")
    mao_name "终于结束了...我差点就死了。"

    show mao chinpocket_happy_1
    with eotw_exam_expression
    "我跟着放下笔。猫猫已经开始翻卷子，找刚才不会的那道题。"

    "后排有人喊着“再也不想考了”，一转头又问同桌选的什么。"

    "我坐着没动，听他们争了半天答案。"

    pause 0.18
    "纪明烛中午那副样子..."
    "该去问问她的，可我一直没起身。"

    "猫猫还在抱怨卷子太难。等她说完再去吧..."

    pause 0.24
   

    show mao leanforward_confident_2 at eotw_exam_pose(520, True) zorder 15
    with eotw_exam_pose_change
    "猫猫把卷子推到我面前，点了点最后一道填空。"

    "她还挺有把握，催我快说答案。"

    $ voice_if("audio/voice/cheng350.ogg")
    pro_name "二分之根号三加一。"

    show mao leanforward_surprised_1
    with eotw_exam_expression
    $ voice_if("audio/voice/mao288.ogg")
    mao_name "呜哇，怎么这么难看？我填的2，你看2多好看。"

    show mao leanforward_protest_1
    with eotw_exam_expression
    mao_name "我去问问其他人，怎么可能有那么难看的答案。"

    show mao at eotw_exam_depart(520, -1, True)
    pause 0.34
    hide mao
    pause 0.18
    "她拿着卷子去找别人。我没再解释，往椅背上靠了靠。"

    # 她确实走近，这一次才有轻微入场；没有质问，也不选责怪的脸。
    show ji armscrossed_worried_2 at eotw_exam_arrive(1400) zorder 15
    pause 0.40
    show ji at eotw_exam_pose(1400)
    "纪明烛走到我桌边，看了看我，又看向猫猫那边。"

    show ji armscrossed_talk_hesitant_2
    with eotw_exam_expression
    "她张了张嘴，最后还是转身回了座位。"

    # 读过她转身回座，再真正退场；留下空位让没叫出口的话停一下。
    show ji at eotw_exam_depart(1400)
    pause 0.34
    hide ji
    pause 0.30
    "我差点叫住她，说我不想查了。"

    "可说了以后呢？她一个人接着查，我就能安心在旁边看着？"

    window auto hide eotw_exam_window_out
    scene bg eotw_exam_window at eotw_exam_bg
    with eotw_exam_cut
    pause 0.20
    window auto show eotw_exam_window_in
    "我起身走到窗边。操场上还有人在跑步。"

    show mao leanforward_confident_2 at eotw_exam_arrive(520, -1) zorder 15
    pause 0.40
    show mao at eotw_exam_pose(520)
    "猫猫拿着两瓶饮料回来，塞给我一瓶。"

    $ voice_if("audio/voice/mao289.ogg")
    mao_name "憨子，你刚才那题肯定填错了！我问了三个人，都说是2！"

    $ voice_if("audio/voice/cheng351.ogg")
    pro_name "行吧，那算我错了。"

    show mao chinpocket_curious_1 at eotw_exam_pose(520) zorder 15
    with eotw_exam_pose_change
    $ voice_if("audio/voice/mao290.ogg")
    mao_name "你怎么不跟我争了？平时不都要算到我认输吗？"

    $ voice_if("audio/voice/cheng352.ogg")
    pro_name "今天没那个精神。"

    show mao chinpocket_hesitant_1
    with eotw_exam_expression
    $ voice_if("audio/voice/mao291.ogg")
    mao_name "怎么啦？"

    $ voice_if("audio/voice/cheng353.ogg")
    pro_name "没什么...就是想早点放学。"

    show mao chinpocket_smug_2
    with eotw_exam_expression
    $ voice_if("audio/voice/mao292.ogg")
    mao_name "哇，憨子考砸啦？还好买了饮料，就当安慰你了。"

    pause 0.22
    "我拧开瓶盖喝了一口。猫猫还在念叨她那个“2”，我有一搭没一搭地应着。"

    # 交还原晚自习：恢复公共音量，随后原scene清除窗边立绘与局部背景。
    # 承接下午窗边：原上段恢复音量之后，晚间教室清除全部人物与局部构图。
    window auto hide eotw_study_window_out
    scene bg classroom_night at eotw_study_bg
    with eotw_study_scene
    window auto show eotw_study_window_in
    "晚自习前，猫猫又来找我讲题。"

    show mao chinpocket_happy_1 at eotw_study_pose(520, True) zorder 15
    with eotw_study_reveal
    "前桌正商量夜宵吃什么，猫猫把卷子往我面前一摊。"

    "离上课还有一会儿，教室里还吵吵嚷嚷的。"

    show mao chinpocket_happy_2
    with eotw_study_expression
    $ voice_if("audio/voice/mao293.ogg")
    mao_name "憨子，给我讲讲这题。我保证这次认真听。"

    $ voice_if("audio/voice/cheng356.ogg")
    pro_name "..."

    show mao chinpocket_apologetic_2
    with eotw_study_expression
    $ voice_if("audio/voice/mao294.ogg")
    mao_name "那就再信我一回嘛，你之前都答应了。"

    "我低头琢磨这道题该怎么给她讲，心思倒慢慢收了回来。"

    show mao chinpocket_happy_1
    with eotw_study_expression
    "我把草稿纸拉过来，又给她画了一遍图。"

    show mao chinpocket_sigh_2
    with eotw_study_expression
    "讲到一半，她已经开始打哈欠。我敲了敲桌角，她赶紧说还在听。"

    "我也有点撑不住了。"

    pause 0.20
    "先把眼前这几道题讲完。"

    window auto hide eotw_study_window_out
    scene bg classroom_night at eotw_study_bg
    show laoban at eotw_study_pose(960) zorder 15
    with eotw_study_cut
    window auto show eotw_study_window_in
    "上课铃响，班主任抱着卷子进来了。"

    $ voice_if("audio/voice/ban47.ogg")
    ban_name "晚上自习。数学、物理、化学的错题都翻出来，别光对答案。"

    $ voice_if("audio/voice/ban48.ogg")
    ban_name "我就在这儿批卷子，有不会的拿上来问。"

    $ voice_if("audio/voice/ban49.ogg")
    ban_name "明天运动会，今晚都给我老实点。"

    ban_name "可不要在比赛前崴脚了，我可不会把你背操场上。"

    "底下笑成一片。有人拿胳膊肘碰了碰报名参赛的同桌，小声问：“听见没？”"

    # 说完叮嘱，视线才从讲台收回，不把班主任当作一直站在面前。
    hide laoban
    with eotw_study_out
    "班主任又叮嘱了一遍早点睡，才低头批卷子。"

    show mao chinpocket_happy_1 at eotw_study_pose(520, True) zorder 15
    with eotw_study_reveal
    "教室里渐渐安静下来。猫猫翻了两页，又把一道题圈起来。"

    show mao chinpocket_upset_2
    with eotw_study_expression
    $ voice_if("audio/voice/mao295.ogg")
    mao_name "憨子憨子，你看这题，我越看越觉得出题人有病。"

    $ voice_if("audio/voice/cheng357.ogg")
    pro_name "小点声，牢班听见又该说你了。"

    show mao chinpocket_confident_2
    with eotw_study_expression
    $ voice_if("audio/voice/mao296.ogg")
    mao_name "我都知道他要说什么：“我看出题人挺正常，就你有病。”"

    show mao chinpocket_happy_1
    with eotw_study_expression
    "她学完班主任的口气，把卷子往我这边推了推。"

    $ voice_if("audio/voice/cheng358.ogg")
    pro_name "试试动能定理。你这儿直接套匀加速的公式，条件对不上。"

    show mao leanforward_surprised_1 at eotw_study_pose(520, True) zorder 15
    with eotw_study_pose_change
    $ voice_if("audio/voice/mao297.ogg")
    mao_name "啊？那我不是前面也全错？"

    $ voice_if("audio/voice/cheng359.ogg")
    pro_name "先别急，前面那几道，你本来也没写对。"

    show mao leanforward_nervous_laugh_4
    with eotw_study_expression
    show mao at eotw_study_chuckle(520)
    "猫猫噗地笑了，赶紧捂住嘴，往讲台上看了一眼。"

    show mao at eotw_study_pose(520, True)
    hide mao
    with eotw_study_out
    "讲完这几道错题，我揉了揉后颈。"

    "课间铃总算响了。"

    window auto hide eotw_study_window_out
    scene bg corridor_night at eotw_study_bg
    with eotw_study_scene
    window auto show eotw_study_window_in
    "我拿着水杯走出教室，靠到栏杆边。"

    pause 0.22
    "外面比屋里凉快些。操场还亮着灯，有几个人在收器材。"

    show ji chinfront_questioning_2 at eotw_study_pose(1400, False, True) zorder 15
    with eotw_study_reveal
    $ voice_if("audio/voice/ji271.ogg")
    ji_name "又在想什么？"

    $ voice_if("audio/voice/cheng360.ogg")
    pro_name "喝水，顺便看看风景。高三就这点娱乐了。"

    show ji chinfront_speaking_4
    with eotw_study_expression
    $ voice_if("audio/voice/ji272.ogg")
    ji_name "我以为有什么异常呢。"

    show ji chinfront_serious_3
    with eotw_study_expression
    "她顺着我的目光看向操场，像是还在等我说具体看见了什么。"

    "一听见“异常”，我就想起中午那些纸。我实在不想再谈下去了。"

    $ voice_if("audio/voice/cheng361.ogg")
    pro_name "你是不是太敏感了...今天不都好好的吗？"

    # 听过“太敏感”才收住；用同一眼型的担心，不换成指责或生气。
    show ji chinfront_worried_3
    with eotw_study_expression
    $ voice_if("audio/voice/cheng362.ogg")
    pro_name "我就站一会儿，总不能这也算出事了吧。"

    pause 0.30
    show ji chinfront_upset_3
    with eotw_study_expression
    $ voice_if("audio/voice/ji273.ogg")
    ji_name "...也是。"

    $ voice_if("audio/voice/ji274.ogg")
    ji_name "可能是我想多了。"

    show ji chinfront_worried_4
    with eotw_study_expression
    "她低头喝水，没再问。"

    pause 0.28
    "她不过问了一句，我就急着拿话堵她。"
    "那句“太敏感了”实在不该说。我想跟她道个歉，最后却也只是低头喝了口水。"

    # 回到教室，笑闹重新围上来；猫猫此时在四处对答案，采用站姿高度。
    window auto hide eotw_study_window_out
    scene bg classroom_night at eotw_study_bg
    show mao chinpocket_confident_2 at eotw_study_pose(520) zorder 15
    with eotw_study_scene
    window auto show eotw_study_window_in
    "回教室时，猫猫正趁课间四处对答案，看见我就招手。"

    $ voice_if("audio/voice/mao298.ogg")
    mao_name "憨子，快快快，再跟我对一道题。"

    $ voice_if("audio/voice/mao299.ogg")
    mao_name "第十六题写了啥？"

    $ voice_if("audio/voice/cheng363.ogg")
    pro_name "是1+e的平方。"

    show mao chinpocket_surprised_1
    with eotw_study_expression
    $ voice_if("audio/voice/mao300.ogg")
    mao_name "有没有人是1+e的平方！"

    "后排立刻有人拖长声音回了一句：没有——！"

    "全班起哄笑了一阵，有人还补刀：“那说明你们都错了。”"

    show mao chinpocket_happy_1
    with eotw_study_expression
    show ji armscrossed_neutral_1 at eotw_study_arrive(1400) zorder 14
    pause 0.40
    show ji at eotw_study_pose(1400)
    "猫猫把纪明烛也拉了过来，一起对答案。"

    show mao chinpocket_happy_2
    with eotw_study_expression
    $ voice_if("audio/voice/mao301.ogg")
    mao_name "小明小明，你第十六题是啥？"

    show ji armscrossed_talk_calm_1
    with eotw_study_expression
    $ voice_if("audio/voice/ji275.ogg")
    ji_name "和他一样。"

    show ji armscrossed_neutral_1
    show mao chinpocket_upset_4
    with eotw_study_expression
    $ voice_if("audio/voice/mao302.ogg")
    mao_name "哦豁，那完蛋了。你俩都这么写，估计真是这个。"

    $ voice_if("audio/voice/cheng364.ogg")
    pro_name "刚才我说你不信，她一说就对了？"

    show mao chinpocket_apologetic_2
    with eotw_study_expression
    $ voice_if("audio/voice/mao303.ogg")
    mao_name "多一个人，多一份把握嘛。"

    show mao chinpocket_happy_1
    with eotw_study_expression
    "她用笔点着那道题，又问纪明烛怎么算。"

    pause 0.18
    "后排已经有人开始喊“下次一定好好复习”。我听着，低头笑了一下。"

    # 略过余下的自习时间；她回到座位收拾，纪明烛已经回到自己的位置。
    window auto hide eotw_study_window_out
    scene bg classroom_night at eotw_study_bg
    show mao chinpocket_happy_1 at eotw_study_pose(520, True) zorder 15
    with eotw_study_elapsed
    window auto show eotw_study_window_in
    "最后一节晚自习结束，猫猫合上卷子，开始收书包。"

    hide mao
    show laoban at eotw_study_pose(960) zorder 15
    with eotw_study_cut
    "班主任又走进来，抬手让门口的人先回座位。"

    $ voice_if("audio/voice/ban50.ogg")
    ban_name "先别走，我再说两句。"

    $ voice_if("audio/voice/ban51.ogg")
    ban_name "这次卷子难，没考好也别光叹气。错在哪儿先找出来，讲题的时候认真听。"

    $ voice_if("audio/voice/ban52.ogg")
    ban_name "明天有比赛的，回去早点睡。到时候跑不动可别来找我。"


    $ voice_if("audio/voice/ban53.ogg")
    ban_name "行了，收拾东西回去吧。"

    # 老师的目光落到猫猫，镜头跟着回到她安静收书包的反应。
    hide laoban
    show mao leanforward_worried_2 at eotw_study_pose(520, True) zorder 15
    with eotw_study_cut
    "他说着往这边看了一眼。猫猫低头拉上书包，没吭声。"

    hide mao
    with eotw_study_out
    "门口很快挤满了人，大家往楼梯口走。"

    # 还没出门：收书包和磨蹭仍留在教室，避免提前切到走廊。
    pause 0.22
    "我故意磨蹭着收拾书包，等大部分人都走了才起身。"

    "纪明烛应该也走了吧。"

    window auto hide eotw_study_window_out
    scene bg corridor_night at eotw_study_bg
    show ji armscrossed_worried_2 at eotw_study_pose(1400, False, True) zorder 15
    with eotw_study_scene
    pause 0.18
    window auto show eotw_study_window_in
    "可刚出教室，我就看见了她。"

    "她靠着栏杆，见我出来，直起了身。"

    show ji armscrossed_talk_hesitant_2
    with eotw_study_expression
    $ voice_if("audio/voice/ji267.ogg")
    ji_name "今天...有没有什么异常？"

    # 记起午间不插回放，不让她在现实与回想之间闪烁；留下眼前等待的人。
    show ji armscrossed_worried_2
    with eotw_study_expression
    pause 0.20
    "我停下来。中午她蹲在楼梯口，手里攥着纸的样子又冒出来。"

    "要是我说没发现什么，她今晚能不能先歇歇？"

    pause 0.20
    $ voice_if("audio/voice/cheng354.ogg")
    pro_name "我..."

    "我确实没查出什么，可她还在等我说下去。"



    $ voice_if("audio/voice/cheng_new02.ogg")
    pro_name "今天倒没什么。就是昨晚月亮那事还是想不明白。"

    show ji armscrossed_talk_calm_1
    with eotw_study_expression
    $ voice_if("audio/voice/ji268.ogg")
    ji_name "嗯。明天再看看，有什么不对就告诉我。"

    show ji armscrossed_talk_serious_1
    with eotw_study_expression
    $ voice_if("audio/voice/ji269.ogg")
    ji_name "今天我还记得，所以会来问你。"

    $ voice_if("audio/voice/ji270.ogg")
    ji_name "哪天我没主动问你，你就找我。"

    # 她说完仍面对程溯等答复；不提前转身，不挪动站位。
    show ji armscrossed_neutral_1
    with eotw_study_expression
    pause 0.35
    "她没走，还在等我回答。"

    "要是她哪天真忘了，我也不提，是不是就能当作没这回事？"

    pause 0.22
    "我没敢看她，过了一会儿才低声应道："

    $ voice_if("audio/voice/cheng_new03.ogg")
    pro_name "...我知道了。"

    show ji lookback_neutral_1 at eotw_study_pose(1400, False, True) zorder 15
    with eotw_study_pose_change
    "她这才转身往楼梯口走。"

    # 收到答复后才离开，空走廊承接最后三句自问。
    show ji at eotw_study_depart(1400, -1, True)
    pause 0.42
    hide ji
    pause 0.30
    "我在栏杆边又站了一会儿。"

    "刚才还躲着她，这会儿又答应了要主动去找她。"

    pause 0.28
    "真到了那时候，我会不会又找个理由拖过去？"

    # 原操场场景接续：恢复公共音量，由下一条原scene清空走廊效果。
    # 承接上段空走廊；操场边先空一拍，猫猫的呼喊随后从画外传来。
    window auto hide eotw_resolve_window_out
    scene bg playground_night at eotw_resolve_bg
    with eotw_resolve_scene
    window auto show eotw_resolve_window_in
    "走到操场边，还有几个班刚放学，路上都是人。"

    $ voice_if("audio/voice/mao304.ogg")
    mao_name "憨子憨子！"

    show mao leanforward_confident_2 at eotw_resolve_arrive(520, -1) zorder 15
    pause 0.38
    show mao at eotw_resolve_pose(520)
    "猫猫从旁边跑过来，书包在手里一晃一晃的。"

    show mao leanforward_awkward_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/mao305.ogg")
    mao_name "你怎么这么慢啊，我都等半天了。"

    show mao leanforward_confident_2
    with eotw_resolve_expression
    mao_name "明天运动会，记得给我加油！敢不来我就咬你。"

    $ voice_if("audio/voice/cheng365.ogg")
    pro_name "你膝盖还疼不疼？中午刚练完，这会儿又跑。"

    show mao chinpocket_happy_2 at eotw_resolve_pose(520) zorder 15
    with eotw_resolve_pose_change
    $ voice_if("audio/voice/mao306.ogg")
    mao_name "没事啦，完全OK。"

    pro_name "月妈呢？怎么没跟你一起？"

    show mao chinpocket_sigh_2
    with eotw_resolve_expression
    mao_name "月妈好像在给家里人打电话，就让我先回去啦。"

    show zhu wavehip_happy_1 at eotw_resolve_arrive(1400) zorder 14
    pause 0.38
    show zhu at eotw_resolve_pose(1400)
    "朱小悠从后面追上来，先看看猫猫，又看看我。"

    show zhu wavehip_teasing_1
    with eotw_resolve_expression
    $ voice_if("audio/voice/zhu70.ogg")
    zhu_name "哎哟，人机哥哥果然也在这啊。"

    zhu_name "猫猫，如果明天要是拿第一，那你要感谢谁呀。"

    show mao chinpocket_upset_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/mao307.ogg")
    mao_name "你好讨厌啊，又在串我！"

    show zhu wavehip_cheerful_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/zhu71.ogg")
    zhu_name "现在加一个呗，感谢完再抱一下。"

    show zhu wavehip_wink_happy_1
    with eotw_resolve_expression
    pause 0.18
    "我低头检查书包拉链，当没听见。"

    # 第三人到场时切成三人构图，不让两边的人横着滑开让位。
    window auto hide eotw_resolve_window_out
    scene bg playground_night at eotw_resolve_bg
    show mao chinpocket_happy_1 at eotw_resolve_pose(360) zorder 15
    show zhu wavehip_happy_1 at eotw_resolve_pose(960) zorder 14
    show ji chinfront_neutral_1 at eotw_resolve_pose(1560) zorder 13
    with eotw_resolve_cut
    window auto show eotw_resolve_window_in
    "纪明烛也从教学楼那边过来了。"

    show mao chinpocket_happy_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/mao308.ogg")
    mao_name "小明，你明天报了什么项目？"

    show ji chinfront_speaking_4
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji276.ogg")
    ji_name "跳远。"

    show mao chinpocket_smug_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/mao309.ogg")
    mao_name "哇，那明天也给你加油！今晚早点睡啊。"

    show ji chinfront_complain_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji277.ogg")
    ji_name "抽签抽到我了，想躲都躲不掉。"

    show ji chinfront_serious_3
    with eotw_resolve_expression
    pause 0.20
    "她看向我，没再接猫猫的话。"

    # 走离操场，进入楼间的小路；到岔路口前不插湖边背景。
    window auto hide eotw_resolve_window_out
    scene bg road_night at eotw_resolve_bg
    show mao chinpocket_happy_1 at eotw_resolve_pose(360) zorder 15
    show zhu wavehip_happy_1 at eotw_resolve_pose(960) zorder 14
    show ji chinfront_serious_3 at eotw_resolve_pose(1560) zorder 13
    with eotw_resolve_scene
    window auto show eotw_resolve_window_in
    "我们一起往宿舍那边走，旁边有人在议论明天的名次，也有人商量怎么溜出去上网。"

    "到了岔路口，左边通宿舍，右边那条小路往湖边去。"

    pause 0.26
    "我看了一眼右边。纪明烛也慢了下来。"

    show ji chinfront_questioning_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji278.ogg")
    ji_name "你是不是不想..."

    show ji chinfront_worried_3
    with eotw_resolve_expression
    $ voice_if("audio/voice/cheng366.ogg")
    pro_name "过几天再说吧。"

    show zhu handonhip_laugh_2 at eotw_resolve_pose(960) zorder 14
    with eotw_resolve_pose_change
    $ voice_if("audio/voice/zhu72.ogg")
    zhu_name "人机哥哥这是急着送猫猫回去呢，小明你就放人吧。"

    # 一次轻笑带过打闹；没有对应推人的手部素材，不让整张立绘来回撞动。
    show mao chinpocket_smug_2
    with eotw_resolve_expression
    show mao at eotw_resolve_chuckle(360)
    "猫猫笑着推了她一下。我顺势跟着往宿舍走，没再看纪明烛。"

    # 已到楼下树旁，镜头略收近；门口谈话不再沿用操场背景。
    window auto hide eotw_resolve_window_out
    scene bg eotw_resolve_tree at eotw_resolve_bg
    show mao chinpocket_happy_1 at eotw_resolve_pose(360) zorder 15
    show zhu handonhip_grin_1 at eotw_resolve_pose(960) zorder 14
    show ji chinfront_worried_3 at eotw_resolve_pose(1560) zorder 13
    with eotw_resolve_scene
    window auto show eotw_resolve_window_in
    "楼下那棵桂花树还开着，走近了能闻见香味。"

    show mao leanforward_confident_2 at eotw_resolve_pose(360) zorder 15
    with eotw_resolve_pose_change
    $ voice_if("audio/voice/mao310.ogg")
    mao_name "那我上去啦，明早见！憨子你敢迟到，我就诅咒你选择题全选错。"

    $ voice_if("audio/voice/cheng367.ogg")
    pro_name "到底谁更容易迟到啊？"

    show zhu wavehip_cheerful_2 at eotw_resolve_pose(960) zorder 14
    with eotw_resolve_pose_change
    $ voice_if("audio/voice/zhu73.ogg")
    zhu_name "人机哥哥，做梦梦见猫猫的时候，可别忘了我这个大功臣。"

    show mao at eotw_resolve_depart(360)
    show zhu at eotw_resolve_depart(960, 0.10)
    pause 0.54
    hide mao
    hide zhu
    "她们一边拌嘴一边上楼，很快就看不见了。"

    # 两人走后才切单人镜头；将纪明烛留在右侧，另一半空下来。
    window auto hide eotw_resolve_window_out
    scene bg eotw_resolve_tree at eotw_resolve_bg
    show ji armscrossed_worried_2 at eotw_resolve_pose(1400) zorder 15
    with eotw_resolve_cut
    window auto show eotw_resolve_window_in
    "我和纪明烛还留在门口。"

    "我把书包往肩上提了提，等她先开口。"

    pause 0.35
    "她看着我，直到楼道里的说笑声渐渐远了，才开口。"

    show ji armscrossed_talk_hesitant_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji_new04.ogg")
    ji_name "你是不是...想让我放弃？"

    pause 0.24
    "我愣住了。"

    $ voice_if("audio/voice/cheng_new04.ogg")
    pro_name "你怎么..."

    show ji armscrossed_talk_serious_1
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji_new05.ogg")
    ji_name "我看得出来。"

    $ voice_if("audio/voice/ji_new06.ogg")
    ji_name "今天你一直在回避我。"

    show ji armscrossed_talk_worried_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji_new07.ogg")
    ji_name "你是不是觉得，只要不查了，我就能好受一点？"

    # 连续的解释留给她一张认真听的脸，避免每个换行都机械闭嘴/张嘴。
    show ji armscrossed_worried_2
    with eotw_resolve_expression
    "她问完，手还攥着书包带。我没法再装作听不懂。"

    $ voice_if("audio/voice/cheng_new05.ogg")
    pro_name "...对不起。"

    $ voice_if("audio/voice/cheng_new06.ogg")
    pro_name "中午在楼梯口，我看见你了。"

    $ voice_if("audio/voice/cheng_new07.ogg")
    pro_name "看你那样子，我就有点怕了。再查下去，你真的受得了吗？"

    $ voice_if("audio/voice/cheng_new08.ogg")
    pro_name "昨天你才把我忘了。就算查出点什么，明天说不定又得从头讲给你听..."

    $ voice_if("audio/voice/cheng_new09.ogg")
    pro_name "要不，我们先歇一歇？"

    show ji armscrossed_talk_hesitant_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji_new08.ogg")
    ji_name "你说的歇一歇，是今晚先不去，还是以后都不提了？"


    show ji armscrossed_serious_1
    with eotw_resolve_expression
    show ji at eotw_resolve_step
    pause 0.44
    show ji at eotw_resolve_pose(1352, 1.03)
    "她往前挪了一步，看着我的眼睛。"
    "我竟然有点不敢直视她的目光。"

    show ji armscrossed_talk_calm_1
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji_new10.ogg")
    ji_name "忘掉的事，你还能再讲给我听。"

    show ji armscrossed_talk_hesitant_2
    with eotw_resolve_expression
    pause 0.25
    $ voice_if("audio/voice/ji_new12.ogg")
    ji_name "可要是有一天..."

    show ji armscrossed_talk_worried_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji_new13.ogg")
    ji_name "我连为什么要查都忘了呢？"

    show ji armscrossed_talk_calm_1
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji_new14.ogg")
    ji_name "到时候，我可能每天照常去上课，还觉得什么都没发生过。"

    show ji armscrossed_talk_serious_1
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji_new16.ogg")
    ji_name "你要是不提，我连自己忘了什么都不知道，更不会想着去查。"

    show ji armscrossed_serious_1
    with eotw_resolve_expression
    $ voice_if("audio/voice/cheng_new10.ogg")
    pro_name "所以你是想..."

    show ji armscrossed_talk_hesitant_2
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji_new23.ogg")
    ji_name "你还愿意陪我查下去吗？"

    $ voice_if("audio/voice/cheng_new13.ogg")
    pro_name "嗯。"
    # 回答已经给出，配乐才接住继续同行的决定。

    # 收到“嗯”之后才松一点点，不转成得意或调情的表情。
    pause 0.24
    show ji armscrossed_talk_closed_smile_1
    with eotw_resolve_expression
    $ voice_if("audio/voice/ji_new24.ogg")
    ji_name "...谢谢。"

    window auto hide eotw_resolve_window_out
    scene bg dorm_night at eotw_resolve_bg
    with eotw_resolve_scene
    window auto show eotw_resolve_window_in
    "纪明烛往校门那边去了。我回到宿舍，室友正凑在一起打游戏，输了又互相埋怨。"

    "我从书包里翻出一张纸，拿着笔爬上床。"

    pause 0.28
    "今天的事，该从哪儿写？"

    "中午她蹲在楼梯口的样子又浮了上来。"
    "我本来想把这些都记下来，免得以后讲给她听时漏了什么..."
    "可现在实在不想再从头想一遍。"
    "明天再写吧。反正我都记得。"
    "我握着笔拖了半天，最后只在纸上写了几个下午做题用过的公式。"

    pause 0.24

    # 主观闭眼，不代表室友已经熄灯；只留下独白，不另放回忆立绘。
    window auto hide eotw_resolve_window_out
    hide screen date_badge
    scene bg eotw_resolve_closedeyes at eotw_resolve_bg
    with eotw_resolve_sleep
    window auto show eotw_resolve_window_in
    "室友的声音渐渐小了。我收起纸，闭上眼。"

    "脑子里倒冒出了猫猫中午的样子。气还没喘匀，就问我有没有破世界纪录。"
    "明天得去给她加油了。要不然就咬我。"
    "然后照常看她跑完，再听她吹两句牛。"

    "如果明天能这样过..."

    pause 0.25
    "那也挺好。"

    pause 0.35
    "美好的每一天...不连续存在..."

    # 真正结束这一天的配乐；次日先让空教室与试广播独立成立。
    $ mark_main_time(7)
    jump main_0905
label main_0905:
    $ day_label = "9月5日"
    show screen date_badge
    # 承接真正的换日；原日期赋值和mark/jump不改，清晨先留一点安静。
    window auto hide eotw_sports_screen_out
    hide screen eotw_wed_note
    scene bg classroom_day at eotw_sports_bg
    with eotw_sports_scene
    window auto show eotw_sports_screen_in
    "（...）"

    $ bgm_if("audio/bgm/F大调弦乐四重奏.ogg")
    "我到教室时，里面还没人。"
    "今天开运动会，我还是把数学和物理练习册带来了，想着有空就做两道题。"

    pause 0.18
    "操场那边正在试广播。喇叭里刚数到“一、二、三”。"

    # 延用前两天的同一张WNRE纸条呈现，写完马上收回桌面。
    show screen eotw_wed_note
    with eotw_sports_screen_in
    "我写下WNRE，把纸条折好搁在桌角，等纪明烛来了再给她。"

    hide screen eotw_wed_note
    with eotw_sports_screen_out
    "接着翻开昨天没做完的物理题，拿笔写下一个公式。"

    show mao leanforward_confident_2 at eotw_sports_arrive(520, -1) zorder 15
    pause 0.38
    show mao at eotw_sports_pose(520)
    $ voice_if("audio/voice/mao311.ogg")
    mao_name "憨子！"

    "门被她一下推开。猫猫敞着运动服外套，头发扎成马尾，一进来就冲我比了个耶。"
    # 日常的人回到画面后，才开始新一天的音乐。

    $ voice_if("audio/voice/cheng369.ogg")
    pro_name "...你怎么这么早？"

    show mao leanforward_happy_4
    with eotw_sports_expression
    $ voice_if("audio/voice/mao312.ogg")
    mao_name "就许你早起刷题啊？今天可是运动会，当然得早点来占个好位置！"

    $ voice_if("audio/voice/cheng370.ogg")
    pro_name "我想先在教室写会儿题，等你比赛再下去。外面太晒了。"

    show mao handsonhips_angry_1 at eotw_sports_pose(520, False, 1.06) zorder 15
    with eotw_sports_pose_change
    $ voice_if("audio/voice/mao313.ogg")
    mao_name "啊？你再说一遍？"

    show mao handsonhips_upset_2
    with eotw_sports_expression
    $ voice_if("audio/voice/mao314.ogg")
    mao_name "开幕式也得一起看！再赖在这儿我明天就给你报马拉松。"

    pause 0.16
    "她啪地合上我的物理练习册。"

    show mao handsonhips_cheerful_1
    with eotw_sports_expression
    show mao at eotw_sports_lift(520, 1.06)
    $ voice_if("audio/voice/mao315.ogg")
    mao_name "别卷啦，据说我们班今年整了个大活！"

    $ voice_if("audio/voice/cheng371.ogg")
    pro_name "咱们班还能整出啥，估计也没意思。"

    show mao chinpocket_confident_2 at eotw_sports_pose(520) zorder 15
    with eotw_sports_pose_change
    $ voice_if("audio/voice/mao316.ogg")
    mao_name "你没看班级群啊？等他们来了你就知道了。笔先交出来。"

    "她拿走我的笔，塞进自己口袋。"

    show mao chinpocket_happy_1
    with eotw_sports_expression
    "我伸了伸手，她捂住口袋看着我。"

    pause 0.20
    "算了，先陪她下去吧，等下去了再做题也没事。"

    # 集合从同桌的小范围对话转到整个教室。
    window auto hide eotw_sports_screen_out
    scene bg classroom_day at eotw_sports_bg
    with eotw_sports_elapsed
    window auto show eotw_sports_screen_in
    "同学们陆续进班，抱横幅的同学把东西堆在讲台边，还有几个穿班服的人正在互相帮着别号码牌。"

    # 声音和本人一起到场；后面的同学起哄仍来自画外，不冒用固定学生身份。
    show hanfu_dufu at eotw_hanfu_arrive(1000) zorder 15
    pause 0.32
    show hanfu_dufu at eotw_hanfu_class_pose(1000)
    $ voice_if("audio/voice/ban54.ogg")
    banzhang_name "让一让让一让！杜甫来了！"

    "大家朝门口看去，前排先笑出了声。"

    "班长穿着深色汉服，头上绑了块硬纸板，歪着写了两个大字：“杜甫”。"

    # 黑衣同学随班长入班，在旁边等李白；不指定他是哪一位画外起哄者。
    show hanfu_classmate at eotw_hanfu_class_pose(1570, 200) zorder 13
    with eotw_sports_reveal
    studenta_name "哈哈哈哈，班长，你这写的是“肚腑”吧？"

    studentb_name "李白呢？怎么还没来？"

    pause 0.18
    studentc_name "在厕所里沉淀呢。"

    studentb_name "让诗仙快点，诗圣都等半天了。"

    show hanfu_libai at eotw_hanfu_arrive(390, 85, -1) zorder 14
    pause 0.32
    show hanfu_libai at eotw_hanfu_class_pose(390, 85)
    "正说着，“李白”也进来了。牌子比班长的还大，上面还画了个小酒壶。"

    $ voice_if("audio/voice/ban55.ogg")
    banzhang_name "咱们班今年的方阵主题，“诗仙诗圣齐聚高三二班”，怎么样？"

    banzhang_name "不这么写，怎么让咱们穿汉服？我这叫曲线过审。"

    studentd_name "班长，口号想好了没？一会儿过主席台，咱们喊什么？"

    # 举拳正好落在喊口号的兴头上，只轻抬一次，不做循环抖动。
    show hanfu_dufu at eotw_hanfu_class_cheer(1000)
    $ voice_if("audio/voice/ban56.ogg")
    banzhang_name "有了有了，“床前明月光，高考不迷茫”！就喊这个！"

    show hanfu_dufu at eotw_hanfu_class_pose(1000)
    "有人嫌丢人，有人已经跟着念上了。班长举起班牌，催他们出去排队。"

    # 队伍离开后才转向空座位；班长随后问纪明烛的话留在画外。
    hide hanfu_dufu
    hide hanfu_libai
    hide hanfu_classmate
    with eotw_sports_out
    pause 0.24
    "我回头看了一眼，纪明烛的座位还空着。"

    show ji armscrossed_worried_2 at eotw_sports_arrive(1400) zorder 15
    pause 0.38
    show ji at eotw_sports_pose(1400)
    "直到班长喊“集合下楼”，她才从后门进来，怀里抱着一本厚题集。"

    show ji armscrossed_talk_hesitant_2
    with eotw_sports_expression
    $ voice_if("audio/voice/ji281.ogg")
    ji_name "你们先去吧。我有点不舒服，在教室坐一会儿。"

    $ voice_if("audio/voice/ban57.ogg")
    banzhang_name "真不下去？上午方阵和长跑，你都不看了？"

    show ji armscrossed_sigh_1
    with eotw_sports_expression
    $ voice_if("audio/voice/ji282.ogg")
    ji_name "嗯。人多，头疼。我的跳远在下午。"

    # 她只是头痛，仍在主动核对昨晚的约定；这里不使用失去高光的差分。
    show ji armscrossed_worried_2
    with eotw_sports_expression
    show ji at eotw_sports_sit(1400)
    pause 0.26
    show ji at eotw_sports_pose(1400, True)
    "我拿起桌角的纸条，走到她座位旁递给她。"

    show screen eotw_wed_note
    with eotw_sports_screen_in
    "她看了两遍，抬头问我。"
    ji_name "昨晚在宿舍楼下说的那些话，你还记得吗？"

    pause 0.24
    pro_name "记得。我会陪你继续查下去，哪天你没来问，我就主动去找你。"

    show ji armscrossed_talk_calm_1
    with eotw_sports_expression
    ji_name "...嗯，是这些。"

    hide screen eotw_wed_note
    with eotw_sports_screen_out
    show ji armscrossed_neutral_1
    with eotw_sports_expression
    "她把纸条收好，翻开题集。我这才稍稍松了口气。"

    "我把数学练习册抽出来，书包留在座位上。走到门口，又停了停。"

    pause 0.30
    "要不要留下来，陪她坐一会儿？"

    show mao chinpocket_speaking_1 at eotw_sports_arrive(520, -1) zorder 16
    pause 0.38
    show mao at eotw_sports_pose(520)
    $ voice_if("audio/voice/mao317.ogg")
    mao_name "看啥呢，走啦，大家都下去了。"

    # 程溯回头时纪明烛仍在座位上，不提前让她消失。
    show mao at eotw_sports_pull(520)
    pause 0.40
    show mao at eotw_sports_pose(520)
    pause 0.16
    "猫猫拉了拉我的手腕。我回头看向纪明烛，她还低着头翻题集。"
    "我站了片刻，还是跟着猫猫下了楼。"

    window auto hide eotw_sports_screen_out
    hide screen eotw_wed_note
    scene bg playground_day at eotw_sports_bg
    with eotw_sports_scene
    window auto show eotw_sports_screen_in
    "看台上已经吵成一片。广播里的音乐开得很响，旁边的人说话也得扯着嗓子。"

    "跑道另一头，各班还在整队，举着班牌的同学正招呼人站好。"

    "太阳直晒下来，我拿练习册挡着太阳，跟猫猫到看台后排找了两个空位坐下。"

    show mao chinpocket_confident_2 at eotw_sports_pose(520, True) zorder 15
    with eotw_sports_reveal
    $ voice_if("audio/voice/mao318.ogg")
    mao_name "诶诶！我们班的“李白”和“杜甫”来了！"

    # 看台到跑道的视点切换，不把身边的猫猫留在方阵远景里。
    window auto hide eotw_sports_screen_out
    scene bg eotw_sports_track at eotw_sports_bg
    show hanfu_classmate at eotw_hanfu_track_pose(1470, 720, 480) zorder 11
    show hanfu_libai at eotw_hanfu_track_pose(1130, 770, 540) zorder 12
    show hanfu_dufu at eotw_hanfu_track_pose(780, 820, 600) zorder 13
    with eotw_sports_cut
    window auto show eotw_sports_screen_in
    "班长顶着“杜甫”的牌子走在前面，“李白”紧随其后，后排还有白居易、苏轼、王维。"

    "昨天还一起上晚自习，今天一个个都成古人了。"

    studente_name "哈哈哈哈，李白那帽子要掉了！"

    studentf_name "白居易那腰封谁给系的，怎么系成围裙了。"

    window auto hide eotw_sports_screen_out
    scene bg playground_day at eotw_sports_bg
    show mao chinpocket_happy_1 at eotw_sports_pose(520, True) zorder 15
    with eotw_sports_cut
    window auto show eotw_sports_screen_in
    "大家忙着给下面的“诗人”拍照。我把带下来的数学练习册放在腿上，翻到昨晚没看懂的那道题。"

    show mao chinpocket_happy_2
    with eotw_sports_expression
    $ voice_if("audio/voice/mao319.ogg")
    mao_name "你看看，别人来操场看人，我同桌来操场看函数。"

    $ voice_if("audio/voice/cheng372.ogg")
    pro_name "我就看这一题。你先看，有好玩的叫我一声。"

    show mao chinpocket_upset_2
    with eotw_sports_expression
    $ voice_if("audio/voice/mao320.ogg")
    mao_name "不行！班长都扮成这样了，你好歹看他一眼！"

    "猫猫啪地合上练习册。我刚想再翻，她就按住封面，另一只手朝跑道上一指。"

    show mao chinpocket_smug_2
    with eotw_sports_expression
    $ voice_if("audio/voice/mao321.ogg")
    mao_name "你看他们几个那傻样，简直不诗人啊。"

    window auto hide eotw_sports_screen_out
    scene bg eotw_sports_track at eotw_sports_bg
    show hanfu_classmate at eotw_hanfu_track_pose(1470, 720, 480) zorder 11
    show hanfu_libai at eotw_hanfu_track_pose(1130, 770, 540) zorder 12
    show hanfu_dufu at eotw_hanfu_track_pose(780, 820, 600) zorder 13
    with eotw_sports_cut
    window auto show eotw_sports_screen_in
    "我抬头去看。"

    show hanfu_dufu at eotw_hanfu_track_cheer
    "班长正举着班牌，带头喊：“床前明月光，高考不迷茫！”"

    show hanfu_dufu at eotw_hanfu_track_pose(780, 820, 600)
    pause 0.18
    "主席台上的老师正跟着鼓掌，听到那句“高考不迷茫”，也笑着摇了摇头。"

    # 手机动作由原文交代；让她凑到镜头前，不制造不存在的自拍CG。
    window auto hide eotw_sports_screen_out
    scene bg playground_day at eotw_sports_bg
    show mao leanforward_confident_2 at eotw_sports_pose(520, True) zorder 15
    with eotw_sports_cut
    window auto show eotw_sports_screen_in
    "我刚摸到练习册的封面，猫猫就凑了过来，把手机举到我们面前。"

    show mao leanforward_happy_4
    with eotw_sports_shutter
    "“咔嚓。”"

    show mao chinpocket_happy_1 at eotw_sports_pose(520, True) zorder 15
    with eotw_sports_pose_change
    "我还没来得及躲，她已经把手机收回去了。"

    $ voice_if("audio/voice/cheng373.ogg")
    pro_name "...拍之前倒是说一声啊。"

    show mao chinpocket_confident_2
    with eotw_sports_expression
    $ voice_if("audio/voice/mao322.ogg")
    mao_name "提前说了那你不就躲了嘛？"
    mao_name "好不容易逮着你抬头，当然得拍下来。"

    $ voice_if("audio/voice/cheng374.ogg")
    pro_name "删了，太尴尬了。"

    show mao chinpocket_smug_2
    with eotw_sports_expression
    $ voice_if("audio/voice/mao323.ogg")
    mao_name "不删！我这张笑得多好看。"

    mao_name "你要嫌自己没拍好，等会儿再拍一张嘛。"

    show mao chinpocket_happy_1
    with eotw_sports_expression
    "我刚伸手去拿手机，她就把手举高了。"

    show zhu wavehip_cheerful_2 at eotw_sports_arrive(1400) zorder 16
    pause 0.38
    show zhu at eotw_sports_pose(1400)
    $ voice_if("audio/voice/zhu74.ogg")
    zhu_name "哎呀呀，你俩抢什么呢？让我也看看！"

    "朱小悠胸前别着号码牌，头发用发带扎了起来，凑过去看猫猫的手机。"

    show zhu wavehip_teasing_1
    with eotw_sports_expression
    $ voice_if("audio/voice/zhu75.ogg")
    zhu_name "哇，这张好。猫猫笑得多开心，人机哥还在旁边装没看见镜头。"

    $ voice_if("audio/voice/cheng375.ogg")
    pro_name "你们是来看比赛还是来损我的？"

    show zhu wavehip_cheerful_2
    with eotw_sports_expression
    $ voice_if("audio/voice/zhu76.ogg")
    zhu_name "来来来，再拍一张！长跑前让我沾点学霸的运气。"

    # 正文明确挤到一起才靠近，保持原有大小，不把靠近做成突然放大。
    show mao leanforward_confident_2 at eotw_sports_pose(520, True) zorder 15
    with eotw_sports_pose_change
    show mao at eotw_sports_photo_move(520, 640, True)
    show zhu at eotw_sports_photo_move(1400, 1180)
    pause 0.40
    show mao at eotw_sports_pose(640, True)
    show zhu at eotw_sports_pose(1180)
    "她俯身凑到我们中间，把我和猫猫往身边拽了拽。猫猫重新举起手机。"

    show mao leanforward_happy_4
    show zhu wavehip_wink_happy_1
    with eotw_sports_shutter
    "“咔嚓。”"

    # 合照结束切回看台普通构图；朱小悠仍站着，衔接下一条检录广播。
    window auto hide eotw_sports_screen_out
    scene bg playground_day at eotw_sports_bg
    show mao chinpocket_happy_1 at eotw_sports_pose(520, True) zorder 15
    show zhu wavehip_happy_2 at eotw_sports_pose(1400) zorder 16
    with eotw_sports_cut
    window auto show eotw_sports_screen_in
    "广播正好放到《阳光总在风雨后》的副歌。年年都是这首。"

    # 本段在检录广播前交接，恢复公共音量；下一段延续看台标准站位。
    # 承接合照后的真实站位，广播响起时不让人物重新进场。
    show bg at eotw_race_bg
    show mao at eotw_race_pose(520, True)
    show zhu at eotw_race_pose(1400)
    broadcast_name "请参加高中女子长跑项目的选手到检录处集合，请参加高中女子长跑项目的选手到检录处集合..."

    show zhu wavehip_surprised_3
    with eotw_race_expression
    $ voice_if("audio/voice/zhu77.ogg")
    zhu_name "哎呀，该我上场了。"

    show zhu wavehip_cheerful_2
    with eotw_race_expression
    $ voice_if("audio/voice/zhu78.ogg")
    zhu_name "人机哥哥，猫猫，你们要给我加油啊！"

    show mao leanforward_confident_2 at eotw_race_pose(520, True) zorder 15
    with eotw_race_pose_change
    $ voice_if("audio/voice/mao324.ogg")
    mao_name "放心吧，我这嗓门保证让所有人都能听见！"

    "我朝自己班的同学看了一眼。待会儿给别班的人喊得太起劲，会不会挨白眼？"

    hide zhu
    with eotw_race_out
    "过了一会儿，朱小悠已经站在起点的队伍里，低头理着胸前的号码牌。"

    show mao chinpocket_happy_2 at eotw_race_pose(520, True) zorder 15
    with eotw_race_pose_change
    $ voice_if("audio/voice/mao325.ogg")
    mao_name "憨子憨子，你说小悠今天能跑第几？"

    $ voice_if("audio/voice/cheng376.ogg")
    pro_name "她认真跑起来，你都不好追吧。我猜前十。"

    show mao chinpocket_confident_2
    with eotw_race_expression
    $ voice_if("audio/voice/mao326.ogg")
    mao_name "就怕她一出发就瞎冲。等跑到咱们这儿，肯定还要招手。"

    $ voice_if("audio/voice/cheng377.ogg")
    pro_name "...好像也没毛病。"

    window auto hide eotw_race_screen_out
    scene bg eotw_sports_track at eotw_race_bg

    with eotw_race_cut
    pause 0.20
    window auto show eotw_race_screen_in
    broadcast_name "各就各位！"

    # 起跑给一个短促的视点推进，枪声仍由原文交代。
    show bg at eotw_race_follow
    pause 0.64
    show bg at eotw_race_track_hold
    "枪声一响，选手们一齐冲了出去。"

    "朱小悠冲进了最前面那一拨，手臂甩得很用力。"

    "跑过看台时，她还扭头朝这边喊了声“天下无双”。"

    window auto hide eotw_race_screen_out
    scene bg playground_day at eotw_race_bg
    show mao leanforward_happy_4 at eotw_race_pose(520, True) zorder 15
    with eotw_race_cut
    show mao at eotw_race_cheer(520)
    pause 0.32
    show mao at eotw_race_pose(520, True)
    window auto show eotw_race_screen_in
    $ voice_if("audio/voice/mao327.ogg")
    mao_name "小悠加油！让他们看看我们的羁绊哈哈哈哈哈哈！"

    show mao leanforward_awkward_2
    with eotw_race_expression
    "她这一嗓子喊出去，旁边几排人都转过头来。"
    "我把练习册竖起来，挡住半张脸。"

    window auto hide eotw_race_screen_out
    scene bg eotw_sports_track at eotw_race_bg

    with eotw_race_lap
    window auto show eotw_race_screen_in
    "第一圈结束，朱小悠渐渐落到了队伍中间，也不再喊了。"

    "第二圈经过我们这里，她倒还有空扭头做个鬼脸。"

    window auto hide eotw_race_screen_out
    scene bg playground_day at eotw_race_bg
    show mao leanforward_confident_2 at eotw_race_pose(520, True) zorder 15
    with eotw_race_cut

    window auto show eotw_race_screen_in
    $ voice_if("audio/voice/mao328.ogg")
    mao_name "加油啊！跑完我给你买奶茶！"

    window auto hide eotw_race_screen_out
    scene bg eotw_sports_track at eotw_race_bg

    with eotw_race_cut

    window auto show eotw_race_screen_in
    "她朝这边看了一眼，又往前追。"

    show bg at eotw_race_follow
    pause 0.64
    show bg at eotw_race_track_hold
    "到了最后一段，朱小悠咬着牙，超过了身前的一个人。"

    "我看了眼计时牌。照这个速度，她的成绩应该不差。"

    "不过，后面还有几组，能不能进前十还得等总成绩出来。"

    pause 0.24
    "朱小悠冲过终点，又往前跑了几步。"
    "刚慢下来，她就踉跄了一下，旁边的裁判连忙伸手扶住她的胳膊。"

    # 比赛完回到看台：先喘一口气，再抬起得意的脸说成绩。
    window auto hide eotw_race_screen_out
    scene bg playground_day at eotw_race_bg
    show mao chinpocket_confident_2 at eotw_race_pose(520, True) zorder 15
    with eotw_race_cut
    show zhu handonhip_sigh_1 at eotw_race_arrive(1400) zorder 16
    pause 0.36
    show zhu at eotw_race_pose(1400)
    pause 0.24
    show zhu handonhip_defiant_4
    with eotw_race_expression
    window auto show eotw_race_screen_in
    $ voice_if("audio/voice/zhu79.ogg")
    zhu_name "呼...咳咳。看到了没！本小姐，这一组稳稳前五！"

    show mao chinpocket_smug_2
    with eotw_race_expression
    $ voice_if("audio/voice/mao329.ogg")
    mao_name "好耶，没拿第一！不然又得听你吹一天。"

    show zhu handonhip_complain_3
    with eotw_race_expression
    $ voice_if("audio/voice/zhu80.ogg")
    zhu_name "啊？你小子，盼着我输是吧？"

    $ voice_if("audio/voice/cheng378.ogg")
    pro_name "还有力气跟她吵，看来没累坏。"

    show zhu handonhip_happy_1
    with eotw_race_expression
    "朱小悠向我吐了下舌头。"

    show zhu handonhip_defiant_4
    with eotw_race_expression
    $ voice_if("audio/voice/zhu81.ogg")
    zhu_name "人机哥哥，如何评价本小姐的英姿？"

    $ voice_if("audio/voice/cheng379.ogg")
    pro_name "强强强。你不是别的班的吗，怎么我们喊得比你们班还卖力？"

    show zhu handonhip_confident_1
    with eotw_race_expression
    $ voice_if("audio/voice/zhu82.ogg")
    zhu_name "嘻嘻，我可是二班荣誉成员呢。"

    show mao leanforward_awkward_2 at eotw_race_pose(520, True) zorder 15
    with eotw_race_pose_change
    $ voice_if("audio/voice/mao330.ogg")
    mao_name "溜了溜了，晒死我了，去食堂。"

    show zhu handonhip_happy_1
    with eotw_race_expression
    $ voice_if("audio/voice/zhu83.ogg")
    zhu_name "走走走，我饿了。"

    $ voice_if("audio/voice/cheng380.ogg")
    pro_name "正好也是饭点，我也有点饿了。"

    window auto hide eotw_race_screen_out
    scene bg road_day at eotw_race_bg

    with eotw_race_scene
    # 原文仍在食堂门外路上，使用校内庭院，不提前进入餐厅。
    window auto show eotw_race_screen_in
    "我们跟着人流往食堂走，快到门口时，已经听不清操场的广播。"

    "猫猫催着我们快点，朱小悠说跑成这样，得多吃个鸡腿。我也盘算起中午吃什么来。"


    window auto hide eotw_race_screen_out
    scene bg playground_day at eotw_race_bg

    with eotw_race_elapsed
    window auto show eotw_race_screen_in
    "吃完饭，我拿着食堂买的冰豆浆，和猫猫、朱小悠回到看台。"
    "跳远区已经开始比赛，广播还在补报上午长跑的成绩。"


    show mao chinpocket_happy_1 at eotw_race_pose(520, True) zorder 15
    show zhu handonhip_happy_1 at eotw_race_pose(1400, True) zorder 16
    with eotw_race_reveal
    "刚坐下，她们又说起上午的比赛。"

    show mao leanforward_happy_4 at eotw_race_pose(520, True) zorder 15
    with eotw_race_pose_change
    show mao at eotw_race_chuckle(520)
    pause 0.34
    show mao at eotw_race_pose(520, True)
    $ voice_if("audio/voice/mao331.ogg")
    mao_name "你上午冲线时那表情，跟戴了痛苦面具一样，笑死我了。"

    show zhu handonhip_complain_1
    with eotw_race_expression
    $ voice_if("audio/voice/zhu84.ogg")
    zhu_name "可恶啊，居然被发现了，惹啊！阿玛特拉斯！"

    $ voice_if("audio/voice/mao332.ogg")
    mao_name "哈哈哈哈哈哈哈哈哈，这下我一点也不紧张了。"

    show zhu handonhip_laugh_2
    with eotw_race_expression
    $ voice_if("audio/voice/zhu85.ogg")
    zhu_name "你就笑吧，等下午跑完，我看你的表情能比我好到哪儿去。"

    window auto hide eotw_race_screen_out
    scene bg playground_day at eotw_race_bg

    with eotw_race_cut
    # 视线离开身旁的笑闹，转向比赛区；不提前插入后面的伤口CG。
    window auto show eotw_race_screen_in
    "她们笑得停不下来。我喝了口豆浆，冰得牙疼，转头看向跳远区。"

    "沙坑旁的裁判正在整平沙面，刚比完的一组选手陆续离开。"

    pause 0.20
    "纪明烛也在人群里，已经离开跳远区，正往教学楼走。"

    pause 0.22
    "她走了几步就慢下来，一条腿像是不太敢使劲。"

    "我把豆浆往脚边一搁，站了起来。"
    "先去看看吧。"

    show mao leanforward_confident_2 at eotw_race_pose(520, True) zorder 15
    show zhu handonhip_happy_1 at eotw_race_pose(1400, True) zorder 16
    with eotw_race_reveal
    $ voice_if("audio/voice/cheng381.ogg")
    pro_name "猫猫，我回教学楼拿个东西，一会儿就回来。"

    show mao leanforward_protest_1
    with eotw_race_expression
    $ voice_if("audio/voice/mao333.ogg")
    mao_name "啊？这会儿你还惦记学习用品？"

    $ voice_if("audio/voice/cheng382.ogg")
    pro_name "不是书，昨天准备的几样东西。"

    show mao chinpocket_upset_2 at eotw_race_pose(520, True) zorder 15
    with eotw_race_pose_change
    $ voice_if("audio/voice/mao334.ogg")
    mao_name "行行行，快去快回。"
    mao_name "等会儿400米你要是不在现场给我喊加油就咬死你。"

    window auto hide eotw_race_screen_out
    scene bg road_day at eotw_race_bg

    with eotw_race_cut
    window auto show eotw_race_screen_in
    "我从看台边挤出去，往教学楼赶。"

    pause 0.18
    "她像是想快点回去，可走不了几步就会停一下。我加快了脚步。"

    # 本段在走廊问伤前交接，恢复公共音量；沿用原有转场与下一段音乐。
    # 从操场追到走廊：先看见她扶墙停着，不再重复一段横向进场。
    window auto hide eotw_bandage_screen_out
    scene bg corridor_day at eotw_bandage_bg
    show ji lookback_worried_2 at eotw_bandage_pose() zorder 16
    with eotw_bandage_scene
    window auto show eotw_bandage_screen_in
    "到走廊时，她正扶着墙。我追上去，叫了她一声。"

    $ voice_if("audio/voice/cheng383.ogg")
    pro_name "你腿怎么了？刚才就看你一瘸一拐的。"

    pause 0.18
    $ voice_if("audio/voice/ji283.ogg")
    ji_name "..."

    show ji lookback_hesitant_2
    with eotw_bandage_expression
    ji_name "离开操场的时候踩到沙子，滑了一下。就擦破点皮。"

    show ji lookback_worried_1
    with eotw_bandage_expression
    pause 0.18
    "她说完还想往前走，膝盖一弯，却吸了口气。"

    $ voice_if("audio/voice/cheng384.ogg")
    pro_name "一起回教室吧，先把伤口处理一下。"

    show ji lookback_hesitant_2
    with eotw_bandage_expression
    $ voice_if("audio/voice/ji284.ogg")
    ji_name "不用，我自己..."

    show ji lookback_worried_1
    with eotw_bandage_expression
    show ji at eotw_bandage_unsteady()
    pause 0.36
    show ji at eotw_bandage_pose()
    "她话说到一半，脚下一软，扶住了墙。"

    $ voice_if("audio/voice/cheng385.ogg")
    pro_name "你先别急着走。"

    pro_name "创可贴就在我书包里，先看看伤口。"

    show ji lookback_worried_2
    with eotw_bandage_expression
    pause 0.22
    "她扶着墙站了一会儿，终于没再推辞。"

    show ji lookback_hesitant_2
    with eotw_bandage_expression
    $ voice_if("audio/voice/ji285.ogg")
    ji_name "...好吧。"

    window auto hide eotw_bandage_screen_out
    scene bg classroom_day at eotw_bandage_bg
    with eotw_bandage_scene
    window auto show eotw_bandage_screen_in
    "教室里没有其他人，窗外还能听见操场上的广播。"
    "我让她先坐下，回自己座位拿了书包。"

    show ji chinside_worried_2 at eotw_bandage_pose(1400, True) zorder 16
    with eotw_bandage_reveal
    "她坐在我前排的椅子上，受伤的那条腿往前伸着。"

    $ voice_if("audio/voice/cheng386.ogg")
    pro_name "伤在膝盖？你把裤腿卷起来，我看看。"

    show ji chinside_talk_worried_1
    with eotw_bandage_expression
    pause 0.16
    $ voice_if("audio/voice/ji286.ogg")
    ji_name "等一下。"

    # CG覆盖整个照顾过程，换图只改嘴型，不对长袜或膝盖另做局部放大。
    window auto hide eotw_bandage_screen_out
    scene cg 0905ming2 at eotw_bandage_cg
    with eotw_bandage_cg_reveal
    pause 0.24
    window auto show eotw_bandage_screen_in
    "她抓住裤腿，停了片刻，才慢慢往上卷。"

    "里面还有一层黑色长袜。她把裤腿卷过膝盖，捏着袜口往下拉了拉。"

    pause 0.20
    "我没想到她还穿着长袜，一时愣了神。"

    "她平时总把校服外套拉得严严实实，我从没留意过里面穿什么。"

    show cg 0905ming1 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    $ voice_if("audio/voice/ji287.ogg")
    ji_name "...看够了吗？"

    show cg 0905ming2 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    "我赶紧移开视线，低头去翻书包。"

    $ voice_if("audio/voice/cheng387.ogg")
    pro_name "我、我只是想看伤口..."

    show cg 0905ming1 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    $ voice_if("audio/voice/ji288.ogg")
    ji_name "怎么，没见过？我就想穿自己喜欢的衣服。"

    ji_name "没什么错吧。"

    show cg 0905ming2 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    "她继续把袜口往下拉，露出膝盖上擦破的一小块皮肤。"

    pause 0.16
    "布料碰到伤口边缘，她的手停了一下。"

    $ voice_if("audio/voice/cheng388.ogg")
    pro_name "没，我没说不行。你先别动。"

    "我从书包里拿出纸巾、一管药膏和几片创可贴。"


    show cg 0905ming1 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    $ voice_if("audio/voice/ji289.ogg")
    ji_name "你随身带这些东西？"

    $ voice_if("audio/voice/cheng389.ogg")
    pro_name "本来是想给猫猫用的...她总是乱跑。"

    show cg 0905ming2 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    pause 0.20
    "她“哦”了一声，没再说话。"

    pause 0.24
    "纸巾刚碰到伤口，她就抓紧了椅沿。"
    "我放轻动作，抹好药膏收回手，她才慢慢松了劲。"

    "过了一会儿，她低头笑了一下。"

    show cg 0905ming1 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    $ voice_if("audio/voice/ji290.ogg")
    ji_name "照顾人倒挺熟练，刚才怎么还慌成那样？"

    $ voice_if("audio/voice/cheng390.ogg")
    pro_name "啊？"

    $ voice_if("audio/voice/ji291.ogg")
    ji_name "没什么。"

    show cg 0905ming2 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    "我把创可贴贴好，按住两边。她试着弯了弯腿。"

    show cg 0905ming1 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    $ voice_if("audio/voice/ji292.ogg")
    ji_name "行了，就这样吧。"

    # 开始放下裤腿时退CG，避免画面仍卷着裤腿；回立绘时她尚未起身。
    window auto hide eotw_bandage_screen_out
    scene bg classroom_day at eotw_bandage_bg
    show ji chinside_happy_1 at eotw_bandage_pose(1400, True) zorder 16
    with eotw_bandage_cg_out
    window auto show eotw_bandage_screen_in
    "她把裤腿放下来，抚平了膝盖处的褶皱。"


    pause 0.18
    "我还蹲在椅子边，把拆下的包装拢到手心。正要起身，她又开口了。"

    show ji chinside_talk_serious_1
    with eotw_bandage_expression
    $ voice_if("audio/voice/ji293.ogg")
    ji_name "刚才的事，还有我穿的这个。"

    "她用下巴点了点自己的膝盖。"

    $ voice_if("audio/voice/ji294.ogg")
    ji_name "只能你知道。传出去的话..."

    show ji chinside_neutral_1
    with eotw_bandage_expression
    pause 0.20
    "她瞥了眼门口，把声音压低了些。"

    show ji chinside_teasing_1
    with eotw_bandage_expression
    $ voice_if("audio/voice/ji295.ogg")
    ji_name "那我就知道是谁说的了，对吧？"

    $ voice_if("audio/voice/cheng391.ogg")
    pro_name "知道了，我不跟别人说。"

    show ji chinside_talk_closed_smile_1
    with eotw_bandage_expression
    $ voice_if("audio/voice/ji296.ogg")
    ji_name "这还差不多。"

    show ji chinside_happy_1
    with eotw_bandage_expression
    show ji at eotw_bandage_stand()
    pause 0.36
    show ji at eotw_bandage_pose()
    "她撑着椅沿站起来，试着走了两步，伤着的那条腿还不太敢弯。"

    show ji chinside_teasing_1
    with eotw_bandage_expression
    $ voice_if("audio/voice/ji297.ogg")
    ji_name "你不是要回操场吗？再不去的话你同桌就该来了。"

    $ voice_if("audio/voice/cheng392.ogg")
    pro_name "也是...那你慢点走。"

    show ji chinside_talk_closed_smile_1
    with eotw_bandage_expression
    $ voice_if("audio/voice/ji298.ogg")
    ji_name "嗯。"

    # 她回座，视点随主角收东西离开；近处立绘淡去，不再闪回旧的站姿。
    hide ji
    with eotw_bandage_out
    pause 0.12
    "等我收好桌上的东西，她已经坐回原位，低头看起了题集。"
    "我没再打扰她，放轻脚步出了教室。"

    # 本段在回操场前交接；近处立绘已退场，恢复公共音量。
    # 从空教室回到操场，先留出一拍找人的空景。
    window auto hide eotw_incident_screen_out
    scene bg playground_day at eotw_incident_bg
    with eotw_incident_scene
    window auto show eotw_incident_screen_in
    "回到操场，广播里正喊四百米的选手集合。"
    "我绕过挤在跑道边的人，正想找找猫猫在哪儿。"



    show mao leanforward_confident_2 at eotw_incident_pose(520) zorder 16
    with eotw_incident_reveal
    show mao at eotw_incident_lift
    pause 0.30
    show mao at eotw_incident_pose(520)
    $ voice_if("audio/voice/mao335.ogg")
    mao_name "憨子！！"

    "她在不远处冲我挥手，旁边几个人也被这一嗓子喊得转过头来。"
    "见我往那边走，她便收回手，弯下腰继续压腿。"

  

    show zhu handonhip_questioning_1 at eotw_incident_pose(1400) zorder 16
    with eotw_incident_reveal
    $ voice_if("audio/voice/zhu86.ogg")
    zhu_name "你跑哪儿去了，怎么这么久才回来？"

    show zhu handonhip_confident_1
    with eotw_incident_expression
    $ voice_if("audio/voice/zhu87.ogg")
    zhu_name "人机哥哥你要是临阵脱逃，我就把你的黑照公开处刑。"

    # 手机递近时落到小悠一人；没有午睡照CG，不借用别人的睡觉CG。
    hide mao
    show zhu wavehip_wink_teasing_1 at eotw_incident_pose(1400)
    with eotw_incident_pose_change
    "朱小悠把手机往我眼前一递，是高一跟她同班时拍的午睡照。"

    "照片里的我趴在课桌上，嘴张着不说，校服领口还湿了一小块。"

    pause 0.20
    "...我睡觉就这德行？"

    $ voice_if("audio/voice/cheng393.ogg")
    pro_name "不是，你怎么还留着这个？"

    show zhu wavehip_confident_1
    with eotw_incident_expression
    $ voice_if("audio/voice/cheng394.ogg")
    pro_name "等会儿给我删了。"

    window auto hide eotw_incident_screen_out
    hide zhu
    with eotw_incident_out
    pause 0.16
    window auto show eotw_incident_screen_in
    "我走到猫猫面前。她蹲下把鞋带重新系紧，又用力扯了扯。"

    show mao chinpocket_happy_2 at eotw_incident_pose(520) zorder 16
    show zhu handonhip_smug_1 at eotw_incident_pose(1400) zorder 16
    with eotw_incident_reveal
    "离起跑不到十分钟，她还在跟朱小悠说笑。"

    $ voice_if("audio/voice/cheng395.ogg")
    pro_name "腿怎么样？"

    $ voice_if("audio/voice/mao336.ogg")
    mao_name "完全没问题！刚才活动完感觉更有劲了。"

    show mao chinpocket_confident_2
    with eotw_incident_expression
    $ voice_if("audio/voice/mao337.ogg")
    mao_name "放心，我今天可是Running Woman！"

    $ voice_if("audio/voice/cheng396.ogg")
    pro_name "前面别冲太猛，留点力气。疼了就停，别硬撑。"

    show mao chinpocket_smug_2
    with eotw_incident_expression
    $ voice_if("audio/voice/mao338.ogg")
    mao_name "遵循军师教诲！"

    show mao at eotw_incident_nod
    pause 0.28
    show mao at eotw_incident_pose(520)
    "她学着我一本正经地点头。"

    pause 0.20
    broadcast_name "请参加女子四百米跑的运动员到检录处集合，请参加女子四百米跑的运动员到检录处集合..."

    show mao chinpocket_happy_1
    with eotw_incident_expression
    "几个女生陆续往检录处走。猫猫拉了拉裤腿，朝我比了个OK。"

    show mao chinpocket_happy_2
    with eotw_incident_expression
    $ voice_if("audio/voice/mao339.ogg")
    mao_name "我去了哈。"

    show mao chinpocket_upset_2
    with eotw_incident_expression
    $ voice_if("audio/voice/mao340.ogg")
    mao_name "憨子，等会你要是敢不喊加油，我就让小悠把你黑历史写成长篇小说发到班级群里。"

    $ voice_if("audio/voice/cheng397.ogg")
    pro_name "我哪敢不喊啊。你就放心跑吧。"

    show mao chinpocket_smug_2
    show zhu handonhip_smirk_1
    with eotw_incident_expression
    pro_name "照片今天必须删。还有，小悠怎么连我们班群都混进去了？"

    hide mao
    with eotw_incident_out
    "我还等着她回答，她倒笑着朝我摆了摆手，转身就往检录处跑。"

    # 进入比赛视角后不再把近处站姿当成跑动的选手。
    window auto hide eotw_incident_screen_out
    scene bg eotw_sports_track at eotw_incident_bg
    with eotw_incident_elapsed
    window auto show eotw_incident_screen_in
    "没办法，我和朱小悠回到看台。过了几分钟，选手们陆续走上跑道。"

    "猫猫在第三道站定，回头朝看台这边找我们，随后远远地挥了两下。"

    

    

    pause 0.22
    $ voice_if("audio/voice/cheng398.ogg")
    pro_name "..."

    "我朝她竖起了大拇指。"

    pause 0.30
    "裁判举起发令枪，我不由得往前探了探身子盯着第三道。"

    show bg at eotw_incident_start_follow
    pause 0.55
    show bg at eotw_incident_follow()
    "枪响了。猫猫双脚一蹬，冲了出去。"

    $ voice_if("audio/voice/cheng399.ogg")
    pro_name "猫猫，加油！就这样保持住节奏！"

    "她起跑很快，出弯时已经稍稍领先。"

    "我扶着看台的栏杆，目光一直追着她。"

    show bg at eotw_incident_finish_follow
    pause 0.42
    show bg at eotw_incident_finish()
    "到最后一段，猫猫还在前面。"

    "我盯着她，只盼她能一直领先到终点。"

    "她已经开始加速。四道的女生却突然追了上来。"

    pause 0.22
    "那人的步子大得奇怪，上身几乎不动，脚刚落地，人就往前滑出一截。"

    studentjia_name "哎等会儿，她怎么..."

    studentyi_name "这速度离谱吧？！"

    "四道的女生很快追平猫猫，几步就冲到了她前面。"

    $ voice_if("audio/voice/cheng400.ogg")
    pro_name "稳住，猫猫！看前面，别乱了节奏！"

    # 保留原稿在这里换到bgm4的音乐转折。
    "猫猫还在追，距离却越拉越大。"

    "四道的女生先冲过终点，猫猫随后也冲了过去，拿了第二。"

    pause 0.20
    "我沿着看台的台阶往下走，想着该怎么安慰她。"

    pause 0.26
    # 第一轮第四道选手：只在冲线后停下时展示站姿。
    show eotw_race_runner at eotw_npc_track_pose(1460, 820, 620) zorder 6
    with eotw_incident_reveal
    "四道的女生停在终点外，低着头喘气。"

    show eotw_incident_light at eotw_incident_glow(0.12) zorder 8
    with eotw_incident_light_change
    pause 0.16
    "她背上忽然亮了一下。"

    # 起火先落到光和音乐的突然收缩，不连续白闪、不先抖对白框。
    hide eotw_race_runner
    show bg at eotw_incident_cold
    show eotw_incident_light at eotw_incident_glow(0.30) zorder 8
    with eotw_incident_light_change
    pause 0.24
    "“噗”的一声，一团火从她背上蹿了起来。"

    "蓝白色的。看不见引火的东西，倒像是从她身体里面冒出来的。"

    pause 0.24
    "我停住了，手还搭在栏杆上。"

    "刚才还好好站着的人，怎么就烧起来了？"

    studentbing_name "着、着火了！！"

    studentding_name "救命啊！水！快拿水来！"

    studentwu_name "怎么会着火？刚才还没有啊！"

    pause 0.12
    "终点旁的人猛地往后退，有人撞翻了裁判桌边的椅子。"

    "几个老师逆着人群往前跑，尖叫声还没停。"

    teacher_name "让开！起来让我过去！"

    show bg at eotw_incident_jostle
    pause 0.30
    show bg at eotw_incident_cold
    "后面又有人挤下来，撞了我一下。我抓紧栏杆，腿却使不上劲。"

    pause 0.18
    "胃里一阵翻腾。我咽了两下，才没吐出来。"

    show eotw_incident_light at eotw_incident_glow(0.09)
    show eotw_incident_mist at eotw_incident_haze zorder 9
    with eotw_incident_cut
    "保安提着灭火器跑来，白雾罩住了那个女生。"

    show eotw_incident_light at eotw_incident_glow(0.32) zorder 10
    with eotw_incident_light_change
    "可雾还没散，里面又透出蓝白色的火。"

    pause 0.26
    "她在叫。隔着这么多人，我还是听得见。"

    show bg at eotw_incident_jostle
    pause 0.30
    show bg at eotw_incident_cold
    "我松开栏杆，往前迈了一步，立刻又被退回来的人推开。"

    # 找到她之后，视线转到近处；背景残留的微光仍在。
    hide eotw_incident_mist
    show eotw_incident_light at eotw_incident_glow(0.15) zorder 8
    show mao leanforward_panic_1 at eotw_incident_mao_arrive zorder 16
    pause 0.38
    show mao at eotw_incident_pose(1320, True)
    "我踮起脚，终于在人群里看见猫猫的号码牌。她正朝看台这边走来。"

    mao_name "..."

    show mao leanforward_worried_1
    with eotw_incident_expression
    pause 0.20
    "猫猫脸上一点血色也没有，嘴张着，没说出话。"

    show mao at eotw_incident_tremble
    pause 0.26
    show mao at eotw_incident_pose(1320, True)
    "我抓住她的胳膊。她在抖，我的手也抖得厉害。"

    pro_name "没事，没事..."

    "我只会反复说这两个字，拉着她往后退。"

    pause 0.24
    "广播还在响，我却听不清里面喊什么。"

    show eotw_incident_eye at eotw_incident_eye_close zorder 90
    show layer master at eotw_incident_faint
    pause 0.65
    "眼前的人影晃了起来。我想抓紧猫猫的胳膊，手上却渐渐使不出力气。"

    "她转过头看我，脸上还是刚才那副惊恐的表情。"

    show eotw_incident_light at eotw_incident_glow(0.24) zorder 8
    with eotw_incident_light_change
    pause 0.24
    "那团蓝白色的火还亮着。"

    # scene清除人物、光、白雾、暗角；同时复位master，避免失焦带进下一次清晨。
    window auto hide eotw_incident_screen_out
    scene black
    show layer master at eotw_incident_layer_reset
    with eotw_incident_black
    window auto show eotw_incident_screen_in
    "随后，我什么也看不见了。"

    # 跨入原闹钟/轮回段时恢复公共音量；原bgm4继续，后续切曲照旧。
    

    # 事故后先看回同一处宿舍天花板；短暂失焦仅作用于背景。
    window auto hide eotw_repeat_morning_screen_out
    $ bgm_if("audio/bgm/第一刻.ogg")
    scene bg eotw_rooms_dorm_ceiling_day at eotw_repeat_morning_waking
    with eotw_repeat_morning_wake_in
    show bg at eotw_sports_bg
    window auto show eotw_repeat_morning_screen_in
    "闹钟响了。我睁开眼，看见了宿舍天花板上那道熟悉的裂纹。"

    $ mark_main_time(8)
    jump main_0905re
label main_0905re:
    $ day_label = "{s}9月5日{/s}"
    show screen date_badge
    scene bg dorm_day at eotw_sports_bg
    with eotw_repeat_morning_expression
    pause 0.20
    "..."

    show screen eotw_repeat_morning_date
    with eotw_repeat_morning_screen_in
    "手机上是6:39，星期五，9月5日。"

    "我把日期看了两遍，手还按在屏幕上。"

    hide screen eotw_repeat_morning_date
    with eotw_repeat_morning_screen_out
    "刚才明明还在操场。那个女生身上的火、灭火器喷出来的白雾，我都记得。"

    "怎么又回来了？"

    "我坐在床沿，张了张嘴，没骂出声。"

    pause 0.18
    "纪明烛。"

    "她说过，重来以后尽量照着上一次过，先别乱动。"

    "我得先去找她。"

    # 下楼的动作留在短黑场内；不借学校走廊冒充宿舍楼梯。
    window auto hide eotw_repeat_morning_screen_out
    scene black
    with eotw_repeat_morning_scene
    window auto show eotw_repeat_morning_screen_in
    "我背起书包下楼。"

    "下楼时，我特意看了一眼台阶上掉漆的地方。"

    "还是那个样子。我加快了脚步。"

    window auto hide eotw_repeat_morning_screen_out
    scene bg classroom_day at eotw_sports_bg
    with eotw_repeat_morning_scene
    pause 0.20
    window auto show eotw_repeat_morning_screen_in
    "教室里没人，我又是第一个到的。"

    "我坐下来，翻开习题册，却一直盯着门口。"

    "那道题上一次就没看懂。现在更看不进去。"

    # 保留原本此处切入bgm3；门响由原文承担，全景留到纪明烛出现。
    pause 0.12
    "砰的一声，教室门被推开。"

    "我从座位上站了起来。"

    show ji chinfront_surprised_1 at eotw_repeat_morning_pose(1400) zorder 16
    with eotw_repeat_morning_reveal
    "纪明烛站在门口，领口歪着，几缕头发贴在脸上。"

    show ji chinfront_sigh_2
    with eotw_repeat_morning_expression
    show ji at eotw_repeat_morning_breath
    pause 0.52
    show ji at eotw_repeat_morning_pose(1400)
    "她看见我，扶着门框喘了好几口气，才往里走。"

    show ji chinfront_upset_3
    with eotw_repeat_morning_expression
    $ voice_if("audio/voice/ji299.ogg")
    ji_name "你...！"

    "她只喊出一个字，后面的话没接上。"

    $ voice_if("audio/voice/cheng402.ogg")
    pro_name "..."

    # 只有真实走到桌边时移动；随后换表情与动作都留在1280。
    show ji chinfront_questioning_2
    with eotw_repeat_morning_expression
    show ji at eotw_repeat_morning_approach
    pause 0.42
    show ji at eotw_repeat_morning_pose(1280)
    "她走到桌边，说自己梦见了一个人，觉得很熟悉，却想不起名字。"

    "“就是你。”她盯着我，却叫不出我的名字。"

    show ji chinfront_worried_3
    with eotw_repeat_morning_expression
    pause 0.18
    "她又忘了。"

    "操场上起火的那一幕，我还记得清清楚楚。她却连我的名字也想不起来了。"

    "这次又是什么触发了轮回？那个着火的女生？"

    "先把话说清楚。她现在比我还慌。"

    $ voice_if("audio/voice/cheng403.ogg")
    pro_name "我叫程溯。我们认识，只是你又忘了。"

    $ voice_if("audio/voice/cheng404.ogg")
    pro_name "你先坐，缓一缓。我慢慢说。"

    # 抱住双臂坐稳，只换一次身体动作；坐姿尺度与前面的场景相同。
    show ji armscrossed_worried_1 at eotw_repeat_morning_pose(1280)
    with eotw_repeat_morning_pose_change
    show ji at eotw_repeat_morning_sit
    pause 0.28
    show ji at eotw_repeat_morning_pose(1280, True)
    "我从我们认识那天讲起，说到她忘掉的调查、每天核对的暗号，最后是刚才的运动会。"

    "说到WNRE，她摇了摇头。"

    show ji at eotw_repeat_morning_tremble
    pause 0.36
    show ji at eotw_repeat_morning_pose(1280, True)
    "她的肩膀一直在抖。我放慢语速，讲几句就停一下。"

    show ji armscrossed_talk_hesitant_1
    with eotw_repeat_morning_expression
    "她抬起头，开始问起那场事故。"

    "我把起火前后的经过又讲了一遍，补上刚才没说清的地方。"

    show ji armscrossed_talk_closed_thoughtful_1
    with eotw_repeat_morning_expression
    ji_name "我知道了。"

    show ji armscrossed_talk_worried_1
    with eotw_repeat_morning_expression
    ji_name "我没见过那个女生。"

    show ji armscrossed_talk_serious_1
    with eotw_repeat_morning_expression
    ji_name "程溯，你去找她。找到了就告诉我，我来问。"

    ji_name "上一轮的事，我得靠你告诉我。"

    ji_name "留意手机，有事我联系你。"

    hide ji
    with eotw_repeat_morning_out
    pause 0.18
    "她回到座位上。我坐回椅子，才发觉肩背已经僵得发酸。"

    "门口又传来一声熟悉的招呼。"

    show mao chinpocket_speaking_1 at eotw_repeat_morning_pose(520) zorder 16
    with eotw_repeat_morning_reveal
    $ voice_if("audio/voice/mao342.ogg")
    mao_name "憨子！"

    show mao chinpocket_sigh_1
    with eotw_repeat_morning_expression
    "猫猫推门进来，哈欠打到一半，才抬手捂住嘴。"

    $ voice_if("audio/voice/cheng405.ogg")
    pro_name "...你怎么这么早？"

    show mao chinpocket_speaking_1
    with eotw_repeat_morning_expression
    $ voice_if("audio/voice/mao343.ogg")
    mao_name "就许你早起刷题啊？"

    show mao chinpocket_confident_2
    with eotw_repeat_morning_expression
    # 猫猫恢复平常的兴致，只轻轻提一下，不循环弹跳。
    show mao at eotw_repeat_morning_lift
    pause 0.28
    show mao at eotw_repeat_morning_pose(520)
    mao_name "今天可是运动会，当然得早点来占个好位置！"

    "上一次猫猫来的时候，纪明烛还没到。"

    "这次已经有事情不一样了。"

    # 主角把注意力移向门外，留出空景，不给猫猫安排额外反应。
    window auto hide eotw_repeat_morning_screen_out
    scene bg corridor_day at eotw_sports_bg
    with eotw_repeat_morning_cut
    window auto show eotw_repeat_morning_screen_in
    "我又往门口看。"

    "那个着火的女生，会不会从门口经过？"

    "同学们陆续到了，我一直留意着走廊，却没见到那个女生。"

    window auto hide eotw_repeat_morning_screen_out
    scene bg playground_day at eotw_sports_bg
    with eotw_repeat_morning_elapsed
    window auto show eotw_repeat_morning_screen_in
    "广播催着各班集合。我跟大家下楼，边走边往人群里找。"

    # 同一方阵再次经过；程溯仍在找人，不重演第一次的起哄动作。
    scene bg eotw_sports_track at eotw_sports_bg
    show hanfu_classmate at eotw_hanfu_track_pose(1470, 720, 480) zorder 11
    show hanfu_libai at eotw_hanfu_track_pose(1130, 770, 540) zorder 12
    show hanfu_dufu at eotw_hanfu_track_pose(780, 820, 600) zorder 13
    with eotw_repeat_morning_cut
    "班长他们又穿着汉服进场，“李白”“杜甫”的牌子从跑道那头移过来。"

    "上一次，我在看台上翻数学练习册。这次连书都没拿出来。"

    window auto hide eotw_repeat_morning_screen_out
    scene bg playground_day at eotw_sports_bg
    with eotw_repeat_morning_elapsed
    window auto show eotw_repeat_morning_screen_in
    "等开幕式结束，我又去检录区和选手休息区找了一圈。"

    pause 0.24
    "还是没有。再想她的样子，最清楚的竟然是起火时那个背影。"

    # 午饭段保持原样；不把本场的低音量或日期特写带过去。
    hide screen eotw_repeat_morning_date

    window auto hide eotw_stair_prevent_screen_out
    scene bg cafeteria_day at eotw_sports_bg
    with eotw_stair_prevent_scene
    window auto show eotw_stair_prevent_screen_in
    "午饭时，食堂里挤满了人。我跟着猫猫和朱小悠找了个位置。"

    # 托盘放下时轻轻俯身一次，随后维持同一座位与尺度。
    show mao leanforward_confident_2 at eotw_stair_prevent_pose(520, True) zorder 16
    with eotw_stair_prevent_reveal
    show mao at eotw_stair_prevent_tray
    pause 0.28
    show mao at eotw_stair_prevent_pose(520, True)
    "猫猫放下托盘，扬了扬下巴让我坐到对面。我才扒了两口饭。"

    $ voice_if("audio/voice/mao344.ogg")
    mao_name "憨子，吃完再去操场呗。下午有跳远，快开始了吧？"

    # 猫猫还停在刚才的笑容，程溯先从“跳远”想到上一次的受伤。
    pause 0.30
    "跳远。"

    "我的筷子停住了。上一轮，纪明烛就是比完跳远以后受的伤。"

    "她说，离开操场时踩到了沙子。"

    "要是这次还走那条路呢？"

    $ voice_if("audio/voice/cheng406.ogg")
    pro_name "我想起点事，得先回趟教学楼。"

    show mao leanforward_surprised_1
    with eotw_stair_prevent_expression
    $ voice_if("audio/voice/mao345.ogg")
    mao_name "啊？啥事啊，你这人机怎么还丢三落四的。"

    $ voice_if("audio/voice/cheng407.ogg")
    pro_name "你们先去操场，我一会儿和你们会合。"

    window auto hide eotw_stair_prevent_screen_out
    scene bg corridor_day at eotw_sports_bg
    with eotw_stair_prevent_scene
    pause 0.16
    window auto show eotw_stair_prevent_screen_in
    "我赶到教学楼外，守在通往操场的台阶旁。"

    # 只取现有背景的石台阶，不把上一轮受伤CG当成这轮已经发生。
    scene bg eotw_stair_prevent_steps at eotw_sports_bg
    with eotw_stair_prevent_cut
    "靠边的几级台阶上有细沙。"

    "大概就是这里。我站到一旁，等了好一阵。"

    window auto hide eotw_stair_prevent_screen_out
    scene bg corridor_day at eotw_sports_bg
    show ji chinfront_questioning_2 at eotw_stair_prevent_pose(1400) zorder 16
    with eotw_stair_prevent_cut
    window auto show eotw_stair_prevent_screen_in
    $ voice_if("audio/voice/ji300.ogg")
    ji_name "...你在干嘛？"

    "纪明烛从操场那边走过来，正要踏上台阶。"

    pause 0.12
    $ voice_if("audio/voice/cheng408.ogg")
    pro_name "慢点，上面沙子多。"

    show ji chinfront_neutral_2
    with eotw_stair_prevent_expression
    pause 0.22
    $ voice_if("audio/voice/ji301.ogg")
    ji_name "..."

    # 停住听完提醒后才走近；不做踉跄或摇晃，以免误读成再次受伤。
    show ji at eotw_stair_prevent_approach
    pause 0.48
    show ji at eotw_stair_prevent_pose(1280)
    "她低头看了一眼，换了个落脚的地方，才走到我面前。"

    show ji chinfront_speaking_3
    with eotw_stair_prevent_expression
    $ voice_if("audio/voice/ji302.ogg")
    ji_name "你特意在这儿等我？"

    show ji chinfront_questioning_3
    with eotw_stair_prevent_expression
    $ voice_if("audio/voice/ji303.ogg")
    ji_name "...怕我又摔倒？"

    show ji chinfront_neutral_2
    with eotw_stair_prevent_expression
    $ voice_if("audio/voice/cheng409.ogg")
    pro_name "嗯，你上次说踩到了沙子，我猜可能是这儿。那个着火的女生，我还是没找到。"

    # 操场方向的短插镜，接她看过去的视线。
    window auto hide eotw_stair_prevent_screen_out
    scene bg playground_day at eotw_sports_bg
    with eotw_stair_prevent_cut
    window auto show eotw_stair_prevent_screen_in
    "她朝操场的方向看了一眼。"

    scene bg corridor_day at eotw_sports_bg
    show ji armscrossed_talk_serious_1 at eotw_stair_prevent_pose(1280) zorder 16
    with eotw_stair_prevent_pose_change
    $ voice_if("audio/voice/ji304.ogg")
    ji_name "比赛还没开始。你回操场，等她们集合的时候再看看。"

    $ voice_if("audio/voice/ji305.ogg")
    ji_name "先照上一次那样去看比赛，看看会不会有变化。"

    show ji armscrossed_speaking_1
    with eotw_stair_prevent_expression
    $ voice_if("audio/voice/ji306.ogg")
    ji_name "谁在场，站在哪里，比赛怎么进行的，记具体一点。"

    $ voice_if("audio/voice/cheng410.ogg")
    pro_name "行。"

    show ji armscrossed_neutral_1
    with eotw_stair_prevent_expression
    pause 0.20
    "她说完却没走，又看了我一眼。"

    show ji armscrossed_talk_hesitant_1
    with eotw_stair_prevent_expression
    $ voice_if("audio/voice/ji307.ogg")
    ji_name "我在想，会不会..."

    $ voice_if("audio/voice/cheng411.ogg")
    pro_name "什么？"

    show ji armscrossed_worried_1
    with eotw_stair_prevent_expression
    pause 0.30
    "她没接着说。"

    show ji armscrossed_talk_calm_1
    with eotw_stair_prevent_expression
    $ voice_if("audio/voice/ji308.ogg")
    ji_name "算了，等你看完比赛再说。"

    $ voice_if("audio/voice/cheng412.ogg")
    pro_name "好吧。"

    pause 0.16
    "她在旁边蹭了蹭鞋底。"

    show ji armscrossed_teasing_1
    with eotw_stair_prevent_expression
    $ voice_if("audio/voice/ji310.ogg")
    ji_name "去吧。再不回去，你同桌要把你从教学楼拎走了。"

    # 后续回操场保留原文；交接前恢复公共音量。

    window auto hide eotw_sports_screen_out
    scene bg playground_day at eotw_sports_bg
    with eotw_race_absence_scene
    window auto show eotw_sports_screen_in
    "我跑回操场，猫猫正扶着栏杆压腿。"

    show mao leanforward_happy_1 at eotw_race_absence_pose(520) zorder 16
    with eotw_race_absence_reveal
    "她一看见我就直起身，朝这边挥手。"

    show mao leanforward_confident_2
    with eotw_race_absence_expression
    show mao at eotw_race_absence_lift
    pause 0.28
    show mao at eotw_race_absence_pose(520)
    $ voice_if("audio/voice/mao346.ogg")
    mao_name "憨子！你可算回来了，我还以为你又偷偷去卷了。"

    $ voice_if("audio/voice/cheng413.ogg")
    pro_name "怎么可能。"

    show mao leanforward_happy_4
    with eotw_race_absence_expression
    $ voice_if("audio/voice/mao347.ogg")
    mao_name "哼哼，待会儿给我好好加油，不许偷懒。"

    show mao leanforward_happy_1
    with eotw_race_absence_expression
    "我朝她点了点头，又往等着上场的选手里看去。"

    "上一轮起火的那个女生，这时候总该来了吧。"

    # 视线越过猫猫去找第四道；检录时展示替补选手，起跑后回到跑道视角。
    window auto hide eotw_sports_screen_out
    scene bg eotw_sports_track at eotw_sports_bg
    with eotw_race_absence_cut
    pause 0.16
    window auto show eotw_sports_screen_in
    "选手陆续上了跑道，我盯住第四道。"

    pause 0.28
    "不对。"

    show eotw_race_replacement at eotw_npc_track_pose(1460, 820, 580) zorder 6
    with eotw_race_absence_reveal
    "站在四道的女生比上一轮那个矮一些。不是她。"

    "换人了？上一轮那个女生呢？"

    "我想起那批不见的化学复习册。明明前一晚发过，第二天大家却都说没发。"

    pause 0.16
    judge_name "各就各位，预备！"

    # 与上一轮同样的两次轻微跟随，终点后的平静才是本轮差别。
    hide eotw_race_replacement
    with eotw_race_absence_cut
    show bg at eotw_race_absence_start_follow
    pause 0.55
    show bg at eotw_race_absence_follow
    "枪一响，猫猫冲了出去。"

    "前半程和上一次差不多，出弯时她稍稍领先。"

    show bg at eotw_race_absence_finish_follow
    pause 0.42
    show bg at eotw_race_absence_finish
    "最后一百米，一道的女生追了上来。她一点点缩短差距，在终点前超过猫猫。"

    pause 0.15
    "猫猫还是第二。"

    # 等待事故的一拍落空：保持终点画面，不闪火、不摇晃。
    pause 0.55
    "我盯着终点，生怕那团火又冒出来。可选手们只是各自扶着膝盖喘气。"

    "旁边有人拍手，有人替猫猫可惜。我又把终点附近的人看了一遍。"

    show bg at eotw_race_absence_thought_track
    with eotw_race_absence_thought
    pause 0.20
    "那个女生到底去哪了？"

    "我试着回想她的脸，却怎么也想不清。跑步的姿势、身上的火，都比她的五官清楚。"

    "当时我到底有没有看清她的脸？"

    "我连她叫什么都不知道..."

    # 远处的猫猫仍在，独白期间维持这一眼，不用频繁换脸打断恐惧。
    scene bg playground_day at eotw_race_absence_thought_bg
    show mao leanforward_happy_1 at eotw_race_absence_far(650, True) zorder 16
    with eotw_race_absence_cut
    "我看向猫猫。她正在擦汗，跟身边的同学说话。"

    pause 0.24
    "下一次，万一我连猫猫也找不到了呢？还有纪明烛..."

    "我不敢再往下想。"

    "猫猫受伤以后，我和纪明烛还在查。现在又出了这种事，还要继续吗？"

    pause 0.28
    "我真的不想查了。"

    "当时找不到复习册，就当是自己记错了不行吗？非得去问，非得弄清楚。"

    "可就算那天没去问，后来的事就不会发生了吗？"

    "我不知道..."

    show mao leanforward_confident_2
    with eotw_race_absence_expression
    "猫猫朝着我喊了一声。我这才发现，自己一直站着没动。"

    # 由她的呼喊接近景；这次切镜表示程溯走过去，尺度回到日常基准。
    window auto hide eotw_sports_screen_out
    scene bg playground_day at eotw_sports_bg
    show mao leanforward_happy_1 at eotw_race_absence_pose(520) zorder 16
    with eotw_race_absence_cut
    window auto show eotw_sports_screen_in
    "我走过去，向着猫猫鼓掌。"

    $ voice_if("audio/voice/cheng414.ogg")
    pro_name "很厉害了，真的。前面两百你一直领先呢。"

    show mao leanforward_nervous_laugh_4
    with eotw_race_absence_expression
    $ voice_if("audio/voice/mao348.ogg")
    mao_name "哼哼，本来是打算给你拿个冠军的...结果还差了一点点。"

    show mao leanforward_hesitant_1
    with eotw_race_absence_expression
    pause 0.16
    "她笑着说完，又看了一眼成绩牌。"

    show mao leanforward_sheepish_1
    with eotw_race_absence_expression
    "我接过她手里的毛巾，替她擦了擦额角。"

    $ voice_if("audio/voice/cheng415.ogg")
    pro_name "都跑赢这么多人了，还不厉害啊？"

    show mao leanforward_happy_1
    with eotw_race_absence_expression
    pro_name "差一点就差一点吧。我觉得你跑得最好。"

    show mao leanforward_teasing_1
    with eotw_race_absence_expression
    $ voice_if("audio/voice/mao349.ogg")
    mao_name "憨子你今天怎么这么会说话？是不是 CPU 被太阳晒坏了。"

    show zhu wavehip_wink_teasing_1 at eotw_race_absence_zhu_arrive zorder 15
    with eotw_race_absence_reveal
    pause 0.38
    show zhu at eotw_race_absence_pose(1400)
    $ voice_if("audio/voice/zhu88.ogg")
    zhu_name "我看是被我们家猫猫的英姿迷住了吧～"

    show mao leanforward_annoyed_1
    show zhu wavehip_laugh_1
    with eotw_race_absence_expression
    # 小悠躲她的回嘴只轻闪一次；对白阅读时固定。
    show zhu at eotw_race_absence_dodge
    pause 0.30
    show zhu at eotw_race_absence_pose(1400)
    "猫猫伸手去拍她，小悠笑着躲开了。她们又拉着我说了几句，我才没再往跑道上看。"

    show zhu wavehip_happy_1
    with eotw_race_absence_expression
    "广播开始报最后几个项目的成绩。"

    broadcast_name "女子四百米，第一名...第二名，高三（2）班茂灿星..."

    # 播报到名字才换成得意姿态；原地溶解，之后仅轻抬一次。
    show mao chinpocket_happy_2 at eotw_race_absence_pose(520)
    with eotw_race_absence_pose_change
    show mao at eotw_race_absence_lift
    pause 0.28
    show mao at eotw_race_absence_pose(520)
    $ voice_if("audio/voice/mao350.ogg")
    mao_name "听见没，报我名字了！哼哼，我也是大明星了。"

    show mao chinpocket_smug_2
    with eotw_race_absence_expression
    "猫猫扬起下巴，等着我们接着夸她。"

    $ voice_if("audio/voice/cheng416.ogg")
    pro_name "你们接着看吧，我先回教室了。"

    show mao chinpocket_hesitant_1
    with eotw_race_absence_expression
    $ voice_if("audio/voice/mao351.ogg")
    mao_name "不要，回教室多没意思啊，闭幕式还没结束呢。"

    $ voice_if("audio/voice/cheng417.ogg")
    pro_name "但是..."

    show mao chinpocket_upset_2
    with eotw_race_absence_expression
    $ voice_if("audio/voice/mao352.ogg")
    mao_name "哼，那你回去吧，略~~不管你了。"

    # 两人先走向主席台；后面的喊话留在这个稍远的构图，不突然返回近景。
    show mao at eotw_race_absence_leave_mao
    show zhu at eotw_race_absence_leave_zhu
    pause 0.48
    show mao at eotw_race_absence_far(840)
    show zhu at eotw_race_absence_far(1440)
    "她说完，便和朱小悠一起往主席台那边走。"

    "广播还在催人集合。我犹豫了一下，朝猫猫那边喊。"

    $ voice_if("audio/voice/cheng418.ogg")
    pro_name "...那我先回去了，有事手机联系我。"

    show mao chinpocket_calling_1
    with eotw_race_absence_expression
    $ voice_if("audio/voice/mao353.ogg")
    mao_name "好好好，学霸快回去刷题，冲刺清北吧。"

    show mao chinpocket_upset_2
    with eotw_race_absence_expression
    mao_name "然后和你的破卷子过一辈子去吧。"

    hide mao
    hide zhu
    with eotw_race_absence_out
    "她冲我做了个鬼脸，跟着小悠挤进人群。"

    "我转身往教学楼走。"

    pause 0.16
    "手机在口袋里震了一下。"

    "纪明烛发来一条消息。"

    # 单条来信仍由原info_name推进、入历史和回退，仅改这一句的显示屏幕。
    window auto hide eotw_sports_screen_out
    info_name "图书馆门口见，马上。" (screen="eotw_race_absence_sms")

    # 来信结束后恢复通常对白与音量，原图书馆场景负责切镜。
    hide screen eotw_race_absence_sms
    window auto show eotw_sports_screen_in

    # 图书馆门口：按重写稿重新衔接；旧配音与新对白不匹配，暂不播放。
    $ voice_if(None)
    window auto hide eotw_sports_screen_out
    scene bg eotw_library_conflict_door at eotw_sports_bg
    $ bgm_if("audio/bgm/月落荒寺.ogg")
    show ji lookback_neutral_1 at eotw_library_conflict_pose
    with eotw_library_conflict_scene
    window auto show eotw_sports_screen_in
    "图书馆的门虚掩着。纪明烛站在门边，手里拿着一串钥匙。"

    "听见脚步声，她转过来。"

    show ji lookback_speaking_1
    with eotw_library_conflict_expression
    ji_name "来得正好。等会儿有人过来还书，你留在外面帮我看一下。"

    pro_name "看什么？"

    show ji armscrossed_talk_serious_1 at eotw_library_conflict_pose
    with eotw_library_conflict_pose_change
    ji_name "你说上次我在门边看着，你就出来了。我想再试一次，把门关上。"

    pro_name "什么意思？"

    "她朝台阶那边看了一眼。"

    ji_name "一个学妹。帮我还书的。"

    pro_name "你想干什么？"

    show ji armscrossed_talk_calm_1
    with eotw_library_conflict_expression
    ji_name "实验。"

    pro_name "你没跟她说？"

    show ji armscrossed_worried_1
    with eotw_library_conflict_expression
    "钥匙在她手里碰了一下。"

    pause 0.16
    show ji armscrossed_talk_hesitant_2
    with eotw_library_conflict_expression
    ji_name "...没有。"

    "我原本想好好跟她说比赛的事，话到嘴边，却一下冲了出来。"

    pro_name "那个女生我没找到。"

    show ji armscrossed_questioning_1
    with eotw_library_conflict_expression
    "她抬起头。"

    pro_name "第四道换人了。我从头到尾都没看见她。"

    show ji armscrossed_talk_worried_2
    with eotw_library_conflict_expression
    ji_name "会不会没参加这一场？"

    pro_name "我不知道。休息区、看台那边，我都找过了。"

   

    show ji armscrossed_sigh_1
    with eotw_library_conflict_expression
    "她低头看向手里的钥匙。"

    show ji armscrossed_talk_hesitant_2
    with eotw_library_conflict_expression
    ji_name "门可以马上打开。我没想让她..."



    show ji armscrossed_worried_1
    with eotw_library_conflict_expression
    girl_name "学姐！"

    show eotw_library_junior at eotw_npc_library_pose(520) zorder 14
    with eotw_library_conflict_reveal
    "一个扎着马尾的女生抱着书赶到门口。"

    girl_name "是这些吧？借阅证我也带了。"

    "纪明烛没有让路。"

    "女生往门里看了看，又看看我们。"

    girl_name "现在还吗？"

    # 接过书后保留头肩构图，手部动作交给正文。
    hide eotw_library_junior
    show ji armscrossed_apologetic_1 at eotw_library_breakdown_close
    with eotw_library_breakdown_cut
    "纪明烛伸手接过了书。"

    show ji armscrossed_talk_hesitant_2
    with eotw_library_conflict_expression
    ji_name "先不还了。不好意思，让你跑一趟。"

    girl_name "那我放你教室也行。"

    ji_name "不用，我拿着。你先回去吧。"

    show ji armscrossed_serious_1
    with eotw_library_conflict_expression
    "她一直等到那个女生走下台阶，才把借阅证夹进书里。"

    "我以为她总算改了主意。"

    show ji armscrossed_talk_serious_1
    with eotw_library_conflict_expression
    ji_name "那我进去。"

    # 程溯挡在门前；纪明烛留在原位，不播放旧版拉扯动作。
    "我往门前挪了一步。"

    ji_name "她不知道。我知道，可以了吧？"

    pro_name "不行。"

    show ji armscrossed_talk_serious_1
    with eotw_library_conflict_expression
    ji_name "那怎么办！"

    show ji armscrossed_serious_1
    with eotw_library_conflict_expression
    "她抱着书站在我面前，等了一会儿。"

    pause 0.16
    show ji armscrossed_talk_serious_1
    with eotw_library_conflict_expression
    ji_name "你说啊。"

    pro_name "我想不出来。"

    ji_name "那你让我等什么？"

    pro_name "...先别查了。"

    show ji armscrossed_upset_1
    with eotw_library_conflict_expression
    "她的脸色变了。"

    show ji armscrossed_talk_worried_2
    with eotw_library_conflict_expression
    ji_name "什么意思。"

    pause 0.18
    show ji armscrossed_serious_1
    with eotw_library_conflict_expression
    "我避开她的目光，没敢把话说得更明白。"

    show ji armscrossed_talk_serious_1
    with eotw_library_conflict_expression
    ji_name "你是来劝我放弃的。"

    pro_name "...我怕你也出事。"

    ji_name "你早上跟我讲了那么多，现在又让我别管了？"

    show ji armscrossed_worried_1
    with eotw_library_conflict_expression
    pro_name "我也以为今天能把她找到。可到现在我还是没找到她。"

    pro_name "她身上起火的时候，还在叫..."
    pro_name "那个声音，我到现在都记得。"

    pause 0.18


    pro_name "你让我在外面看着，可真出了事我能做什么？"

    show ji armscrossed_talk_worried_2
    with eotw_library_conflict_expression
    ji_name "可我也不能就这么等着啊"

    ji_name "我早上连你的名字都叫不出来。你就在我面前，我知道我认识你，可我就是叫不出来！"

    ji_name "我忘了！我忘了！"

    show ji armscrossed_worried_1
    with eotw_library_conflict_expression

    pro_name "你先歇一会儿行不行？星期四中午我就看见你蹲在楼梯口，拿着几张纸..."

    show ji armscrossed_talk_hesitant_2
    with eotw_library_conflict_expression
    ji_name "什么纸？"

    pro_name "我没看清上面写的什么..."
    pro_name "只是..."
    pro_name "你一直低头看着，拿着纸的手还在抖。"

    show ji armscrossed_questioning_1
    with eotw_library_conflict_expression

    show ji armscrossed_talk_hesitant_2
    with eotw_library_conflict_expression
    ji_name "我那时候..."
    ji_name "为什么会这样..."

    show ji armscrossed_worried_1
    with eotw_library_conflict_expression
    "她等着我往下说。我只能摇头。"

    pro_name "我不知道..."

    show ji armscrossed_talk_worried_2
    with eotw_library_conflict_expression
    ji_name "你没问我？"

    pro_name "...没。"

    show ji armscrossed_sigh_1
    with eotw_library_conflict_expression
    "她看了我一会儿，低下头。"

    show ji armscrossed_talk_hesitant_2
    with eotw_library_conflict_expression
    ji_name "所以你也不知道。"

    # 无法确认旧记忆后才转入失落差分；接书时保持固定近景。
    show ji armscrossed_worried_1_non
    with eotw_library_breakdown_expression


    show ji armscrossed_talk_hesitant_1_non
    with eotw_library_breakdown_expression
    ji_name "我早上翻过自己的本子，都是上课记的那些。哪还有什么纸。"

    ji_name "我那时候可能已经发现什么了。也可能...我不知道。"

    show ji armscrossed_sigh_1
    with eotw_library_breakdown_expression
    "她想继续说，先吸了口气，眼泪却掉了下来。"

    show ji armscrossed_talk_worried_1_non
    with eotw_library_breakdown_expression
    ji_name "我连自己当时在想什么，都要来问你。"

    # 她先蹲下；用低位固定构图承接，不把站姿平移成蹲姿。
    window auto hide eotw_sports_screen_out
    scene bg eotw_library_breakdown_low_wall at eotw_sports_bg
    show ji armscrossed_worried_1_non at eotw_library_breakdown_low
    with eotw_library_breakdown_cut
    window auto show eotw_sports_screen_in
    "她抬手擦了下脸，转向墙边，慢慢蹲了下去。"

    show ji armscrossed_talk_worried_1_non
    with eotw_library_breakdown_expression
    ji_name "你要是也不知道，我还能问谁？"

    # 程溯也蹲下后回到平视近景。
    window auto hide eotw_sports_screen_out
    scene bg eotw_library_breakdown_eye_wall at eotw_sports_bg
    show ji armscrossed_worried_1_non at eotw_library_promise_close
    with eotw_library_promise_cut
    window auto show eotw_sports_screen_in
    "我沉默了..."
    "是啊，我能做什么...能做的只有书放到墙边，在她身边蹲了下来。"

    show ji armscrossed_sigh_1
    with eotw_library_promise_expression
    "她把脸埋进臂弯里。几个学生说笑着从旁边走过，还在聊刚才的比赛。"

    "等那阵说笑声远了，她才闷闷地开口。"

    show ji armscrossed_talk_closed_thoughtful_1
    with eotw_library_promise_expression
    ji_name "对不起，刚才不该叫那个学妹来。"


    ji_name "可我现在不做点什么，明天说不定连为什么想做都不记得了。"

    ji_name "到时候你再说别查了，我可能就真答应了..."

    show ji armscrossed_sigh_1
    with eotw_library_promise_expression


    show ji armscrossed_worried_1_non
    with eotw_library_promise_expression
    "她抬起脸，眼睛已经哭红了。"

    pro_name "...你要是忘了，我就把今天这些话再讲给你听。"

    show ji armscrossed_talk_worried_1_non
    with eotw_library_promise_expression
    ji_name "...那你记得告诉我，我现在还想查下去"

    pro_name "嗯，我记住了。"
    # 与宿舍楼下的承诺相呼应；不在崩溃或请求之前替她得到答案。

    show ji armscrossed_sigh_1
    with eotw_library_promise_expression
    "她用袖口按着眼睛，低下头，又哭了一会儿。"

    "我陪她蹲着。等她再开口的时候声音已经哑了。"

    pause 0.20
    show ji armscrossed_talk_hesitant_1_non
    with eotw_library_promise_expression
    

    ji_name "...今天先不做了。"

    ji_name "我想回去了。"

    "她把钥匙收回口袋，扶着墙慢慢站起来。"
    "我抱起墙边的书，跟着起身。"

    ji_name "借阅证还在最上面那本里。"

    window auto hide eotw_sports_screen_out
    scene bg corridor_day at eotw_sports_bg
    show ji armscrossed_worried_1_non at eotw_library_return_standing
    with eotw_library_return_walk_cut
    window auto show eotw_sports_screen_in
    "她往教室的方向走了两步，又停下来。"

    show ji armscrossed_talk_hesitant_1_non
    with eotw_library_return_expression
    ji_name "程溯。"

    pro_name "嗯？"

    ji_name "下次我要是没来问，你也得来找我。"

    pro_name "嗯。"

    show ji armscrossed_worried_1_non
    with eotw_library_return_expression
    "她点了一下头，转身往前走。"

    # 课堂重新接回日常曲。门口的纪明烛随场景切换退场，老师保持常规大小。
    scene bg classroom_day at eotw_sports_bg
    show laoban at eotw_dismissal_teacher
    with eotw_dismissal_scene
    "进教室时，班主任已经站在讲台边，难得带着笑。"

    $ voice_if("audio/voice/ban58.ogg")
    ban_name "今天咱们班跑得不错。不过都高三了，还搞一天运动会，实在耽误时间。"

    $ voice_if("audio/voice/ban59.ogg")
    ban_name "我要是校长，高三一个都不许参加。"

    pause 0.12
    $ voice_if("audio/voice/ban60.ogg")
    ban_name "但既然学校办了，咱们也不能丢人。"
    ban_name "茂灿星，四百米跑了个第二？不练体育有点可惜啊。"

    $ voice_if("audio/voice/ban61.ogg")
    ban_name "这个第二可不好拿，跑得不错。"

    # 被点名的反应分两拍：先一愣，再笑；老师的声音留在画外。
    hide laoban
    show mao chinpocket_surprised_2 at eotw_dismissal_class_mao
    with eotw_dismissal_cut
    pause 0.16
    show mao chinpocket_happy_3 at eotw_dismissal_class_mao
    with eotw_dismissal_expression
    "被点到名的猫猫先是微微一愣，很快就笑起来。"

    show mao chinpocket_happy_2 at eotw_dismissal_class_lift
    with eotw_dismissal_expression
    $ voice_if("audio/voice/mao354.ogg")
    mao_name "老师，我还是想学理科嘛，以后也好找工作。"

    show mao chinpocket_happy_1 at eotw_dismissal_class_mao
    with eotw_dismissal_expression
    $ voice_if("audio/voice/ban62.ogg")
    ban_name "行，那就把这股劲也用到学习上。别光嘴上说啊。"

    show mao chinpocket_hesitant_1 at eotw_dismissal_class_mao
    with eotw_dismissal_expression
    $ voice_if("audio/voice/ban63.ogg")
    ban_name "好了，说个不太喜庆的事。昨天那套数学卷子，考得都挺有意思。"

    pause 0.16
    "他把一摞试卷交给班长，让班长发下去。"

    show mao chinpocket_hesitant_1 at eotw_dismissal_cover_paper
    with eotw_dismissal_expression
    pause 0.12
    "我考了138分。猫猫把她那张往桌上一扣，可我已经看见了上面的57分。"

    show mao chinpocket_awkward_3 at eotw_dismissal_class_mao
    with eotw_dismissal_expression
    pause 0.16
    $ voice_if("audio/voice/mao355.ogg")
    mao_name "啊哈哈..."

    # 卷子的小插曲结束，回到讲台听放学交代。
    hide mao
    show laoban at eotw_dismissal_teacher
    with eotw_dismissal_cut
    $ voice_if("audio/voice/ban64.ogg")
    ban_name "你们自己看看分数。考得好的别骄傲，没考好的也别破罐子破摔。"

    ban_name "路上注意车，别翻墙，也别在外面晃到半夜。"

    $ voice_if("audio/voice/ban65.ogg")
    ban_name "就这样，都收拾收拾回家吧。"

    # 校门口先容纳猫猫和沈照月，给随后追来的祝知雪留出位置。
    scene bg school_gate at eotw_sports_bg
    show mao leanforward_happy_1 at eotw_dismissal_pose(480)
    show shen armholdfront_gentle_1 at eotw_dismissal_pose(960)
    with eotw_dismissal_scene
    "校门口挤得走不动。我们绕过人群，到路边等车，才闻到一点桂花香。"

    show mao leanforward_confident_2 at eotw_dismissal_mao_lift
    with eotw_dismissal_expression
    $ voice_if("audio/voice/mao356.ogg")
    mao_name "憨子，那套卷子你考了多少？"

    show mao leanforward_confident_2 at eotw_dismissal_pose(480)
    $ voice_if("audio/voice/cheng459.ogg")
    pro_name "138。"

    show mao leanforward_surprised_1 at eotw_dismissal_pose(480)
    with eotw_dismissal_expression
    $ voice_if("audio/voice/mao357.ogg")
    mao_name "呜哇，怪物。月妈你呢？"

    show mao leanforward_happy_1 at eotw_dismissal_pose(480)
    show shen armholdfront_speaking_1 at eotw_dismissal_pose(960)
    with eotw_dismissal_expression
    $ voice_if("audio/voice/shen139.ogg")
    shen_name "101，后面几道大题没做好。"

    show shen armholdfront_gentle_1 at eotw_dismissal_pose(960)
    show mao leanforward_hesitant_1 at eotw_dismissal_pose(480)
    with eotw_dismissal_expression
    pause 0.16
    $ voice_if("audio/voice/mao358.ogg")
    mao_name "我...57。"

    show mao leanforward_nervous_laugh_2 at eotw_dismissal_pose(480)
    with eotw_dismissal_expression
    "她把舌头伸出来，做了个夸张的鬼脸。"

    # 脚步声由原文交代；祝知雪真正追到身边时才有一次小幅入场。
    show mao leanforward_happy_1 at eotw_dismissal_pose(480)
    show zhu wavehip_cheerful_2 at eotw_dismissal_zhu_arrive
    with eotw_dismissal_expression
    "这时，一串脚步声从背后追上来。"

    show zhu wavehip_cheerful_2 at eotw_dismissal_pose(1440)
    $ voice_if("audio/voice/zhu89.ogg")
    zhu_name "哎呀呀，等等我！我刚才去交器材了，不带我就走？"

    show mao leanforward_confident_2 at eotw_dismissal_pose(480)
    with eotw_dismissal_expression
    $ voice_if("audio/voice/mao359.ogg")
    mao_name "来得正好，你数学考了多少？"

    # 挥手招呼结束后才放下手；往后保持叉腰姿势，不随发言反复切动作。
    show mao leanforward_happy_1 at eotw_dismissal_pose(480)
    show zhu handonhip_confident_1 at eotw_dismissal_pose(1440)
    with eotw_dismissal_pose_change
    $ voice_if("audio/voice/zhu90.ogg")
    zhu_name "27。怎么啦，我负责给你们加油，又不负责拉高平均分。"

    show shen armholdfront_speaking_4 at eotw_dismissal_pose(960)
    with eotw_dismissal_expression
    pause 0.12
    $ voice_if("audio/voice/shen140.ogg")
    shen_name "...这孩子也太实诚了。"

    show shen armholdfront_gentle_1 at eotw_dismissal_pose(960)
    show zhu handonhip_happy_1 at eotw_dismissal_pose(1440)
    with eotw_dismissal_expression
    $ voice_if("audio/voice/zhu91.ogg")
    zhu_name "不过我有八卦！我们班都在传，你们班有人数学满分。"

    # 程溯想到刚才的谈话：只给一点安静，不插回忆、不把三人染成悲伤表情。
    pause 0.30
    "我们班，满分。难道是..."

    $ voice_if("audio/voice/zhu92.ogg")
    zhu_name "是小明吧？她全名叫什么来着？最后那个字，跟我的姓读音有点像。"

    show mao leanforward_hesitant_1 at eotw_dismissal_pose(480)
    with eotw_dismissal_expression
    $ voice_if("audio/voice/mao360.ogg")
    mao_name "纪明烛。"

    show zhu handonhip_happy_4 at eotw_dismissal_pose(1440)
    with eotw_dismissal_expression
    $ voice_if("audio/voice/zhu93.ogg")
    zhu_name "对对对，就是她！"

    show mao leanforward_neutral_1 at eotw_dismissal_pose(480)
    show zhu handonhip_happy_2 at eotw_dismissal_pose(1440)
    with eotw_dismissal_expression
    pause 0.20
    "她们又聊起卷子。我没接话，站在候车亭下等车。"

    show mao leanforward_pleading_2 at eotw_dismissal_pose(480)
    with eotw_dismissal_expression
    $ voice_if("audio/voice/mao361.ogg")
    mao_name "憨子，明天给我讲讲题呗，我这分数可怎么办啊！"

    # 用有高光的波浪嘴惊慌差分，替换原来的空白眼；不另加摇屏。
    show mao leanforward_distressed_1 at eotw_dismissal_pose(480)
    with eotw_dismissal_expression
    $ voice_if("audio/voice/mao362.ogg")
    mao_name "高考要完蛋了！"

    show mao leanforward_happy_1 at eotw_dismissal_pose(480)
    with eotw_dismissal_expression
    $ voice_if("audio/voice/cheng460.ogg")
    pro_name "明天上午我在家，你过来吧。我给你把函数那块从头捋一遍。"

    show zhu handonhip_happy_1 at eotw_dismissal_pose(1440)
    with eotw_dismissal_expression
    $ voice_if("audio/voice/zhu94.ogg")
    zhu_name "我也想去！27分也需要抢救一下。我保证认真学，最多吃一点点零食。"

    show shen armholdfront_speaking_4 at eotw_dismissal_pose(960)
    with eotw_dismissal_expression
    pause 0.12
    $ voice_if("audio/voice/shen141.ogg")
    shen_name "...你说的“一点点”，是“亿点点”吧。"

    # 暂无车厢背景；用上车时的淡黑结束日常，清掉全部人物。
    scene black
    with eotw_dismissal_end
    "车到站后，我们跟着人群上了车。"

    pause 0.20
    "坐下以后，我才觉得累。今晚早点睡吧，明天还得给猫猫讲题。"

    # 本日收尾：保证快进同样停止音乐，再恢复公共音量，交回原来的跨日代码。


    $ mark_main_time(9)
    jump main_0906
label main_0906:

    $ day_label = "9月6日"
    show screen date_badge

    # 清晨先留安静；闹钟与按掉的动作由原文交代，不借用不相干的音效。
    scene bg mc_room_day at eotw_reject_wake
    with fade
    show screen eotw_reject_time("6:40")
    "手机在枕边响了。我按掉闹钟，看了眼时间，6:40。"

    hide screen eotw_reject_time
    show bg mc_room_day at eotw_reject_bg
    with eotw_reject_screen
    pause 0.20
    "昨天折腾了一天，身上还乏着。我又躺了一会儿，才慢慢坐起来。"

    show screen eotw_reject_notice()
    with eotw_reject_screen
    "屏幕上有两条未读消息。"

    show screen eotw_reject_notice(times=True)
    with eotw_reject_screen
    "发送时间分别是6:31和6:34。"

    hide screen eotw_reject_notice
    mao_name "憨子，起床了没？" (screen="eotw_reject_sms", show_previous=None)

    mao_name "你说要给我补习的，我一会就来。" (screen="eotw_reject_sms", show_previous=('茂灿星', '憨子，起床了没？'))

    hide screen eotw_reject_sms
    show screen eotw_reject_phone('茂灿星', '你说要给我补习的，我一会就来。', previous=('茂灿星', '憨子，起床了没？'), status=None)
    pause 0.30
    "我盯着最后那条消息看了一会儿。"

    "昨天回来的路上，我确实答应过给她补习。"

    # 从手机抬眼想到她平时的习惯；菜单两条路共用干净的房间状态。
    hide screen eotw_reject_phone
    hide screen eotw_reject_sms
    with eotw_reject_screen
    "不过照她平时的性子，多半没写几道题就要喊饿，吃完还想逛商场。"
    "补习的事，又得拖到下周。"

    menu:
        "你来了也坐不住吧":
            jump main_0906_reject

        "行，过来吧，我给你讲题":
            $ stop_bgm()
            jump main_0906_accept


label main_0906_reject:
    pro_name "你来了也坐不住吧。" (screen="eotw_reject_sms", show_previous=('茂灿星', '你说要给我补习的，我一会就来。'))

    hide screen eotw_reject_sms
    hide screen eotw_reject_phone
    scene bg mc_room_day at eotw_reject_room_light
    with eotw_reject_cut
    "我下床拉开窗帘。阳光照进来，街上还没几辆车。"

    # 视线转向新卧室左侧的窗边书桌；卷子和分数仍由文字交代。
    scene bg eotw_reject_desk at eotw_reject_bg
    with eotw_reject_cut
    "书桌上叠着数学卷子和理综错题本，昨天发的试卷放在最上面，138分。"

    "猫猫只考了57，确实该补补。可她会老实坐下来写题吗？"

    pro_name "讲题没问题，出去玩就算了。我今天还有几套卷子要做。" (screen="eotw_reject_sms", show_previous=('程溯', '你来了也坐不住吧。'))

    hide screen eotw_reject_sms
    show screen eotw_reject_phone('程溯', '讲题没问题，出去玩就算了。我今天还有几套卷子要做。', previous=('程溯', '你来了也坐不住吧。'), status='正在输入…')
    "“正在输入”亮了一会儿，又没了。等了十几秒，她才发来消息。"

    hide screen eotw_reject_phone
    pause 0.25
    mao_name "我还没去呢，你就开始嫌弃我了？翻脸不认人！" (screen="eotw_reject_sms", show_previous=('程溯', '讲题没问题，出去玩就算了。我今天还有几套卷子要做。'))

    pro_name "真是来学习的？" (screen="eotw_reject_sms", show_previous=('茂灿星', '我还没去呢，你就开始嫌弃我了？翻脸不认人！'))

    mao_name "哎呀，就出去半天嘛，回来再学不行吗？" (screen="eotw_reject_sms", show_previous=('程溯', '真是来学习的？'))

    pro_name "高三了，周末就这点时间。" (screen="eotw_reject_sms", show_previous=('茂灿星', '哎呀，就出去半天嘛，回来再学不行吗？'))

    pro_name "这几天够乱了，我想安安静静做两套卷子。" (screen="eotw_reject_sms", show_previous=('程溯', '高三了，周末就这点时间。'))

    hide screen eotw_reject_sms
    show screen eotw_reject_phone('程溯', '这几天够乱了，我想安安静静做两套卷子。', previous=('程溯', '高三了，周末就这点时间。'), status=None)
    pause 0.38
    "她那边又没了动静。我抽出数学卷子，正要放下手机，她的消息才过来。"

    hide screen eotw_reject_phone
    pause 0.25
    mao_name "我还以为你会答应呢。" (screen="eotw_reject_sms", show_previous=('程溯', '这几天够乱了，我想安安静静做两套卷子。'))

    hide screen eotw_reject_sms
    show screen eotw_reject_phone('茂灿星', '我还以为你会答应呢。', previous=('程溯', '这几天够乱了，我想安安静静做两套卷子。'), status=None)
    pause 0.20
    "下个周末再陪她出去也行吧。"

    hide screen eotw_reject_phone
    pro_name "下次吧。" (screen="eotw_reject_sms", show_previous=('茂灿星', '我还以为你会答应呢。'))

    hide screen eotw_reject_sms
    show screen eotw_reject_phone('程溯', '下次吧。', previous=('茂灿星', '我还以为你会答应呢。'), status=None)
    "她很快回了消息。"

    hide screen eotw_reject_phone
    mao_name "那我自己找点事做去。" (screen="eotw_reject_sms", show_previous=('程溯', '下次吧。'))

    hide screen eotw_reject_sms
    show screen eotw_reject_phone('茂灿星', '那我自己找点事做去。', previous=('程溯', '下次吧。'), status=None)
    "后面还跟着一个吐舌头的小猫表情。我笑了一下，松了口气。"

    "过一会儿，她应该就不气了吧。"

    hide screen eotw_reject_phone
    hide screen eotw_reject_sms
    scene bg eotw_reject_desk at eotw_reject_bg
    with eotw_reject_cut
    pause 0.20
    "我扣下手机，翻开第一套数学卷子。选择题里不少都是昨天才见过的题型，做起来挺顺。"

    # 沿用既定时间节点，由报时画面交代日程进展，不增加实际等待。
    scene bg eotw_reject_desk at eotw_reject_bg
    with eotw_reject_elapsed
    show screen eotw_reject_time("9:20 → 10:45")
    with eotw_reject_screen
    "做完这套，我又把错题订正了一遍。"

    hide screen eotw_reject_time
    scene bg eotw_reject_desk at eotw_reject_room_light
    with eotw_reject_elapsed
    show screen eotw_reject_time("11:30")
    with eotw_reject_screen
    "吃过午饭歇了十几分钟，我接着做下一套。"

    hide screen eotw_reject_time
    with eotw_reject_screen
    pause 0.16
    "翻到最后一页，是道椭圆综合题。"

    # 疲惫从失焦开始；没有突发红闪、乱抖或提前黑场。
    show bg eotw_reject_desk at eotw_reject_drowsy
    show eotw_reject_eye at eotw_reject_eye_amount(0.18) zorder 20
    with eotw_reject_cut
    "第一个式子还没写完，我忽然困得睁不开眼。"

    show bg eotw_reject_desk at eotw_reject_unfocused
    show eotw_reject_eye at eotw_reject_blink zorder 20
    "卷子上的字叠在一起。我停下笔，使劲眨了几下。"

    show eotw_reject_eye at eotw_reject_eye_amount(0.28) zorder 20
    pro_name "怎么突然这么困..."

    "昨晚没熬夜，今天也只是坐着写题，怎么会困成这样？"

    pause 0.18
    "我用另一只手拿起手机看时间。"

    show screen eotw_reject_time("12:13", close=True)
    with eotw_reject_screen
    pause 0.25
    "12:13。"

    pause 0.25
    "才十二点多。起来走走吧。"

    show screen eotw_reject_time("12:13", close=True, slipping=True)
    "我想再看清楚些，手机却握不稳了。"

    hide screen eotw_reject_time
    with eotw_reject_screen
    show bg eotw_reject_desk at eotw_reject_heavy
    show eotw_reject_eye at eotw_reject_eye_amount(0.58) zorder 20
    with eotw_reject_cut
    "我把它放回桌上，撑着桌沿想站起来，腿却使不上力。"

    pause 0.20
    "这种感觉..."

    show eotw_reject_eye at eotw_reject_eye_amount(0.76) zorder 20
    with eotw_reject_cut
    "胳膊沉得抬不起来，手指也渐渐发麻。窗外的鸣笛声越来越远。"

    "握笔的手也软了下去，笔尖在卷面上拖出一道歪斜的黑线。"

    show bg eotw_reject_desk at eotw_reject_falling
    show eotw_reject_eye at eotw_reject_eye_amount(0.94) zorder 20
    with eotw_reject_cut
    "头一沉，压在手臂上，再也抬不起来。"

    # scene清掉景物和暗角；手机时间屏幕也显式移除，后续重置保持原代码。
    hide screen eotw_reject_notice
    hide screen eotw_reject_phone
    hide screen eotw_reject_sms
    hide screen eotw_reject_time
    scene black
    with eotw_reject_blackout
    "什么也听不见了。"

    pause 0.35
    "..."

    pause 1.0

    jump main_0906_after_reset


label main_0906_after_reset:

    $ day_label = "{s}9月6日{/s}"
    show screen date_badge

    # 上一场的黑屏后直接恢复清楚的晨光；不沿用昏倒时的暗角和模糊。
    hide screen eotw_reject_time
    hide screen eotw_reject_phone
    hide screen eotw_reject_sms
    hide screen eotw_reject_notice
    hide screen eotw_reset_clock
    hide screen eotw_reset_quiet
    scene bg mc_room_day at eotw_reject_bg
    with eotw_reset_wake
    "我睁开眼，看见天花板。窗帘边透着晨光。"

    "我怎么躺在床上？被子盖着，手机也回到了枕边。"

    # 复用12:13的尺寸、位置与配色，时间变化本身就是重置的证据。
    show screen eotw_reset_clock("6:39", "9月6日", "周六")
    with eotw_reject_screen
    "我摸到手机，按亮屏幕。"

    "周六。"

    pause 0.32
    "6:39。"

    pro_name "..."

    hide screen eotw_reset_clock
    with eotw_reject_screen
    "做梦？应该是做梦吧，别再整什么幺蛾子了。"

    # 与昏倒前同一个书桌构图；空白卷子由原文交代，不添加虚构题目CG。
    scene bg eotw_reject_desk at eotw_reject_bg
    with eotw_reject_cut
    pause 0.22
    "我下床翻开卷子。第一页没写过，翻到椭圆题那页，也找不到那条黑线。"

    "难道又回到早上了？"

    "我宁愿相信自己只是做了个梦。"

    "可梦见自己刷了一上午卷子，未免也太亏了。"

    "我揉了揉太阳穴。头没疼，身体也好好的。"

    "闹钟还没响，我就坐到了桌前。"

    "第一道选择题还没看完，我就想起了答案。第二题、第三题也是。"

    # 画面保持稳定，给“连式子都记得”留出一点空隙。
    pause 0.28
    "连要用哪个式子都记得。"

    pro_name "...就当是梦吧。"

    "我不想再琢磨轮回的事，拿起笔，把记得的步骤重新写在卷子上。"

    # 从晨间书桌略过整天；临时夜景由同一张新图调暗，保持左侧书桌的机位。
    scene bg eotw_reset_night_desk at eotw_reject_bg
    with eotw_reset_elapsed
    "上午数学，下午理综，晚上整理错题。手机一直没响。"

    scene bg mc_room_night at eotw_reject_bg
    with eotw_reject_cut

    pause 0.22
    "晚上十点多，我合上练习册。都这个点了，猫猫竟然还没找我。"

    "她今天是怎么回事？"

    # 手伸向手机又停住，仍留在空房间里，不擅自打开或发送聊天。
    pause 0.25
    "我摸到手机，却没想好该说什么。"

    "明天下午返校就能见到她。买瓶饮料，再给她讲讲题，应该就好了。"

    "我放下手机，洗漱上床。"

    scene black
    with eotw_reset_sleep
    pause 0.18
    "闭眼时还在想那道椭圆题，不知不觉睡了过去。"

    jump main_0907


label main_0907:

    $ day_label = "9月7日"
    show screen date_badge
    # 保留原来的跨日label、日期与jump；周日正常向前走到6:40。
    hide screen eotw_reset_clock
    hide screen eotw_reset_quiet
    scene bg mc_room_day at eotw_reject_bg
    with eotw_reset_wake
    show screen eotw_reset_clock("6:40", "9月7日", "周日")
    with eotw_reject_screen
    "手机上是周日，6:40。"

    hide screen eotw_reset_clock
    with eotw_reject_screen
    "昨天那场“梦”还记得清清楚楚，我却不愿再想。下午要返校，上午先把剩下的题做完。"

    scene bg eotw_reject_desk at eotw_reject_bg
    with eotw_reject_cut
    "洗漱后，我把英语阅读、物理错题和化学卷子摊在桌上。"

    # 只提示本句已说明的“猫猫没有新消息”，不虚构聊天记录或发信状态。
    scene bg eotw_reject_desk at eotw_reject_room_light
    with eotw_reject_elapsed
    show screen eotw_reset_quiet
    with eotw_reject_screen
    "十一点多，我又看了一眼手机。猫猫还是没找我，也没问我几点回学校。"

    "以前哪怕吵架，她也很少一整天不理我。"

    "她该不会还等着我先找她吧？"

    hide screen eotw_reset_quiet
    with eotw_reject_screen
    show bg eotw_reject_desk at eotw_reject_bg
    with eotw_reject_cut
    pause 0.24
    "我放下笔，伸手去拿手机。看了眼卷子上剩下的几道题，又把手收了回来。"

    # 收回手，留在卷子前；下一场出门不带入手机界面或本段音乐。
    hide screen eotw_reset_clock
    hide screen eotw_reset_quiet
    "先写完吧，下午到学校再找她。"

    hide screen eotw_reset_clock
    hide screen eotw_reset_quiet
    hide screen eotw_rain_notice
    $ eotw_rain_stop()
    scene bg street_day at eotw_rain_overcast
    with eotw_rain_scene
    "下午一点出门时，天阴着，闷得难受。"

    # 没有巴士CG；模糊的街景与雨幕只表现从车窗看不清外面的感觉。
    scene bg street_day at eotw_rain_bus
    show eotw_rain_weather at eotw_rain_layer(False, 1.2) zorder 15
    with eotw_rain_cut
    $ eotw_rain_start(False)
    $ renpy.music.set_volume(0.48, delay=0.0, channel="eotw_rain_amb")
    "刚到公交站就下起雨。车开出去没多久，雨点已经连成片，窗外看不清了。"

    scene bg street_day at eotw_rain_bus
    show eotw_rain_weather at eotw_rain_layer(False, 1.2) zorder 15
    with eotw_rain_elapsed
    "车一路走走停停，快到三点才到站。平时坐这趟车，一个多小时就够了。"

    # 到校后恢复清楚的空间，不把车窗模糊带到人物对话。
    scene bg school_gate at eotw_rain_overcast
    show eotw_rain_weather at eotw_rain_layer(False, 1.0) zorder 15
    with eotw_rain_scene
    "下车后，我撑着伞往学校走。等走到校门口，半边校服还是湿了。"

    "门口挤满返校的人，有的顶着书包往里跑，有的在门卫室檐下拧袖子。"

    show screen eotw_rain_notice("broadcast")
    with eotw_reject_screen
    $ renpy.music.set_volume(0.30, delay=0.35, channel="eotw_rain_amb")
    "广播响了。"

    broadcast_name "各位同学请注意，各位同学请注意。"

    show screen eotw_rain_notice("broadcast", cancelled=True)
    with eotw_reject_screen
    broadcast_name "受持续暴雨天气影响，为确保学生安全，今天晚自习临时取消。"

    broadcast_name "已经返校的同学请留在宿舍，不要随意离开校园。"

    broadcast_name "尚未返校的同学注意安全，具体安排另行通知。"

    hide screen eotw_rain_notice
    with eotw_reject_screen
    $ renpy.music.set_volume(0.42, delay=0.40, channel="eotw_rain_amb")
    "广播又放了一遍，旁边几个学生骂了起来。"

    studenta_name "早知道不上晚自习，我冒这么大雨回来干什么？"

    studentb_name "学校不能提前两个小时说吗？我鞋里都能养鱼了。"

    studentc_name "现在回家还来得及不？"

    pause 0.15
    "也有人开始商量晚上去哪儿。"

    studentd_name "去上网不？"

    studente_name "这么大的雨你还去？"

    studentd_name "都已经湿成这样了，再淋一会儿有什么区别？今晚直接通宵。"

    $ renpy.music.set_volume(0.48, delay=0.35, channel="eotw_rain_amb")
    pause 0.16
    "几个人把书包往头上一顶，转身重新冲进雨里。"

    "我看着那几个人跑远。真有劲，淋成这样还去上网。"

    "晚自习取消了，去教室也未必能碰上她。还是先回宿舍，把这身湿衣服换了。"

    # 房间三张图保持同一机位，雨幕严格限在窗玻璃内。
    scene bg dorm_day at eotw_rain_room
    show eotw_rain_weather at eotw_rain_layer(True, 0.70) zorder 15
    with eotw_rain_scene
    $ eotw_rain_start(True)
    $ renpy.music.set_volume(0.38, delay=0.0, channel="eotw_rain_amb")
    pause 0.22
    "宿舍没人，床铺还是周五走时的样子。桌上堆着零食袋，几个水杯也没洗。"

    "室友大概还没到。"

    # 本句才打开顶灯：使用亮灯差分，窗玻璃单独保持阴雨天的亮度。
    show bg dorm_night at eotw_rain_day_lit
    with eotw_rain_cut
    "换下湿外套后，我开灯继续做题。雨一直打在窗上。"

    scene bg dorm_night at eotw_rain_room_lit
    show eotw_rain_weather at eotw_rain_layer(True, 0.55) zorder 15
    with eotw_rain_elapsed
    show screen eotw_reset_clock("21:40", "9月7日", "周日")
    with eotw_reject_screen
    "再看时间，已经九点四十了。"

    hide screen eotw_reset_clock
    show screen eotw_rain_notice("group")
    with eotw_reject_screen
    "还是没人回来。班级群里有人发网吧照片，还有人在问空机。"

    "室友大概也去了，他们以前就趁停课这么干过。"

    hide screen eotw_rain_notice
    with eotw_reject_screen
    "也好，宿舍安静，正好把题做完。"

    scene bg dorm_dark at eotw_rain_dark
    show eotw_rain_weather at eotw_rain_layer(True, 0.45) zorder 15
    with eotw_rain_elapsed
    $ renpy.music.set_volume(0.32, delay=0.50, channel="eotw_rain_amb")
    "快十一点半，我才收起卷子，洗漱上床。"

    # 只有这句触发一次柔和窗光；延迟的远雷也仅播放一次。
    show eotw_rain_glow at eotw_rain_flash zorder 18
    $ renpy.music.set_volume(0.38, delay=0.0, channel="eotw_rain_fx")
    $ eotw_rain_thunder_once()
    "雨还没停，偶尔一道闪电照亮窗帘，过一会儿才听见雷。"

    hide eotw_rain_glow
    $ renpy.music.stop(channel="eotw_rain_fx", fadeout=0.0)
    show screen eotw_reset_quiet
    with eotw_reject_screen
    $ renpy.music.set_volume(0.26, delay=0.40, channel="eotw_rain_amb")
    "手机上还是没有猫猫的新消息。"

    "这么大的雨，她也许还没返校。等明天见面先跟她道个歉吧。"

    "可我也只是没陪她出去，又没说以后都不陪。"

    hide screen eotw_reset_quiet
    with eotw_reject_screen
    pause 0.25
    "我关掉屏幕。宿舍里很静，窗外的雨声听得格外清楚。"

    # 入睡时收掉天气画面，雨声渐远；后面的9/8清晨保留原跳转。
    hide screen eotw_rain_notice
    hide screen eotw_reset_clock
    hide screen eotw_reset_quiet
    $ renpy.music.stop(channel="eotw_rain_amb", fadeout=0.85)
    scene black
    with eotw_rain_sleep
    "听了一会儿，我睡着了。"

    $ eotw_rain_stop()

    jump main_0908


label main_0908:

    $ day_label = "9月8日"
    show screen date_badge

    # 承接昨夜黑屏，先让普通清晨成立。天气和手机界面均在此清干净。
    hide screen eotw_rain_notice
    hide screen eotw_reset_quiet
    hide screen eotw_reset_clock
    $ eotw_rain_stop()
    $ eotw_empty_stop()
    scene bg dorm_day at eotw_empty_waking
    with eotw_empty_wake
    $ bgm_if("audio/bgm/G大调小提琴与钢琴奏鸣曲.ogg")
    show screen eotw_reset_clock("6:40", "9月8日", "周一")
    with eotw_empty_screen
    $ eotw_empty_cue("alarm")
    "闹钟把我吵醒了。周一，六点四十分。"

    hide screen eotw_reset_clock
    with eotw_empty_screen
    # 末尾短鸟鸣和屋檐滴水可供后续重置复用；保安咳嗽仍由原旁白交代。
    $ eotw_empty_cue("morning")
    "雨已经停了，屋檐还滴着水。窗外几声鸟叫过后，楼下有人咳嗽了一声。"

    "对面的被子没动过。那群家伙真在网吧待了一夜？"

    # 只是回想不清：一次浅失焦，随后恢复，不插入虚构的梦境CG。
    show bg dorm_day at eotw_empty_thought
    with eotw_empty_cut
    "昨晚好像又做了怪梦。大雨里有人叫我，我回头，却只看见楼梯，一直往上，望不到头。"

    "我坐了一会儿。想不起后来怎么了，总觉得漏了什么事。"

    pro_name "又做怪梦了..."

    $ eotw_empty_stop()
    show bg dorm_day at eotw_empty_morning
    with eotw_empty_cut
    "我没再想那个梦，背着书包出了门。"

    scene bg playground_day at eotw_empty_after_rain
    with eotw_empty_scene
    "操场边积着水，落叶泡在里面。昨晚去网吧的人正陆续翻墙回来，边走边打哈欠。"

    "几个人从我身边经过，还在争昨晚那局该怪谁。"

    pause 0.16
    "平时这时候，猫猫早该喊我了。今天一直没听见。"

    scene bg classroom_day at eotw_empty_morning
    with eotw_empty_scene
    "教室的窗户半开着。我走到座位前，旁边那把椅子收在桌子底下。"

    # 第一次把目光落到空桌；其余机位不跟着呼吸或阅读时长移动。
    scene bg eotw_empty_desks at eotw_empty_morning
    with eotw_empty_cut
    "桌上没有书，桌洞也是空的。"

    pro_name "猫猫？"

    scene bg classroom_day at eotw_empty_morning
    with eotw_empty_cut
    pause 0.18
    "没人应。我看向门口。"

    "还没到吧。昨天下那么大雨，也许她今天才返校。"

    # 复用同一空桌构图，让“桌缝”成为第二次注意到的细节。
    scene bg eotw_empty_desks at eotw_empty_morning
    with eotw_empty_cut
    "我把书包塞进桌洞，才发现两张桌子隔开了一道缝。"

    pause 0.18
    "以前明明挨在一起。"

    "我伸手想把她的桌子拉回来，碰到桌沿，却又停住了。"

    scene bg classroom_day at eotw_empty_morning
    with eotw_empty_elapsed
    $ eotw_empty_cue("bell")
    "早读铃响了两遍，同学陆续坐下，猫猫的位置还是空的。"

    $ eotw_empty_stop()
    pause 0.20
    "走廊一有脚步声，我就抬头。进来的始终不是她，也没人隔着半条走廊喊“憨子”。"

    show shen armholdangle_neutral_1 at eotw_empty_shen
    with eotw_empty_reveal
    "沈照月从我旁边经过时，我叫住了她。"

    pro_name "月妈，猫猫今天请假了？"

    "沈照月停下脚步。"

    "她看了我一眼，又看向我旁边的空桌。"

    show shen armholdangle_questioning_2 at eotw_empty_shen
    with eotw_empty_expression
    shen_name "猫猫？"

    pro_name "茂灿星。"

    # 原文确实看向空桌时才换视线，不随每句台词摆动眼睛。
    show shen armholdangle_glance_questioning_1 at eotw_empty_shen
    with eotw_empty_expression
    "沈照月看着那张空桌，迟迟没接话。"

    # 第一处明确否认：收掉熟悉的晨间音乐，人物仍然只是自然困惑。
    pause 0.30
    shen_name "谁啊？"

    pause 0.22
    "我愣了一下。"

    pro_name "茂灿星啊。"

    pro_name "你没睡醒吗？就天天和我们待在一起的那个。"

    show shen armholdangle_surprised_1 at eotw_empty_shen
    with eotw_empty_expression
    shen_name "我们？"

    pro_name "短头发，个子不高，嗓门特别大。"

    pro_name "她做的薯片寿司，你也吃过，还夸海苔香。"

    show shen armholdangle_worried_4 at eotw_empty_shen
    with eotw_empty_expression
    shen_name "..."

    "她看了我一会儿，才迟疑着开口。"

    show shen armholdangle_hesitant_1 at eotw_empty_shen
    with eotw_empty_expression
    shen_name "程溯，你是不是记错名字了？"

    pro_name "怎么可能记错？"

    "我声音一高，周围几个人看了过来。"

    pro_name "她运动会四百米拿了第二，你不记得？"

    pro_name "她一直坐这儿，我同桌啊。"

    "沈照月顺着我指的方向，看向旁边的位置。"

    show shen armholdangle_questioning_4 at eotw_empty_shen
    with eotw_empty_expression
    shen_name "你一直自己坐啊。"

    shen_name "班主任说怕别人打扰你学习，特意把桌子分开的。"

    pause 0.20
    "我张了张嘴，一时没接上话。"

    pro_name "别闹了。这一点都不好笑。"

    # 正面认真回答，动作变化只作原地交叉淡化。
    show shen armholdfront_questioning_1 at eotw_empty_shen
    with eotw_empty_pose_change
    shen_name "我没跟你开玩笑。"

    show shen armholdfront_questioning_1 at eotw_empty_shen_lean
    "她往前靠了些。"

    show shen armholdfront_speaking_1 at eotw_empty_shen(True)
    with eotw_empty_expression
    shen_name "昨晚没睡好吗？"

    shen_name "是不是又在宿舍做题做到半夜了？"

    show shen armholdfront_worried_1 at eotw_empty_shen(True)
    with eotw_empty_expression
    pause 0.20
    "我没有回答。"

    # 她离开后仍是同一间教室，空景承担上课后的走神与等待。
    hide shen
    scene bg classroom_day at eotw_empty_wait
    with eotw_empty_elapsed
    $ eotw_empty_stop()
    "第一节课开始后，我一个字也没听进去。"

    "也许是猫猫找她一起捉弄我。我只盼着真是这样。"

    "我盯着门口，等她跳出来笑我上当。"

    # 最后回到已经看过两次的空桌，等来的仍然是空位。
    scene bg eotw_empty_desks at eotw_empty_wait
    with eotw_empty_cut
    pause 0.24
    "一直等到下课，她都没来。"

    # 接回原文下课后找班主任的全景；本场音量和界面在边界复位。
    $ eotw_empty_stop()
    hide screen eotw_reset_clock
    scene bg classroom_day at eotw_empty_bg
    with eotw_empty_cut

    # 下课后的普通询问，承接上一场全景；没有持续抖动的老师。
    $ eotw_empty_stop()
    $ eotw_rain_stop()
    show layer master at eotw_incident_layer_reset
    scene bg classroom_day at eotw_denial_bg
    show laoban at eotw_denial_teacher()
    with eotw_denial_cut
    $ eotw_denial_bell()
    "下课铃一响，我就推开椅子，快步走到班主任面前。"

    $ eotw_empty_stop()
    pro_name "老师，茂灿星今天请假了吗？"

    "班主任正整理教案，听见我的话，抬头看了过来。"

    pause 0.18
    ban_name "谁？"

    pause 0.24
    "又是这个反应。"

    pro_name "茂灿星。"

    pro_name "四百米跑了第二的那个，运动会那天您还夸她来着。"

    "班主任皱起眉。"

    pause 0.20
    ban_name "我们班没有这个人。"

    pro_name "怎么可能没有！"

    pause 0.14
    "我喊得太响，旁边说话的人都停了下来。"

    # “同桌”唤回真实发生过的耳机画面，尺寸沿用8/31原场。
    scene bg classroom_night at eotw_denial_bg
    show cg 0831mao3 at eotw_denial_qcg zorder 10
    with eotw_denial_recall
    pro_name "她是我同桌，一直坐在我旁边。"

    pro_name "短头发，大大咧咧的，大家都叫她猫猫。"

    # 后排的玩笑打断回忆；同学只从画外出声，不借别的主角充当群演。
    scene bg classroom_day at eotw_denial_bg
    with eotw_denial_return
    studenta_name "你家猫丢了？"

    "后排传来一声笑。"

    studentb_name "我们班好像真没有这个人吧。"

    pro_name "闭嘴！"

    # 猛地转身后视线落向座位；只切一次，不做循环摇镜。
    scene bg eotw_empty_desks at eotw_denial_bg
    with eotw_denial_return
    "我猛地转过身。"

    pause 0.22
    "笑声立刻停下。"

    "我盯着他们，盼着有人说一句“逗你的”。"

    pause 0.26
    "没人笑了。他们只看着我，连刚才起哄的那个也不说话。"

    # 先让质问独立落地，再以湖边相聚的旋律承接具体记忆。
    pro_name "你们怎么可能不认识？"

    pro_name "她运动会跑过四百米，她还在教室里做过薯片海苔寿司。"

    pro_name "她暑假作业没写完，是我和月妈帮她把本子拿回来的。"

    pro_name "图书馆停电的时候，她也在！"

    "我越说越快，这些事哪一件我不记得？"

    pause 0.22
    "还有周六那句“我还以为你会答应呢”。"

    pause 0.32
    "可我说了这么多，他们还是一脸茫然。"

    scene bg classroom_day at eotw_denial_bg
    show laoban at eotw_denial_teacher()
    with eotw_denial_cut
    ban_name "程溯，冷静一点。"

    # 老师只有抱臂原图；靠近只表达距离，按肩由原旁白交代。
    show laoban at eotw_denial_approach
    "他走过来，抬手按住我的肩膀。"

    show laoban at eotw_denial_teacher(True)
    ban_name "你先坐下。"

    pro_name "你也忘了？"

    "我盯着他的眼睛。"

    # 睡颜CG紧接着就是当时老师叫“瞎猫”的场景，画面与记忆有确切对应。
    scene cg 0902mao4 at eotw_denial_sleep_cg
    with eotw_denial_recall
    pro_name "你明明还拿她开过玩笑。"

    pro_name "你叫她“瞎猫”。图书馆停电那晚，还是你把我们三个带出来的！"

    scene bg classroom_day at eotw_denial_bg
    show laoban at eotw_denial_teacher(True)
    with eotw_denial_return
    ban_name "我真不知道你说的是谁。"

    pro_name "你们都在说谎。"

    pro_name "或者..."

    pause 0.24
    "我停了一下，还是说了出来。"

    pause 0.22
    pro_name "或者世界把她删掉了。"

    pause 0.32
    "教室里没人说话。我自己听着也觉得荒唐。"

    "以前纪明烛说这些，我还嫌她中二。"

    "连那批书都能不见，猫猫会不会也..."

    # 递水的人来自侧面；视线离开老师，教室仍是正常而清晰的。
    scene bg classroom_day at eotw_denial_bg
    with eotw_denial_cut
    studentc_name "你先喝口水。"

    "有人把水瓶递了过来。"

    studentd_name "要不去医务室吧。"

    studentd_name "你最近是不是太累了？"

    "我没接水瓶，旁边的人还在劝我去医务室。"

    pause 0.20
    "我明明在说猫猫，他们担心的却只有我。"

    pro_name "不是我记错了。"

    pause 0.18
    pro_name "我不可能记错。"

    # 原文开始看不清，才让空间失焦；不提前把同学的关心拍成幻觉。
    show layer master at eotw_denial_focus_loss
    "黑板上的字忽然看不清了。"

    show layer master at eotw_denial_hearing_loss
    show eotw_denial_eye at eotw_denial_eye() zorder 90
    "有人叫我，有人扶住我的胳膊。我抓紧讲桌边沿，想听清他们在说什么，声音却越来越远。"

    pro_name "猫猫还在。"

    pro_name "她一定还在。"

    show layer master at eotw_denial_faint
    show eotw_denial_eye at eotw_denial_eye(True) zorder 90
    "又是那阵眩晕。我抓着桌沿，眼前却晃得越来越厉害，连他们的脸也看不清了。"

    # 一次短暂晃开后落黑。清理master，不能让下一轮宿舍继承失焦。
    scene black
    with eotw_denial_blackout
    show layer master at eotw_incident_layer_reset
    $ eotw_empty_stop()
    "我再也抓不住桌沿。"

    "..."

    pause 0.8

    jump main_0908_after_first_reset


label main_0908_after_first_reset:

    $ day_label = "{s}9月8日{/s}"
    show screen date_badge

    scene bg dorm_day at eotw_rooms_bg
    with fade

    # 原日期与醒来转场已经执行。宿舍保持清楚，重放同一小段鸟鸣。
    hide screen eotw_erasure_phone
    hide screen eotw_reset_clock
    hide screen eotw_reset_quiet
    hide screen eotw_reject_phone
    hide screen eotw_reject_sms
    $ eotw_empty_stop()
    $ eotw_rain_stop()
    show layer master at eotw_incident_layer_reset
    show bg dorm_day at eotw_erasure_bg
    $ eotw_erasure_morning_tail()
    "我又躺在了宿舍床上。窗外的鸟叫停了，楼下保安咳嗽了一声。"

    $ eotw_empty_stop()
    pause 0.18
    "刚才醒来的时候，也是这两声，次序都没变。"

    show screen eotw_erasure_phone("clock")
    with eotw_erasure_screen_in
    "我按亮手机。周一，6:39。"

    pro_name "..."

    "我喘了几口气。班主任刚才还按着我的肩膀，怎么又躺回来了？"

    pause 0.20
    "6:39，比今早闹钟响的时候还早一分钟。"

    pro_name "噩梦..."

    show screen eotw_erasure_phone("contacts")
    with eotw_erasure_screen_in
    "话一出口，我自己也不信，赶紧翻开通讯录。"

    "字母M下面，“猫猫（茂灿星）”还在。"

    "头像也在。她凑得太近，整张笑脸挤满了画面。"

    pause 0.28
    "我盯着她的头像，慢慢松了口气。"

    # 看到联系人还在，才让先前耳机的旋律轻轻回来。
    pro_name "还在..."

    pro_name "只是个梦。"

    pro_name "吓死我了..."

    show screen eotw_erasure_phone("chat_first")
    with eotw_erasure_screen_in
    "我点进聊天框。周六早晨的消息还在。"

    mao_name "我还以为你会答应呢。"

    show screen eotw_erasure_phone("chat_both")
    mao_name "那我自己找点事做去。"

    show screen eotw_erasure_phone("call_ready")
    "我想听听她的声音，伸手去点通话键。"

    # 只闪头像一次，宿舍、日期和对白不跟着闪；熟悉的音乐在此中断。
    show screen eotw_erasure_phone("avatar_flash")
    "手指还没点下去，头像突然闪了一下。"

    pause 0.18
    pro_name "..."

    show screen eotw_erasure_phone("avatar_fade")
    "头像从边缘开始褪色。头发、眼睛，连笑着的嘴角也淡下去，最后只剩一块灰白的空格。"

    show screen eotw_erasure_phone("avatar_empty")
    pro_name "别..."

    show screen eotw_erasure_phone("garbled")
    "聊天框里的字也乱了，笔画挤在一起，变成一串乱码。"

    mao_name "锟斤拷锟斤拷锟斤拷／锟斤拷＝NULL"

    pro_name "别动！"

    # 当前两条旧消息由下到上退去；后面的历史痕迹另随对应旁白推进。
    show screen eotw_erasure_phone("delete_recent")
    "我冲着手机喊。最下面那条消息消失了，紧接着是上一条，连聊天气泡也没留下。"

    show screen eotw_erasure_phone("recent_gone")
    pro_name "停下来！"

    show screen eotw_erasure_phone("history")
    "我拼命往上翻，想找一条还在的。"
    "问作业的，问我身体好点没有的，还有那些表情包和催我睡觉的语音，刚翻出来就没了。"

    show screen eotw_erasure_phone("copy_lost")
    "我试着截图，却没反应。长按一条消息想复制，菜单还没出来，消息就没了。"

    show screen eotw_erasure_phone("chat_empty")
    pause 0.20
    "再往上翻，什么也没有。"

    show screen eotw_erasure_phone("contacts_gap")
    "我退回通讯录，字母M下面也找不到“猫猫（茂灿星）”了。"

    show screen eotw_erasure_phone("contacts_shift")
    "原本排在她后面的名字挪了上来。"

    pro_name "怎么会..."

    show screen eotw_erasure_phone("hand")
    "我的手开始发抖。"

    pro_name "不对。"

    pro_name "不对不对不对..."

    show screen eotw_erasure_phone("search")
    "我搜“茂灿星”，没有。换成“猫猫”，还是没有。"

    show screen eotw_erasure_phone("call")
    "我照着记得的号码拨过去，听筒里却提示号码不存在。"

    show screen eotw_erasure_phone("retry")
    "我又拨了一遍，还是同样的提示。"

    pause 0.28
    "这串数字看过一次就记住了，怎么可能输错？"

    # 手机收进口袋前清掉本场界面；下一句仍用原来的走廊转场。
    hide screen eotw_erasure_phone
    with eotw_erasure_screen_out
    $ eotw_empty_stop()
    show layer master at eotw_incident_layer_reset

    scene bg corridor_day at bg_cover
    with fade

    # 先前手机收起和走廊转场已执行。本场所有异常都留到结尾。
    hide screen eotw_erasure_phone
    hide screen eotw_search_phone
    $ eotw_empty_stop()
    $ eotw_rain_stop()
    show bg corridor_day at eotw_search_bg
    show layer master at eotw_search_rush
    "我把手机塞进口袋，翻身下床，踩着鞋帮冲出宿舍。"

    show layer master at eotw_incident_layer_reset
    scene bg eotw_stair_prevent_steps at eotw_search_bg
    with eotw_search_cut
    "下楼时手扶了一把栏杆，掌心沾上凉水。"

    scene bg playground_day at eotw_search_bg
    with eotw_search_arrival
    "拐过小操场，女生宿舍那栋红砖楼出现在眼前。"

    pro_name "茂灿星！"

    # 跟随“仰头”把注意力移到原图右侧红砖楼；呼喊之间让空画面停住。
    scene bg eotw_search_redbrick at eotw_search_bg
    with eotw_search_look
    "喊完，我仰头盯着楼上的窗户。"

    pro_name "猫猫！你在吗！"

    pause 0.28
    "窗户还关着，没人探头。"

    pro_name "猫猫！"

    pro_name "我知道你在里面！"

    # 先听见响铃，直到第12句才揭示闹钟。
    $ eotw_search_alarm(False)
    "我正要再喊，忽然听见口袋里的铃声，赶紧掏出手机。"

    pause 0.16
    "是她？"

    show screen eotw_search_phone("alarm")
    with eotw_erasure_screen_in
    $ eotw_search_alarm(True)
    "屏幕上却写着“闹钟”，6:40。"

    # 膝盖磕地只下坠一次；手机保持清晰，正文不随主观镜头晃动。
    scene bg eotw_search_ground at eotw_search_bg
    with eotw_search_cut
    show layer master at eotw_search_drop
    "我没顾上关闹钟，腿一软，膝盖磕在了水泥地上。"

    show layer master at eotw_incident_layer_reset
    show screen eotw_search_phone("contacts")
    with eotw_erasure_screen_in
    "手机还攥在手里。我低头又去找那个名字，还是没有。"

    pause 0.25
    "刚才明明还在的。我亲眼看着它没了。"

    # 宿管的声音从画外打断找名字；不借用其他人物立绘。
    hide screen eotw_search_phone
    with eotw_erasure_screen_out
    $ eotw_empty_stop()
    dorm_manager_name "大清早干什么！"

    scene bg eotw_search_redbrick at eotw_search_bg
    with eotw_search_cut
    "宿管阿姨从门卫室走出来。"

    dorm_manager_name "这里是女生宿舍门口，赶紧离远点！"

    "我撑着地面爬起来。"

    pro_name "阿姨，茂灿星住在哪个宿舍？"

    pause 0.16
    dorm_manager_name "谁？"

    pro_name "茂灿星。"

    "我抬手比了比她的身高。"

    pro_name "个子不高，短头发，平时说话特别大声。"

    pro_name "您一定认识她！"

    dorm_manager_name "找人也不能在这儿大喊大叫啊。"

    "她站在门口，皱着眉看我。"

    dorm_manager_name "我们楼里的学生，我比你清楚。"

    # “没有”落在稳定画面上，留一个听清之后的空隙。
    pause 0.25
    dorm_manager_name "这楼里没有叫茂灿星的。"

    pro_name "您再想想！"

    pro_name "她住在三楼，她有时候回来晚了，还求您别登记她名字。"

    dorm_manager_name "你先别喊了！"

    dorm_manager_name "你哪个班的？"

    # 楼上出现围观，才把视线抬高；连续的画外对白共享一个机位。
    scene bg eotw_search_upper at eotw_search_bg
    with eotw_search_look
    "我还站着没走。楼上几扇窗帘掀开了，有人推开窗往下看。"

    girl_a_name "谁啊？"

    girl_a_name "大清早跑女生宿舍表白？"

    girl_b_name "好像表白失败了。"

    girl_b_name "哎，他是不是哭了？"

    pause 0.18
    "楼上有人笑了。我仰着头，在探出窗口的人里找她。"

    "要是猫猫在，早该趴在窗台上骂我“憨子你有病啊”了。"

    pause 0.42
    "可我等了半天，还是没见到她。"

    pro_name "你们听我说！"

    "我的嗓子已经发疼。"

    pro_name "这个世界不对！"

    pro_name "你们的记忆被改过！"

    pro_name "她明明就住在这里，你们怎么会不记得？"

    # 喊完没有得到回应，退回远景；把孤立感交给空旷的操场。
    scene bg playground_day at eotw_search_alone
    with eotw_search_look
    "楼上还有人在笑。我攥着手机，却连一条她的消息都拿不出来。"

    "纪明烛提醒过我，别因为别人都不记得，就否定自己的记忆。"

    pause 0.24
    "可现在，谁肯听我说？"

    pause 0.18
    pro_name "她不是我幻想出来的..."

    "我声音低了下去。"

    pro_name "我记得她。"

    pause 0.32
    pro_name "我明明记得她。"

    # 到原文发白时才出现异常：地面明暗先收再拉回，视野轻微错位后停住。
    show bg playground_day at eotw_search_reverse
    show eotw_search_glare at eotw_search_glare() zorder 8
    show layer master at eotw_search_whiten
    "眼前开始发白。旗子忽然往回摆了一下，教学楼的影子缩短，又猛地拉长。"

    "我撑住膝盖，想站稳。"

    pro_name "别再来这一套。"

    "又要回去了。"

    pause 0.18
    pro_name "别想让我也忘记。"

    show layer master at eotw_search_collapse
    show eotw_search_glare at eotw_search_glare(True) zorder 8
    "眩晕越来越重，我撑不住了。"

    # 失声时整场收黑；对白层和日期不参与模糊，也没有新增撞击声。
    scene black
    with eotw_search_blackout
    show layer master at eotw_incident_layer_reset
    $ eotw_empty_stop()
    pause 0.24
    "我还想喊她，嘴里却没发出声音。"

    pause 0.30
    "..."

    pause 0.8

    # 原jump继续进入6:38；清场只恢复本场改动，不触碰剧情变量。
    hide screen eotw_search_phone
    hide screen eotw_erasure_phone
    hide eotw_search_glare
    show layer master at eotw_incident_layer_reset
    $ eotw_empty_stop()

    jump main_0908_after_second_reset


label main_0908_after_second_reset:

    scene bg dorm_day at eotw_rooms_bg
    with fade

    # 承接第二次重置的原宿舍入口；时间没有闹铃，先让6:38被看清。
    hide screen eotw_search_phone
    hide screen eotw_erasure_phone
    $ eotw_empty_stop()
    $ eotw_rain_stop()
    show layer master at eotw_incident_layer_reset
    show bg dorm_day at eotw_montage_room(0)
    $ bgm_if("audio/bgm/中断的画卷.ogg")
    show screen eotw_montage_clock("6:38")
    with eotw_erasure_screen_in
    "手机上是周一，6:38。"

    hide screen eotw_montage_clock
    with eotw_erasure_screen_out
    "我下床走了两圈，手机在汗湿的手里打滑。"

    "她最后那条消息到底是什么意思？"

    # 这是脑中记起的一句话，不恢复已经消失的聊天记录。
    pause 0.22
    "“那我自己找点事做去。”"

    "她会去哪里？"

    "图书馆、湖边，还有她说过的那段楼梯..."

    "上次她说过，想去图书馆探险，说不定能解决谜团。"

    pro_name "探险..."

    pause 0.20
    "我停下脚步。"

    pro_name "她说要自己找点事做。"

    # 抓住线索，画面只在这一处往前收紧。
    show bg dorm_day at eotw_montage_resolve
    pro_name "图书馆。"

    pause 0.18
    pro_name "对，图书馆。"

    "她会不会自己去查了？先去图书馆看看。"

    scene bg library_day at eotw_montage_bg
    with eotw_montage_arrive
    "我冲进图书馆，在书架间找了一圈，没有看见她。"

    "那晚停电后，我们怎么也走不出去。她会不会也被困住了？我拉上窗帘，伸手去关灯。"

    scene bg library_dark at eotw_montage_library
    with eotw_montage_dark
    show eotw_montage_eye at eotw_montage_eye_pain zorder 8
    show layer master at eotw_montage_pain
    "最后一盏灯灭了，胸口猛地一紧，疼得我吸不进气。"

    scene black
    with eotw_montage_fast
    show layer master at eotw_incident_layer_reset
    pause 0.24
    "再往后，我就什么也不知道了。"

    scene bg dorm_day at eotw_montage_room(1)
    with eotw_montage_wake
    show screen eotw_montage_clock("6:37")
    with eotw_erasure_screen_in
    "周一，6:37。"

    "比刚才又早一分钟。"

    hide screen eotw_montage_clock
    with eotw_erasure_screen_out
    show bg dorm_day at eotw_montage_gap(1)
    "可刚才赶去图书馆的经过，怎么都想不起来了。我只记得自己站在开关旁。"

    "先不管了。如果还能往前回，能不能回到她发消息的时候？"

    scene bg library_dark at eotw_montage_library
    with eotw_montage_cut
    "我又去了图书馆，把灯关掉。"

    # 第二遍省去赶路，只留下关灯后的空白和提前的一分钟。
    scene black
    with eotw_montage_fast
    pause 0.18
    scene bg dorm_day at eotw_montage_room(2)
    with eotw_montage_fast
    show screen eotw_montage_clock("6:36")
    with eotw_erasure_screen_in
    "周一，6:36。"

    hide screen eotw_montage_clock
    with eotw_erasure_screen_out
    show bg dorm_day at eotw_montage_gap(2)
    "昨晚做过的几道题也记不清了，明明都写过一遍。"

    # 第三遍再缩短；不增加原文没有的时间或记忆内容。
    scene bg library_dark at eotw_montage_library
    with eotw_montage_fast
    pause 0.10
    scene black
    with None
    pause 0.12
    scene bg dorm_day at eotw_montage_room(3)
    with eotw_montage_fast
    show screen eotw_montage_clock("6:35")
    with eotw_erasure_screen_in
    "下一次，6:35。"

    hide screen eotw_montage_clock
    with eotw_erasure_screen_out
    scene bg eotw_montage_hospital at eotw_montage_memory
    show eotw_montage_eye at eotw_montage_eye_amount(0.38) zorder 8
    with eotw_montage_recall
    "我记得住院时猫猫坐在我身边，却想不起她当时对我说了什么。"

    # 还能想起病房，但话语抓不住；退回同一间逐渐失焦的宿舍。
    scene bg dorm_day at eotw_montage_gap(3)
    with eotw_montage_recall
    "再来一次，我还会忘掉什么？"

    pause 0.28
    "可时间还在往前退。我还得再试。"

    scene bg library_dark at eotw_montage_library
    with eotw_montage_cut
    "一次。"

    # 次数由原文说明，剪辑只是压缩印象。没有自动循环，也不快进台词。
    scene black
    with None
    pause 0.22
    scene bg dorm_day at eotw_montage_room(3)
    with None
    pause 0.22
    scene bg library_dark at eotw_montage_library
    with None
    pause 0.22
    "十次。"

    # 第二组剪得更短，终点留黑；不做满屏白闪或持续抖动。
    scene black
    with None
    pause 0.12
    scene bg dorm_day at eotw_montage_room(3)
    with None
    pause 0.14
    scene bg library_dark at eotw_montage_library
    with None
    pause 0.16
    scene black
    with None
    pause 0.16
    "一百次。"

    scene bg library_dark at eotw_montage_exhausted
    with eotw_montage_wake
    "后来连次数也记不清了。每次醒来都更早，忘掉的事也越来越多。"

    show eotw_montage_eye at eotw_montage_eye_close zorder 8
    "有时还在流泪，却想不起刚才为什么哭。我怕连要做什么都会忘，只好一遍遍默念。"

    # 念到名字时，所有快速剪辑停住。最后六句交给原旁白与静止的黑场。
    scene black
    with eotw_montage_blackout
    show layer master at eotw_incident_layer_reset
    pause 0.35
    "猫猫叫茂灿星。"

    "她在周六邀请我出去。"

    pause 0.20
    "我拒绝了她。"

    "她可能一个人去学校探险了。现在谁都不记得她。"

    pause 0.26
    "我要回去救她。"

    pause 0.30
    "只要还记得要去找她，别的忘了就忘了。"

    pause 0.65

    # 仅恢复演出状态。下面原有9月7日、家中醒来与后续剧情保持原样。
    hide screen eotw_montage_clock
    hide eotw_montage_eye
    show layer master at eotw_incident_layer_reset
    $ eotw_empty_stop()
    $ eotw_rain_stop()

    $ day_label = "{s}9月7日{/s}"
    show screen date_badge

    scene bg mc_room_day at eotw_rooms_bg
    with fade

    # 承接原9月7日和家中醒来；四处找她之前，先看清确实回到了周日。
    hide screen eotw_montage_clock
    hide screen eotw_final_phone
    hide screen eotw_final_clock
    $ eotw_empty_stop()
    $ eotw_rain_stop()
    show layer master at eotw_incident_layer_reset
    show bg mc_room_day at eotw_final_sunday
    show screen eotw_final_clock("9月7日", "周日")
    with eotw_erasure_screen_in
    "周日，6:39。"

    hide screen eotw_final_clock
    with eotw_erasure_screen_out
    "身下是家里的床。我赶紧翻开通讯录，去找她的名字。"

    # 周日仍然记得完整号码；只表现原文确认的拨号失败。
    show screen eotw_final_phone("call_failed", "9月7日", "周日")
    with eotw_erasure_screen_in
    "通讯录、聊天记录、班级群里，都找不到她。按记得的号码拨过去，还是提示号码不存在。"

    hide screen eotw_final_phone
    with eotw_erasure_screen_out
    pause 0.20
    "还不够早。"

    show bg mc_room_day at eotw_final_resolve
    "再回一天，回到周六她找我的时候。这次我一定答应。"

    scene bg library_dark at eotw_final_library
    with eotw_final_depart
    "我又赶回学校，走进图书馆。"

    # 把几次循环压成一组有限剪辑；不再逐次列出分钟。
    scene black
    with None
    pause 0.18
    scene bg mc_room_day at eotw_final_sunday
    with None
    pause 0.24
    scene bg library_dark at eotw_final_library
    with None
    pause 0.24
    "后来已经分不清是哪一次了。关灯，疼得站不住，再醒过来时，手机上的时间又早了一点。"

    show bg library_dark at eotw_final_worn_library
    "一些同学的名字想不起来了，去过的地方也忘了。连猫猫家怎么走，我都记不全。"

    # “有一回”切入坐在床上的回忆，画面仍是自己的空房间。
    scene bg mc_room_day at eotw_final_memory_room
    show eotw_final_eye at eotw_final_eye(0.30) zorder 8
    with eotw_final_recall
    pause 0.30
    "有一回，我坐在床上，怎么都想不起她笑起来是什么声音。"

    # 只有称呼重新想起来，没有播放不存在的笑声或“憨子”录音。
    pause 0.50
    show bg mc_room_day at eotw_final_word
    "想了很久，才记起她叫我的那声“憨子”。"

    pause 0.35
    pro_name "别让我忘了她..."

    pause 0.45
    pro_name "其他的随便拿。"

    pause 0.45
    scene bg library_dark at eotw_final_library
    with eotw_final_depart
    "我又坐了一会儿，还是起身去了图书馆。"

    # 原日期变更及家中转场保持在原位置，星期六暂时恢复清晰与颜色。
    $ day_label = "{s}9月6日{/s}"
    show screen date_badge
    scene bg mc_room_day at eotw_rooms_bg
    with fade
    show bg mc_room_day at eotw_final_room
    show screen eotw_final_clock("9月6日", "周六")
    with eotw_erasure_screen_in
    "周六，6:39。"

    "终于回来了。6:31、6:34，她那两条消息应该已经到了。"

    hide screen eotw_final_clock
    with eotw_erasure_screen_out
    show bg mc_room_day at eotw_final_hope
    "这次不说下次了。我现在就答应她。"

    # 不显示猫猫头像或旧短信；“没有未读”也不清空其他人的聊天列表。
    show screen eotw_final_phone("unread", "9月6日", "周六")
    with eotw_erasure_screen_in
    "我打开聊天软件，没有未读消息。"

    show screen eotw_final_phone("search", "9月6日", "周六")
    with eotw_erasure_screen_in
    "搜“茂灿星”，没有结果。翻通讯录，也没有。"

    # 这次连号码也输不全，不出现“拨号失败”的结果。
    show screen eotw_final_phone("missing_digits", "9月6日", "周六")
    with eotw_erasure_screen_in
    pause 0.28
    "我试着输入她的号码，却突然想不起最后四位。"

    hide screen eotw_final_phone
    with eotw_erasure_screen_out
    show bg mc_room_day at eotw_final_empty_room
    "我还记得她在等我回复，记得我说“下次吧”。"

    pause 0.25
    "可这个周六，连那两条消息都没收到。"

    "连她发消息的那个早晨，都已经变了。"

    pause 0.45
    "我忘了那么多才回来，她还是不在。"

    # 同一闹钟打断静止的房间，不再晃手机或做惊跳。
    show screen eotw_final_phone("alarm", "9月6日", "周六")
    with eotw_erasure_screen_in
    $ eotw_final_alarm()
    "手机又响了。6:40，还是那个闹钟。"

    # 维持原镜头和响铃，读多久由玩家决定。
    pause 0.35
    "我坐着没动，任它响。"

    # 末句读完后再离场；原return仍负责结束这条分支。
    pause 0.85
    hide screen eotw_final_phone
    hide screen eotw_final_clock
    with eotw_erasure_screen_out
    scene black
    with eotw_final_blackout
    $ renpy.music.stop(channel="eotw_empty_fx", fadeout=0.45)
    pause 0.50
    $ eotw_empty_stop()
    $ eotw_rain_stop()
    $ bgm_if(None, fadeout=0.0)
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    hide eotw_final_eye
    hide screen date_badge
    show layer master at eotw_incident_layer_reset
    "目前做到了这里，希望大家能一起来群里聊天呀1006204465"
    "目前做到了这里，希望大家能一起来群里聊天呀1006204465"
    "目前做到了这里，希望大家能一起来群里聊天呀1006204465"
    "目前做到了这里，希望大家能一起来群里聊天呀1006204465"

    # Demo当前写到这里；后续加入“继续 / 我放弃了”选项时替换此处。
    return


label main_0906_accept:

    pro_name "行，过来吧，我给你讲题。"

    mao_name "这才对嘛！等我，我一会儿就到。"

    "真是拿她没办法。"

    centered "—— 猫猫线 ——"
    "目前做到了这里，希望大家能一起来群里聊天呀1006204465"
    "目前做到了这里，希望大家能一起来群里聊天呀1006204465"
    "目前做到了这里，希望大家能一起来群里聊天呀1006204465"

    return

