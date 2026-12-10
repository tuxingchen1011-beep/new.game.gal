# -*- coding: utf-8 -*-
# End Of The World — 演出辅助脚本总集
#
# 由原来的 29 份 eotw 脚本合并。正文仍使用原来的名称，无须改调用。
# 按原文件的加载顺序排列；每节先归零 init offset，再保留原节的设置。
# 不要直接删除 offset：序章与常规演出的初始化优先级不同。
# 后续演出定义可继续添加到本文件，并在此目录注明场景。
# 原文件及对应 rpyc 已由部署步骤备份到游戏目录外的 codex_backups。
#
# 目录（搜索“第 NN 节”可跳转）：
# 第 01 节 | eotw_0831_direction.rpy | 8/31 全日演出。仅由该日剧情显式调用，不改变后续章节。
# 第 02 节 | eotw_blackout_direction.rpy | 9/1：图书馆停电。只在本场显式调用；固定机位，不改全局画面与音频配置。
# 第 03 节 | eotw_cafeteria_gossip_direction.rpy | 9/1食堂收尾：家徽、穿搭闲聊与程溯的疑问。仅本场显式调用。
# 第 04 节 | eotw_chemistry_direction.rpy | 化学课：讲台、练习册、邻座耳语三个注意力落点；保持前场立绘尺度。
# 第 05 节 | eotw_classroom_care_direction.rpy | 第二节晚自习：掌机闲聊、住院回忆、约好一起取录像。
# 第 06 节 | eotw_classroom_intro_direction.rpy | 教室初聚（进门至三人分工）：先听到、再看到；以反应和视线组织画面。
# 第 07 节 | eotw_detective_agreement_direction.rpy | 9/1课间：从发呆到决定调查，最后收回纪明烛留下的疑点。
# 第 08 节 | eotw_dorm_walk_direction.rpy | 8/31夜送宿舍：活泼感谢、关心睡眠、门口告别；只供本场显式调用。
# 第 09 节 | eotw_earphone_direction.rpy | 晚自习耳机：抄题、递耳机、旋律触发回想、下课打趣。
# 第 10 节 | eotw_inquiry_direction.rpy | 9/1课间调查：同学提供线索，再回座位商量。仅本场显式调用。
# 第 11 节 | eotw_ji_anchor_direction.rpy | 9月1日夜间走廊：纪明烛提出记忆约定。仅在本场显式调用。
# 第 12 节 | eotw_ji_corridor_direction.rpy | 纪明烛走廊夜谈：独处、学号测试、背面图案、记忆的追问与离场。
# 第 13 节 | eotw_ji_intro_direction.rpy | 纪明烛初见：调侃、留联系方式、带路。只在本段显式调用。
# 第 14 节 | eotw_library_bottle_direction.rpy | 9/1图书馆饮料事件；原地换姿势，只在瓶子落地时轻惊一次。
# 第 15 节 | eotw_library_intro_direction.rpy | 9/1图书馆开场与特调组命名。仅本段显式调用。
# 第 16 节 | eotw_library_permission_direction.rpy | 图书馆问监控、走廊商量申请批示；只在本段显式调用。
# 第 17 节 | eotw_lunch_direction.rpy | 9/1主线午饭：坚持记忆、暂时吃饭、走神与辣条；仅此段显式调用。
# 第 18 节 | eotw_memory_direction.rpy | 8/31 夜谈到9/1查书：纸张仅展示原剧情中的信息，不拦截点击或参与分支。
# 第 19 节 | eotw_missing_workbook_direction.rpy | 9/1复习册消失：邻座、讲台、同学议论、程溯的沉默；仅本场显式调用。
# 第 20 节 | eotw_morning_notice_direction.rpy | 9/1清晨与公告栏：只供本场显式调用，不改后续章节的公共演出。
# 第 21 节 | eotw_night_copy_direction.rpy | 9/1 晚：走廊恶作剧、领取批示、监控室拷录像。
# 第 22 节 | eotw_office_direction.rpy | 办公室 / 自习段落专用：短暗场省略没有对应素材的拥抱动作。
# 第 23 节 | eotw_office_retrieval_direction.rpy | 取回作业：门外等候 → 引开老师 → 墙角确认 → 取本撤离 → 回班。
# 第 24 节 | eotw_prologue_flash_fx.rpy | 序章闪回：10 个确定帧，每帧 0.2 秒。只处理序章画面。
# 第 25 节 | eotw_registration_direction.rpy | 9/1午休查表：门外、教务处、登记表、走廊安慰；仅本场显式调用。
# 第 26 节 | eotw_return_homework_direction.rpy | 归还作业：沈照月主动帮忙、短暂拥抱、归还、回班与独处。
# 第 27 节 | eotw_school_gate_direction.rpy | 8/31 校门开场专用演出；由正文显式调用，其他段落不共用这些动作。
# 第 28 节 | eotw_sushi_direction.rpy | 第一节晚自习做寿司；仅由该场显式调用。
# 第 29 节 | eotw_zhu_lunch_direction.rpy | 9/1食堂：朱小悠入场、调侃、诅咒之书与探险提议。仅此段显式调用。
# 第 30 节 | 9/1夜聊至9/2午饭前：短信、噩梦、补眠与午饭分开。
# 第 31 节 | 9/2午休重返图书馆：门前坦白、水瓶验证与手电引路。
# 第 32 节 | 9/2午饭回班：送饭打趣、隐瞒异常与约好看录像。
# 第 33 节 | 9/2晚自习：停电闲谈、Q版鬼故事与运动会通知。
# 第 34 节 | 9/2放学：运动会打趣、湖边许愿与合照晚安。
# 第 35 节 | 第二次9/2清晨至午休：重复确认、纪明烛失忆与重新约定。
# 第 36 节 | 第二次9/2夜晚：短信拒约、庭院对账与带着疑问入睡。
# 第 37 节 | 9/3清晨：确认日期、WNRE纸条与练习册记忆分歧。
# 第 38 节 | 9/3天台：日期核对、猫猫闯入与楼梯失足。
# 第 39 节 | 再次9/3：惊醒、猫猫受伤与纪明烛重新建立共识。
# 第 40 节 | 再次9/3午饭：抢鸡腿、纪明烛的误会与四人同桌。
# 第 41 节 | 再次9/3夜晚：零食邀约、缺月与水月、湖边聚会及护送。
# 第 42 节 | 再次9/3深夜：关灯验月、局部拨水、WNRE约定与宿舍收夜。
# 第 43 节 | 9/4早晨至午休：日期与纸条、猫猫练跑、树荫零食和小悠打趣。
# 第 44 节 | 9/4午后：楼梯口失态、数学考试走神、欲言又止与窗边饮料。
# 第 45 节 | 9/4晚自习：讲题、课间失言、对答案和放学后的约定。
# 第 46 节 | 9/4收夜：同行打闹、楼下的决定与回寝后的犹豫。
# 第 47 节 | 9/5开场：教室集合、纸条确认、诗人方阵与看台合照。
# 第 48 节 | 9/5长跑：看台加油、赛后拌嘴、午饭过渡与发现跛行。
# 第 49 节 | 9/5包扎：走廊问伤、空教室照顾与两个人的秘密。
# 第 50 节 | 9/5四百米：赛前打趣、异常追赶、终点事故与意识中断。
# 第 51 节 | 再次9/5清晨：确认日期、重新相认与运动会寻找无果。
# 第 52 节 | 再次9/5午饭：想起跳远、台阶避伤与欲言又止的告别。
# 第 53 节 | 再次9/5四百米：第四道换人、等待落空、赛后安慰与图书馆来信。
# 第 54 节 | 再次9/5图书馆门外：实验争执、记忆恐惧与被拉住的冒险。
# 第 55 节 | 再次9/5门外失控：支走学妹、记忆崩溃与第一次安慰。
# 第 56 节 | 再次9/5门外承诺：害怕、分歧与替她记住。
# 第 57 节 | 再次9/5走回教室：暂缓调查、起身与余韵。
# 第 58 节 | 再次9/5放学：发卷、校门口报分与约好补习。
# 第 59 节 | 9/6拒约清晨：未读消息、独自刷题与12:13失去意识。
# 第 60 节 | 重置后独自刷题：6:39、无人联系的周末与返校前的犹豫。
# 第 61 节 | 9/7暴雨返校：广播、人群、空宿舍与夜雨中的手机。
# 第 62 节 | 9/8清晨：空座、沈照月的困惑与等到下课的落空。
# 第 63 节 | 9/8下课求证：集体否认、确凿的回忆与第一次眩晕。
# 第 64 节 | 第一次重置后的手机：6:39、短暂安心与联络痕迹逐层消失。
# 第 65 节 | 女生宿舍门前：6:40闹钟、无人承认的猫猫与第二次重置。
# 第 66 节 | 主动回溯：递减的分钟、遗失的记忆与最后默念的名字。
# 第 67 节 | 回到周六：未完成的号码、仍旧缺席的人与6:40的闹钟。
# 第 68 节 | 纪明烛前传第一天：遗忘感、栏杆异常与夜间记录。
# 第 69 节 | 纪明烛前传第二天：被替换的笔记、记忆的矛盾与留给明天的提醒。
# 第 70 节 | 纪明烛前传第三天：提醒被替换、回溯推理与不落笔的验证。
# 第 71 节 | 新宿舍与卧室背景：统一画布、灯光差分与重新取景。
# 第 72 节 | 纪明烛前传第四天：试探伪装、把记录改写成故事。
# 第 73 节 | 纪明烛外传第五天：确认记录、返校试探与重新认识程溯。
# 第 74 节 | 纪明烛外传：天台独处、打听超忆症与走廊测试。
# 第 75 节 | 纪明烛外传：藏起练习册、伪装笔记与楼梯口的备用纸条。
# 第 76 节 | 纪明烛外传：复习册的集体改口、新书与共同见证者。
# 第 77 节 | 纪明烛外传：教务处核实与走廊上未说出的请求。
# 第 78 节 | 纪明烛外传：消失的藏书、两张纸条与夜间的记录。
# 第 79 节 | 纪明烛外传：门边观察、水瓶验证与双手电引路。
# 第 80 节 | 纪明烛外传：第四份记录与停电后的校园传说。
# 第 81 节 | 纪明烛外传：夜间消息、曝光与未写完的记录。
# 第 82 节 | 纪明烛外传：轮回清晨与无法核对的笔记。
# 第 83 节 | 纪明烛外传：天台迟疑、陌生的同学与家徽追问。
# 第 84 节 | 纪明烛外传9月3日清晨：收到WNRE纸条。
# 第 85 节 | 纪明烛外传9月3日天台：困倦、失焦与楼梯黑场。
# 第 86 节 | 纪明烛外传再次9月3日：惊醒与“出来”纸条。

# ============================================================================
# 第 01 节 | 8/31 全日演出。仅由该日剧情显式调用，不改变后续章节。
# 原文件：eotw_0831_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 8/31 全日演出。仅由该日剧情显式调用，不改变后续章节。
# 第三版：固定背景；补齐差分短淡化，并统一地点切换的淡出、淡入。

# 等待主脚本的 CH_* 常量完成定义；仅影响本文件。
init offset = 10

# 场景只过渡主画面层；对话框先淡出、场景完成后再淡入。
# None: Pause 让分层转场等待完成，避免对话框在场景淡化途中自动出现。
# 差分使用短交叉淡化；地点切换使用淡出、淡入，不引入镜头运动。
define eotw_0831_expression = {"master": Dissolve(0.20)}
define eotw_0831_scene = {"master": Fade(0.40, 0.10, 0.60), None: Pause(1.10)}
define eotw_0831_opening = {"master": Fade(0.25, 0.10, 0.65), None: Pause(1.00)}

# 固定背景：不平移、不缩放、不摇晃，始终使用标准构图。
transform eotw_0831_bg_fixed:
    xysize (config.screen_width, config.screen_height)
    fit "cover"
    align (0.5, 0.5)
    zoom 1.0
    xoffset 0
    yoffset 0

# 保留第一版的名称与参数，已有引用仍可解析，但不再执行任何背景运动。
transform eotw_0831_bg_open:
    eotw_0831_bg_fixed

transform eotw_0831_bg_to(dx=0, dy=0, magnify=1.055, seconds=0.55):
    eotw_0831_bg_fixed

transform eotw_0831_bg_startle:
    eotw_0831_bg_fixed

transform eotw_0831_bg_corridor:
    eotw_0831_bg_fixed

transform eotw_0831_bg_reset:
    eotw_0831_bg_fixed

transform eotw_0831_bg_walk:
    eotw_0831_bg_fixed

transform eotw_0831_pose(px=CH_RIGHT_X, size=1.0):
    xanchor 0.5
    xpos eotw_dialogue_x(px)
    xoffset 0
    yalign 0.0
    yoffset CH_DOWN
    zoom (CH_ZOOM * size)
    alpha 1.0

# 教室沿用校门、纪明烛初见的画布基准，避免 scene 后缺少旋转留白而整体上浮。
# 仅本段调用；新版叉腰通过 size=1.06 对齐前段插兜姿势的头脸大小。
transform eotw_0831_classroom_pose(px, size=1.0):
    xanchor 0.5
    yanchor 0.0
    xpos eotw_dialogue_x(px)
    ypos 0
    xoffset 0
    yoffset CH_DOWN
    zoom (CH_ZOOM * size)
    rotate 0
    rotate_pad True
    alpha 1.0

transform eotw_0831_enter(px=CH_RIGHT_X, side=1, size=1.0):
    eotw_0831_pose(px, size)
    xpos eotw_dialogue_x(px + side * 45)
    alpha 0.0
    ease 0.42 xpos eotw_dialogue_x(px) alpha 1.0

transform eotw_0831_move(px=CH_RIGHT_X, size=1.0, seconds=0.45):
    xanchor 0.5
    yalign 0.0
    xoffset 0
    ease seconds xpos eotw_dialogue_x(px) zoom (CH_ZOOM * size) yoffset CH_DOWN alpha 1.0

transform eotw_0831_nod(px=CH_RIGHT_X, size=1.0):
    eotw_0831_pose(px, size)
    ease 0.12 yoffset (CH_DOWN + 5)
    ease 0.20 yoffset CH_DOWN

transform eotw_0831_lift(px=CH_RIGHT_X, size=1.0):
    eotw_0831_pose(px, size)
    ease 0.11 yoffset (CH_DOWN - 8)
    ease 0.18 yoffset CH_DOWN

transform eotw_0831_leave(px=300):
    xanchor 0.5
    yalign 0.0
    ease 0.68 xpos eotw_dialogue_x(px) alpha 0.0

# 兼容第一版调用：行走段人物保持静止，脚步动作由叙述表达。
transform eotw_0831_ji_walk:
    eotw_0831_pose(1260, 1.0)

# 背景保持固定；人物向左侧楼梯退场。
transform eotw_0831_ji_stairs:
    xanchor 0.5
    yalign 0.0
    ease 0.85 xpos eotw_dialogue_x(1010) alpha 0.0

# 袖章使用 character_images.rpy 的 ji lookback_emblem_* 差分。
# 仍以 as ji 显示，共用人物标签和本文件的演出动作。

# 教室与办公室续段：短促、有限的人物反应；阅读时全部停稳。
define eotw_0831_soft = {"master": Dissolve(0.30)}
define eotw_0831_time = {"master": Fade(0.40, 0.12, 0.60), None: Pause(1.12)}
define eotw_0831_cg_reveal = {"master": Dissolve(0.40), None: Pause(0.40)}

transform eotw_0831_tense(px=1320):
    eotw_0831_pose(px)
    ease 0.07 xoffset -4
    ease 0.10 xoffset 4
    ease 0.07 xoffset -2
    ease 0.12 xoffset 0

transform eotw_0831_exit(px=1400):
    xanchor 0.5
    yalign 0.0
    xoffset 0
    ease 0.45 xpos eotw_dialogue_x(px) alpha 0.0

transform eotw_0831_cg_fixed:
    zoom 0.40
    align (0.5, 0.42)
    xoffset 0
    yoffset 0

image eotw_0831_cg_shade = Solid("#00000052")

# 只淡化界面层；日期等未变的界面保持原样，背景不参与窗口淡化。
# 两个阶段显式等待完成，正常点击可以跳过动画，保留原有快进习惯。
define eotw_0831_window_out = {"screens": Dissolve(0.40), None: Pause(0.40)}
define eotw_0831_window_in = {"screens": Dissolve(0.45), None: Pause(0.45)}

# 走廊夜谈 CG 采用固定全幅构图，与 Q 版耳机 CG 的小幅插图分开。
transform eotw_0831_cg_full:
    eotw_0831_bg_fixed

# 当日收尾：窗口已淡出，夜景和日期标识一起缓缓淡去。
image eotw_0831_day_end = Solid("#000000")
define eotw_0831_close = {"master": Dissolve(0.65), "screens": Dissolve(0.65), None: Pause(0.65)}


# ============================================================================
# 第 02 节 | 9/1：图书馆停电。只在本场显式调用；固定机位，不改全局画面与音频配置。
# 原文件：eotw_blackout_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1：图书馆停电。只在本场显式调用；固定机位，不改全局画面与音频配置。
init offset = 10

define eotw_blackout_expression = {"master": Dissolve(0.16)}
define eotw_blackout_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_blackout_cut = {"master": Dissolve(0.08), None: Pause(0.08)}
define eotw_blackout_light = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_blackout_empty = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_blackout_scene = {"master": Fade(0.22, 0.10, 0.38), None: Pause(0.70)}
define eotw_blackout_walk = {"master": Fade(0.26, 0.20, 0.40), None: Pause(0.86)}
define eotw_blackout_window_out = {"screens": Dissolve(0.15), None: Pause(0.15)}
define eotw_blackout_window_in = {"screens": Dissolve(0.18), None: Pause(0.18)}

init python:
    def eotw_blackout_view(crop=None, dim="#253047", light=None, beam=None):
        """静态合成。beam 为亮区左上角及宽高；不追随鼠标，也不运行循环。"""
        dark = Transform("images/bg/library_night.png",
                         crop=crop, xysize=(1920, 1080),
                         matrixcolor=TintMatrix(dim))
        if light is None:
            return dark
        lit = Transform("images/bg/library_night.png",
                        crop=crop, xysize=(1920, 1080),
                        matrixcolor=TintMatrix(light))
        x, y, w, h = beam
        mask = Composite((1920, 1080),
                         (0, 0), Solid("#0000", xysize=(1920, 1080)),
                         (x, y), Transform("images/mm/mask/reveal_circle.png",
                                           xysize=(w, h)))
        return Composite((1920, 1080), (0, 0), dark,
                         (0, 0), AlphaMask(lit, mask))

# 应急灯没有亮：全馆仍暗。手机只照到中央的一小段路。
image bg eotw_blackout_hall_dark = eotw_blackout_view()
image bg eotw_blackout_hall_phone = eotw_blackout_view(
    light="#a3b4ce", beam=(420, 220, 1200, 850))

# 两次认出书架均复用同一固定裁切；不加鬼影，不用故障效果解释原因。
image bg eotw_blackout_shelf = eotw_blackout_view(
    crop=(1020, 180, 900, 506), dim="#29354b",
    light="#b3bfd1", beam=(380, 80, 1320, 1000))

# 手帕第一次放下与第二次出现：背景、光区、道具位置完全相同。
image bg eotw_blackout_floor = eotw_blackout_view(
    crop=(1000, 560, 900, 506), dim="#253047",
    light="#a8bad1", beam=(250, 160, 1450, 1050))
image eotw_blackout_marker = "images/props/eotw_blackout_handkerchief.svg"

transform eotw_blackout_marker_place:
    xpos 975
    ypos 720
    anchor (0.5, 0.5)
    xysize (280, 140)
    alpha 1.0

# 教师携带的灯扩大可见范围；背景边缘依旧暗，未恢复顶灯。
image bg eotw_blackout_hall_rescue = eotw_blackout_view(
    dim="#354357", light="#9cabc0", beam=(-30, 220, 2050, 1100))

transform eotw_blackout_pose(px, mode="phone"):
    eotw_0831_classroom_pose(px, 1.0)
    matrixcolor TintMatrix("#748198" if mode == "dark" else "#b9c6d8")

# 撞到背后只短促一颤；下一句显式回到同一站位。
transform eotw_blackout_startle:
    eotw_blackout_pose(520, "dark")
    linear 0.06 xoffset 10
    easeout 0.14 xoffset 0

# 紧张只在“手还在抖”处轻颤一次，保持脸与视线可读。
transform eotw_blackout_tremble:
    eotw_blackout_pose(1400)
    linear 0.06 xoffset 2
    linear 0.06 xoffset -2
    easeout 0.12 xoffset 0

transform eotw_blackout_teacher:
    pose_center
    matrixcolor TintMatrix("#bdcadd")

# 出馆后恢复正常色彩。只有猫猫最后逞强时轻弹一下。
transform eotw_blackout_outdoor(px):
    eotw_0831_classroom_pose(px, 1.0)
    matrixcolor IdentityMatrix()

transform eotw_blackout_boast:
    eotw_blackout_outdoor(520)
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 5)
    easein 0.20 yoffset CH_DOWN


# ============================================================================
# 第 03 节 | 9/1食堂收尾：家徽、穿搭闲聊与程溯的疑问。仅本场显式调用。
# 原文件：eotw_cafeteria_gossip_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1食堂收尾：家徽、穿搭闲聊与程溯的疑问。仅本场显式调用。
init offset = 10

define eotw_cafeteria_gossip_expression = {"master": Dissolve(0.16)}
define eotw_cafeteria_gossip_cut = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_cafeteria_gossip_out = {"master": Dissolve(0.18), None: Pause(0.18)}
define eotw_cafeteria_gossip_thought = {"master": Dissolve(0.48), None: Pause(0.48)}
define eotw_cafeteria_gossip_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_cafeteria_gossip_window_in = {"screens": Dissolve(0.20), None: Pause(0.20)}

# 沿用上一场的三人尺寸、位置；纪明烛用单人右侧构图看清家徽。
transform eotw_cafeteria_gossip_ji:
    eotw_0831_classroom_pose(1400, 1.0)

transform eotw_cafeteria_gossip_mao:
    eotw_0831_classroom_pose(360, 1.0)

transform eotw_cafeteria_gossip_zhu:
    eotw_0831_classroom_pose(960, 1.0)

transform eotw_cafeteria_gossip_shen:
    eotw_0831_classroom_pose(1560, 1.0)

# 只在猫猫说自己也要这样穿时轻弹一次，下一句复位。
transform eotw_cafeteria_gossip_excited:
    eotw_cafeteria_gossip_mao
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 5)
    easein 0.20 yoffset CH_DOWN


# ============================================================================
# 第 04 节 | 化学课：讲台、练习册、邻座耳语三个注意力落点；保持前场立绘尺度。
# 原文件：eotw_chemistry_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 化学课：讲台、练习册、邻座耳语三个注意力落点；保持前场立绘尺度。
init offset = 10

define eotw_chem_expression = {"master": Dissolve(0.14)}
define eotw_chem_attention = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_chem_entrance = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_chem_departure = {"master": Dissolve(0.38), None: Pause(0.38)}
define eotw_chem_scene = {"master": Fade(0.20, 0.06, 0.40), None: Pause(0.66)}
define eotw_chem_time = {"master": Fade(0.35, 0.22, 0.55), None: Pause(1.12)}
define eotw_chem_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_chem_window_in = {"screens": Dissolve(0.20), None: Pause(0.20)}

# 老师独占讲台画面，猫猫只在邻座对话中出现；两者不做同框闲置。
# 老师当前只有一张原图，不用摇晃或缩放冒充不同表情。
transform eotw_chem_teacher:
    eotw_0831_classroom_pose(960, 0.92)

transform eotw_chem_mao:
    eotw_0831_classroom_pose(1320, 1.0)


# ============================================================================
# 第 05 节 | 第二节晚自习：掌机闲聊、住院回忆、约好一起取录像。
# 原文件：eotw_classroom_care_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 第二节晚自习：掌机闲聊、住院回忆、约好一起取录像。
init offset = 10

define eotw_classroom_care_expression = {"master": Dissolve(0.16)}
define eotw_classroom_care_pose = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_classroom_care_empty = {"master": Dissolve(0.38), None: Pause(0.38)}

# 延续前面教室双人构图的大小与坐标；换姿势只交叉淡化。
transform eotw_classroom_care_mao:
    eotw_0831_classroom_pose(520, 1.0)

transform eotw_classroom_care_shen:
    eotw_0831_classroom_pose(1400, 1.0)

# 仅用于两句组队宣言；单次轻弹结束后停在原位，下一句也显式复位。
transform eotw_classroom_care_excited:
    eotw_classroom_care_mao
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 5)
    easein 0.20 yoffset CH_DOWN


# ============================================================================
# 第 06 节 | 教室初聚（进门至三人分工）：先听到、再看到；以反应和视线组织画面。
# 原文件：eotw_classroom_intro_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 教室初聚（进门至三人分工）：先听到、再看到；以反应和视线组织画面。
# 仅供这一场显式调用，不修改其他章节的演出或立绘定义。
init offset = 10

define eotw_classroom_intro_expression = {"master": Dissolve(0.14)}
# 身体姿势原位淡化完成后，才启动正文明确描述的动作。
define eotw_classroom_intro_pose_change = {"master": Dissolve(0.26), None: Pause(0.26)}
define eotw_classroom_intro_look = {"master": Dissolve(0.20), None: Pause(0.20)}
define eotw_classroom_intro_reaction = {"master": Dissolve(0.10), None: Pause(0.10)}
define eotw_classroom_intro_window_out = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_classroom_intro_window_in = {"screens": Dissolve(0.24), None: Pause(0.24)}

# 与校门、纪明烛初遇使用同一画布基准。
# 新版 mao1-1 叉腰图使用 size=1.06，补偿原图中的人物占比。
transform eotw_classroom_intro_pose(px, size=1.0, dy=0):
    eotw_0831_classroom_pose(px, size)
    yoffset (CH_DOWN + dy)

# 仅“并桌”使用：不推镜头、不放大身体，只缩短两人横向距离。
transform eotw_classroom_intro_join_desks:
    eotw_classroom_intro_pose(1320)
    ease 0.36 xpos eotw_dialogue_x(1200)

# “趴在桌上”没有专用姿势图；沿用前倾图，只轻轻沉下肩膀。
transform eotw_classroom_intro_slump:
    eotw_classroom_intro_pose(1200)
    ease 0.24 yoffset (CH_DOWN + 10)

# 接上沉肩后的高度；听到有办法才坐起，结束回到本场基准。
transform eotw_classroom_intro_sit_up:
    eotw_classroom_intro_pose(1200, dy=10)
    easeout 0.16 yoffset (CH_DOWN - 4)
    ease 0.16 yoffset CH_DOWN

# 只在分工敲定时高兴一次；总计 0.42 秒，无循环或左右摇摆。
transform eotw_classroom_intro_excited:
    eotw_classroom_intro_pose(1200, 1.06)
    easeout 0.10 yoffset (CH_DOWN - 10)
    easein 0.12 yoffset CH_DOWN
    easeout 0.08 yoffset (CH_DOWN - 4)
    easein 0.12 yoffset CH_DOWN


# ============================================================================
# 第 07 节 | 9/1课间：从发呆到决定调查，最后收回纪明烛留下的疑点。
# 原文件：eotw_detective_agreement_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1课间：从发呆到决定调查，最后收回纪明烛留下的疑点。
init offset = 10

define eotw_agreement_expression = {"master": Dissolve(0.14)}
define eotw_agreement_pose = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_agreement_entrance = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_agreement_quiet = {"master": Dissolve(0.40), None: Pause(0.40)}

# 保持已经校准的站位和头像大小；动作切换只作原地交叉淡化。
transform eotw_agreement_mao:
    eotw_0831_classroom_pose(1320, 1.0)

transform eotw_agreement_shen:
    eotw_0831_classroom_pose(550, 1.0)

transform eotw_agreement_mao_standing:
    eotw_0831_classroom_pose(1320, 1.06)

# 侦探宣言的一次小幅上弹，0.34秒后停稳；不循环、不改变大小或横坐标。
transform eotw_agreement_excited:
    eotw_agreement_mao
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 8)
    easein 0.18 yoffset CH_DOWN


# ============================================================================
# 第 08 节 | 8/31夜送宿舍：活泼感谢、关心睡眠、门口告别；只供本场显式调用。
# 原文件：eotw_dorm_walk_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 8/31夜送宿舍：活泼感谢、关心睡眠、门口告别；只供本场显式调用。
init offset = 10

define eotw_dorm_expression = {"master": Dissolve(0.14)}
define eotw_dorm_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_dorm_entrance = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_dorm_scene = {"master": Fade(0.25, 0.08, 0.45), None: Pause(0.78)}
define eotw_dorm_arrival = {"master": Fade(0.18, 0.10, 0.32), None: Pause(0.60)}
define eotw_dorm_departure = {"master": Dissolve(0.38), None: Pause(0.38)}
define eotw_dorm_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_dorm_window_in = {"screens": Dissolve(0.20), None: Pause(0.20)}

# 与前面的课堂、走廊共用画布基准；换身体姿势时固定位置、原位淡换。
transform eotw_dorm_mao:
    eotw_0831_classroom_pose(1320, 1.0)

transform eotw_dorm_shen:
    eotw_0831_classroom_pose(550, 1.0)

# 只在夸月妈时轻轻一抬，0.34秒后停稳；没有循环、缩放或左右位移。
# 先完成表情淡换，再挂动作，避免淡换吞掉起伏。
transform eotw_dorm_thanks:
    eotw_0831_classroom_pose(1320, 1.0)
    easeout 0.12 yoffset (CH_DOWN - 8)
    easein 0.22 yoffset CH_DOWN


# ============================================================================
# 第 09 节 | 晚自习耳机：抄题、递耳机、旋律触发回想、下课打趣。
# 原文件：eotw_earphone_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 晚自习耳机：抄题、递耳机、旋律触发回想、下课打趣。
# 只供这一场调用；不修改公共 CG 缩放和其他章节的音乐。
init offset = 10

define eotw_earphone_expression = {"master": Dissolve(0.14)}
define eotw_earphone_look = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_earphone_time = {"master": Fade(0.24, 0.08, 0.44), None: Pause(0.76)}
define eotw_earphone_cg_reveal = {"master": Dissolve(0.48), None: Pause(0.48)}
define eotw_earphone_cg_action = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_earphone_ellipsis = {"master": Fade(0.18, 0.12, 0.30), None: Pause(0.60)}
define eotw_earphone_window_out = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_earphone_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

# 五张原图的画布一致，完整保留桌面、耳机和两人的头部。
# 与16:9画布相差的几像素由同色底衬填充；不裁切、不拉伸。
# 每次show差分均显式使用本变换，避免公共cg标签的0.73缩放重新生效。
image eotw_earphone_paper = Solid("#f5f0ec")

transform eotw_earphone_cg:
    xysize (config.screen_width, config.screen_height)
    fit "contain"
    zoom 0.75
    align (0.5, 0.15)
    xoffset 0
    yoffset 100
    alpha 1.0

transform eotw_earphone_pose(px=1320):
    eotw_0831_classroom_pose(px, 1.0)

# 欢呼时才轻抬一下；说到手酸便已落稳，后面的回想保持安静。
transform eotw_earphone_relief:
    eotw_earphone_pose()
    easeout 0.12 yoffset (CH_DOWN - 8)
    easein 0.22 yoffset CH_DOWN


# ============================================================================
# 第 10 节 | 9/1课间调查：同学提供线索，再回座位商量。仅本场显式调用。
# 原文件：eotw_inquiry_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1课间调查：同学提供线索，再回座位商量。仅本场显式调用。
init offset = 10

define eotw_inquiry_expression = {"master": Dissolve(0.14)}
define eotw_inquiry_pose = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_inquiry_entrance = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_inquiry_attention = {"master": Dissolve(0.34), None: Pause(0.34)}

# 沿用已经校准的大小与站位；所有姿势切换原位淡换。
transform eotw_inquiry_student_left:
    eotw_0831_classroom_pose(550, 1.0)

transform eotw_inquiry_student_right:
    eotw_0831_classroom_pose(1320, 1.0)

transform eotw_inquiry_mao:
    eotw_0831_classroom_pose(1320, 1.0)

transform eotw_inquiry_mao_standing:
    eotw_0831_classroom_pose(1320, 1.06)

transform eotw_inquiry_shen:
    eotw_0831_classroom_pose(550, 1.0)

# “怎么样怎么样”只轻弹一次；不循环、不横移，下一句显式恢复静态变换。
transform eotw_inquiry_excited:
    eotw_inquiry_mao
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 8)
    easein 0.18 yoffset CH_DOWN


# ============================================================================
# 第 11 节 | 9月1日夜间走廊：纪明烛提出记忆约定。仅在本场显式调用。
# 原文件：eotw_ji_anchor_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9月1日夜间走廊：纪明烛提出记忆约定。仅在本场显式调用。
init offset = 10

define eotw_ji_anchor_expression = {"master": Dissolve(0.16)}
define eotw_ji_anchor_pose = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_ji_anchor_empty = {"master": Dissolve(0.40), None: Pause(0.40)}
define eotw_ji_anchor_scene = {"master": Fade(0.30, 0.12, 0.48), None: Pause(0.90)}
define eotw_ji_anchor_window_out = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_ji_anchor_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

# 沿用前文的纪明烛画布基准。三段姿势均在原位淡换。
transform eotw_ji_anchor_ji:
    eotw_0831_classroom_pose(1260, 1.0)


# ============================================================================
# 第 12 节 | 纪明烛走廊夜谈：独处、学号测试、背面图案、记忆的追问与离场。
# 原文件：eotw_ji_corridor_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 纪明烛走廊夜谈：独处、学号测试、背面图案、记忆的追问与离场。
# 只供本场调用；换身体姿势原位淡换，表情保持相同视线，不做循环动作。
init offset = 10

define eotw_jic_expression = {"master": Dissolve(0.14)}
define eotw_jic_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_jic_entrance = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_jic_scene = {"master": Fade(0.20, 0.06, 0.40), None: Pause(0.66)}
define eotw_jic_cg_reveal = {"master": Dissolve(0.55), None: Pause(0.55)}
define eotw_jic_turn_front = {"master": Dissolve(0.42), None: Pause(0.42)}
define eotw_jic_departure = {"master": Dissolve(0.38), None: Pause(0.38)}
define eotw_jic_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_jic_window_in = {"screens": Dissolve(0.20), None: Pause(0.20)}

transform eotw_jic_pose:
    eotw_0831_classroom_pose(1260, 1.0)

# 三张有效CG为同构图2727×1523；第1和第4张完全相同，本场只调用1/2/3。
# 完整保留背部图案及人物，不放大裁切；极窄的上下边缘用夜色底衬填满。
# 每次show cg都显式at，防止公共cg默认zoom0.73覆盖。
image eotw_jic_matte = Solid("#101923")

transform eotw_jic_cg:
    xysize (config.screen_width, config.screen_height)
    fit "contain"
    align (0.5, 0.5)
    zoom 1.0
    xoffset 0
    yoffset 0
    alpha 1.0


# ============================================================================
# 第 13 节 | 纪明烛初见：调侃、留联系方式、带路。只在本段显式调用。
# 原文件：eotw_ji_intro_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 纪明烛初见：调侃、留联系方式、带路。只在本段显式调用。
# 2026-10-19：按反应组织节奏；手机原位交接，短起步承接带路，留空景结束。
init offset = 10

define eotw_ji_intro_expression = {"master": Dissolve(0.14)}
define eotw_ji_intro_soft = {"master": Dissolve(0.26)}
define eotw_ji_intro_reveal = {"master": Dissolve(0.30)}
define eotw_ji_intro_phone_out = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_ji_intro_travel = {"master": Fade(0.22, 0.06, 0.34), None: Pause(0.62)}
define eotw_ji_intro_window_out = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_ji_intro_window_in = {"screens": Dissolve(0.24), None: Pause(0.24)}

transform eotw_ji_intro_pose(px, size=1.0):
    xanchor 0.5
    yanchor 0.0
    xpos eotw_dialogue_x(px)
    ypos 0
    xoffset 0
    yoffset CH_DOWN
    zoom (CH_ZOOM * size)
    rotate 0
    alpha 1.0

# 保留旧调用名；抬头只揭示已经站在旁边的人，不额外横移。
transform eotw_ji_intro_enter(px=1280):
    eotw_ji_intro_pose(px)
    alpha 0.0
    easeout 0.30 alpha 1.0

transform eotw_ji_intro_move(px, size=1.0, seconds=0.42):
    xanchor 0.5
    yanchor 0.0
    ypos 0
    xoffset 0
    rotate 0
    ease seconds xpos eotw_dialogue_x(px) zoom (CH_ZOOM * size) yoffset CH_DOWN alpha 1.0

transform eotw_ji_intro_nod(px, size=1.0):
    eotw_ji_intro_pose(px, size)
    ease 0.12 yoffset (CH_DOWN + 4)
    ease 0.18 yoffset CH_DOWN

# 接过手机后略垂视线。只做小幅沉肩，手部交接仍由旁白表达。
transform eotw_ji_intro_attend(px, size=1.0):
    eotw_ji_intro_pose(px, size)
    ease 0.20 yoffset (CH_DOWN + 5)
    ease 0.25 yoffset CH_DOWN

# 左侧才是楼梯：先靠近楼梯，再向左上方离开；结束由正文 hide。
transform eotw_ji_intro_stairs:
    xanchor 0.5
    yanchor 0.0
    ypos 0
    xoffset 0
    rotate 0
    parallel:
        ease 0.38 xpos eotw_dialogue_x(680) zoom (CH_ZOOM * 0.96)
        easein 0.54 xpos eotw_dialogue_x(-430) zoom (CH_ZOOM * 0.90) yoffset (CH_DOWN - 28)
    parallel:
        pause 0.38
        ease 0.54 alpha 0.0

# 只用于“让我跟上”：小幅起步，随后立即换到走廊，不扩大人物。
transform eotw_ji_intro_lead(px):
    xanchor 0.5
    yanchor 0.0
    ypos 0
    xoffset 0
    rotate 0
    alpha 1.0
    ease 0.38 xpos eotw_dialogue_x(px) yoffset CH_DOWN zoom CH_ZOOM

# 离开交谈距离的一小步。转身／上楼没有对应动作图，用短淡出省略。
# 最终透明且不循环；正文在下一次交互前 hide，快进与回退均不留残影。
transform eotw_ji_intro_leave(px):
    eotw_ji_intro_pose(px)
    parallel:
        easein 0.46 xpos eotw_dialogue_x(px - 150)
    parallel:
        pause 0.10
        ease 0.36 alpha 0.0

# 手机内容作为短暂插入信息，不拦截点击、不提供选择，也不改变游戏状态。
transform eotw_ji_intro_card_motion:
    on show:
        alpha 0.0
        yoffset 16
        easeout 0.25 alpha 1.0 yoffset 0
    on hide:
        ease 0.18 alpha 0.0 yoffset 10

style eotw_friend_text is default:
    font "SourceH1anSansLite.ttf"
    color "#202d3e"
    size 21
    outlines []

screen eotw_ji_intro_friend():
    zorder 20
    modal False

    # 手机在画面左侧。小屏版为较高的对白框预留空间。
    $ phone_scale = min(1.0, (config.screen_height - gui.textbox_height - 94) / 724.0)
    fixed:
        at eotw_ji_intro_card_motion
        xpos 520 xanchor 0.5 ypos 68
        xysize (int(388 * phone_scale), int(724 * phone_scale))
        fixed:
            xysize (388, 724)
            at Transform(zoom=phone_scale)
            style_prefix "eotw_friend"
            add "images/ch1/NPC/chengsu_phone/friend_request_phone.svg"

            text "12:00" xpos 45 ycenter 33 size 17 bold True color "#ffffff"
            text "QQ" xpos 59 ycenter 79 size 18 color "#ffffff"
            text "新朋友" xcenter 194 ycenter 79 size 25 bold True color "#ffffff"

            add eotw_chat_avatar("纪明烛", 96) xcenter 194 ycenter 191
            text "纪明烛" xcenter 194 ycenter 277 size 34
            text "请求添加你为好友" xcenter 194 ycenter 325 size 22 color "#506078"

            text "申请详情" xpos 48 ycenter 401 size 18 color "#596b81"
            text "添加方式" xpos 84 ycenter 458 size 20
            text "扫描二维码" xpos 332 xanchor 1.0 ycenter 458 size 20 color "#526378"
            text "申请时间" xpos 84 ycenter 515 size 20
            text "刚刚" xpos 332 xanchor 1.0 ycenter 515 size 20 color "#526378"
            text "等待验证" xpos 164 ycenter 606 size 18 color "#5a7089"


# ============================================================================
# 第 14 节 | 9/1图书馆饮料事件；原地换姿势，只在瓶子落地时轻惊一次。
# 原文件：eotw_library_bottle_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1图书馆饮料事件；原地换姿势，只在瓶子落地时轻惊一次。
init offset = 10

define eotw_library_bottle_expression = {"master": Dissolve(0.16)}
define eotw_library_bottle_pose = {"master": Dissolve(0.26), None: Pause(0.26)}
define eotw_library_bottle_reaction = {"master": Dissolve(0.12), None: Pause(0.12)}
define eotw_library_bottle_empty = {"master": Dissolve(0.38), None: Pause(0.38)}
define eotw_library_bottle_window_out = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_library_bottle_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

transform eotw_library_bottle_mao:
    eotw_0831_classroom_pose(360, 1.0)

transform eotw_library_bottle_zhu:
    eotw_0831_classroom_pose(960, 1.0)

transform eotw_library_bottle_shen:
    eotw_0831_classroom_pose(1560, 1.0)

transform eotw_library_bottle_startled:
    eotw_library_bottle_mao
    easeout 0.09 yoffset (CH_DOWN - 4)
    easein 0.19 yoffset CH_DOWN

init python:
    # 项目的 voice_if 会停止 sound 通道，瓶子声使用独立的音效通道。
    renpy.music.register_channel("eotw_bottle_fx", mixer="sfx", loop=False,
        stop_on_mute=True, tight=True)

    def eotw_bottle_play_drop():
        if renpy.is_skipping():
            renpy.music.stop(channel="eotw_bottle_fx", fadeout=0.0)
        else:
            renpy.music.play("audio/sfx/eotw_bottle_drop.wav",
                channel="eotw_bottle_fx", loop=False, fadeout=0.0)

    def eotw_bottle_play_roll():
        if renpy.is_skipping():
            renpy.music.stop(channel="eotw_bottle_fx", fadeout=0.0)
        else:
            renpy.music.play("audio/sfx/eotw_bottle_roll.wav",
                channel="eotw_bottle_fx", loop=True, fadeout=0.05,
                fadein=0.08, tight=True)


# ============================================================================
# 第 15 节 | 9/1图书馆开场与特调组命名。仅本段显式调用。
# 原文件：eotw_library_intro_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1图书馆开场与特调组命名。仅本段显式调用。
init offset = 10

define eotw_library_intro_expression = {"master": Dissolve(0.16)}
define eotw_library_intro_arrival = {"master": Fade(0.30, 0.10, 0.55), None: Pause(0.95)}
define eotw_library_intro_enter = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_library_intro_window_out = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_library_intro_window_in = {"screens": Dissolve(0.24), None: Pause(0.24)}

# 沿用食堂三人构图的尺寸；入画后不横移、不推近。
transform eotw_library_intro_mao:
    eotw_0831_classroom_pose(360, 1.0)

transform eotw_library_intro_zhu:
    eotw_0831_classroom_pose(960, 1.0)

transform eotw_library_intro_shen:
    eotw_0831_classroom_pose(1560, 1.0)

# 猫猫宣布来破案时轻弹一次；朱小悠接话前显式复位。
transform eotw_library_intro_excited:
    eotw_library_intro_mao
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 5)
    easein 0.20 yoffset CH_DOWN


# ============================================================================
# 第 16 节 | 图书馆问监控、走廊商量申请批示；只在本段显式调用。
# 原文件：eotw_library_permission_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 图书馆问监控、走廊商量申请批示；只在本段显式调用。
init offset = 10

define eotw_library_permission_expression = {"master": Dissolve(0.16)}
define eotw_library_permission_pose = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_library_permission_empty = {"master": Dissolve(0.36), None: Pause(0.36)}
define eotw_library_permission_scene = {"master": Fade(0.28, 0.10, 0.44), None: Pause(0.82)}
define eotw_library_permission_window_out = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_library_permission_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

# 同学三人沿用上一场尺寸和位置；管理员单人反打沿用原来的尺寸。
transform eotw_library_permission_mao:
    eotw_0831_classroom_pose(360, 1.0)

transform eotw_library_permission_zhu:
    eotw_0831_classroom_pose(960, 1.0)

transform eotw_library_permission_shen:
    eotw_0831_classroom_pose(1560, 1.0)

transform eotw_library_permission_librarian:
    eotw_0831_classroom_pose(960, 1.0)

# 只在“特调组行动”落点轻弹一次，下一句恢复静态。
transform eotw_library_permission_excited:
    eotw_library_permission_mao
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 5)
    easein 0.20 yoffset CH_DOWN


# ============================================================================
# 第 17 节 | 9/1主线午饭：坚持记忆、暂时吃饭、走神与辣条；仅此段显式调用。
# 原文件：eotw_lunch_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1主线午饭：坚持记忆、暂时吃饭、走神与辣条；仅此段显式调用。
init offset = 10

define eotw_lunch_expression = {"master": Dissolve(0.16)}
define eotw_lunch_pose = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_lunch_entrance = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_lunch_scene = {"master": Fade(0.28, 0.10, 0.42), None: Pause(0.80)}
define eotw_lunch_window_out = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_lunch_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

# 走廊延续前场站位；换到食堂时才切换左右构图，姿势切换没有横移或缩放。
transform eotw_lunch_corridor_mao:
    eotw_0831_classroom_pose(1320, 1.0)

transform eotw_lunch_corridor_shen:
    eotw_0831_classroom_pose(550, 1.0)

transform eotw_lunch_table_mao:
    eotw_0831_classroom_pose(520, 1.0)

transform eotw_lunch_table_shen:
    eotw_0831_classroom_pose(1400, 1.0)

# 叫走神的程溯时仅抬起4像素一次；下一句恢复静态，不循环。
transform eotw_lunch_call:
    eotw_lunch_table_mao
    pause 0.04
    easeout 0.10 yoffset (CH_DOWN - 4)
    easein 0.16 yoffset CH_DOWN


# ============================================================================
# 第 18 节 | 8/31 夜谈到9/1查书：纸张仅展示原剧情中的信息，不拦截点击或参与分支。
# 原文件：eotw_memory_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 8/31 夜谈到9/1查书：纸张仅展示原剧情中的信息，不拦截点击或参与分支。
init offset = 10

image eotw_memory_paper_shade = Solid("#00000050")
define eotw_memory_paper_in = {"master": Dissolve(0.25), "screens": Dissolve(0.25), None: Pause(0.25)}

screen eotw_memory_paper(title, lines):
    zorder 20
    modal False
    frame:
        xalign 0.5
        yalign 0.35
        xsize 1140
        padding (2, 2)
        background Solid("#7F8B8B")
        frame:
            xfill True
            padding (42, 36)
            background Solid("#F8F5EC")
            vbox:
                xfill True
                spacing 22
                text title:
                    font gui.interface_text_font
                    size 38
                    color "#273A43"
                    outlines []
                add Solid("#B9C3C2") xsize 1052 ysize 2
                for paper_line in lines:
                    text paper_line:
                        font gui.interface_text_font
                        size 31
                        color "#303A3D"
                        outlines []
                        xmaximum 1052

# 猫猫兴奋时的一次轻弹。保持前段站位和旋转留白基准，不缩放、不横移。
# 12 像素主动作 + 4 像素余势，0.48 秒内收回；不 repeat。
transform eotw_memory_excited(px, size=1.0):
    xanchor 0.5
    yanchor 0.0
    xpos eotw_dialogue_x(px)
    ypos 0
    xoffset 0
    yoffset CH_DOWN
    zoom (CH_ZOOM * size)
    rotate 0
    rotate_pad True
    alpha 1.0
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 12)
    easein 0.14 yoffset CH_DOWN
    easeout 0.08 yoffset (CH_DOWN - 4)
    easein 0.10 yoffset CH_DOWN
    yoffset CH_DOWN


# ============================================================================
# 第 19 节 | 9/1复习册消失：邻座、讲台、同学议论、程溯的沉默；仅本场显式调用。
# 原文件：eotw_missing_workbook_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1复习册消失：邻座、讲台、同学议论、程溯的沉默；仅本场显式调用。
init offset = 10

define eotw_workbook_expression = {"master": Dissolve(0.14)}
define eotw_workbook_attention = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_workbook_entrance = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_workbook_quiet = {"master": Dissolve(0.40), None: Pause(0.40)}
define eotw_workbook_scene = {"master": Fade(0.25, 0.08, 0.45), None: Pause(0.78)}
define eotw_workbook_time = {"master": Fade(0.28, 0.18, 0.45), None: Pause(0.91)}
define eotw_workbook_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_workbook_window_in = {"screens": Dissolve(0.20), None: Pause(0.20)}

# 沿用既有大小与位置，所有入画、转焦均原位淡化，不移动背景。
transform eotw_workbook_mao:
    eotw_0831_classroom_pose(1320, 1.0)

transform eotw_workbook_shen:
    eotw_0831_classroom_pose(550, 1.0)

transform eotw_workbook_ji:
    eotw_0831_classroom_pose(1260, 1.0)

transform eotw_workbook_teacher:
    eotw_0831_classroom_pose(960, 0.92)

transform eotw_workbook_student_left:
    eotw_0831_classroom_pose(550, 1.0)

transform eotw_workbook_student_right:
    eotw_0831_classroom_pose(1320, 1.0)

# 对应“重重地一点头”：单次6像素下落再回位，不摇头、不弹跳、不循环。
transform eotw_workbook_nod:
    eotw_workbook_mao
    easeout 0.10 yoffset (CH_DOWN + 6)
    easein 0.20 yoffset CH_DOWN


# ============================================================================
# 第 20 节 | 9/1清晨与公告栏：只供本场显式调用，不改后续章节的公共演出。
# 原文件：eotw_morning_notice_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1清晨与公告栏：只供本场显式调用，不改后续章节的公共演出。
init offset = 10

define eotw_morning_expression = {"master": Dissolve(0.14)}
define eotw_morning_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_morning_entrance = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_morning_scene = {"master": Fade(0.25, 0.08, 0.45), None: Pause(0.78)}
define eotw_morning_walk = {"master": Fade(0.18, 0.10, 0.32), None: Pause(0.60)}
define eotw_morning_departure = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_morning_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_morning_window_in = {"screens": Dissolve(0.20), None: Pause(0.20)}

# 延续前一日的构图：新版叉腰1.06，前倾1.0；姿势变化不带位移。
transform eotw_morning_mao_hips:
    eotw_0831_classroom_pose(1320, 1.06)

transform eotw_morning_mao_lean:
    eotw_0831_classroom_pose(1320, 1.0)

transform eotw_morning_student:
    eotw_0831_classroom_pose(960, 1.0)

# 招呼与冲刺各轻抬一次。先完成淡入，再挂动作；没有循环或缩放动画。
transform eotw_morning_greeting:
    eotw_morning_mao_hips
    easeout 0.12 yoffset (CH_DOWN - 8)
    easein 0.20 yoffset CH_DOWN

transform eotw_morning_dash:
    eotw_morning_mao_hips
    easeout 0.12 yoffset (CH_DOWN - 12)
    easein 0.24 yoffset CH_DOWN


# ============================================================================
# 第 21 节 | 9/1 晚：走廊恶作剧、领取批示、监控室拷录像。
# 原文件：eotw_night_copy_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1 晚：走廊恶作剧、领取批示、监控室拷录像。
init offset = 10

define eotw_night_copy_expression = {"master": Dissolve(0.16)}
define eotw_night_copy_pose = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_night_copy_empty = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_night_copy_scene = {"master": Fade(0.24, 0.08, 0.40), None: Pause(0.72)}
define eotw_night_copy_time = {"master": Fade(0.35, 0.22, 0.50), None: Pause(1.07)}
define eotw_night_copy_window_out = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_night_copy_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

# 暂借现有办公室的电脑桌区域，固定裁切，进入监控室后不再显示书架大厅。
# crop 参数依次为左、上、宽、高；没有移动镜头或新生成的美术文件。
image bg eotw_night_copy_monitor = Transform(
    "images/bg/office_night.png",
    crop=(760, 240, 1120, 630),
    xysize=(1920, 1080))

# 原脚本注册的停电 PNG 目前缺失。排在原 image 语句之后，仅缺图时
# 用同一间图书馆压暗代替；日后放入正式 PNG，无须再改正文或本文件。
init 501 python:
    if not renpy.loadable("images/bg/library_dark.png"):
        renpy.image("bg library_dark", Transform(
            "images/bg/library_night.png",
            matrixcolor=TintMatrix("#3c485e")))

transform eotw_night_copy_mao:
    eotw_0831_classroom_pose(520, 1.0)

transform eotw_night_copy_shen:
    eotw_0831_classroom_pose(1400, 1.0)

# 喊恶作剧口号和重新集合时各轻弹一次；下一句显式复位。
transform eotw_night_copy_excited:
    eotw_night_copy_mao
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 5)
    easein 0.20 yoffset CH_DOWN

# 仅用于“开溜啦”这次真正离场；换表情、换姿势均不调用。
transform eotw_night_copy_flee:
    eotw_night_copy_mao
    pause 0.10
    easein 0.24 xoffset -85 alpha 0.0


# ============================================================================
# 第 22 节 | 办公室 / 自习段落专用：短暗场省略没有对应素材的拥抱动作。
# 原文件：eotw_office_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 办公室 / 自习段落专用：短暗场省略没有对应素材的拥抱动作。
# 立绘继续使用前段 eotw_0831_classroom_pose 的统一比例与基准。
init offset = 10

define eotw_office_ellipsis = {"master": Fade(0.18, 0.06, 0.28), None: Pause(0.52)}


# ============================================================================
# 第 23 节 | 取回作业：门外等候 → 引开老师 → 墙角确认 → 取本撤离 → 回班。
# 原文件：eotw_office_retrieval_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 取回作业：门外等候 → 引开老师 → 墙角确认 → 取本撤离 → 回班。
# 仅供这一段显式调用；不改变公共立绘定义与后续晚自习演出。
init offset = 10

define eotw_retrieval_expression = {"master": Dissolve(0.14)}
define eotw_retrieval_pose_change = {"master": Dissolve(0.26), None: Pause(0.26)}
define eotw_retrieval_soft = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_retrieval_travel = {"master": Fade(0.24, 0.04, 0.36), None: Pause(0.64)}
define eotw_retrieval_turn = {"master": Fade(0.16, 0.04, 0.24), None: Pause(0.44)}
define eotw_retrieval_escape = {"master": Fade(0.12, 0.02, 0.20), None: Pause(0.34)}
define eotw_retrieval_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_retrieval_window_in = {"screens": Dissolve(0.20), None: Pause(0.20)}

# 沿用校门与教室的实际画布大小、脸部尺寸和高度。
transform eotw_retrieval_pose(px, size=1.0):
    eotw_0831_classroom_pose(px, size)

# 班主任向办公室画面左侧的门走去；保持大小，最终透明。
transform eotw_retrieval_teacher_leave:
    eotw_retrieval_pose(960)
    parallel:
        easein 0.38 xpos eotw_dialogue_x(780)
    parallel:
        pause 0.04
        ease 0.34 alpha 0.0

# 直接把原走廊图的左侧墙柱当作前景，像素与固定背景一一对齐。
# 原图与游戏逻辑画布均为1920×1080；532处是已核对的墙柱右边缘。
# 只在“探头”的走廊镜头出现，下一次 scene 会连同人物一起清掉。
image eotw_retrieval_corner = Crop((0, 0, 532, 1080), "images/bg/corridor_day.png")

transform eotw_retrieval_corner_position:
    xpos 0
    ypos 0
    xanchor 0.0
    yanchor 0.0
    zoom 1.0
    alpha 1.0

# 与前一场同大小、同高度；探出后整个人物轮廓越过墙沿。
transform eotw_retrieval_peek:
    eotw_retrieval_pose(670)
    alpha 0.0
    easeout 0.28 xpos eotw_dialogue_x(810) alpha 1.0

# 找到本子时只有一次小幅抬身；还没脱险，不反复蹦跳。
transform eotw_retrieval_found:
    eotw_retrieval_pose(1320)
    easeout 0.10 yoffset (CH_DOWN - 6)
    easein 0.18 yoffset CH_DOWN

# 听完“先撤”才离开：朝门口迈一步，接更短的切景。
transform eotw_retrieval_mao_leave:
    eotw_retrieval_pose(1320)
    parallel:
        easein 0.28 xpos eotw_dialogue_x(1140)
    parallel:
        pause 0.03
        ease 0.25 alpha 0.0


# ============================================================================
# 第 24 节 | 序章闪回：10 个确定帧，每帧 0.2 秒。只处理序章画面。
# 原文件：eotw_prologue_flash_fx.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 序章闪回：10 个确定帧，每帧 0.2 秒。只处理序章画面。
# 图片、裁切、位置、透明度均列于下方，日后可直接替换正式 CG。

define EOTW_FLASH_INTERVAL = 0.2

image eotw_intro_eye = "images/prologue/fx/eye_vignette.svg"

transform eotw_eye_memory:
    alpha 0.96

transform eotw_eye_wake:
    alpha 1.0
    ease 1.6 alpha 0.82

init 5 python:
    # 裁切为原图比例 (x,y,w,h)，后接屏幕 x,y,w,h、旋转角及透明度。
    # 第一帧不叠人物，后九帧每帧添一片；旧片段保留在下面。
    EOTW_FLASH_BASE = "images/bg/corridor_night.png"
    EOTW_FLASH_TILES = (
        ("images/cg/main/0902mao1.png", (.50,.16,.32,.42), 890,55,850,660,-7,.94),
        ("images/bg/classroom_night.png", (.04,.10,.92,.76), 45,525,1100,450,6,.87),
        ("images/cg/main/0831ming1.png", (.43,.23,.22,.30), 100,65,960,620,8,.91),
        ("images/cg/main/0902mao2.png", (.43,.40,.19,.35), 630,500,650,540,-5,.94),
        ("images/bg/library_day.png", (.0,.12,1.0,.48), -75,285,1500,300,-3,.72),
        ("images/cg/main/0903ming3.png", (.45,.24,.36,.37), 1090,85,790,690,9,.93),
        ("images/bg/mc_room_day.png", (.04,.22,.62,.62), 680,690,1150,330,4,.79),
        ("images/cg/main/0801ming1.png", (.20,.64,.52,.31), 20,140,1200,360,-10,.89),
        ("images/cg/main/0902mao4.png", (.32,.20,.42,.53), 440,240,1110,650,5,.92),
    )

    def _eotw_flash_tile(spec):
        path, fraction, x, y, width, height, angle, opacity = spec
        iw, ih = renpy.image_size(path)
        fx, fy, fw, fh = fraction
        crop = (int(iw*fx), int(ih*fy), int(iw*fw), int(ih*fh))
        # 先截取，再等比填满片段，避免人脸被强行拉伸。
        content = Transform(Crop(crop, Image(path)), xysize=(width,height), fit="cover")
        # 程溯的新卧室暂用同源调暗，闪回也不再混入旧房间。
        if path == "images/bg/mc_room_day.png":
            content = Transform(content, matrixcolor=eotw_rooms_mc_night_color)
        return content

    def eotw_build_flash_frame(stage):
        w, h = 1920, 1080
        base = Transform(EOTW_FLASH_BASE, xysize=(w,h), fit="cover")
        layers = [(0,0), base]
        for index, spec in enumerate(EOTW_FLASH_TILES[:stage]):
            path, fraction, x, y, width, height, angle, opacity = spec
            tile = _eotw_flash_tile(spec)
            layers.extend([(x,y), Transform(tile, rotate=angle, rotate_pad=False,
                alpha=opacity, matrixcolor=SaturationMatrix(.68))])

        if stage:
            spec = EOTW_FLASH_TILES[stage-1]
            path, fraction, x, y, width, height, angle, opacity = spec
            tile = _eotw_flash_tile(spec)
            # 新记忆碎片上的红/青套色偏移。
            layers.extend([
                (x+13,y-3), Transform(tile, rotate=angle, rotate_pad=False,
                    matrixcolor=ColorizeMatrix("#071923", "#59e5f4"), alpha=.21),
                (x-11,y+4), Transform(tile, rotate=angle, rotate_pad=False,
                    matrixcolor=ColorizeMatrix("#270616", "#ff447e"), alpha=.18),
            ])

        # 撕裂来自当前累计画面本身，局部挪位；不是整屏平移。
        collage = LiveComposite((w,h), *layers)
        if not stage:
            return collage
        torn = [(0,0), collage]
        for band in range(3 + stage//3):
            yy = 120 + ((stage*113 + band*181) % 815)
            hh = 9 + ((stage*7 + band*11) % 35)
            dx = (25 + stage*4 + band*9) * (-1 if (band+stage)%2 else 1)
            strip = Crop((0,yy,w,hh), collage)
            torn.extend([(dx,yy), strip])
            if band % 2 == 0:
                torn.extend([(dx-12,yy+3), Transform(strip,
                    matrixcolor=ColorizeMatrix("#101124", "#7fe9ee"), alpha=.30)])
        torn.extend([(0,0), Transform("images/prologue/fx/flash_scanlines.svg", alpha=.20 + stage*.025)])
        # 短横条在每个确定帧换位置，不引入随机状态或额外帧时长。
        for n in range(3):
            xx = (stage*173+n*479)%1500
            yy = 100 + (stage*211+n*257)%830
            torn.extend([(xx,yy), Solid("#96e9ed88" if n%2 else "#dc477a66",
                xsize=90+(stage*37+n*53)%360, ysize=2+n)])
        return LiveComposite((w,h), *torn)

    eotw_intro_frames = tuple(eotw_build_flash_frame(i) for i in range(10))

    # 每次显示都从自身 st=0 开始。最后一帧停留至主脚本两秒后切场，
    # 不循环回首帧，也不保存任何系统时钟锚点；存读档/回滚交给引擎处理。
    _eotw_sequence_args = []
    for _eotw_frame in eotw_intro_frames[:-1]:
        _eotw_sequence_args.extend((_eotw_frame, EOTW_FLASH_INTERVAL))
    _eotw_sequence_args.append(eotw_intro_frames[-1])
    eotw_intro_sequence = Animation(*_eotw_sequence_args, anim_timebase=False)


# ============================================================================
# 第 25 节 | 9/1午休查表：门外、教务处、登记表、走廊安慰；仅本场显式调用。
# 原文件：eotw_registration_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1午休查表：门外、教务处、登记表、走廊安慰；仅本场显式调用。
init offset = 10

define eotw_registration_expression = {"master": Dissolve(0.14)}
define eotw_registration_entrance = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_registration_scene = {"master": Fade(0.25, 0.08, 0.40), None: Pause(0.73)}
define eotw_registration_paper_in = {"master": Dissolve(0.34), "screens": Dissolve(0.34), None: Pause(0.34)}
define eotw_registration_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_registration_window_in = {"screens": Dissolve(0.20), None: Pause(0.20)}

# 同前场固定站位和大小。出发叉腰1.06，门外再会时插兜恢复既有1.0。
transform eotw_registration_mao_standing:
    eotw_0831_classroom_pose(1320, 1.06)

transform eotw_registration_mao:
    eotw_0831_classroom_pose(1320, 1.0)

transform eotw_registration_shen:
    eotw_0831_classroom_pose(550, 1.0)

transform eotw_registration_teacher:
    eotw_0831_classroom_pose(960, 1.0)

# 出发时一次8像素轻弹；下一句显式复位，不横移、不缩放、不循环。
transform eotw_registration_excited:
    eotw_registration_mao_standing
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 8)
    easein 0.18 yoffset CH_DOWN

# 只展示正文中的唯一一条领书记录。空白横线不是额外记录；无新增签名、日期或批次。
# 不拦截输入；正文仍由玩家点击推进。离开办公室前显式隐藏。
screen eotw_registration_ledger():
    zorder 20
    modal False
    frame:
        xalign 0.5
        ypos 160
        xsize 1200
        ysize 470
        padding (2, 2)
        background Solid("#7F8B8B")
        frame:
            xfill True
            yfill True
            padding (38, 28)
            background Solid("#F8F5EC")
            vbox:
                xfill True
                spacing 18
                text "领书登记表":
                    font gui.interface_text_font
                    size 38
                    color "#273A43"
                    outlines []
                add Solid("#7F8B8B") xsize 1120 ysize 2
                hbox:
                    fixed:
                        xysize (210, 42)
                        text "日期" style "eotw_registration_header"
                    fixed:
                        xysize (420, 42)
                        text "书目" style "eotw_registration_header"
                    fixed:
                        xysize (130, 42)
                        text "份数" style "eotw_registration_header"
                    fixed:
                        xysize (340, 42)
                        text "备注" style "eotw_registration_header"
                add Solid("#B9C3C2") xsize 1120 ysize 1
                hbox:
                    fixed:
                        xysize (210, 48)
                        text "9月1日" style "eotw_registration_cell"
                    fixed:
                        xysize (420, 48)
                        text "化学复习册" style "eotw_registration_cell"
                    fixed:
                        xysize (130, 48)
                        text "40" style "eotw_registration_cell"
                    fixed:
                        xysize (340, 48)
                        text "高三（2）班" style "eotw_registration_cell"
                add Solid("#B9C3C2") xsize 1120 ysize 1
                null height 24
                add Solid("#D9DAD2") xsize 1120 ysize 1
                null height 24
                add Solid("#D9DAD2") xsize 1120 ysize 1

style eotw_registration_cell:
    font gui.interface_text_font
    size 31
    color "#303A3D"
    outlines []

style eotw_registration_header is eotw_registration_cell:
    size 27
    color "#5A686D"


# ============================================================================
# 第 26 节 | 归还作业：沈照月主动帮忙、短暂拥抱、归还、回班与独处。
# 原文件：eotw_return_homework_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 归还作业：沈照月主动帮忙、短暂拥抱、归还、回班与独处。
# 本场专用；身体姿势在原位淡换，只有文字明确发生的动作才移动。
init offset = 10

define eotw_return_expression = {"master": Dissolve(0.14)}
define eotw_return_look = {"master": Dissolve(0.26), None: Pause(0.26)}
define eotw_return_hug_gap = {"master": Fade(0.14, 0.10, 0.26), None: Pause(0.50)}
define eotw_return_cut = {"master": Fade(0.12, 0.04, 0.22), None: Pause(0.38)}
define eotw_return_back = {"master": Dissolve(0.40), None: Pause(0.40)}
define eotw_return_time = {"master": Fade(0.25, 0.20, 0.50), None: Pause(0.95)}
define eotw_return_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_return_window_in = {"screens": Dissolve(0.20), None: Pause(0.20)}

transform eotw_return_pose(px):
    eotw_0831_classroom_pose(px, 1.0)

# 猫猫听见有人愿意帮忙，只轻抬一次；没有循环抖动。
transform eotw_return_thanks:
    eotw_return_pose(1320)
    easeout 0.12 yoffset (CH_DOWN - 8)
    easein 0.22 yoffset CH_DOWN

# 拥抱省略后已换好姿势，再对应“往旁边挪了挪”小移一步。
# 只在这一句使用，下一次切景用固定姿势重置偏移。
transform eotw_return_shy_step:
    eotw_return_pose(550)
    ease 0.26 xoffset -26


# ============================================================================
# 第 27 节 | 8/31 校门开场专用演出；由正文显式调用，其他段落不共用这些动作。
# 原文件：eotw_school_gate_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 8/31 校门开场专用演出；由正文显式调用，其他段落不共用这些动作。
# 背景固定。表情短淡化，跑近、退场只播放一次，停下来后不循环晃动。
init offset = 10

define eotw_gate_expression = {"master": Dissolve(0.16)}
define eotw_gate_snap = {"master": Dissolve(0.08)}
define eotw_gate_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_gate_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

transform eotw_gate_pose(px, size=1.0, top=0):
    xanchor 0.5
    yanchor 0.0
    xpos eotw_dialogue_x(px)
    ypos top
    xoffset 0
    yoffset CH_DOWN
    zoom (CH_ZOOM * size)
    rotate 0
    alpha 1.0

# 在“猫猫？”时进入视野；声音先于人物。
transform eotw_gate_enter(px, side=1, size=1.0):
    eotw_gate_pose(px, size)
    xpos eotw_dialogue_x(px + side * 160)
    alpha 0.0
    easeout 0.38 xpos eotw_dialogue_x(px) alpha 1.0

# 保留上一个动作的当前位置与大小，平滑接入下一站位。
transform eotw_gate_move(px, size=1.0, seconds=0.40):
    xanchor 0.5
    yanchor 0.0
    ypos 0
    xoffset 0
    rotate 0
    ease seconds xpos eotw_dialogue_x(px) yoffset CH_DOWN zoom (CH_ZOOM * size) alpha 1.0

# 报喜时的一次轻快反应；落回原位后保持静止。
transform eotw_gate_delight(px, size=1.0, top=0):
    eotw_gate_pose(px, size, top)
    easeout 0.10 yoffset (CH_DOWN - 9)
    easein 0.16 yoffset CH_DOWN

# 小悠由较远处跑近。位移、放大和两次短促起伏同时完成。
transform eotw_gate_run_to(px, size=1.0):
    xanchor 0.5
    yanchor 0.0
    ypos 0
    xoffset 0
    rotate 0
    alpha 1.0
    parallel:
        easeout 0.62 xpos eotw_dialogue_x(px) zoom (CH_ZOOM * size)
    parallel:
        easeout 0.14 yoffset (CH_DOWN - 7)
        easein 0.15 yoffset CH_DOWN
        easeout 0.14 yoffset (CH_DOWN - 4)
        easein 0.19 yoffset CH_DOWN

# 被点破时轻轻后缩；不旋转画布，避免脚下像在打滑。
transform eotw_gate_startle(px, size=1.0):
    eotw_gate_pose(px, size)
    easeout 0.07 xpos eotw_dialogue_x(px + 13) yoffset (CH_DOWN + 3)
    ease 0.17 xpos eotw_dialogue_x(px) yoffset CH_DOWN

# 打断玩笑时快速靠到小悠身边；正文用 zorder 确保猫猫处于前层。
transform eotw_gate_intercept(px, size=1.0):
    xanchor 0.5
    yanchor 0.0
    ypos 0
    xoffset 0
    rotate 0
    easeout 0.25 xpos eotw_dialogue_x(px) yoffset CH_DOWN zoom (CH_ZOOM * size) alpha 1.0

# 两人同向离开，终点真正移出画面。随后正文显式 hide，快进也不留残影。
transform eotw_gate_depart(px, size=1.0):
    xanchor 0.5
    yanchor 0.0
    ypos 0
    xoffset 0
    rotate 0
    parallel:
        easein 0.72 xpos eotw_dialogue_x(px) zoom (CH_ZOOM * size) yoffset (CH_DOWN + 6)
    parallel:
        pause 0.24
        ease 0.48 alpha 0.0


# ============================================================================
# 第 28 节 | 第一节晚自习做寿司；仅由该场显式调用。
# 原文件：eotw_sushi_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 第一节晚自习做寿司；仅由该场显式调用。
init offset = 10

define eotw_sushi_expression = {"master": Dissolve(0.16)}
define eotw_sushi_pose = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_sushi_empty = {"master": Dissolve(0.36), None: Pause(0.36)}

# 与前面的双人教室演出共用画布基准，姿势切换不移动或放大。
transform eotw_sushi_mao:
    eotw_0831_classroom_pose(520, 1.0)

transform eotw_sushi_shen:
    eotw_0831_classroom_pose(1400, 1.0)

# 寿司完成时轻弹一次，递给同伴前显式复位。
transform eotw_sushi_finished:
    eotw_sushi_mao
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 5)
    easein 0.20 yoffset CH_DOWN


# ============================================================================
# 第 29 节 | 9/1食堂：朱小悠入场、调侃、诅咒之书与探险提议。仅此段显式调用。
# 原文件：eotw_zhu_lunch_direction.rpy
# ============================================================================
init offset = 0
# -*- coding: utf-8 -*-
# 9/1食堂：朱小悠入场、调侃、诅咒之书与探险提议。仅此段显式调用。
init offset = 10

define eotw_zhu_lunch_expression = {"master": Dissolve(0.16)}
define eotw_zhu_lunch_pose = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_zhu_lunch_reframe_out = {"master": Dissolve(0.16), None: Pause(0.16)}
define eotw_zhu_lunch_reframe_in = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_zhu_lunch_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_zhu_lunch_window_in = {"screens": Dissolve(0.20), None: Pause(0.20)}

# 前两句沿用午饭双人构图；回头时淡出旧构图，再淡入三人构图，不滑动立绘。
transform eotw_zhu_lunch_mao:
    eotw_0831_classroom_pose(360, 1.0)

transform eotw_zhu_lunch_zhu:
    eotw_0831_classroom_pose(960, 1.0)

transform eotw_zhu_lunch_shen:
    eotw_0831_classroom_pose(1560, 1.0)

# 只在猫猫提出探险时轻弹一次；沈照月接话前显式复位。
transform eotw_zhu_lunch_excited:
    eotw_zhu_lunch_mao
    pause 0.04
    easeout 0.12 yoffset (CH_DOWN - 6)
    easein 0.18 yoffset CH_DOWN




# ============================================================================
# 第 30 节 | 9/1夜聊至9/2午饭前：短信、噩梦、晨光补眠、讲台调侃与分开。
# 本节直接维护在总集；不再另建一份 eotw 辅助脚本。
# ============================================================================
init offset = 0
init offset = 10

define eotw_aftercare_expression = {"master": Dissolve(0.16)}
define eotw_aftercare_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_aftercare_reveal = {"master": Dissolve(0.42), None: Pause(0.42)}
define eotw_aftercare_cg_reveal = {"master": Dissolve(0.65), None: Pause(0.65)}
define eotw_aftercare_cut = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_aftercare_time = {"master": Fade(0.42, 0.20, 0.62), None: Pause(1.24)}
define eotw_aftercare_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_aftercare_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

# 机位固定；蓝灰晨色仅限早到教室这段，CG之后恢复原教室光线。
transform eotw_aftercare_early:
    eotw_0831_bg_fixed
    matrixcolor TintMatrix("#DCE5F0") * BrightnessMatrix(-0.025)

transform eotw_aftercare_night:
    eotw_rooms_bg
    matrixcolor TintMatrix("#E1E6F0")

transform eotw_aftercare_pose(px=1320):
    eotw_0831_classroom_pose(px, 1.0)

# 只在“低下了头”完成一次很轻的下沉，不摇摆、不循环。
transform eotw_aftercare_lower:
    eotw_aftercare_pose(1320)
    ease 0.28 yoffset (CH_DOWN + 4)

# 午饭邀约恢复精神时轻弹一次。后续正文复位，快速点击也不会残留位移。
transform eotw_aftercare_bright:
    eotw_aftercare_pose(520)
    easeout 0.11 yoffset (CH_DOWN - 6)
    easein 0.20 yoffset CH_DOWN

# 只有真实离场才横移。换表情、换身体姿势仍然在原位短淡化。
transform eotw_aftercare_depart(px, delay=0.0):
    eotw_aftercare_pose(px)
    pause delay
    parallel:
        easein 0.50 xpos eotw_dialogue_x(px - 165)
    parallel:
        ease 0.50 alpha 0.0

transform eotw_aftercare_cg:
    xysize (config.screen_width, config.screen_height)
    fit "cover"
    align (0.5, 0.5)
    zoom 1.0
    xoffset 0
    yoffset 0
    alpha 1.0

# 头像使用同一张原立绘的面部区域；没有另存或重画素材。
image eotw_aftercare_avatar = Transform(
    "images/ch1/mao1-2/mao_chinpocket_happy_2.png",
    crop=(930, 190, 1120, 1120), xysize=(72, 72), fit="cover")

transform eotw_aftercare_notice_in:
    on show:
        alpha 0.0
        yoffset 6
        easeout 0.22 alpha 1.0 yoffset 0

# The lock wallpaper is the approved lake design, without sample dates or an
# embedded gesture prompt. These non-modal story inserts use normal VN advance.
# Photo: eberhard grossgasteiger, Pexels 29609552, https://www.pexels.com/license/
style eotw_cheng_lock_text is default:
    font gui.interface_text_font
    color "#263F44"
    outlines []
    slow_cps False

screen eotw_cheng_lock(value, date_text, weekday, notice=None, notice_detail=None, notice_times=None, alarm=False, slipping=False, time_id="cheng_lock_time", alarm_id="cheng_lock_alarm"):
    $ phone_w, phone_h = eotw_cheng_chat_size(compact=True)
    add Solid("#09132150")
    fixed:
        xalign 0.5
        ypos 28
        xysize (phone_w, phone_h)
        if slipping:
            at eotw_reject_phone_slip
        add "images/ch1/NPC/chengsu_phone/lock_lake.webp" xysize (phone_w, phone_h)
        vbox:
            xalign 0.5
            ypos int(phone_h * .108)
            spacing 2
            text value id time_id style "eotw_cheng_lock_text" font "DejaVuSans.ttf" size 74 xalign 0.5
            text (date_text + "   " + weekday.replace("周", "星期")) id "cheng_lock_date" style "eotw_cheng_lock_text" size 22 xalign 0.5
        if notice or alarm:
            frame:
                xalign 0.5
                ypos int(phone_h * .55)
                xsize (phone_w - 44)
                padding (18, 14)
                background Frame("images/phone_chat/bubble_white.svg", 16, 16)
                if alarm:
                    text "闹钟" id alarm_id style "eotw_cheng_lock_text" size 26 xalign 0.5
                else:
                    hbox:
                        spacing 14
                        yalign 0.5
                        if notice == "茂灿星":
                            add "eotw_aftercare_avatar" xysize (48, 48) yalign 0.5
                        vbox:
                            spacing 3
                            text notice style "eotw_cheng_lock_text" size 24
                            if notice_detail:
                                text notice_detail style "eotw_cheng_lock_text" size 21 color "#465B62"
                            if notice_times:
                                text notice_times style "eotw_cheng_lock_text" size 18 color "#596C72"

# 来信提示只陪伴“头像亮起”的旁白；第一条短信之前即移除。
screen eotw_aftercare_notice(value=None):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        # 放学来信在两次周二出现在同一刻。日期徽章可能带有轮回的删除线。
        if "9月2日" in day_label:
            $ notice_time, date_text, weekday = "21:40", "9月2日", "星期二"
        else:
            $ notice_time, date_text, weekday = "22:30", "9月1日", "星期一"
        use eotw_cheng_lock(value or notice_time, date_text, weekday, notice="茂灿星", notice_detail="发来一条消息")

# 仅十二条短信通过 say 的 screen 参数使用本屏幕。原说话人、历史、
# 点击推进、自动、语音、存读档及回退仍由 Character 正常处理。
# previous 为上一条原文的不可变二元组，无计时器、额外点击或全局替换。
screen eotw_aftercare_sms(who, what, previous=None):
    zorder 10
    modal False
    if not main_ui_hidden:
        # 不使用标准 say 的 window ID，避免继承底部对话框的高度和锚点。
        fixed:
            xfill True
            yfill True
            add Solid("#090E2070")
            frame:
                xpos 590
                ypos 95
                xysize (740, 810)
                padding (3, 3)
                background Solid("#9A91B4")
                frame:
                    xfill True
                    yfill True
                    padding (36, 32)
                    background Solid("#1C2133")
                    fixed:
                        hbox:
                            spacing 20
                            add "eotw_aftercare_avatar"
                            vbox:
                                spacing 8
                                text "茂灿星" size 32 color "#F2ECFF" outlines [] font gui.interface_text_font
                                text "消息" size 22 color "#ADA8C1" outlines [] font gui.interface_text_font
                        add Solid("#62667C") ypos 102 xsize 662 ysize 1
                        if previous:
                            vbox:
                                ypos 150
                                xsize 662
                                spacing 14
                                text previous[0]:
                                    xalign (0.0 if previous[0] == "茂灿星" else 1.0)
                                    size 24
                                    color "#AAA9BC"
                                    outlines []
                                    font gui.interface_text_font
                                frame:
                                    xalign (0.0 if previous[0] == "茂灿星" else 1.0)
                                    xmaximum 610
                                    padding (22, 18)
                                    background Solid("#34394D")
                                    text previous[1]:
                                        size 29
                                        line_spacing 6
                                        color "#C7C5D5"
                                        outlines []
                                        font gui.text_font
                        vbox:
                            ypos 425
                            xsize 662
                            spacing 14
                            text who id "who":
                                xalign (0.0 if who == "茂灿星" else 1.0)
                                ypos 0
                                yanchor 0.0
                                size 26
                                color ("#DBBFF9" if who == "茂灿星" else "#C9DFF1")
                                outlines []
                                font gui.interface_text_font
                            frame:
                                xalign (0.0 if who == "茂灿星" else 1.0)
                                xmaximum 610
                                padding (22, 20)
                                background Solid("#E5D8F2" if who == "茂灿星" else "#D5E5F0")
                                text what id "what":
                                    xpos 0
                                    ypos 0
                                    xanchor 0.0
                                    yanchor 0.0
                                    xsize 566
                                    size int(36 + persistent.dialogue_font_plus)
                                    line_spacing 8
                                    color "#282A3D"
                                    outlines []
                                    font gui.text_font

# 本节结束归零，方便以后继续追加不同初始化优先级的定义。
init offset = 0

# ============================================================================
# 第 31 节 | 9/2午休：纪明烛重访图书馆，水瓶验证与观测者实验。
# 只由本场正文显式调用；所有画面均在 master，日期和对白不会被遮住。
# ============================================================================
init offset = 10

define eotw_observer_expression = {"master": Dissolve(0.16)}
define eotw_observer_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_observer_scene = {"master": Fade(0.22, 0.08, 0.38), None: Pause(0.68)}
define eotw_observer_soft = {"master": Dissolve(0.35), None: Pause(0.35)}
define eotw_observer_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_observer_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

# 普通交谈继承已经统一的立绘尺寸；姿态切换只溶解，不横移。
transform eotw_observer_ji(px=1280, size=1.0):
    eotw_ji_intro_pose(px, size)
    matrixcolor IdentityMatrix()

# 门边视线以脚下同一固定点为锚，角色没有行走、漂浮或待机摆动。
# 前进时从 0.28 到 0.36，正文在下一句用 arrived 显式固定终点。
transform eotw_observer_ji_far:
    anchor (0.5, 1.0)
    pos (1200, 880)
    offset (0, 0)
    zoom (CH_ZOOM * 0.28)
    rotate 0
    alpha 1.0
    matrixcolor TintMatrix("#8d9caf")

transform eotw_observer_ji_approach:
    eotw_observer_ji_far
    ease 1.20 zoom (CH_ZOOM * 0.36)

transform eotw_observer_ji_arrived:
    eotw_observer_ji_far
    zoom (CH_ZOOM * 0.36)

# 与靠近门边同时使用，只有一次非常小的前进，不摇晃也不循环。
transform eotw_observer_view_approach:
    anchor (0.625, 0.815)
    pos (1200, 880)
    offset (0, 0)
    zoom 1.0
    ease 1.20 zoom 1.035

transform eotw_observer_view_arrived:
    anchor (0.625, 0.815)
    pos (1200, 880)
    offset (0, 0)
    zoom 1.035

init python:
    def eotw_observer_roll_sound():
        # 复用已有独立通道，语音不会截断它；本次只放一遍，不开循环。
        if renpy.is_skipping():
            renpy.music.stop(channel="eotw_bottle_fx", fadeout=0.0)
            return
        renpy.music.play("audio/sfx/eotw_bottle_roll.wav",
                         channel="eotw_bottle_fx", loop=False,
                         fadein=0.08, fadeout=0.0)

    def eotw_observer_floor_view(close=False):
        """复用现有右下地面，不把瓶子叠到阅读桌上。"""
        crop = (1270, 940, 580, 140) if close else (1140, 900, 780, 180)
        return Transform("images/bg/library_day.png", crop=crop,
                         xysize=(1920, 1080), matrixcolor=TintMatrix("#e5dfd0"))

    def eotw_observer_pool(x, y, width, height):
        """径向透明遮罩自带边距，缩放后仍平滑归零，不依赖裁边模糊。"""
        return Composite((1920, 1080),
            (0, 0), Solid("#0000", xysize=(1920, 1080)),
            (x, y), Transform("images/props/eotw_observer_soft_pool.svg",
                              xysize=(width, height)))

    def eotw_observer_dark_view(phone=False, door=False):
        # 底色直接近黑，关灯后不会仍看到白天发亮的窗户和顶灯。
        layers = [(0, 0), Solid("#05080e", xysize=(1920, 1080))]
        if phone or door:
            # 与角色同一广角比例，仅照原场景右下地面，不放大地板纹理。
            floor = Transform("images/bg/library_day.png", xysize=(1920, 1080),
                              matrixcolor=TintMatrix("#70819a"))
            layers.extend([(0, 0), AlphaMask(floor,
                eotw_observer_pool(900, 720, 1000, 440))])
        if door:
            # 只有门外暖光进入，不以全屏白闪代替开门。
            layers.extend([(0, 0), AlphaMask(
                Solid("#ffebbd99", xysize=(1920, 1080)),
                eotw_observer_pool(1090, -240, 1150, 1700))])
        return Composite((1920, 1080), *layers)

image bg eotw_observer_floor = eotw_observer_floor_view()
image bg eotw_observer_floor_close = eotw_observer_floor_view(close=True)
image bg eotw_observer_shelf = Transform("images/bg/library_day.png",
    crop=(1010, 140, 880, 495), xysize=(1920, 1080))
image bg eotw_observer_dark = eotw_observer_dark_view()
image bg eotw_observer_flashlight = eotw_observer_dark_view(phone=True)
image bg eotw_observer_doorlight = eotw_observer_dark_view(phone=True, door=True)

image eotw_observer_bottle = "images/props/eotw_observer_water_bottle.svg"
image eotw_observer_bottle still = "images/props/eotw_observer_water_bottle.svg"
image eotw_observer_bottle settled = "images/props/eotw_bottle_roll/phase_12.svg"

# 标签绕瓶身翻转一圈半，最后停在背标；所有帧的轮廓、尺寸、贴地阴影一致。
# 有限动画不repeat；settled显式接管，快进/回退不会留下持续滚动。
image eotw_observer_bottle rolling:
    "images/props/eotw_bottle_roll/phase_00.svg"
    0.027973
    "images/props/eotw_bottle_roll/phase_01.svg"
    0.028376
    "images/props/eotw_bottle_roll/phase_02.svg"
    0.028797
    "images/props/eotw_bottle_roll/phase_03.svg"
    0.029236
    "images/props/eotw_bottle_roll/phase_04.svg"
    0.029697
    "images/props/eotw_bottle_roll/phase_05.svg"
    0.030179
    "images/props/eotw_bottle_roll/phase_06.svg"
    0.030687
    "images/props/eotw_bottle_roll/phase_07.svg"
    0.031221
    "images/props/eotw_bottle_roll/phase_08.svg"
    0.031783
    "images/props/eotw_bottle_roll/phase_09.svg"
    0.032378
    "images/props/eotw_bottle_roll/phase_10.svg"
    0.033006
    "images/props/eotw_bottle_roll/phase_11.svg"
    0.033674
    "images/props/eotw_bottle_roll/phase_12.svg"
    0.034382
    "images/props/eotw_bottle_roll/phase_13.svg"
    0.035139
    "images/props/eotw_bottle_roll/phase_14.svg"
    0.035947
    "images/props/eotw_bottle_roll/phase_15.svg"
    0.036813
    "images/props/eotw_bottle_roll/phase_16.svg"
    0.037746
    "images/props/eotw_bottle_roll/phase_17.svg"
    0.038752
    "images/props/eotw_bottle_roll/phase_18.svg"
    0.039845
    "images/props/eotw_bottle_roll/phase_19.svg"
    0.041036
    "images/props/eotw_bottle_roll/phase_20.svg"
    0.042339
    "images/props/eotw_bottle_roll/phase_21.svg"
    0.043775
    "images/props/eotw_bottle_roll/phase_22.svg"
    0.045369
    "images/props/eotw_bottle_roll/phase_23.svg"
    0.047149
    "images/props/eotw_bottle_roll/phase_00.svg"
    0.049159
    "images/props/eotw_bottle_roll/phase_01.svg"
    0.051449
    "images/props/eotw_bottle_roll/phase_02.svg"
    0.054093
    "images/props/eotw_bottle_roll/phase_03.svg"
    0.057191
    "images/props/eotw_bottle_roll/phase_04.svg"
    0.060892
    "images/props/eotw_bottle_roll/phase_05.svg"
    0.065420
    "images/props/eotw_bottle_roll/phase_06.svg"
    0.071141
    "images/props/eotw_bottle_roll/phase_07.svg"
    0.078689
    "images/props/eotw_bottle_roll/phase_08.svg"
    0.089317
    "images/props/eotw_bottle_roll/phase_09.svg"
    0.105945
    "images/props/eotw_bottle_roll/phase_10.svg"
    0.138072
    "images/props/eotw_bottle_roll/phase_11.svg"
    0.333333
    "images/props/eotw_bottle_roll/phase_12.svg"

transform eotw_observer_bottle_place:
    anchor (0.5, 0.5)
    pos (1060, 700)
    offset (0, 0)
    xysize (340, 140)
    zoom 1.0
    yzoom 1.0
    rotate -10
    alpha 1.0

# 瓶轴始终横躺。轨迹与瓶轴近乎垂直，向大厅深处滚去；不再沿瓶轴滑走。
# 位移和标签转角使用同一减速节奏，瓶身不压扁，不绕屏幕中心翻跟头。
transform eotw_observer_bottle_roll:
    eotw_observer_bottle_place
    linear 0.027973 xpos 1058 ypos 691 zoom 0.996111
    linear 0.028376 xpos 1057 ypos 682 zoom 0.992222
    linear 0.028797 xpos 1055 ypos 674 zoom 0.988333
    linear 0.029236 xpos 1054 ypos 665 zoom 0.984444
    linear 0.029697 xpos 1052 ypos 656 zoom 0.980556
    linear 0.030179 xpos 1051 ypos 648 zoom 0.976667
    linear 0.030687 xpos 1049 ypos 639 zoom 0.972778
    linear 0.031221 xpos 1048 ypos 630 zoom 0.968889
    linear 0.031783 xpos 1046 ypos 621 zoom 0.965000
    linear 0.032378 xpos 1045 ypos 612 zoom 0.961111
    linear 0.033006 xpos 1043 ypos 604 zoom 0.957222
    linear 0.033674 xpos 1042 ypos 595 zoom 0.953333
    linear 0.034382 xpos 1040 ypos 586 zoom 0.949444
    linear 0.035139 xpos 1039 ypos 578 zoom 0.945556
    linear 0.035947 xpos 1037 ypos 569 zoom 0.941667
    linear 0.036813 xpos 1036 ypos 560 zoom 0.937778
    linear 0.037746 xpos 1034 ypos 551 zoom 0.933889
    linear 0.038752 xpos 1032 ypos 542 zoom 0.930000
    linear 0.039845 xpos 1031 ypos 534 zoom 0.926111
    linear 0.041036 xpos 1029 ypos 525 zoom 0.922222
    linear 0.042339 xpos 1028 ypos 516 zoom 0.918333
    linear 0.043775 xpos 1026 ypos 508 zoom 0.914444
    linear 0.045369 xpos 1025 ypos 499 zoom 0.910556
    linear 0.047149 xpos 1023 ypos 490 zoom 0.906667
    linear 0.049159 xpos 1022 ypos 481 zoom 0.902778
    linear 0.051449 xpos 1020 ypos 472 zoom 0.898889
    linear 0.054093 xpos 1019 ypos 464 zoom 0.895000
    linear 0.057191 xpos 1017 ypos 455 zoom 0.891111
    linear 0.060892 xpos 1016 ypos 446 zoom 0.887222
    linear 0.065420 xpos 1014 ypos 438 zoom 0.883333
    linear 0.071141 xpos 1013 ypos 429 zoom 0.879444
    linear 0.078689 xpos 1011 ypos 420 zoom 0.875556
    linear 0.089317 xpos 1010 ypos 411 zoom 0.871667
    linear 0.105945 xpos 1008 ypos 402 zoom 0.867778
    linear 0.138072 xpos 1007 ypos 394 zoom 0.863889
    linear 0.333333 xpos 1005 ypos 385 zoom 0.860000

transform eotw_observer_bottle_settled:
    eotw_observer_bottle_place
    pos (1005, 385)
    zoom 0.86

init offset = 0

# ============================================================================
# 第 32 节 | 9/2午饭回班：送饭打趣、隐瞒异常与约好看录像。
# 仅由本场显式调用；沿用前场人物基准，所有变化都留在 master 层。
# ============================================================================
init offset = 10

define eotw_classlunch_expression = {"master": Dissolve(0.16)}
define eotw_classlunch_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_classlunch_reaction = {"master": Dissolve(0.10)}
define eotw_classlunch_scene = {"master": Fade(0.22, 0.08, 0.36), None: Pause(0.66)}
define eotw_classlunch_out = {"master": Dissolve(0.16), None: Pause(0.16)}
define eotw_classlunch_in = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_classlunch_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_classlunch_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

# mao1-1 新叉腰图使用 1.06；其它人物与姿态都使用 1.0。
# 身体动作切换时重新给定相同坐标，只用溶解，不带过渡位移。
transform eotw_classlunch_pose(px, size=1.0):
    eotw_0831_classroom_pose(px, size)
    matrixcolor IdentityMatrix()

# 沈线晚自习接过掌机时切到近景，镜头有独立构图。
transform eotw_classlunch_game_closeup(px):
    eotw_classlunch_pose(px, 1.30)
    xpos px
    yoffset -70

# 只在“追进来”时使用，短促入场后停在基准点，不循环。
transform eotw_classlunch_enter:
    eotw_classlunch_pose(520, 1.06)
    xoffset -24
    alpha 0.0
    easeout 0.24 xoffset 0 alpha 1.0

# 只在调查小队宣言时轻弹一次；下一句显式恢复静态基准。
transform eotw_classlunch_excited:
    eotw_classlunch_pose(360, 1.0)
    easeout 0.11 yoffset (CH_DOWN - 8)
    easein 0.17 yoffset CH_DOWN

init offset = 0

# ============================================================================
# 第 33 节 | 9/2晚自习：停电闲谈、Q版鬼故事与运动会通知。
# 仅本场显式调用；保持前场人物尺度，Q版沿用递耳机CG的画框。
# ============================================================================
init offset = 10

define eotw_ghost_expression = {"master": Dissolve(0.16)}
define eotw_ghost_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_ghost_reaction = {"master": Dissolve(0.10)}
define eotw_ghost_cut = {"master": Dissolve(0.08), None: Pause(0.08)}
define eotw_ghost_scene = {"master": Fade(0.22, 0.10, 0.36), None: Pause(0.68)}
define eotw_ghost_out = {"master": Dissolve(0.20), None: Pause(0.20)}
define eotw_ghost_in = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_ghost_cg_reveal = {"master": Dissolve(0.48), None: Pause(0.48)}
define eotw_ghost_cg_change = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_ghost_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_ghost_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

# 与8/31递耳机Q版使用同一尺寸和位置；每张差分显式指定，
# 避免公共cg_default介入。保留完整人物和桌面，不放大裁边。
transform eotw_ghost_cg:
    eotw_earphone_cg
    matrixcolor IdentityMatrix()

# 夜间只略降亮度，脸和眼睛高光仍然可读；没有循环待机动作。
transform eotw_ghost_pose(px, size=1.0, dark=True):
    eotw_0831_classroom_pose(px, size)
    matrixcolor TintMatrix("#b4c0d5" if dark else "#ffffff")

transform eotw_ghost_teacher:
    pose_center
    xoffset 0
    alpha 1.0
    matrixcolor TintMatrix("#a9b8ce")

# 猫猫只有停电欢呼时弹一下，下一句恢复同点静态变换。
transform eotw_ghost_cheer:
    eotw_ghost_pose(360)
    easeout 0.11 yoffset (CH_DOWN - 8)
    easein 0.18 yoffset CH_DOWN

# 小悠突然探头时猫猫轻缩一下，不带循环抖动或镜头摇晃。
transform eotw_ghost_startle:
    eotw_ghost_pose(360)
    linear 0.06 xoffset -7
    easeout 0.14 xoffset 0

# 只在真正跑向门口/溜走时位移；换身体姿势仍为原地淡化。
transform eotw_ghost_zhu_exit(px=960):
    eotw_ghost_pose(px)
    easein 0.30 xoffset 210 alpha 0.0

init offset = 0

# ============================================================================
# 第 34 节 | 9/2放学：运动会打趣、湖边许愿与合照晚安。
# 姿势沿用前场尺度；表情原地淡化，只有实际走近/离场才移动。
# ============================================================================
init offset = 10

define eotw_lake_expression = {"master": Dissolve(0.16)}
define eotw_lake_reaction = {"master": Dissolve(0.10)}
define eotw_lake_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_lake_out = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_lake_scene = {"master": Fade(0.24, 0.12, 0.38), None: Pause(0.74)}
define eotw_lake_cg_reveal = {"master": Dissolve(0.55), None: Pause(0.55)}
define eotw_lake_cg_change = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_lake_sleep = {"master": Dissolve(0.70), None: Pause(0.70)}
define eotw_lake_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_lake_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

transform eotw_lake_pose(px, size=1.0):
    eotw_0831_classroom_pose(px, size)
    matrixcolor TintMatrix("#b4c0d5")

transform eotw_lake_cheer(px):
    eotw_lake_pose(px)
    easeout 0.11 yoffset (CH_DOWN - 8)
    easein 0.18 yoffset CH_DOWN

transform eotw_lake_conspire:
    eotw_lake_pose(1400)
    easeout 0.22 xoffset -110

transform eotw_lake_retreat:
    eotw_lake_pose(1400)
    xoffset -110
    easeout 0.26 xoffset 0

transform eotw_lake_exit(px, seconds=0.30):
    eotw_lake_pose(px)
    easein seconds xoffset 190 alpha 0.0

# 这组三张为完整场景CG，与前场Q版区分；全幅装进画布，不裁头顶。
transform eotw_lake_cg:
    xysize (config.screen_width, config.screen_height)
    fit "contain"
    align (0.5, 0.5)
    zoom 1.0
    xoffset 0
    yoffset 0
    alpha 1.0
    matrixcolor IdentityMatrix()

# 直接从同一CG取水面静态细节，保持原来的光与颜色；不新增图片文件。
image eotw_lake_reflection = Transform(
    "images/cg/main/0902mao1.png", crop=(0, 590, 2272, 1278))

init offset = 0

# ============================================================================
# 第 35 节 | 第二次9/2清晨至午休：重复确认、纪明烛失忆与重新约定。
# 晨间复用第30节构图；所有睁眼立绘有高光，回头使用无家徽版本。
# ============================================================================
init offset = 10

define eotw_repeat_expression = {"master": Dissolve(0.16)}
define eotw_repeat_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_repeat_out = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_repeat_reveal = {"master": Dissolve(0.40), None: Pause(0.40)}
define eotw_repeat_time = {"master": Fade(0.30, 0.16, 0.44), None: Pause(0.90)}
define eotw_repeat_cg_reveal = {"master": Dissolve(0.65), None: Pause(0.65)}
define eotw_repeat_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_repeat_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}
define eotw_repeat_screen_reveal = {"screens": Dissolve(0.25), None: Pause(0.25)}
define eotw_repeat_screen_out = {"screens": Dissolve(0.20), None: Pause(0.20)}

transform eotw_repeat_ji(px=1280):
    eotw_observer_ji(px)

# 仅用于“往前走了半步”：不改变缩放，下一拍显式固定终点。
transform eotw_repeat_step:
    eotw_repeat_ji(1280)
    easeout 0.28 xpos eotw_dialogue_x(1216)

transform eotw_repeat_exit:
    eotw_repeat_ji(1216)
    easein 0.45 xpos eotw_dialogue_x(1056) alpha 0.0

# 日期特写只呈现原文已经给出的手机信息。没有按钮、计时器、
# 持久状态或额外推进操作，正常对白、快进和回退照常工作。
screen eotw_repeat_date():
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_cheng_lock(value="7:03", date_text="9月2日", weekday="星期二")

init offset = 0

# ============================================================================
# 第 36 节 | 第二次9/2夜晚：短信拒约、庭院对账与带着疑问入睡。
# 短信沿用第30节；睁眼均有高光，换姿势原地淡化，仅实际走近/离场移动。
# ============================================================================
init offset = 10

define eotw_repeat_night_expression = {"master": Dissolve(0.16)}
define eotw_repeat_night_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_repeat_night_scene = {"master": Fade(0.25, 0.12, 0.40), None: Pause(0.77)}
define eotw_repeat_night_sleep = {"master": Dissolve(0.75), None: Pause(0.75)}
define eotw_repeat_night_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_repeat_night_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

# 保持午休段的尺寸、锚点；冷色只加在本场人物，宿舍使用原图暖光。
transform eotw_repeat_night_ji(px=1280):
    eotw_observer_ji(px)
    matrixcolor TintMatrix("#BDCADD")

transform eotw_repeat_night_wait:
    eotw_repeat_night_ji(1344)
    matrixcolor TintMatrix("#B4C0D5")

transform eotw_repeat_night_step:
    eotw_repeat_night_wait
    easeout 0.32 xpos eotw_dialogue_x(1280) matrixcolor TintMatrix("#BDCADD")

transform eotw_repeat_night_exit:
    eotw_repeat_night_ji(1280)
    easein 0.45 xpos eotw_dialogue_x(1440) alpha 0.0

init offset = 0

# ============================================================================
# 第 37 节 | 9/3清晨：确认日期、WNRE纸条与练习册记忆分歧。
# 角色沿用原有尺度；表情按语气变化，换姿势原地淡化，无循环待机动作。
# ============================================================================
init offset = 10

define eotw_wed_expression = {"master": Dissolve(0.16)}
define eotw_wed_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_wed_reveal = {"master": Dissolve(0.34), None: Pause(0.34)}
define eotw_wed_out = {"master": Dissolve(0.22), None: Pause(0.22)}
define eotw_wed_scene = {"master": Fade(0.24, 0.10, 0.38), None: Pause(0.72)}
define eotw_wed_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_wed_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}
define eotw_wed_screen_in = {"screens": Dissolve(0.22), None: Pause(0.22)}
define eotw_wed_screen_out = {"screens": Dissolve(0.18), None: Pause(0.18)}

# 白天显式清掉夜间染色，站位、大小、锚点与已完成的课堂段保持一致。
transform eotw_wed_pose(px, size=1.0):
    eotw_0831_classroom_pose(px, size)
    matrixcolor IdentityMatrix()

transform eotw_wed_ji(px=1280):
    eotw_observer_ji(px)
    matrixcolor IdentityMatrix()

# 仅对应“等她走近时递了过去”；下一句固定终点，不把位移带入换表情。
transform eotw_wed_ji_step:
    eotw_wed_ji(1360)
    easeout 0.32 xpos eotw_dialogue_x(1280)

# 食堂鸡腿的邀约只轻弹一次；后句恢复同点静态立绘。
transform eotw_wed_mao_cheer:
    eotw_wed_pose(520)
    easeout 0.11 yoffset (CH_DOWN - 7)
    easein 0.18 yoffset CH_DOWN

# 清晨闹钟和到教室后第二次查看手机共用同一张锁屏。
screen eotw_wed_date(value="6:40"):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_cheng_lock(value, "9月3日", "星期三")

# 纸条在立绘左边，收进口袋时随即撤下，不覆盖脸或对白。
screen eotw_wed_note():
    zorder -1
    modal False
    if not main_ui_hidden:
        frame:
            xpos 476
            ypos 316
            xysize (440, 230)
            padding (0, 0)
            background Solid("#252A3440")
        frame:
            xpos 466
            ypos 306
            xysize (440, 230)
            padding (28, 28)
            background Solid("#F4F0E8")
            text "WNRE":
                align (0.5, 0.5)
                size 68
                color "#303844"
                outlines []
                font gui.interface_text_font

init offset = 0

# ============================================================================
# 第 38 节 | 9/3天台：日期核对、猫猫闯入与楼梯失足。
# CG全幅固定构图；身体姿势仅原地淡化，位移只用于到场、离场和失衡。
# ============================================================================
init offset = 10

define eotw_rooftop_expression = {"master": Dissolve(0.16)}
define eotw_rooftop_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_rooftop_reveal = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_rooftop_scene = {"master": Fade(0.24, 0.10, 0.38), None: Pause(0.72)}
define eotw_rooftop_cg_in = {"master": Dissolve(0.55), None: Pause(0.55)}
define eotw_rooftop_cg_change = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_rooftop_cut = {"master": Dissolve(0.16), None: Pause(0.16)}
define eotw_rooftop_blackout = {"master": Dissolve(0.08), None: Pause(0.08)}
define eotw_rooftop_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_rooftop_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

transform eotw_rooftop_pose(px, size=1.0):
    eotw_0831_classroom_pose(px, size)
    matrixcolor IdentityMatrix()

transform eotw_rooftop_ji(px=1280):
    eotw_observer_ji(px)
    matrixcolor IdentityMatrix()

# 这四张是完整场景CG，保持原图全幅；每张显式调用，避开公共cg_default。
transform eotw_rooftop_cg:
    xysize (config.screen_width, config.screen_height)
    fit "contain"
    align (0.5, 0.5)
    zoom 1.0
    offset (0, 0)
    rotate 0
    alpha 1.0
    matrixcolor IdentityMatrix()

# 猫猫追上楼后的一次入场，只有短距离，不连续喘气晃动。
transform eotw_rooftop_mao_enter:
    eotw_rooftop_pose(520, 1.06)
    xoffset -36
    alpha 0.0
    easeout 0.26 xoffset 0 alpha 1.0

transform eotw_rooftop_mao_interest:
    eotw_rooftop_pose(520)
    easeout 0.11 yoffset (CH_DOWN - 6)
    easein 0.18 yoffset CH_DOWN

# 楼梯位于画面左边。离场只是走出交谈镜头，结束后正文明确hide。
transform eotw_rooftop_depart(px, size=1.0, down=False):
    eotw_rooftop_pose(px, size)
    easein 0.42 xpos eotw_dialogue_x(px - 140) yoffset (CH_DOWN + (8 if down else -4)) alpha 0.0

# 跌倒只变换bg图片，绝不设置camera或整个master层，字幕与菜单保持水平。
# 放大留足旋转边缘；两阶段都是一次性动画，随后固定终点供阅读。
transform eotw_rooftop_stumble:
    eotw_0831_bg_fixed
    matrixcolor IdentityMatrix()
    rotate 0
    rotate_pad True
    easeout 0.16 zoom 1.08 rotate -2.0 xoffset 8 yoffset 6

transform eotw_rooftop_unsteady:
    eotw_0831_bg_fixed
    matrixcolor IdentityMatrix()
    zoom 1.08
    rotate -2.0
    rotate_pad True
    offset (8, 6)

transform eotw_rooftop_fall:
    eotw_rooftop_unsteady
    easein 0.20 zoom 1.34 rotate -10.0 xoffset 24 yoffset -12

transform eotw_rooftop_fallen:
    eotw_0831_bg_fixed
    matrixcolor IdentityMatrix()
    zoom 1.34
    rotate -10.0
    rotate_pad True
    offset (24, -12)

init offset = 0

# ============================================================================
# 第 39 节 | 再次9/3：惊醒、猫猫受伤与纪明烛重新建立共识。
# 受伤猫猫不弹跳；表情跟随谈话转折，换身体姿势只在原地溶解。
# ============================================================================
init offset = 10

define eotw_reawake_expression = {"master": Dissolve(0.16)}
define eotw_reawake_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_reawake_reveal = {"master": Dissolve(0.34), None: Pause(0.34)}
define eotw_reawake_out = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_reawake_focus = {"master": Dissolve(0.12), None: Pause(0.12)}
define eotw_reawake_wake_in = {"master": Dissolve(0.65), None: Pause(0.65)}
define eotw_reawake_scene = {"master": Fade(0.24, 0.12, 0.38), None: Pause(0.74)}
define eotw_reawake_time = {"master": Fade(0.28, 0.15, 0.40), None: Pause(0.83)}
define eotw_reawake_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_reawake_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}
define eotw_reawake_screen_in = {"screens": Dissolve(0.22), None: Pause(0.22)}
define eotw_reawake_screen_out = {"screens": Dissolve(0.18), None: Pause(0.18)}

transform eotw_reawake_pose(px, size=1.0):
    eotw_0831_classroom_pose(px, size)
    matrixcolor IdentityMatrix()

transform eotw_reawake_ji(px=1280):
    eotw_observer_ji(px)
    matrixcolor IdentityMatrix()

# 只虚化宿舍背景；“猛地坐起”时切回清晰，不摇动对白层。
transform eotw_reawake_unfocused:
    eotw_0831_bg_fixed
    rotate 0
    blur 5.0
    matrixcolor IdentityMatrix()

transform eotw_reawake_clear:
    eotw_0831_bg_fixed
    rotate 0
    blur 0.0
    matrixcolor IdentityMatrix()

# 小悠扶着猫猫来到桌旁：同向短距离、慢速、无上下起伏。
transform eotw_reawake_arrive(px):
    eotw_reawake_pose(px)
    xoffset 32
    alpha 0.0
    easeout 0.65 xoffset 0 alpha 1.0

# 扶住椅背后只做一次小幅坐稳；后续表情沿用固定座位高度。
transform eotw_reawake_settle:
    eotw_reawake_pose(520)
    easeout 0.30 yoffset (CH_DOWN + 20)

transform eotw_reawake_seated:
    eotw_reawake_pose(520)
    yoffset (CH_DOWN + 20)

transform eotw_reawake_zhu_exit:
    eotw_reawake_pose(1360)
    easein 0.28 xpos eotw_dialogue_x(1510) alpha 0.0

# 仅对应正文中真实的半步后退；后续换脸/换姿势固定在1344。
transform eotw_reawake_ji_retreat:
    eotw_reawake_ji(1280)
    easeout 0.28 xpos eotw_dialogue_x(1344)

transform eotw_reawake_ji_exit:
    eotw_reawake_ji(1344)
    easein 0.42 xpos eotw_dialogue_x(1504) alpha 0.0

# 日期特写与前两次清晨一致；仅显示这句正文提供的信息。
screen eotw_reawake_date():
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_cheng_lock(value="6:39", date_text="9月3日", weekday="星期三")

# 真正约人时显示“出来”，不混入WNRE，也不提前显示未写好的纸条。
# 无按钮、无自动推进，退回原句时由Ren'Py正常恢复。
screen eotw_reawake_note(content=None, lines=()):
    zorder -1
    modal False
    if not main_ui_hidden:
        # 这段的旧存档只记了纸上最后一两句，用末句还原当时的行数。
        if content and content.startswith("{size=30}"):
            $ last_reply = renpy.filter_text_tags(content, allow=[]).rsplit("\n", 1)[-1]
            if last_reply in eotw_shen_math_note:
                $ lines = eotw_shen_math_note[:eotw_shen_math_note.index(last_reply) + 1]

        $ sheet_height = 288 if lines else 230
        frame:
            xpos 476
            ypos 316
            xysize (440, sheet_height)
            padding (0, 0)
            background Solid("#252A3440")
        frame:
            xpos 466
            ypos 306
            xysize (440, sheet_height)
            padding (28, 28)
            background Solid("#F4F0E8")
            text ("\n".join(lines) if lines else content):
                align ((0.0, 0.0) if lines else (0.5, 0.5))
                size (30 if lines else 68)
                line_spacing (7 if lines else 0)
                color "#303844"
                outlines []
                font gui.interface_text_font

init offset = 0

# ============================================================================
# 第 40 节 | 再次9/3午饭：抢鸡腿、纪明烛的误会与四人同桌。
# 换脸不移动；三人构图一次切镜建立，伤腿猫猫不弹跳。
# ============================================================================
init offset = 10

define eotw_lunch_redo_expression = {"master": Dissolve(0.16)}
define eotw_lunch_redo_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_lunch_redo_reveal = {"master": Dissolve(0.34), None: Pause(0.34)}
define eotw_lunch_redo_out = {"master": Dissolve(0.20), None: Pause(0.20)}
define eotw_lunch_redo_scene = {"master": Fade(0.24, 0.10, 0.40), None: Pause(0.74)}
define eotw_lunch_redo_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_lunch_redo_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

transform eotw_lunch_redo_pose(px, seated=False):
    eotw_0831_classroom_pose(px, 1.0)
    yoffset (CH_DOWN + (20 if seated else 0))
    matrixcolor IdentityMatrix()

# 同一个既有食堂机位；三人沿用前场食堂360/960/1560的横向间隔。
transform eotw_lunch_redo_bg:
    eotw_0831_bg_fixed
    rotate 0
    blur 0.0
    matrixcolor IdentityMatrix()

# 只有猫猫和沈照月真实走到餐桌时，才做一次很短、很慢的水平移动。
transform eotw_lunch_redo_arrive(px):
    eotw_lunch_redo_pose(px)
    xoffset 26
    alpha 0.0
    easeout 0.65 xoffset 0 alpha 1.0

# 放下餐盘、接过午饭时一次小幅坐稳。后续调用静态pose，不保留动作。
transform eotw_lunch_redo_settle(px):
    eotw_lunch_redo_pose(px)
    easeout 0.28 yoffset (CH_DOWN + 20)

init offset = 0

# ============================================================================
# 第 41 节 | 再次9/3夜晚：零食邀约、缺月与水月、湖边聚会及护送。
# 角色换脸原地淡化；猫猫腿伤未愈，不使用上下弹跳或循环动作。
# ============================================================================
init offset = 10

define eotw_gather_expression = {"master": Dissolve(0.16)}
define eotw_gather_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_gather_reveal = {"master": Dissolve(0.38), None: Pause(0.38)}
define eotw_gather_out = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_gather_scene = {"master": Fade(0.24, 0.12, 0.40), None: Pause(0.76)}
define eotw_gather_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_gather_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

image bg lake_gathering_night = "images/bg/lake_gathering_night_ai.png"

transform eotw_gather_bg:
    eotw_0831_bg_fixed
    rotate 0
    blur 0.0
    matrixcolor IdentityMatrix()

transform eotw_gather_pose(px, seated=False, outside=True):
    eotw_0831_classroom_pose(px, 1.0)
    yoffset (CH_DOWN + (20 if seated else 0))
    matrixcolor TintMatrix("#b4c0d5" if outside else "#e1e7f0")

# 下楼集合的一次慢步；之后切回静态pose，伤腿不做上下运动。
transform eotw_gather_arrive(px):
    eotw_gather_pose(px)
    xoffset -24
    alpha 0.0
    easeout 0.70 xoffset 0 alpha 1.0

# 护送入门是一次共同缓慢离场，始终保持原比例和垂直高度。
transform eotw_gather_leave(px):
    eotw_gather_pose(px)
    easein 0.80 xoffset 70 alpha 0.0

init offset = 0

# ============================================================================
# 第 42 节 | 再次9/3深夜：关灯验月、局部拨水、WNRE约定与宿舍收夜。
# shader只包背景本身，天空/远岸/立绘/UI不随拨水扭曲；有限动画后显式复原。
# ============================================================================
init offset = 10

define eotw_moon_expression = {"master": Dissolve(0.16)}
define eotw_moon_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_moon_reveal = {"master": Dissolve(0.38), None: Pause(0.38)}
define eotw_moon_out = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_moon_scene = {"master": Fade(0.24, 0.12, 0.40), None: Pause(0.76)}
define eotw_moon_sleep = {"master": Dissolve(0.80), None: Pause(0.80)}
define eotw_moon_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_moon_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

init -10 python:
    renpy.register_shader("eotw_moon.water_ripple", variables="""
        uniform sampler2D tex0;
        uniform float u_lod_bias;
        varying vec2 v_tex_coord;
        uniform float u_eotw_moon_progress;
    """, fragment_300="""
        float l__p = clamp(u_eotw_moon_progress, 0.0, 1.0);
        vec2 l__uv = v_tex_coord.xy;
        vec2 l__d = (l__uv - vec2(0.30, 0.535)) / vec2(0.14, 0.10);
        float l__r = length(l__d);
        float l__mask = (1.0 - smoothstep(0.72, 1.0, l__r));
        l__mask *= smoothstep(0.445, 0.475, l__uv.y);
        l__mask *= 1.0 - smoothstep(0.605, 0.64, l__uv.y);

        // Outside this water-only mask, keep renpy.texture's exact output.
        // Endpoint branches also avoid any residual displacement at t=0/1.
        if (l__mask > 0.0 && l__p > 0.0 && l__p < 1.0) {
            float l__envelope = 4.0 * l__p * (1.0 - l__p);
            float l__ring = l__r - (0.08 + 1.12 * l__p);
            float l__band = exp(-12.0 * l__ring * l__ring);
            vec2 l__offset = vec2(
                0.014 * sin(40.0 * l__r - 15.0 * l__p),
                0.006 * cos(34.0 * l__r - 12.0 * l__p));
            l__offset *= l__mask * l__envelope * l__band;
            gl_FragColor = texture2D(tex0, l__uv + l__offset, u_lod_bias);
        }
    """)

    renpy.register_shader("eotw_moon.field_light", variables="""
        varying vec2 v_tex_coord;
        uniform float u_eotw_moon_dark;
    """, fragment_300="""
        // The source's windows and sky end above this soft horizontal boundary.
        float l__ground = smoothstep(0.525, 0.61, v_tex_coord.y);
        float l__amount = clamp(u_eotw_moon_dark, 0.0, 1.0) * l__ground;
        gl_FragColor.rgb *= mix(vec3(1.0), vec3(0.27, 0.31, 0.40), l__amount);
    """)

# Explicitly clear inherited shader state whenever returning to an ordinary bg.
transform eotw_moon_bg_clean:
    eotw_0831_bg_fixed
    rotate 0
    blur 0.0
    mesh None
    shader None
    matrixcolor IdentityMatrix()

transform eotw_moon_water_once:
    eotw_moon_bg_clean
    mesh True
    shader "eotw_moon.water_ripple"
    u_eotw_moon_progress 0.0
    linear 1.25 u_eotw_moon_progress 1.0
    u_eotw_moon_progress 1.0

transform eotw_moon_field_off:
    eotw_moon_bg_clean
    mesh True
    shader "eotw_moon.field_light"
    u_eotw_moon_dark 0.0
    linear 0.20 u_eotw_moon_dark 1.0
    u_eotw_moon_dark 1.0

# Explicit stable endpoint, including when skip advances before the fade finishes.
transform eotw_moon_field_dark:
    eotw_moon_bg_clean
    mesh True
    shader "eotw_moon.field_light"
    u_eotw_moon_dark 1.0


# 原夜路的前景步石，明确避开仍亮着的楼窗；只在步行旁白使用。
image eotw_moon_night_path = Transform(
    "images/bg/road_night.png", crop=(896, 792, 640, 360))

transform eotw_moon_path_view:
    eotw_moon_bg_clean
    matrixcolor TintMatrix("#7e92af")

transform eotw_moon_pose(px, dark=False):
    eotw_0831_classroom_pose(px, 1.0)
    mesh None
    shader None
    matrixcolor TintMatrix("#7c8ba6" if dark else "#b4c0d5")

# 只有正文明确追上/离开时才短距离位移，其余换姿势原地淡化。
transform eotw_moon_arrive(px, dark=False):
    eotw_moon_pose(px, dark)
    xoffset 30
    alpha 0.0
    easeout 0.42 xoffset 0 alpha 1.0

transform eotw_moon_depart(px):
    eotw_moon_pose(px)
    easein 0.38 xoffset 46 alpha 0.0

init offset = 0

# ============================================================================
# 第 43 节 | 9/4早晨至午休：日期与纸条、猫猫练跑、树荫零食和小悠打趣。
# 固定画面和人物尺度；动作仅在到场、起跑、坐下、躲梅干时短暂出现。
# ============================================================================
init offset = 10

define eotw_picnic_expression = {"master": Dissolve(0.16)}
define eotw_picnic_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_picnic_reveal = {"master": Dissolve(0.34), None: Pause(0.34)}
define eotw_picnic_out = {"master": Dissolve(0.22), None: Pause(0.22)}
define eotw_picnic_scene = {"master": Fade(0.24, 0.10, 0.38), None: Pause(0.72)}
define eotw_picnic_elapsed = {"master": Fade(0.16, 0.08, 0.26), None: Pause(0.50)}
define eotw_picnic_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_picnic_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}
define eotw_picnic_screen_in = {"screens": Dissolve(0.22), None: Pause(0.22)}
define eotw_picnic_screen_out = {"screens": Dissolve(0.18), None: Pause(0.18)}

transform eotw_picnic_bg:
    eotw_0831_bg_fixed
    rotate 0
    blur 0.0
    mesh None
    shader None
    matrixcolor IdentityMatrix()

transform eotw_picnic_early:
    eotw_picnic_bg
    matrixcolor TintMatrix("#f0f3fa")

transform eotw_picnic_pose(px, size=1.0, seated=False, shade=False):
    eotw_0831_classroom_pose(px, size)
    yoffset (CH_DOWN + (20 if seated else 0))
    mesh None
    shader None
    matrixcolor (TintMatrix("#e4eaf0") if shade else IdentityMatrix())

# 同前场的新mao1-1按1.06校准头脸，不改变她在对话中的站位。
transform eotw_picnic_arrive(px, size=1.0, shade=False):
    eotw_picnic_pose(px, size, False, shade)
    xoffset 24
    alpha 0.0
    easeout 0.42 xoffset 0 alpha 1.0

# 一次起跑离画，接空跑道；不把站姿在屏幕里反复横移当成跑步。
transform eotw_picnic_run_out:
    eotw_picnic_pose(520, 1.06)
    easein 0.26 xoffset -105 alpha 0.0

transform eotw_picnic_sit(px):
    eotw_picnic_pose(px, 1.0, False, True)
    easeout 0.28 yoffset (CH_DOWN + 20)

# 只对应小悠举着梅干向后躲这一下，结束回原位，不做循环摆动。
transform eotw_picnic_dodge:
    eotw_picnic_pose(1400, 1.0, True, True)
    easeout 0.12 xoffset 18
    pause 0.08
    easein 0.22 xoffset 0

# 周四的闹钟沿用程溯通常的起床时间。
screen eotw_picnic_date():
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_cheng_lock("6:40", "9月4日", "星期四")

init offset = 0

# ============================================================================
# 第 44 节 | 9/4午后：楼梯口失态、数学考试走神、欲言又止与窗边饮料。
# 静态局部构图承接未画出的动作；只在实际走来/离开时短暂移动。
# ============================================================================
init offset = 10

define eotw_exam_expression = {"master": Dissolve(0.16)}
define eotw_exam_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_exam_reveal = {"master": Dissolve(0.38), None: Pause(0.38)}
define eotw_exam_out = {"master": Dissolve(0.26), None: Pause(0.26)}
define eotw_exam_cut = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_exam_scene = {"master": Fade(0.24, 0.10, 0.38), None: Pause(0.72)}
define eotw_exam_elapsed = {"master": Fade(0.18, 0.14, 0.30), None: Pause(0.62)}
define eotw_exam_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_exam_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

transform eotw_exam_bg:
    eotw_0831_bg_fixed
    rotate 0
    blur 0.0
    mesh None
    shader None
    matrixcolor IdentityMatrix()

# 仍是同一间教室，固定裁切分别面向黑板与窗户；不添假钟点/新教室。
image bg eotw_exam_board = Transform("images/bg/classroom_day.png", crop=(0.3125, 0.121528, 0.6875, 0.6875), xysize=(1920, 1080))
image bg eotw_exam_window = Transform("images/bg/classroom_day.png", crop=(0.0, 0.121528, 0.6875, 0.6875), xysize=(1920, 1080))

transform eotw_exam_pose(px, seated=False):
    eotw_0831_classroom_pose(px, 1.0)
    crop None
    yoffset (CH_DOWN + (20 if seated else 0))
    mesh None
    shader None
    matrixcolor IdentityMatrix()

# 从归一后的立绘单独取头肩特写，裁区不含交叉的手臂，底端正好到屏底。
# 这是一次固定局部镜头；没有蹲下位移，也不用整个人抖动来模拟攥纸。
transform eotw_exam_ji_detail:
    crop (402, 83, 868, 719)
    anchor (0.5, 0.0)
    pos (1380, 0)
    offset (0, 0)
    zoom (1080.0 / 719.0)
    rotate 0
    # 特写必须关旋转留白，否则裁图会被扩成对角线方形，脸被推到对白框里。
    rotate_pad False
    alpha 1.0
    blur 0.0
    mesh None
    shader None
    matrixcolor TintMatrix("#d9e3ef")

transform eotw_exam_arrive(px, side=1):
    eotw_exam_pose(px)
    xoffset (24 * side)
    alpha 0.0
    easeout 0.40 xoffset 0 alpha 1.0

transform eotw_exam_depart(px, side=1, seated=False):
    eotw_exam_pose(px, seated)
    easein 0.34 xoffset (38 * side) alpha 0.0

init offset = 0

# ============================================================================
# 第 45 节 | 9/4晚自习：讲题、课间失言、对答案和放学后的约定。
# 教室热闹与走廊沉默交替；对话中固定站位，转身只发生在收到答复之后。
# ============================================================================
init offset = 10

define eotw_study_expression = {"master": Dissolve(0.16)}
define eotw_study_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_study_reveal = {"master": Dissolve(0.38), None: Pause(0.38)}
define eotw_study_out = {"master": Dissolve(0.26), None: Pause(0.26)}
define eotw_study_cut = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_study_scene = {"master": Fade(0.24, 0.10, 0.38), None: Pause(0.72)}
define eotw_study_elapsed = {"master": Fade(0.18, 0.16, 0.30), None: Pause(0.64)}
define eotw_study_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_study_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

transform eotw_study_bg:
    eotw_0831_bg_fixed
    rotate 0
    blur 0.0
    mesh None
    shader None
    matrixcolor IdentityMatrix()

transform eotw_study_pose(px, seated=False, corridor=False):
    eotw_0831_classroom_pose(px, 1.0)
    crop None
    yoffset (CH_DOWN + (20 if seated else 0))
    blur 0.0
    mesh None
    shader None
    matrixcolor (TintMatrix("#dce8f3") if corridor else IdentityMatrix())

# 只有文本中的实际走近/离开才移动；切动作使用固定站位的淡化。
transform eotw_study_arrive(px, side=1, corridor=False):
    eotw_study_pose(px, False, corridor)
    xoffset (24 * side)
    alpha 0.0
    easeout 0.40 xoffset 0 alpha 1.0

transform eotw_study_depart(px, side=1, corridor=False):
    eotw_study_pose(px, False, corridor)
    easein 0.42 xoffset (42 * side) alpha 0.0

# 忍笑只轻动一下上身的画面位置；不循环、不跳起，结束后回到坐姿基准。
transform eotw_study_chuckle(px):
    eotw_study_pose(px, True)
    ease 0.09 yoffset (CH_DOWN + 23)
    ease 0.18 yoffset (CH_DOWN + 20)

init offset = 0

# ============================================================================
# 第 46 节 | 9/4收夜：同行打闹、楼下的决定与回寝后的犹豫。
# 三人站位保留既有大小；独处后用切镜收束，只有正文那一步真正靠近。
# ============================================================================
init offset = 10

define eotw_resolve_expression = {"master": Dissolve(0.16)}
define eotw_resolve_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_resolve_reveal = {"master": Dissolve(0.36), None: Pause(0.36)}
define eotw_resolve_cut = {"master": Dissolve(0.34), None: Pause(0.34)}
define eotw_resolve_scene = {"master": Fade(0.24, 0.10, 0.40), None: Pause(0.74)}
define eotw_resolve_sleep = {"master": Dissolve(0.90), None: Pause(0.90)}
define eotw_resolve_window_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_resolve_window_in = {"screens": Dissolve(0.22), None: Pause(0.22)}

# 复用院落原图的树与楼下道路，形成到达楼下的近景，不另造宿舍外景。
image bg eotw_resolve_tree = Transform("images/bg/road_night.png", crop=(0, 240, 1536, 864), xysize=(1920, 1080))
image bg eotw_resolve_closedeyes = Solid("#080b12")

transform eotw_resolve_bg:
    eotw_0831_bg_fixed
    crop None
    rotate 0
    blur 0.0
    alpha 1.0
    mesh None
    shader None
    matrixcolor IdentityMatrix()

transform eotw_resolve_pose(px, size=1.0):
    eotw_0831_classroom_pose(px, size)
    crop None
    blur 0.0
    mesh None
    shader None
    matrixcolor TintMatrix("#dce8f3")

transform eotw_resolve_arrive(px, side=1):
    eotw_resolve_pose(px)
    xoffset (36 * side)
    alpha 0.0
    easeout 0.38 xoffset 0 alpha 1.0

# 腿伤仍在，笑闹只轻动一下上身，不用连续跳跃。
transform eotw_resolve_chuckle(px):
    eotw_resolve_pose(px)
    ease 0.10 yoffset (CH_DOWN + 4)
    ease 0.18 yoffset CH_DOWN

transform eotw_resolve_depart(px, wait=0.0):
    eotw_resolve_pose(px)
    pause wait
    easein 0.44 xoffset -42 alpha 0.0

# “往前站了一步”只向程溯靠近一次；后续表情继承这个落点。
transform eotw_resolve_step:
    eotw_resolve_pose(1400)
    ease 0.44 xpos eotw_dialogue_x(1352) zoom (CH_ZOOM * 1.03)

init offset = 0

# ============================================================================
# 第 47 节 | 9/5开场：教室集合、纸条确认、诗人方阵与看台合照。
# 课堂与看台分开组织视点；纪明烛此处是头痛和确认记忆，保留眼中高光。
# ============================================================================
init offset = 10

define eotw_sports_expression = {"master": Dissolve(0.16)}
define eotw_sports_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_sports_reveal = {"master": Dissolve(0.34), None: Pause(0.34)}
define eotw_sports_out = {"master": Dissolve(0.26), None: Pause(0.26)}
define eotw_sports_cut = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_sports_scene = {"master": Fade(0.24, 0.10, 0.40), None: Pause(0.74)}
define eotw_sports_elapsed = {"master": Fade(0.18, 0.12, 0.28), None: Pause(0.58)}
define eotw_sports_screen_in = {"screens": Dissolve(0.20), None: Pause(0.20)}
define eotw_sports_screen_out = {"screens": Dissolve(0.16), None: Pause(0.16)}
define eotw_sports_shutter = {"master": Fade(0.025, 0.035, 0.16, color="#e9edf0"), None: Pause(0.22)}

# 跑道裁切配合汉服NPC方阵；自拍仍由猫猫立绘和快门呈现，不挪用后续剧情CG。
image bg eotw_sports_track = Transform("images/bg/playground_day.png", crop=(256, 280, 1536, 864), xysize=(1920, 1080))

transform eotw_sports_bg:
    eotw_0831_bg_fixed
    crop None
    rotate 0
    blur 0.0
    alpha 1.0
    mesh None
    shader None
    matrixcolor IdentityMatrix()

transform eotw_sports_pose(px, seated=False, size=1.0):
    eotw_0831_classroom_pose(px, size)
    crop None
    yoffset (CH_DOWN + (20 if seated else 0))
    blur 0.0
    mesh None
    shader None
    matrixcolor IdentityMatrix()

transform eotw_sports_arrive(px, side=1, seated=False, size=1.0):
    eotw_sports_pose(px, seated, size)
    xoffset (36 * side)
    alpha 0.0
    easeout 0.38 xoffset 0 alpha 1.0

# 汉服NPC原画的留白和头身比与主角不同，单独校准，避免套用主角坐标后放大过头。
# 教室以半身群像为主；李白帽子占高，单独调顶边使三人的眼睛接近同一水平。
transform eotw_hanfu_class_pose(px, top=180):
    xanchor 0.5
    yanchor 0.0
    xpos eotw_dialogue_x(px)
    ypos (top - EOTW_DIALOGUE_LIFT)
    zoom 0.75
    xoffset 0
    yoffset 0
    rotate 0
    alpha 1.0

# 只在人物真正进来时用一次小幅入场，接下来站定说话。
transform eotw_hanfu_arrive(px, top=180, side=1):
    eotw_hanfu_class_pose(px, top)
    xoffset (24 * side)
    alpha 0.0
    easeout 0.32 xoffset 0 alpha 1.0

transform eotw_hanfu_class_cheer(px, top=180):
    eotw_hanfu_class_pose(px, top)
    easeout 0.10 yoffset -5
    easein 0.18 yoffset 0

# 看台望向跑道：全身小景别，前后排沿同一条跑道错开；两次轮回复用同一站位。
transform eotw_hanfu_track_pose(px, foot, height):
    xanchor 0.5
    yanchor 1.0
    xpos px
    ypos foot
    zoom (height / 2400.0)
    xoffset 0
    yoffset 0
    rotate 0
    alpha 1.0

transform eotw_hanfu_track_cheer:
    eotw_hanfu_track_pose(780, 820, 600)
    easeout 0.10 yoffset -3
    easein 0.18 yoffset 0

# 猫猫扬起兴致时只轻动一次，保留腿伤连续性，不循环弹跳。
transform eotw_sports_lift(px, size=1.0):
    eotw_sports_pose(px, False, size)
    ease 0.10 yoffset (CH_DOWN - 5)
    ease 0.18 yoffset CH_DOWN

transform eotw_sports_sit(px):
    eotw_sports_pose(px)
    ease 0.26 yoffset (CH_DOWN + 20)

transform eotw_sports_pull(px):
    eotw_sports_pose(px)
    ease 0.18 xoffset -12
    ease 0.22 xoffset 0

# 合照才挤近，站/坐高度各自保留；照完以切镜恢复普通对话构图。
transform eotw_sports_photo_move(start_x, target_x, seated=False):
    eotw_sports_pose(start_x, seated)
    ease 0.40 xpos eotw_dialogue_x(target_x)

init offset = 0

# ============================================================================
# 第 48 节 | 9/5长跑：看台加油、赛后拌嘴、午饭过渡与发现跛行。
# 比赛用跑道与看台交替；留出喘息和观察，后续伤口CG另场完整展开。
# ============================================================================
init offset = 10

define eotw_race_expression = {"master": Dissolve(0.16)}
define eotw_race_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_race_reveal = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_race_out = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_race_cut = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_race_lap = {"master": Fade(0.14, 0.08, 0.22), None: Pause(0.44)}
define eotw_race_scene = {"master": Fade(0.24, 0.10, 0.38), None: Pause(0.72)}
define eotw_race_elapsed = {"master": Fade(0.24, 0.16, 0.36), None: Pause(0.76)}
define eotw_race_screen_in = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_race_screen_out = {"screens": Dissolve(0.14), None: Pause(0.14)}

transform eotw_race_bg:
    eotw_sports_bg

transform eotw_race_pose(px, seated=False):
    eotw_sports_pose(px, seated)

# 只在起跑和最后追赶时轻推视点；不晃动UI，也不拿站姿充作跑姿。
transform eotw_race_follow:
    eotw_race_bg
    ease 0.64 zoom 1.03 xoffset -14

transform eotw_race_track_hold:
    eotw_race_bg
    zoom 1.03
    xoffset -14

transform eotw_race_arrive(px):
    eotw_race_pose(px)
    xoffset 30
    alpha 0.0
    easeout 0.36 xoffset 0 alpha 1.0

# 猫猫腿伤仍在：加油只让上身轻抬一次，午后笑声只做一次轻沉。
transform eotw_race_cheer(px):
    eotw_race_pose(px, True)
    easeout 0.12 yoffset (CH_DOWN + 14)
    easein 0.20 yoffset (CH_DOWN + 20)

transform eotw_race_chuckle(px):
    eotw_race_pose(px, True)
    ease 0.14 yoffset (CH_DOWN + 23)
    ease 0.20 yoffset (CH_DOWN + 20)

init offset = 0

# ============================================================================
# 第 49 节 | 9/5包扎：走廊问伤、空教室照顾与两个人的秘密。
# 疼痛与犹豫保留高光；卷裤腿到包扎结束持续全幅CG，动作只在失衡和起身时发生。
# ============================================================================
init offset = 10

define eotw_bandage_expression = {"master": Dissolve(0.16)}
define eotw_bandage_reveal = {"master": Dissolve(0.34), None: Pause(0.34)}
define eotw_bandage_out = {"master": Dissolve(0.36), None: Pause(0.36)}
define eotw_bandage_cg_reveal = {"master": Dissolve(0.46), None: Pause(0.46)}
define eotw_bandage_cg_expression = {"master": Dissolve(0.14)}
define eotw_bandage_cg_out = {"master": Dissolve(0.40), None: Pause(0.40)}
define eotw_bandage_scene = {"master": Fade(0.24, 0.12, 0.40), None: Pause(0.76)}
define eotw_bandage_screen_in = {"screens": Dissolve(0.20), None: Pause(0.20)}
define eotw_bandage_screen_out = {"screens": Dissolve(0.16), None: Pause(0.16)}

transform eotw_bandage_bg:
    eotw_sports_bg

transform eotw_bandage_pose(px=1400, seated=False):
    eotw_sports_pose(px, seated)

# 全幅按原比例铺满，不把2727×1523的CG直接用原尺寸放到1920×1080画布。
transform eotw_bandage_cg:
    eotw_bandage_bg

# 脚下一软只表现一次很轻的失衡，回到稳定站位，不持续抖动。
transform eotw_bandage_unsteady(px=1400):
    eotw_bandage_pose(px)
    ease 0.10 yoffset (CH_DOWN + 6)
    ease 0.26 yoffset CH_DOWN

# 已经包扎完，起身仍慢；同一位置从坐姿基线抬到站姿，不额外滑动。
transform eotw_bandage_stand(px=1400):
    eotw_bandage_pose(px, True)
    ease 0.36 yoffset CH_DOWN

init offset = 0

# ============================================================================
# 第 50 节 | 9/5四百米：赛前打趣、异常追赶、终点事故与意识中断。
# 所有晃动均有限且落回定点；无专用事件CG，用固定跑道、局部环境光与角色反应承接。
# ============================================================================
init offset = 10

define eotw_incident_expression = {"master": Dissolve(0.16)}
define eotw_incident_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_incident_reveal = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_incident_out = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_incident_cut = {"master": Dissolve(0.26), None: Pause(0.26)}
define eotw_incident_scene = {"master": Fade(0.22, 0.10, 0.38), None: Pause(0.70)}
define eotw_incident_elapsed = {"master": Fade(0.16, 0.12, 0.28), None: Pause(0.56)}
define eotw_incident_light_change = {"master": Dissolve(0.20), None: Pause(0.20)}
define eotw_incident_black = {"master": Dissolve(0.70), None: Pause(0.70)}
define eotw_incident_screen_in = {"screens": Dissolve(0.20), None: Pause(0.20)}
define eotw_incident_screen_out = {"screens": Dissolve(0.14), None: Pause(0.14)}

transform eotw_incident_bg:
    eotw_sports_bg

transform eotw_incident_pose(px, shaken=False):
    eotw_sports_pose(px)
    matrixcolor (TintMatrix("#e3e8ee") if shaken else IdentityMatrix())

# 单次轻抬与点头，下一句复位；不循环弹跳，也不用站姿模拟跑步。
transform eotw_incident_lift:
    eotw_incident_pose(520)
    easeout 0.10 yoffset (CH_DOWN - 5)
    easein 0.20 yoffset CH_DOWN

transform eotw_incident_nod:
    eotw_incident_pose(520)
    ease 0.10 yoffset (CH_DOWN + 4)
    ease 0.18 yoffset CH_DOWN

# 固定跑道的视点只在起跑和最后冲刺各前移一次，文本阅读时停稳。
transform eotw_incident_start_follow:
    eotw_incident_bg
    ease 0.55 zoom 1.025 xoffset -12

transform eotw_incident_follow:
    eotw_incident_bg
    zoom 1.025
    xoffset -12

transform eotw_incident_finish_follow:
    eotw_incident_follow
    ease 0.42 zoom 1.045 xoffset -30

transform eotw_incident_finish:
    eotw_incident_bg
    zoom 1.045
    xoffset -30

transform eotw_incident_cold:
    eotw_incident_finish()
    matrixcolor SaturationMatrix(0.72) * TintMatrix("#dce8f4")

# 被人撞到才晃一下背景；覆盖放大余量充足，不露黑边、不晃对白框。
transform eotw_incident_jostle:
    eotw_incident_cold
    linear 0.06 xoffset -23 yoffset 3
    linear 0.07 xoffset -35 yoffset -2
    easeout 0.17 xoffset -30 yoffset 0

transform eotw_incident_mao_arrive:
    eotw_incident_pose(1320, True)
    xoffset -24
    alpha 0.0
    easeout 0.38 xoffset 0 alpha 1.0

transform eotw_incident_tremble:
    eotw_incident_pose(1320, True)
    linear 0.06 xoffset 2
    linear 0.06 xoffset -2
    easeout 0.14 xoffset 0

# 在透明画布里留足羽化空间，表现画面右侧的环境光，不代替人物/火焰CG。
image eotw_incident_light = Transform(Composite((1100, 1000), (290, 200), Solid("#bde8ff", xysize=(520, 600))), blur=130)
image eotw_incident_mist = Transform(Composite((1400, 1000), (200, 230), Solid("#e8edf0", xysize=(1000, 520))), blur=100)
image eotw_incident_eye = "images/prologue/fx/eye_vignette.svg"

transform eotw_incident_glow(strength=0.20):
    anchor (0.5, 0.5)
    pos (1500, 540)
    alpha strength

transform eotw_incident_haze:
    anchor (0.5, 0.5)
    pos (1340, 600)
    alpha 0.22

transform eotw_incident_eye_close:
    xysize (1920, 1080)
    align (0.5, 0.5)
    alpha 0.0
    ease 0.65 alpha 0.68

# 晕厥只作用于master，日期/台词不变糊；最后黑屏前显式清理层状态。
transform eotw_incident_faint:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.018
    offset (0, 0)
    rotate 0
    blur 0.0
    ease 0.25 xoffset 4 yoffset 2 blur 2.5
    ease 0.40 xoffset 0 yoffset 0 blur 4.0

transform eotw_incident_layer_reset:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 1.0
    offset (0, 0)
    rotate 0
    blur 0.0
    alpha 1.0
    matrixcolor IdentityMatrix()

init offset = 0

# ============================================================================
# 第 51 节 | 再次9/5清晨：确认日期、重新相认与运动会寻找无果。
# 慌乱逐渐收住；换动作原地溶解，走近/坐下才改变位置，不循环抖动。
# ============================================================================
init offset = 10

define eotw_repeat_morning_expression = {"master": Dissolve(0.16)}
define eotw_repeat_morning_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_repeat_morning_reveal = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_repeat_morning_out = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_repeat_morning_cut = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_repeat_morning_wake_in = {"master": Dissolve(0.68), None: Pause(0.68)}
define eotw_repeat_morning_scene = {"master": Fade(0.24, 0.10, 0.38), None: Pause(0.72)}
define eotw_repeat_morning_elapsed = {"master": Fade(0.22, 0.14, 0.34), None: Pause(0.70)}
define eotw_repeat_morning_screen_in = {"screens": Dissolve(0.20), None: Pause(0.20)}
define eotw_repeat_morning_screen_out = {"screens": Dissolve(0.16), None: Pause(0.16)}

transform eotw_repeat_morning_pose(px, seated=False):
    eotw_sports_pose(px, seated)

transform eotw_repeat_morning_waking:
    eotw_sports_bg
    blur 3.0
    easeout 0.65 blur 0.0

# 两次很浅的呼吸，结束后立即恢复固定位置。
transform eotw_repeat_morning_breath:
    eotw_repeat_morning_pose(1400)
    ease 0.12 yoffset (CH_DOWN + 3)
    ease 0.14 yoffset CH_DOWN
    ease 0.12 yoffset (CH_DOWN + 2)
    ease 0.14 yoffset CH_DOWN

transform eotw_repeat_morning_approach:
    eotw_repeat_morning_pose(1400)
    easeout 0.42 xpos eotw_dialogue_x(1280)

transform eotw_repeat_morning_sit:
    eotw_repeat_morning_pose(1280)
    easeout 0.28 yoffset (CH_DOWN + 20)

# 正文“肩膀一直在抖”只提示一次细颤，不让整段画面一直晃。
transform eotw_repeat_morning_tremble:
    eotw_repeat_morning_pose(1280, True)
    linear 0.06 xoffset -2
    linear 0.06 xoffset 2
    linear 0.06 xoffset -1
    linear 0.06 xoffset 1
    ease 0.12 xoffset 0

transform eotw_repeat_morning_lift:
    eotw_repeat_morning_pose(520)
    ease 0.10 yoffset (CH_DOWN - 5)
    ease 0.18 yoffset CH_DOWN

# 沿用先前轮回的手机版式；仅在核对日期的两句出现，无交互/自动推进。
screen eotw_repeat_morning_date():
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_cheng_lock(value="6:39", date_text="9月5日", weekday="星期五")

init offset = 0

# ============================================================================
# 第 52 节 | 再次9/5午饭：想起跳远、台阶避伤与欲言又止的告别。
# 记忆靠停顿和音量变化；两次真实动作，静态插镜后回到相同人物尺度。
# ============================================================================
init offset = 10

define eotw_stair_prevent_expression = {"master": Dissolve(0.16)}
define eotw_stair_prevent_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_stair_prevent_reveal = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_stair_prevent_cut = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_stair_prevent_scene = {"master": Fade(0.24, 0.10, 0.38), None: Pause(0.72)}
define eotw_stair_prevent_screen_in = {"screens": Dissolve(0.20), None: Pause(0.20)}
define eotw_stair_prevent_screen_out = {"screens": Dissolve(0.16), None: Pause(0.16)}

# 原图1920×1080的左下台阶，边界内16:9静态裁切。
# 素材没有可辨的细沙或鞋底，具体信息由原旁白承担。
image bg eotw_stair_prevent_steps = Transform("images/bg/corridor_day.png", crop=(0, 630, 800, 450), xysize=(1920, 1080))

transform eotw_stair_prevent_pose(px, seated=False):
    eotw_sports_pose(px, seated)

# 放托盘的一次小幅俯身，不沿用旧脚本的循环bob。
transform eotw_stair_prevent_tray:
    eotw_stair_prevent_pose(520, True)
    ease 0.12 yoffset (CH_DOWN + 26)
    ease 0.16 yoffset (CH_DOWN + 20)

# 只在正文“才走到我面前”移动，换脸与换动作均保持落点。
transform eotw_stair_prevent_approach:
    eotw_stair_prevent_pose(1400)
    easeout 0.48 xpos eotw_dialogue_x(1280)

init offset = 0

# ============================================================================
# 第 53 节 | 再次9/5四百米：第四道换人、等待落空、赛后安慰与图书馆来信。
# 复用上一轮跑道视点；独白保持静态，人物走近/走远才改变尺度和位置。
# ============================================================================
init offset = 10

define eotw_race_absence_expression = {"master": Dissolve(0.16)}
define eotw_race_absence_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_race_absence_reveal = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_race_absence_out = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_race_absence_cut = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_race_absence_scene = {"master": Fade(0.24, 0.10, 0.40), None: Pause(0.74)}
define eotw_race_absence_thought = {"master": Dissolve(0.45), None: Pause(0.45)}

transform eotw_race_absence_pose(px):
    eotw_sports_pose(px)

transform eotw_race_absence_far(px, thinking=False):
    eotw_sports_pose(px, False, 0.84)
    xpos px
    yoffset 120
    matrixcolor (SaturationMatrix(0.88) * TintMatrix("#eef1f7") if thinking else IdentityMatrix())

transform eotw_race_absence_lift:
    eotw_race_absence_pose(520)
    easeout 0.10 yoffset (CH_DOWN - 5)
    easein 0.18 yoffset CH_DOWN

# 与第50节采用相同的终点，重复场面形成可辨的对照。
transform eotw_race_absence_start_follow:
    eotw_sports_bg
    ease 0.55 zoom 1.025 xoffset -12

transform eotw_race_absence_follow:
    eotw_sports_bg
    zoom 1.025
    xoffset -12

transform eotw_race_absence_finish_follow:
    eotw_race_absence_follow
    ease 0.42 zoom 1.045 xoffset -30

transform eotw_race_absence_finish:
    eotw_sports_bg
    zoom 1.045
    xoffset -30

transform eotw_race_absence_thought_track:
    eotw_race_absence_finish
    matrixcolor SaturationMatrix(0.88) * TintMatrix("#eef1f7")

transform eotw_race_absence_thought_bg:
    eotw_sports_bg
    matrixcolor SaturationMatrix(0.88) * TintMatrix("#eef1f7")

transform eotw_race_absence_zhu_arrive:
    eotw_race_absence_pose(1400)
    xoffset 36
    alpha 0.0
    easeout 0.38 xoffset 0 alpha 1.0

transform eotw_race_absence_dodge:
    eotw_race_absence_pose(1400)
    ease 0.12 xoffset 12
    ease 0.18 xoffset 0

transform eotw_race_absence_leave_mao:
    eotw_race_absence_pose(520)
    easeout 0.48 xpos 840 zoom (CH_ZOOM * 0.84) yoffset 120

transform eotw_race_absence_leave_zhu:
    eotw_race_absence_pose(1400)
    easeout 0.48 xpos 1440 zoom (CH_ZOOM * 0.84) yoffset 120

# 只用于末尾的一句来信，无头像借用、计时器或额外点击。
# who/what仍来自原Character，保持历史、自动、快进与回退。
screen eotw_race_absence_sms(who, what):
    zorder 10
    modal False
    if not main_ui_hidden:
        fixed:
            xfill True
            yfill True
            add Solid("#090E2070")
            frame:
                xpos 590
                ypos 170
                xysize (740, 670)
                padding (3, 3)
                background Solid("#9A91B4")
                frame:
                    xfill True
                    yfill True
                    padding (36, 32)
                    background Solid("#1C2133")
                    fixed:
                        vbox:
                            spacing 10
                            text "纪明烛" size 36 color "#F2ECFF" outlines [] font gui.interface_text_font
                            text who id "who":
                                xpos 0
                                ypos 0
                                xanchor 0.0
                                yanchor 0.0
                                size 24
                                color "#ADA8C1"
                                outlines []
                                font gui.interface_text_font
                        add Solid("#62667C") ypos 105 xsize 662 ysize 1
                        frame:
                            ypos 185
                            xsize 662
                            padding (26, 24)
                            background Solid("#D5E5F0")
                            text what id "what":
                                xpos 0
                                ypos 0
                                xanchor 0.0
                                yanchor 0.0
                                xsize 610
                                size int(36 + persistent.dialogue_font_plus)
                                line_spacing 8
                                color "#282A3D"
                                outlines []
                                font gui.text_font

init offset = 0

# ============================================================================
# 第 54 节 | 再次9/5图书馆门外：实验争执、记忆恐惧与被拉住的冒险。
# 门外暂无独立背景，复用学校外廊门区。门缝、灯光和钥匙由原文交代。
# 人物尺度沿用前场；换姿势原地淡换，仅在原文走向门和挣扎时位移。
# ============================================================================
init offset = 10

image bg eotw_library_conflict_door = Transform("images/bg/corridor_day.png", crop=(480, 210, 1280, 720), xysize=(1920, 1080))

define eotw_library_conflict_expression = {"master": Dissolve(0.16)}
define eotw_library_conflict_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_library_conflict_reveal = {"master": Dissolve(0.35), None: Pause(0.35)}
define eotw_library_conflict_cut = {"master": Dissolve(0.40), None: Pause(0.40)}
define eotw_library_conflict_scene = {"master": Fade(0.22, 0.08, 0.40), None: Pause(0.70)}

transform eotw_library_conflict_pose(px=1380):
    eotw_sports_pose(px)

# 先向画面左侧的门走，再被拉停；停止后不回到原先谈话位置。
transform eotw_library_conflict_catch:
    eotw_library_conflict_pose(1380)
    easein 0.36 xpos eotw_dialogue_x(1030)
    easeout 0.14 xpos eotw_dialogue_x(1080)
    ease 0.10 xpos eotw_dialogue_x(1070)

# 拉住后的稳定位置，换表情不会重播移动。
transform eotw_library_conflict_held:
    eotw_library_conflict_pose(1070)

# 一次短促挣动；不摇晃整个画面，不循环，也不改变人物大小。
transform eotw_library_conflict_struggle:
    eotw_library_conflict_held
    easein 0.09 xoffset -12
    easeout 0.12 xoffset 4
    ease 0.13 xoffset 0

init offset = 0

# ============================================================================
# 第 55 节 | 再次9/5门外失控：支走学妹、记忆崩溃与第一次安慰。
# 接前场被拉住的站位。书、袖口和泪水由原文交代，头肩近景避免站姿穿帮。
# 只有走向门和试图绕开时位移；蹲下、程溯跟着蹲下均用固定切镜。
# ============================================================================
init offset = 10

image bg eotw_library_breakdown_low_wall = Transform("images/bg/corridor_day.png", crop=(500, 450, 1120, 630), xysize=(1920, 1080))
image bg eotw_library_breakdown_eye_wall = Transform("images/bg/corridor_day.png", crop=(500, 340, 1120, 630), xysize=(1920, 1080))

define eotw_library_breakdown_expression = {"master": Dissolve(0.16)}
define eotw_library_breakdown_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_library_breakdown_cut = {"master": Dissolve(0.38), None: Pause(0.38)}

transform eotw_library_breakdown_to_door:
    eotw_library_conflict_pose(1070)
    ease 0.48 xpos eotw_dialogue_x(850)

transform eotw_library_breakdown_blocked:
    eotw_library_conflict_pose(850)
    easein 0.14 xpos eotw_dialogue_x(795)
    easeout 0.18 xpos eotw_dialogue_x(830)

transform eotw_library_breakdown_stopped:
    eotw_library_conflict_pose(830)

# 裁切坐标对应character_images中的1523×2727归一立绘。
# rotate_pad必须关闭，避免继承旋转包围盒后头肩裁切被扩大。
transform eotw_library_breakdown_detail(px=1250, py=0, height=1080):
    crop (402, 83, 868, 719)
    anchor (0.5, 0.0)
    pos (px, py)
    offset (0, 0)
    zoom (height / 719.0)
    rotate 0
    rotate_pad False
    alpha 1.0
    blur 0.0
    mesh None
    shader None
    matrixcolor IdentityMatrix()

transform eotw_library_breakdown_close:
    eotw_library_breakdown_detail(1250, 0, 1080)

transform eotw_library_breakdown_low:
    eotw_library_breakdown_detail(1200, 120, 960)

transform eotw_library_breakdown_eye_level:
    eotw_library_breakdown_detail(1250, 0, 1080)

init offset = 0

# ============================================================================
# 第 56 节 | 再次9/5门外承诺：害怕、分歧与替她记住。
# 两人一直蹲着，继承第55节平视头肩近景；动作和泪水由原文交代。
# 只在程溯看向走廊时切空镜。表情按情绪节点换，听者不随每句台词开闭嘴。
# ============================================================================
init offset = 10

image bg eotw_library_promise_outside = Transform("images/bg/corridor_day.png", crop=(960, 290, 960, 540), xysize=(1920, 1080))

define eotw_library_promise_expression = {"master": Dissolve(0.16)}
define eotw_library_promise_cut = {"master": Dissolve(0.32), None: Pause(0.32)}

# 不继承旧版pose_right的站姿缩放；每次换差分都回到相同固定头肩构图。
transform eotw_library_promise_close:
    eotw_library_breakdown_eye_level

init offset = 0

# ============================================================================
# 第 57 节 | 再次9/5走回教室：暂缓调查、起身与余韵。
# 前半段承接蹲下的疲惫近景；扶墙站起才恢复校园常规大小。
# 起身和走回教室均用固定构图淡切。原地换表情，不滑动、不循环。
# ============================================================================
init offset = 10

define eotw_library_return_expression = {"master": Dissolve(0.16)}
define eotw_library_return_reframe = {"master": Dissolve(0.38), None: Pause(0.38)}
define eotw_library_return_walk_cut = {"master": Fade(0.18, 0.06, 0.34), None: Pause(0.58)}

transform eotw_library_return_close:
    eotw_library_breakdown_eye_level

# 清除前场头肩裁切；大小与此前校园、图书馆门口的站姿完全一致。
transform eotw_library_return_standing:
    eotw_sports_pose(1380)

init offset = 0

# ============================================================================
# 第 58 节 | 再次9/5放学：发卷、校门口报分与约好补习。
# 课堂只在老师与猫猫之间反打；校门口固定三人位置，发言时适度换差分。
# 沿用校园常规大小。轻动作仅执行一次，换姿势原地淡换，不循环弹跳。
# ============================================================================
init offset = 10

define eotw_dismissal_expression = {"master": Dissolve(0.16)}
define eotw_dismissal_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_dismissal_cut = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_dismissal_scene = {"master": Fade(0.24, 0.08, 0.40), None: Pause(0.72)}
define eotw_dismissal_end = {"master": Dissolve(0.65), None: Pause(0.65)}

transform eotw_dismissal_teacher:
    eotw_sports_pose(960)

transform eotw_dismissal_class_mao:
    eotw_sports_pose(1380, True)

transform eotw_dismissal_pose(px):
    eotw_sports_pose(px)

# 猫猫受表扬时的一点精神；幅度保留在既有腿伤允许的小范围内。
transform eotw_dismissal_class_lift:
    eotw_dismissal_class_mao
    easeout 0.10 yoffset (CH_DOWN + 16)
    easein 0.18 yoffset (CH_DOWN + 20)

# 扣住卷子时短促低一下肩，不把整个画面或旁边人物一起晃动。
transform eotw_dismissal_cover_paper:
    eotw_dismissal_class_mao
    easeout 0.10 yoffset (CH_DOWN + 27)
    easein 0.18 yoffset (CH_DOWN + 20)

transform eotw_dismissal_mao_lift:
    eotw_dismissal_pose(480)
    easeout 0.10 yoffset (CH_DOWN - 5)
    easein 0.18 yoffset CH_DOWN

# 原文确实有人追上来：只在这一处让祝知雪从右侧挪近一点。
transform eotw_dismissal_zhu_arrive:
    eotw_dismissal_pose(1440)
    xoffset 28
    alpha 0.0
    easeout 0.36 xoffset 0 alpha 1.0

init offset = 0

# ============================================================================
# 第 59 节 | 9/6拒约清晨：未读消息、独自刷题与12:13失去意识。
# 手机保持同一版式，消息仍由原Character推进；旁白时保留最后一条消息。
# 书桌取自原卧室，不伪造试卷CG。失焦只作用于景物，日期和对白保持清晰。
# ============================================================================
init offset = 10

define eotw_reject_cut = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_reject_screen = {"screens": Dissolve(0.18), None: Pause(0.18)}
define eotw_reject_elapsed = {"master": Fade(0.22, 0.12, 0.38), None: Pause(0.72)}
define eotw_reject_blackout = {"master": Dissolve(0.80), None: Pause(0.80)}

# 新程溯卧室4800×2700：书桌位于左侧，裁切保留桌面、台灯和笔记本。
image bg eotw_reject_desk = Transform("images/bg/mc_room_day.png", crop=(450, 850, 2160, 1215), xysize=(1920, 1080))
image eotw_reject_eye = "images/prologue/fx/eye_vignette.svg"

transform eotw_reject_bg:
    xysize (1920, 1080)
    fit "cover"
    align (0.5, 0.5)
    offset (0, 0)
    zoom 1.0
    rotate 0
    rotate_pad False
    alpha 1.0
    blur 0.0
    crop None
    mesh None
    shader None
    matrixcolor IdentityMatrix()

transform eotw_reject_wake:
    eotw_reject_bg
    blur 1.6
    matrixcolor BrightnessMatrix(-0.06)
    ease 0.60 blur 0.0 matrixcolor IdentityMatrix()

transform eotw_reject_room_light:
    eotw_reject_bg
    matrixcolor BrightnessMatrix(0.025)

transform eotw_reject_drowsy:
    eotw_reject_bg
    ease 0.65 blur 1.4 matrixcolor SaturationMatrix(0.92)

transform eotw_reject_unfocused:
    eotw_reject_bg
    blur 1.4
    matrixcolor SaturationMatrix(0.92)
    ease 0.50 blur 3.0 matrixcolor SaturationMatrix(0.86)

transform eotw_reject_heavy:
    eotw_reject_bg
    blur 3.0
    matrixcolor SaturationMatrix(0.86)
    ease 0.65 blur 6.0 matrixcolor SaturationMatrix(0.72) * BrightnessMatrix(-0.10)

transform eotw_reject_falling:
    eotw_reject_bg
    zoom 1.035
    blur 6.0
    matrixcolor SaturationMatrix(0.72) * BrightnessMatrix(-0.10)
    ease 0.55 yoffset -12 blur 10.0 matrixcolor SaturationMatrix(0.60) * BrightnessMatrix(-0.22)

transform eotw_reject_eye_amount(level):
    xysize (1920, 1080)
    align (0.5, 0.5)
    offset (0, 0)
    zoom 1.0
    alpha level

# 只眨一次；停在轻暗角，不按阅读时长持续闪动。
transform eotw_reject_blink:
    eotw_reject_eye_amount(0.18)
    ease 0.10 alpha 0.72
    ease 0.20 alpha 0.28

transform eotw_reject_typing:
    alpha 1.0
    pause 0.65
    ease 0.20 alpha 0.0

transform eotw_reject_phone_slip:
    offset (0, 0)
    blur 0.0
    linear 0.09 xoffset 3 yoffset 2
    linear 0.09 xoffset -2 yoffset 3
    easeout 0.20 xoffset 0 yoffset 4 blur 1.2

# 内部公共布局：reading=True时才提供who/what给Character，不替换全局say。
# 740x680面板止于y762，旁白的底部文本框和左上日期都有独立空间。
screen eotw_reject_phone_body(who, what, previous=None, status=None, reading=False):
    add Solid("#090E2058")
    frame:
        xpos 590
        ypos 82
        xysize (740, 680)
        padding (3, 3)
        background Solid("#9A91B4")
        frame:
            xfill True
            yfill True
            padding (36, 28)
            background Solid("#1C2133")
            fixed:
                hbox:
                    spacing 20
                    add "eotw_aftercare_avatar"
                    vbox:
                        spacing 8
                        text "茂灿星" size 32 color "#F2ECFF" outlines [] font gui.interface_text_font
                        text "消息" size 22 color "#ADA8C1" outlines [] font gui.interface_text_font
                if status:
                    text status:
                        at eotw_reject_typing
                        xalign 1.0
                        ypos 42
                        size 22
                        color "#ADA8C1"
                        outlines []
                        font gui.interface_text_font
                add Solid("#62667C") ypos 98 xsize 662 ysize 1
                if previous:
                    vbox:
                        ypos 120
                        xsize 662
                        spacing 10
                        text previous[0]:
                            xalign (0.0 if previous[0] == "茂灿星" else 1.0)
                            size 24
                            color "#AAA9BC"
                            outlines []
                            font gui.interface_text_font
                        frame:
                            xalign (0.0 if previous[0] == "茂灿星" else 1.0)
                            xsize 610
                            padding (22, 16)
                            background Solid("#34394D")
                            text previous[1]:
                                xsize 566
                                size 26
                                line_spacing 5
                                color "#C7C5D5"
                                outlines []
                                font gui.text_font
                vbox:
                    ypos 300
                    xsize 662
                    spacing 12
                    if reading:
                        text who id "who":
                            xalign (0.0 if who == "茂灿星" else 1.0)
                            ypos 0
                            yanchor 0.0
                            size 26
                            color ("#DBBFF9" if who == "茂灿星" else "#C9DFF1")
                            outlines []
                            font gui.interface_text_font
                    else:
                        text who:
                            xalign (0.0 if who == "茂灿星" else 1.0)
                            size 26
                            color ("#DBBFF9" if who == "茂灿星" else "#C9DFF1")
                            outlines []
                            font gui.interface_text_font
                    frame:
                        xalign (0.0 if who == "茂灿星" else 1.0)
                        xsize 610
                        padding (22, 18)
                        background Solid("#E5D8F2" if who == "茂灿星" else "#D5E5F0")
                        if reading:
                            text what id "what":
                                xpos 0
                                ypos 0
                                xanchor 0.0
                                yanchor 0.0
                                xsize 566
                                size int(32 + persistent.dialogue_font_plus)
                                line_spacing 6
                                color "#282A3D"
                                outlines []
                                font gui.text_font
                        else:
                            text what:
                                xsize 566
                                size 32
                                line_spacing 6
                                color "#282A3D"
                                outlines []
                                font gui.text_font

screen eotw_reject_sms(who, what, previous=None):
    zorder 10
    modal False
    if not main_ui_hidden:
        use eotw_reject_phone_body(who, what, previous, reading=True)

screen eotw_reject_phone(who, what, previous=None, status=None):
    zorder -1
    modal False
    if not main_ui_hidden:
        use eotw_reject_phone_body(who, what, previous, status)

screen eotw_reject_notice(times=False):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_cheng_lock("6:45", "9月6日", "星期六", notice="茂灿星", notice_detail="2条未读消息", notice_times=("6:31    /    6:34" if times else None))

# 手机镜头使用锁屏；做题过程中的报时保留角落的小字。
screen eotw_reject_time(value, close=False, slipping=False):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        if close or value == "6:40":
            use eotw_cheng_lock(value, "9月6日", "星期六", slipping=slipping)
        else:
            frame:
                xpos 1370
                ypos 148
                padding (24, 16)
                background Solid("#142033B8")
                text value size 36 color "#EDF1F6" outlines [] font gui.interface_text_font

init offset = 0


# ============================================================================
# 第 60 节 | 重置后独自刷题：6:39、无人联系的周末与返校前的犹豫。
# ============================================================================
init offset = 10

define eotw_reset_wake = {"master": Dissolve(0.85), None: Pause(0.85)}
define eotw_reset_elapsed = {"master": Fade(0.30, 0.18, 0.48), None: Pause(0.96)}
define eotw_reset_sleep = {"master": Dissolve(0.70), None: Pause(0.70)}

# 与白天完全同一书桌、同一机位；暂用用户确认的引擎夜色。
image bg eotw_reset_night_desk = Transform("images/bg/mc_room_day.png", crop=(450, 850, 2160, 1215),
    xysize=(1920, 1080), matrixcolor=eotw_rooms_mc_night_color)

# 复用程溯的锁屏；时间和日期跟随当前剧情。
screen eotw_reset_clock(value, date_text, weekday):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_cheng_lock(value, date_text, weekday)

# 只展示已由旁白确认的联络状态，不展示空聊天历史或可发送的输入框。
# 面板止于y685，避开下方旁白框；不拦截点击，不写入游戏状态。
screen eotw_reset_quiet():
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_cheng_inbox(quiet=True)


init offset = 0


# ============================================================================
# 第 61 节 | 9/7暴雨返校：广播、人群、空宿舍与夜雨中的手机。
# 雨幕只放master，宿舍只落窗格；雷光有限一次，读多久都不会重复闪烁。
# ============================================================================
init offset = 10

define eotw_rain_scene = {"master": Fade(0.28, 0.12, 0.44), None: Pause(0.84)}
define eotw_rain_cut = {"master": Dissolve(0.35), None: Pause(0.35)}
define eotw_rain_elapsed = {"master": Fade(0.32, 0.20, 0.48), None: Pause(1.0)}
define eotw_rain_sleep = {"master": Dissolve(0.90), None: Pause(0.90)}

init -10 python:
    renpy.register_shader("eotw_rain.window_overcast", variables="""
        varying vec2 v_tex_coord;
    """, fragment_300="""
        // Match the exterior storm without turning the lit room itself grey.
        vec2 l__px = v_tex_coord.xy * vec2(1920.0, 1080.0);
        float l__wx = smoothstep(1086.0, 1089.0, l__px.x) * (1.0 - smoothstep(1255.0, 1258.0, l__px.x));
        float l__wy = smoothstep(325.0, 328.0, l__px.y) * (1.0 - smoothstep(568.0, 571.0, l__px.y));
        float l__bar = smoothstep(1165.0, 1168.0, l__px.x) * (1.0 - smoothstep(1179.0, 1182.0, l__px.x));
        float l__mask = l__wx * l__wy * (1.0 - l__bar);
        float l__grey = dot(gl_FragColor.rgb, vec3(0.2126, 0.7152, 0.0722));
        vec3 l__cloudy = mix(vec3(0.54, 0.58, 0.62), vec3(l__grey) * vec3(0.80, 0.84, 0.89), 0.35);
        gl_FragColor.rgb = mix(gl_FragColor.rgb, l__cloudy, l__mask);
    """)

    renpy.register_shader("eotw_rain.streaks", variables="""
        varying vec2 v_tex_coord;
        uniform float u_time;
        uniform float u_eotw_rain_inside;
        uniform float u_eotw_rain_strength;
    """, fragment_300="""
        vec2 l__uv = v_tex_coord.xy;
        vec2 l__px = l__uv * vec2(1920.0, 1080.0);
        float l__mask = 1.0;
        if (u_eotw_rain_inside > 0.5) {
            float l__wx = smoothstep(1086.0, 1089.0, l__px.x) * (1.0 - smoothstep(1255.0, 1258.0, l__px.x));
            float l__wy = smoothstep(325.0, 328.0, l__px.y) * (1.0 - smoothstep(568.0, 571.0, l__px.y));
            float l__bar = smoothstep(1165.0, 1168.0, l__px.x) * (1.0 - smoothstep(1179.0, 1182.0, l__px.x));
            l__mask = l__wx * l__wy * (1.0 - l__bar);
        }
        float l__x = (l__uv.x + 0.16 * l__uv.y) * 94.0;
        float l__id = floor(l__x);
        float l__seed = fract(sin(l__id * 127.1 + 19.7) * 43758.5453);
        float l__head = fract(l__uv.y * 7.0 - u_time * (2.6 + l__seed) + l__seed * 13.0);
        float l__thin = 1.0 - smoothstep(0.018, 0.060, abs(fract(l__x) - 0.5));
        float l__tail = smoothstep(0.56, 0.92, l__head) * (1.0 - smoothstep(0.94, 1.0, l__head));
        float l__farx = (l__uv.x + 0.12 * l__uv.y) * 153.0;
        float l__fseed = fract(sin(floor(l__farx) * 63.7) * 4358.5);
        float l__fy = fract(l__uv.y * 11.0 - u_time * (2.0 + l__fseed) + l__fseed * 21.0);
        float l__far = (1.0 - smoothstep(0.014, 0.045, abs(fract(l__farx) - 0.5))) * smoothstep(0.70, 0.95, l__fy) * (1.0 - smoothstep(0.96, 1.0, l__fy));
        float l__a = (0.045 + 0.27 * l__thin * l__tail + 0.11 * l__far) * u_eotw_rain_strength * l__mask;
        // Premultiplied alpha; full transparency outside the two indoor window panes.
        gl_FragColor = vec4(vec3(0.72, 0.79, 0.85) * l__a, l__a);
    """)

    renpy.register_shader("eotw_rain.window_glow", variables="""
        varying vec2 v_tex_coord;
    """, fragment_300="""
        vec2 l__d = (v_tex_coord.xy - vec2(0.611, 0.415)) / vec2(0.115, 0.26);
        float l__a = 1.0 - smoothstep(0.22, 1.0, length(l__d));
        gl_FragColor = vec4(vec3(0.82, 0.89, 1.0) * l__a, l__a);
    """)

init python:
    # 与voice_if、按键和瓶子通道分开；不改变项目全局BGM规则。
    renpy.music.register_channel("eotw_rain_amb", mixer="sfx", loop=True, stop_on_mute=True, tight=True)
    renpy.music.register_channel("eotw_rain_fx", mixer="sfx", loop=False, stop_on_mute=True, tight=True)

    def eotw_rain_start(indoor=False):
        renpy.music.play("audio/sfx/eotw_rain_indoor.wav" if indoor else "audio/sfx/eotw_rain_outdoor.wav",
            channel="eotw_rain_amb", loop=True, fadeout=0.25, fadein=0.45, tight=True)

    def eotw_rain_thunder_once():
        renpy.music.stop(channel="eotw_rain_fx", fadeout=0.0)
        if not renpy.is_skipping():
            # 文件前0.65秒为静音，让雷声在新后窗亮起之后才传来。
            renpy.music.play("audio/sfx/eotw_rain_thunder.wav", channel="eotw_rain_fx", loop=False)

    def eotw_rain_stop():
        renpy.music.stop(channel="eotw_rain_amb", fadeout=0.0)
        renpy.music.stop(channel="eotw_rain_fx", fadeout=0.0)
        renpy.music.set_volume(1.0, delay=0.0, channel="eotw_rain_amb")
        renpy.music.set_volume(1.0, delay=0.0, channel="eotw_rain_fx")

image eotw_rain_weather = Solid("#FFFFFF", xysize=(1920, 1080))
image eotw_rain_glow = Solid("#FFFFFF", xysize=(1920, 1080))

transform eotw_rain_overcast:
    eotw_reject_bg
    matrixcolor ContrastMatrix(0.76) * SaturationMatrix(0.15) * TintMatrix("#aab7c6") * BrightnessMatrix(-0.08)

transform eotw_rain_bus:
    eotw_rain_overcast
    zoom 1.06
    blur 4.0

transform eotw_rain_room:
    eotw_reject_bg
    mesh True
    shader "eotw_rain.window_overcast"
    matrixcolor ContrastMatrix(0.70) * SaturationMatrix(0.28) * TintMatrix("#B6C1D0") * BrightnessMatrix(-0.055)

transform eotw_rain_room_lit:
    eotw_reject_bg
    matrixcolor SaturationMatrix(0.72) * TintMatrix("#e6e8ef")

transform eotw_rain_day_lit:
    eotw_rain_room_lit
    mesh True
    shader "eotw_rain.window_overcast"

transform eotw_rain_dark:
    eotw_reject_bg
    matrixcolor SaturationMatrix(0.52) * TintMatrix("#b9c8de")

transform eotw_rain_layer(indoor=False, strength=1.0):
    eotw_reject_bg
    mesh True
    shader "eotw_rain.streaks"
    u_eotw_rain_inside (1.0 if indoor else 0.0)
    u_eotw_rain_strength strength
    # 只让天气持续更新；镜头、房间及UI没有循环运动。
    pause 0.0333
    repeat

transform eotw_rain_flash:
    eotw_reject_bg
    mesh True
    shader "eotw_rain.window_glow"
    alpha 0.0
    linear 0.10 alpha 0.20
    easeout 0.50 alpha 0.0
    alpha 0.0

# 广播保留原Character台词，提示牌不接管say或隐藏日期。
screen eotw_rain_notice(kind="broadcast", cancelled=False):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        if kind == "group":
            use eotw_cheng_lock("21:40", "9月7日", "星期日", notice="班级群", notice_detail="图片消息")
        else:
            frame:
                xpos 720
                ypos 125
                xsize 480
                padding (28, 20)
                background Solid("#172532DB")
                vbox:
                    spacing 14
                    text "校园广播" size 32 color "#E1E9F3" outlines [] font gui.interface_text_font
                    if cancelled:
                        text "今晚晚自习取消" size 28 color "#B7C6D9" outlines [] font gui.interface_text_font

init offset = 0

# ============================================================================
# 第 62 节 | 9/8清晨：空座、沈照月的困惑与等到下课的落空。
# 普通清晨渐渐失去解释；沈照月保持高光，异常来自她认真的回答。
# ============================================================================
init offset = 10

define eotw_empty_expression = {"master": Dissolve(0.16)}
define eotw_empty_pose_change = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_empty_reveal = {"master": Dissolve(0.34), None: Pause(0.34)}
define eotw_empty_cut = {"master": Dissolve(0.34), None: Pause(0.34)}
define eotw_empty_scene = {"master": Fade(0.26, 0.10, 0.42), None: Pause(0.78)}
define eotw_empty_elapsed = {"master": Fade(0.28, 0.22, 0.46), None: Pause(0.96)}
define eotw_empty_wake = {"master": Dissolve(0.70), None: Pause(0.70)}
define eotw_empty_screen = {"screens": Dissolve(0.18), None: Pause(0.18)}

# 既有教室图的前排空桌。局部构图独立于立绘，不给人物连带放大。
image bg eotw_empty_desks = Transform("images/bg/classroom_day.png",
    crop=(0.0, 0.3125, 0.6875, 0.6875), xysize=(1920, 1080))

transform eotw_empty_bg:
    eotw_reject_bg

transform eotw_empty_morning:
    eotw_empty_bg
    matrixcolor SaturationMatrix(0.91) * TintMatrix("#e7eff5")

# 只有刚睁眼时的一次对焦；不把梦做成已发生的具体画面。
transform eotw_empty_waking:
    eotw_empty_morning
    blur 1.2
    easeout 0.60 blur 0.0

transform eotw_empty_thought:
    eotw_empty_morning
    blur 0.8
    matrixcolor SaturationMatrix(0.85) * TintMatrix("#e7eff5")

transform eotw_empty_after_rain:
    eotw_empty_bg
    matrixcolor SaturationMatrix(0.86) * TintMatrix("#e3edf5")

transform eotw_empty_wait:
    eotw_empty_bg
    matrixcolor SaturationMatrix(0.90) * TintMatrix("#e8edf4")

transform eotw_empty_shen(near=False):
    eotw_sports_pose(1368 if near else 1400, False, 1.025 if near else 1.0)

# 只有原文“往前靠了些”才靠近；后续差分固定在这个落点。
transform eotw_empty_shen_lean:
    eotw_empty_shen()
    easeout 0.38 xpos eotw_dialogue_x(1368) zoom (CH_ZOOM * 1.025)

# 独立音效通道，不占对白voice_if使用的sound。全部单次，跳读不启动。
init python:
    renpy.music.register_channel("eotw_empty_fx", mixer="sfx", loop=False,
                                 stop_on_mute=True, tight=True)

    def eotw_empty_cue(cue):
        renpy.music.stop(channel="eotw_empty_fx", fadeout=0.0)
        if renpy.is_skipping():
            return
        cues = {
            "alarm": ("audio/sfx/eotw_morning_alarm.wav", 0.46),
            "morning": ("audio/sfx/eotw_morning_tail.wav", 0.40),
            "bell": ("audio/sfx/eotw_school_bell_twice.wav", 0.34),
        }
        path, level = cues[cue]
        renpy.music.set_volume(level, delay=0.0, channel="eotw_empty_fx")
        renpy.music.play(path, channel="eotw_empty_fx", loop=False)

    def eotw_empty_stop():
        renpy.music.stop(channel="eotw_empty_fx", fadeout=0.0)
        renpy.music.set_volume(1.0, delay=0.0, channel="eotw_empty_fx")

init offset = 0

# ============================================================================
# 第 63 节 | 9/8下课求证：集体否认、确凿的回忆与第一次眩晕。
# 普通询问先成立，最后才失焦；回忆只复用确有对应关系的两张旧CG。
# ============================================================================
init offset = 10

define eotw_denial_cut = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_denial_recall = {"master": Dissolve(0.42), None: Pause(0.42)}
define eotw_denial_return = {"master": Dissolve(0.18), None: Pause(0.18)}
define eotw_denial_blackout = {"master": Dissolve(0.24), None: Pause(0.24)}

transform eotw_denial_bg:
    eotw_reject_bg

transform eotw_denial_teacher(near=False):
    eotw_sports_pose(960, False, 1.36 if near else 1.0)

# 只有老师走近时才改变距离；停稳后不随阅读时长反复浮动。
transform eotw_denial_approach:
    eotw_denial_teacher()
    easeout 0.45 zoom (CH_ZOOM * 1.36)

# Q版保持原耳机场的完整画布、.75缩放和位置；不把它当全屏大CG裁切。
transform eotw_denial_qcg:
    eotw_earphone_cg
    rotate 0
    rotate_pad False
    crop None
    blur 0
    mesh None
    shader None
    matrixcolor IdentityMatrix()

transform eotw_denial_sleep_cg:
    eotw_denial_bg

# 各阶段都是有限的一次变化。仅master变糊，台词和日期保持清晰。
transform eotw_denial_focus_loss:
    eotw_incident_layer_reset
    zoom 1.018
    ease 0.60 blur 2.0

transform eotw_denial_hearing_loss:
    eotw_incident_layer_reset
    zoom 1.018
    blur 2.0
    ease 0.65 blur 4.0

transform eotw_denial_faint:
    eotw_incident_layer_reset
    zoom 1.025
    blur 4.0
    ease 0.22 xoffset 7 yoffset 3 blur 5.0
    ease 0.43 xoffset 0 yoffset 0 blur 7.0

image eotw_denial_eye = "images/prologue/fx/eye_vignette.svg"

transform eotw_denial_eye(ending=False):
    xysize (1920, 1080)
    align (0.5, 0.5)
    offset (0, 0)
    zoom 1.0
    rotate 0
    blur 0
    alpha (0.32 if ending else 0.0)
    ease 0.65 alpha (0.72 if ending else 0.32)

init python:
    def eotw_denial_bell():
        eotw_empty_stop()
        if renpy.is_skipping():
            return
        # 这里只取已有双次铃声的第一次，不把一次下课写成两轮响铃。
        renpy.music.set_volume(0.30, delay=0.0, channel="eotw_empty_fx")
        renpy.music.play("<to 1.35>audio/sfx/eotw_school_bell_twice.wav",
                         channel="eotw_empty_fx", loop=False)

init offset = 0

# ============================================================================
# 第 64 节 | 第一次重置后的手机：6:39、短暂安心与联络痕迹逐层消失。
# 界面阶段只由正文推进，无计时器改状态；所有动画有限，回退可以还原。
# ============================================================================
init offset = 10

define eotw_erasure_screen_in = {"screens": Dissolve(0.20), None: Pause(0.20)}
define eotw_erasure_screen_out = {"screens": Dissolve(0.16), None: Pause(0.16)}

transform eotw_erasure_bg:
    eotw_reject_bg

# 通讯录和消失前的聊天记录沿用茂灿星的社交头像。
image eotw_erasure_avatar = eotw_chat_avatar("茂灿星", size=144)

init -10 python:
    renpy.register_shader("eotw_erasure.avatar_edge", variables="""
        varying vec2 v_tex_coord;
        uniform float u_eotw_erasure_amount;
    """, fragment_300="""
        vec2 l__d = abs(v_tex_coord.xy - vec2(0.5)) * 2.0;
        float l__r = max(l__d.x, l__d.y);
        float l__edge = 1.14 - 1.20 * u_eotw_erasure_amount;
        float l__keep = 1.0 - smoothstep(l__edge - 0.12, l__edge, l__r);
        float l__grey = dot(gl_FragColor.rgb, vec3(0.2126, 0.7152, 0.0722));
        gl_FragColor.rgb = mix(gl_FragColor.rgb, vec3(l__grey),
                              clamp(u_eotw_erasure_amount * 1.4, 0.0, 1.0));
        gl_FragColor *= l__keep;
    """)

transform eotw_erasure_avatar_flick:
    alpha 1.0
    linear 0.06 alpha 0.24
    linear 0.10 alpha 1.0

transform eotw_erasure_avatar_fade:
    mesh True
    shader "eotw_erasure.avatar_edge"
    u_eotw_erasure_amount 0.0
    linear 0.72 u_eotw_erasure_amount 1.0

transform eotw_erasure_remove(delay=0.0):
    alpha 1.0
    offset (0, 0)
    pause delay
    easeout 0.20 alpha 0.0 yoffset -8

transform eotw_erasure_rows_up:
    yoffset 0
    easeout 0.36 yoffset -160

transform eotw_erasure_hand:
    offset (0, 0)
    linear 0.08 xoffset 3
    linear 0.08 xoffset -2
    linear 0.10 xoffset 1
    easeout 0.14 xoffset 0

transform eotw_erasure_still:
    offset (0, 0)
    alpha 1.0
    blur 0

transform eotw_erasure_query_first:
    alpha 1.0
    pause 0.48
    linear 0.12 alpha 0.0

transform eotw_erasure_query_second:
    alpha 0.0
    pause 0.48
    linear 0.12 alpha 1.0

transform eotw_erasure_retry:
    alpha 1.0
    linear 0.12 alpha 0.35
    linear 0.18 alpha 1.0

init python:
    def eotw_erasure_morning_tail():
        eotw_empty_stop()
        if renpy.is_skipping():
            return
        # 重复上轮同一鸟鸣尾音，不把后面的雨滴声或虚构咳嗽混进来。
        renpy.music.set_volume(0.40, delay=0.0, channel="eotw_empty_fx")
        renpy.music.play("<to 0.55>audio/sfx/eotw_morning_tail.wav",
                         channel="eotw_empty_fx", loop=False)

style eotw_erasure_text:
    font gui.interface_text_font
    size 28
    color "#F2ECFF"
    outlines []
    line_spacing 5

style eotw_erasure_muted is eotw_erasure_text:
    size 23
    color "#A9A7BC"

style eotw_erasure_message is eotw_erasure_text:
    font gui.text_font
    size 29
    color "#282A3D"
    line_spacing 7

# 本段手机只有展示，没有按钮/输入框/事件拦截；原Character及历史仍照常工作。
# 外框与前面短信场同为740×680、x590/y82，底边762给旁白保留空间。
screen eotw_erasure_phone(stage):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        fixed:
            id "erasure_phone_body"
            if stage == "clock":
                use eotw_reset_clock("6:39", "9月8日", "周一")
            elif stage not in ("contacts", "contacts_gap", "contacts_shift", "hand", "search", "call", "retry"):
                use eotw_cheng_chat_record(stage)
            else:
                add Solid("#090E2058")
                frame:
                    id "erasure_panel"
                    at (eotw_erasure_hand if stage == "hand" else eotw_erasure_still)
                    xpos 590
                    ypos 82
                    xysize (740, 680)
                    padding (3, 3)
                    background Solid("#9A91B4")
                    frame:
                        xfill True
                        yfill True
                        padding (32, 24)
                        background Solid("#1C2133")
                        fixed:
                            text "6:39" style "eotw_erasure_muted" xpos 0 ypos 0
                            text "周一" style "eotw_erasure_muted" xalign 1.0 ypos 0
                            if stage in ("contacts", "contacts_gap", "contacts_shift", "hand"):
                                text "通讯录" style "eotw_erasure_text" size 32 ypos 48
                                add Solid("#62667C") ypos 101 xsize 670 ysize 1
                                text "M" style "eotw_erasure_muted" ypos 119
                                if stage == "contacts":
                                    frame:
                                        xpos 0
                                        ypos 160
                                        xysize (670, 158)
                                        padding (8, 7)
                                        background Solid("#34394D")
                                        fixed:
                                            add "eotw_erasure_avatar" id "erasure_avatar"
                                            text "猫猫（茂灿星）":
                                                id "erasure_contact_name"
                                                style "eotw_erasure_text"
                                                xpos 170
                                                ypos 48
                                                size 30
                                # 背景联系人只给不可辨的字形块，不补写未设定的名字和号码。
                                fixed:
                                    id "erasure_following_rows"
                                    ypos 340
                                    if stage in ("contacts_shift", "hand"):
                                        if stage == "contacts_shift":
                                            at eotw_erasure_rows_up
                                        else:
                                            yoffset -160
                                    for n in range(2):
                                        fixed:
                                            ypos (n * 118)
                                            add Solid("#3A4052") xysize (76, 76)
                                            add Solid("#777C8C") xpos 104 ypos 18 xysize (138, 12)
                                            add Solid("#4A5064") xpos 104 ypos 46 xysize (220, 9)
                                            add Solid("#33394B") ypos 97 xysize (670, 1)
                            elif stage == "search":
                                text "搜索联系人" style "eotw_erasure_text" size 32 ypos 48
                                frame:
                                    xpos 0
                                    ypos 128
                                    xysize (670, 72)
                                    padding (20, 16)
                                    background Solid("#34394D")
                                    fixed:
                                        text "茂灿星" id "erasure_query_first" style "eotw_erasure_text" at eotw_erasure_query_first
                                        text "猫猫" id "erasure_query_second" style "eotw_erasure_text" at eotw_erasure_query_second
                                text "无搜索结果" id "erasure_search_result" style "eotw_erasure_muted" size 30 xalign 0.5 ypos 316
                            elif stage in ("call", "retry"):
                                text "手动拨号" style "eotw_erasure_text" size 32 ypos 48
                                add Solid("#62667C") ypos 101 xsize 670 ysize 1
                                text "•••  ••••  ••••" style "eotw_erasure_text" size 40 xalign 0.5 ypos 212
                                text "号码不存在":
                                    id "erasure_call_result"
                                    if stage == "retry":
                                        at eotw_erasure_retry
                                    style "eotw_erasure_text"
                                    size 36
                                    color "#D9C3CE"
                                    xalign 0.5
                                    ypos 330
                                text "通话已结束" style "eotw_erasure_muted" xalign 0.5 ypos 401


init offset = 0

# ============================================================================
# 第 65 节 | 女生宿舍门前：6:40闹钟、无人承认的猫猫与第二次重置。
# 仅本场显式调用；远近取景承接视线，画外人声保留原说话人，不借用别人的立绘。
# ============================================================================
init offset = 10

define eotw_search_cut = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_search_look = {"master": Dissolve(0.38), None: Pause(0.38)}
define eotw_search_arrival = {"master": Fade(0.16, 0.06, 0.26), None: Pause(0.48)}
define eotw_search_blackout = {"master": Dissolve(0.38), None: Pause(0.38)}

# 同一操场原图中实际存在的红砖楼。上方视角仍是原图，不画不存在的窗帘或围观者。
image bg eotw_search_redbrick = Transform("images/bg/playground_day.png", crop=(1088, 216, 960, 540), xysize=(1920, 1080))
image bg eotw_search_ground = Transform("images/bg/playground_day.png", crop=(1088, 400, 960, 540), xysize=(1920, 1080))
image bg eotw_search_upper = Transform("images/bg/playground_day.png", crop=(1024, 110, 1024, 576), xysize=(1920, 1080))
image eotw_search_glare = Solid("#F6F5ED")

transform eotw_search_bg:
    eotw_reject_bg

# 只有跑出宿舍时有一次短促的前冲，放大留出边缘余量；停稳后不循环晃动。
transform eotw_search_rush:
    eotw_incident_layer_reset
    zoom 1.025
    ease 0.12 yoffset 4
    ease 0.16 yoffset -3 zoom 1.035
    easeout 0.22 yoffset 0

transform eotw_search_drop:
    eotw_incident_layer_reset
    zoom 1.04
    easein 0.16 yoffset -14 blur 1.2
    easeout 0.30 yoffset 0 blur 0.0

# 从楼上的问话退回大远景，逐渐失去与旁人的联系；这里仍不出现时空异常。
transform eotw_search_alone:
    eotw_search_bg
    matrixcolor SaturationMatrix(0.84) * BrightnessMatrix(-0.025)

init -10 python:
    renpy.register_shader("eotw_search.shadow_reverse", variables="""
        varying vec2 v_tex_coord;
        uniform float u_eotw_search_shadow;
    """, fragment_300="""
        float l__a = u_eotw_search_shadow;
        float l__ground = smoothstep(0.54, 0.88, v_tex_coord.y);
        float l__edge = 0.63 + 0.14 * v_tex_coord.x + 0.13 * l__a;
        float l__band = 1.0 - smoothstep(0.02, 0.14, abs(v_tex_coord.y - l__edge));
        gl_FragColor.rgb *= 1.0 - 0.24 * abs(l__a) * l__ground * l__band;
        gl_FragColor.rgb += gl_FragColor.a * l__ground * max(l__a, 0.0) * 0.035;
    """)

# 仅在“眼前开始发白”这一句改变原图下半部的明暗边界：先收，再反向拉回。
# 没有旗帜分层素材，因此不另造旗帜；原文仍承担具体物件的叙述。
transform eotw_search_reverse:
    eotw_search_alone
    mesh True
    shader "eotw_search.shadow_reverse"
    u_eotw_search_shadow 0.0
    ease 0.24 u_eotw_search_shadow 0.8
    ease 0.44 u_eotw_search_shadow -0.6
    easeout 0.32 u_eotw_search_shadow -0.2

transform eotw_search_whiten:
    eotw_incident_layer_reset
    zoom 1.025
    ease 0.25 xoffset 5 blur 1.4
    ease 0.24 xoffset -3 yoffset 3 blur 2.2
    easeout 0.32 xoffset 0 yoffset 0 blur 2.0

transform eotw_search_collapse:
    eotw_incident_layer_reset
    zoom 1.025
    blur 2.0
    ease 0.20 yoffset 10 xoffset -5 blur 3.5
    easeout 0.35 yoffset 0 xoffset 0 blur 5.0

transform eotw_search_glare(ending=False):
    xysize (1920, 1080)
    align (0.5, 0.5)
    offset (0, 0)
    zoom 1.0
    alpha (0.20 if ending else 0.0)
    ease 0.65 alpha (0.52 if ending else 0.20)

init python:
    def eotw_search_alarm(reveal=False):
        eotw_empty_stop()
        if renpy.is_skipping():
            return
        # 同一闹钟，先只听见第一组，看到6:40时再完整响两组；不循环催促阅读。
        renpy.music.set_volume(0.36 if reveal else 0.30, delay=0.0, channel="eotw_empty_fx")
        renpy.music.play("audio/sfx/eotw_morning_alarm.wav" if reveal else
                         "<to 0.90>audio/sfx/eotw_morning_alarm.wav",
                         channel="eotw_empty_fx", loop=False)

# 只展示原文确定的信息；同前场尺寸及配色，既无接听按钮，也不伪造来电者。
screen eotw_search_phone(stage):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden and stage == "alarm":
        use eotw_cheng_lock("6:40", "9月8日", "周一", alarm=True, time_id="search_alarm_time", alarm_id="search_alarm_label")
    elif not main_ui_hidden and not _windows_hidden:
        fixed:
            id "search_phone_body"
            add Solid("#090E2058")
            frame:
                id "search_phone_panel"
                xpos 590
                ypos 82
                xysize (740, 680)
                padding (3, 3)
                background Solid("#9A91B4")
                frame:
                    xfill True
                    yfill True
                    padding (32, 24)
                    background Solid("#1C2133")
                    fixed:
                        text "6:40" style "eotw_erasure_muted"
                        text "周一" style "eotw_erasure_muted" xalign 1.0
                        text "通讯录" style "eotw_erasure_text" size 32 ypos 48
                        add Solid("#62667C") ypos 101 xsize 670 ysize 1
                        text "M" style "eotw_erasure_muted" ypos 119
                        # 延续上一场猫猫的空位和后续联系人，绝不恢复头像或名字。
                        fixed:
                            id "search_contact_rows"
                            ypos 180
                            for n in range(2):
                                fixed:
                                    ypos (n * 118)
                                    add Solid("#3A4052") xysize (76, 76)
                                    add Solid("#777C8C") xpos 104 ypos 18 xysize (138, 12)
                                    add Solid("#4A5064") xpos 104 ypos 46 xysize (220, 9)
                                    add Solid("#33394B") ypos 97 xysize (670, 1)

init offset = 0

# ============================================================================
# 第 66 节 | 主动回溯：递减的分钟、遗失的记忆与最后默念的名字。
# 仅本场调用；循环用有限剪辑表达，不自动推进台词，不改写真实游戏时间。
# ============================================================================
init offset = 10

define eotw_montage_cut = {"master": Dissolve(0.28), None: Pause(0.28)}
define eotw_montage_recall = {"master": Dissolve(0.45), None: Pause(0.45)}
define eotw_montage_dark = {"master": Dissolve(0.32), None: Pause(0.32)}
define eotw_montage_blackout = {"master": Dissolve(0.65), None: Pause(0.65)}
define eotw_montage_wake = {"master": Dissolve(0.36), None: Pause(0.36)}
define eotw_montage_fast = {"master": Dissolve(0.18), None: Pause(0.18)}
define eotw_montage_arrive = {"master": Fade(0.16, 0.08, 0.28), None: Pause(0.52)}

image bg eotw_montage_hospital = "images/prologue/hospital_room.png"
image eotw_montage_eye = "images/prologue/fx/eye_vignette.svg"

transform eotw_montage_bg:
    eotw_reject_bg

# 想起图书馆时才做一次微推，之后停在同一个构图，不来回找视线。
transform eotw_montage_resolve:
    eotw_montage_bg
    ease 0.75 zoom 1.035

transform eotw_montage_library:
    eotw_montage_bg
    zoom 1.035
    matrixcolor SaturationMatrix(0.78) * BrightnessMatrix(-0.10)

# 同一宿舍和机位反复出现；分钟越早，现实的颜色和焦点越难抓住。
transform eotw_montage_room(stage=0):
    eotw_montage_bg
    zoom 1.025
    blur (stage * 0.4)
    matrixcolor SaturationMatrix(1.0 - stage * 0.10) * BrightnessMatrix(-stage * 0.015)

transform eotw_montage_gap(stage=1):
    eotw_montage_room(stage)
    ease 0.65 blur (stage * 1.0) matrixcolor SaturationMatrix(1.0 - stage * 0.15) * BrightnessMatrix(-stage * 0.025)

# 疼痛仅一次短促收紧；主图放大兜住位移，文字、日期和手机层保持清晰。
transform eotw_montage_pain:
    eotw_incident_layer_reset
    zoom 1.025
    easein 0.10 yoffset 5 blur 1.3
    easeout 0.28 yoffset 0 blur 0.6

transform eotw_montage_eye_amount(level):
    xysize (1920, 1080)
    align (0.5, 0.5)
    offset (0, 0)
    zoom 1.0
    alpha level

transform eotw_montage_eye_pain:
    eotw_montage_eye_amount(0.12)
    ease 0.12 alpha 0.54
    ease 0.30 alpha 0.28

# 原医院CG缺失，保留真实病房空景作记忆插镜。没有新增人物或补写她的话。
transform eotw_montage_memory:
    eotw_montage_bg
    zoom 1.04
    blur 1.5
    matrixcolor SaturationMatrix(0.55) * BrightnessMatrix(-0.06)
    ease 0.95 blur 5.0 matrixcolor SaturationMatrix(0.30) * BrightnessMatrix(-0.12)

transform eotw_montage_exhausted:
    eotw_montage_library
    blur 1.6
    matrixcolor SaturationMatrix(0.40) * BrightnessMatrix(-0.16)

transform eotw_montage_eye_close:
    eotw_montage_eye_amount(0.28)
    ease 0.90 alpha 0.65

# 沿用前文的手机时间特写。只给原文确定的四个时间；无闹钟、联系人或按钮。
screen eotw_montage_clock(value):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        fixed:
            id "montage_clock_body"
            use eotw_reset_clock(value, "9月8日", "周一")

init offset = 0

# ============================================================================
# 第 67 节 | 回到周六：未完成的号码、仍旧缺席的人与6:40的闹钟。
# 本场结束后原return照常执行；没有新增分支、联络对象或可操作手机。
# ============================================================================
init offset = 10

define eotw_final_cut = {"master": Dissolve(0.30), None: Pause(0.30)}
define eotw_final_recall = {"master": Dissolve(0.48), None: Pause(0.48)}
define eotw_final_depart = {"master": Fade(0.20, 0.14, 0.34), None: Pause(0.68)}
define eotw_final_blackout = {"master": Dissolve(0.75), None: Pause(0.75)}

image eotw_final_eye = "images/prologue/fx/eye_vignette.svg"

transform eotw_final_room:
    eotw_reject_bg
    zoom 1.025

transform eotw_final_sunday:
    eotw_final_room
    blur 1.0
    matrixcolor SaturationMatrix(0.72) * BrightnessMatrix(-0.025)

transform eotw_final_resolve:
    eotw_final_sunday
    ease 0.65 zoom 1.045

transform eotw_final_library:
    eotw_montage_library

transform eotw_final_worn_library:
    eotw_final_library
    ease 0.75 blur 2.8 matrixcolor SaturationMatrix(0.40) * BrightnessMatrix(-0.16)

# 想不起笑声时留在自己的空房间；不借用别的语音，也不补出记忆中的对话。
transform eotw_final_memory_room:
    eotw_final_room
    blur 3.0
    matrixcolor SaturationMatrix(0.55) * BrightnessMatrix(-0.06)

transform eotw_final_word:
    eotw_final_memory_room
    ease 0.80 blur 1.5

transform eotw_final_eye(level):
    eotw_montage_eye_amount(level)

# 回到周六时颜色和清晰度暂时恢复；失败后的镜头停在完全相同的距离。
transform eotw_final_hope:
    eotw_final_room
    ease 0.70 zoom 1.045

transform eotw_final_empty_room:
    eotw_final_room
    zoom 1.045
    ease 1.0 matrixcolor SaturationMatrix(0.50) * BrightnessMatrix(-0.045)

init python:
    def eotw_final_alarm():
        eotw_empty_stop()
        if renpy.is_skipping():
            return
        # 同一个1.8秒闹钟片段，只有最后两句保持响铃；正文离场前显式停止。
        renpy.music.set_volume(0.34, delay=0.0, channel="eotw_empty_fx")
        renpy.music.play("audio/sfx/eotw_morning_alarm.wav",
                         channel="eotw_empty_fx", loop=True)

# 日期显式传入，避免旧的周一手机界面在周末出现。
screen eotw_final_clock(date_text, weekday):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        fixed:
            id "final_clock_body"
            use eotw_reset_clock("6:39", date_text, weekday)

# 外壳沿用740×680手机版式。所有屏幕均为正文驱动的静态展示，不新增联系人。
screen eotw_final_phone(stage, date_text, weekday):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden and stage == "alarm":
        use eotw_cheng_lock("6:40", date_text, weekday, alarm=True, time_id="final_alarm_time", alarm_id="final_alarm_label")
    elif not main_ui_hidden and not _windows_hidden and stage == "unread":
        use eotw_cheng_inbox(date_text=date_text, weekday=weekday)
    elif not main_ui_hidden and not _windows_hidden:
        fixed:
            id "final_phone_body"
            add Solid("#090E2058")
            frame:
                id "final_phone_panel"
                xpos 590
                ypos 82
                xysize (740, 680)
                padding (3, 3)
                background Solid("#9A91B4")
                frame:
                    xfill True
                    yfill True
                    padding (32, 24)
                    background Solid("#1C2133")
                    fixed:
                        text "6:39" style "eotw_erasure_muted"
                        text (date_text + " · " + weekday) style "eotw_erasure_muted" xalign 1.0
                        if stage == "search":
                            text "搜索联系人" style "eotw_erasure_text" size 32 ypos 48
                            frame:
                                ypos 128
                                xysize (670, 72)
                                padding (20, 16)
                                background Solid("#34394D")
                                text "茂灿星" id "final_search_query" style "eotw_erasure_text"
                            text "无搜索结果" id "final_search_result" style "eotw_erasure_muted" size 30 xalign 0.5 ypos 316
                        else:
                            text "手动拨号" style "eotw_erasure_text" size 32 ypos 48
                            add Solid("#62667C") ypos 101 xysize (670, 1)
                            if stage == "missing_digits":
                                # 七位只用遮蔽符号表示，最后四位留空；这里并未拨出电话。
                                text "•••  ••••  _ _ _ _" id "final_partial_number" style "eotw_erasure_text" size 40 xalign 0.5 ypos 212
                            elif stage == "call_failed":
                                text "•••  ••••  ••••" style "eotw_erasure_text" size 40 xalign 0.5 ypos 212
                                text "号码不存在" id "final_call_result" style "eotw_erasure_text" size 36 color "#D9C3CE" xalign 0.5 ypos 330
                                text "通话已结束" style "eotw_erasure_muted" xalign 0.5 ypos 401

init offset = 0

# ============================================================================
# 第 68 节 | 纪明烛前传第一天：遗忘感、栏杆异常与夜间记录。
# 仅 extra_ming_intro 第一天调用；不改公共CG默认缩放与外传独立UI。
# ============================================================================
init offset = 10

define eotw_extra_first_expression = {"master": Dissolve(0.18), None: Pause(0.18)}
define eotw_extra_first_cut = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_extra_first_reaction = {"master": Dissolve(0.40), None: Pause(0.40)}
define eotw_extra_first_scene = {"master": Fade(0.20, 0.08, 0.40), None: Pause(0.68)}
define eotw_extra_first_night = {"master": Fade(0.32, 0.20, 0.50), None: Pause(1.02)}

# 上部宽幅特写，手指在字幕顶线（y802）之前；下部深色底衬与外传字幕衔接。
# 只在引擎中取景，不另存改图。源图 2727×1523，所有裁切均在边界内。
image eotw_extra_first_hand = Composite(
    (1920, 1080),
    (0, 0), Solid("#11151F"),
    (0, 0), Transform("images/cg/main/0801ming1.png",
        crop=(300, 850, 1550, 650), xysize=(1920, 805)))

# 最后一次触碰失败后回到她的神情；不伪造新姿势、屏障或手指穿入画面。
image eotw_extra_first_face = Transform("images/cg/main/0801ming1.png",
    crop=(350, 0, 2304, 1296), xysize=(1920, 1080))

# 显式覆盖公共 cg_default；所有CG与背景固定到屏幕，不继承旧偏移。
transform eotw_extra_first_frame:
    eotw_reject_bg

# 与正文初遇保持相同的画布、缩放及下移量；换表情原地淡化。
transform eotw_extra_first_pose:
    eotw_rooms_girl_pose

# 末句只轻推一次，0.8秒后停稳；第二天的scene会完全移除本CG与变换。
transform eotw_extra_first_doubt:
    eotw_extra_first_frame
    ease 0.80 zoom 1.025

init offset = 0

# ============================================================================
# 第 69 节 | 纪明烛前传第二天：被替换的笔记、记忆的矛盾与留给明天的提醒。
# 仅第二天显式调用；家中JK、原文不拆句，笔记展示不拦截点击。
# ============================================================================
init offset = 10

define eotw_extra_second_note_cut = {"master": Dissolve(0.25), "screens": Dissolve(0.25), None: Pause(0.25)}
define eotw_extra_second_memory_cut = {"master": Dissolve(0.45), None: Pause(0.45)}

# 同一房间上部天花板；醒来时不拿站姿代替躺卧，也不借用医院背景。
image bg eotw_extra_second_ceiling = Transform("images/bg/girl_room_day.png",
    crop=(1540, 0, 960, 540), xysize=(1920, 1080))

transform eotw_extra_second_wake:
    eotw_extra_first_frame
    blur 1.0
    ease 0.70 blur 0.0

transform eotw_extra_second_memory:
    eotw_extra_first_frame
    matrixcolor SaturationMatrix(0.70) * BrightnessMatrix(0.025)

# 笔记特写的房间底衬，不改master层；回人物时用first_frame显式恢复。
transform eotw_extra_second_paper_bg:
    eotw_rooms_girl_paper_bg

# 两页纸共用固定版式。知识点只以远看笔迹表示，不捏造科目、公式或旧记录内容。
# ready的下半页是正在落笔的位置；只有reminder阶段展示原文那一句话。
screen eotw_extra_second_note(stage="knowledge"):
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        fixed:
            id "extra_second_notebook"
            xpos 330
            ypos 100
            xysize (1260, 630)
            if stage == "closed":
                add Solid("#10151C50") xpos 327 ypos 14 xysize (630, 630)
                add Solid("#52666F") xpos 315 xysize (630, 630)
                add Solid("#8A9A9D") xpos 322 ypos 7 xysize (616, 616)
                add Solid("#52666F") xpos 352 ypos 7 xysize (4, 616)
                add Solid("#BFC9C7") xpos 505 ypos 228 xysize (250, 120)
                text "笔记本" id "extra_second_cover_label" font gui.text_font size 40 color "#34454D" outlines [] xpos 565 ypos 264
            else:
                add Solid("#10151C50") xpos 12 ypos 14 xysize (1260, 630)
                add Solid("#52666F") xysize (1260, 630)
                add Solid("#EDE7DA") xpos 7 ypos 7 xysize (623, 616)
                add Solid("#F7F1E6") xpos 630 ypos 7 xysize (623, 616)
                add Solid("#B7AD9E") xpos 627 ypos 7 xysize (3, 616)
                add Solid("#DAD0BF") xpos 630 ypos 7 xysize (10, 616)
                for page_x in (35, 666):
                    add Solid("#C7979240") xpos (page_x + 26) ypos 30 xysize (1, 570)
                    for line_no in range(12):
                        add Solid("#AAB3B84D") xpos page_x ypos (74 + line_no * 44) xysize (557, 1)
                # 细小分段笔迹，色淡于提醒正文；没有可误读成情报的新句子。
                for page_no in range(2):
                    for row in range(8):
                        for segment in range(8):
                            add Solid("#74797385") xpos (83 + page_no * 631 + segment * 61) ypos (58 + row * 44 + (segment % 2)) xysize (39 + (row + segment) % 4 * 4, 3)
                            add Solid("#74797365") xpos (86 + page_no * 631 + segment * 61) ypos (63 + row * 44) xysize (31 + (row * 2 + segment) % 4 * 5, 2)
                if stage == "reminder":
                    text "看到这些知识点，\n先想想自己的记忆有没有被改过。":
                        id "extra_second_reminder"
                        font gui.text_font
                        size 30
                        color "#263B45"
                        outlines []
                        line_spacing 16
                        xpos 707
                        ypos 445
                        xsize 510
                        slow_cps False

init offset = 0

# ============================================================================
# 第 70 节 | 纪明烛前传第三天：提醒被替换、回溯推理与不落笔的验证。
# 仅第三天显式调用；保留第二天纸面版式，不改变原有章节及UI。
# ============================================================================
init offset = 10

# 五点的室内光线，比昨天略暗。全程静止，第四天scene使用原背景恢复。
transform eotw_extra_third_dawn:
    eotw_extra_first_frame
    matrixcolor SaturationMatrix(0.92) * BrightnessMatrix(-0.075)

transform eotw_extra_third_paper_bg:
    eotw_extra_first_frame
    blur 2.0
    matrixcolor SaturationMatrix(0.92) * BrightnessMatrix(-0.18)

# 同一本笔记、相同取景。原提醒的位置已是普通笔迹，打开时就完整呈现。
# 第69节保持原样；追加的四行也受同一H/×守卫控制，不截获点击或按键。
screen eotw_extra_third_note():
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        use eotw_extra_second_note("knowledge")
        fixed:
            id "extra_third_replacement_notes"
            xpos 330
            ypos 100
            xysize (1260, 630)
            for page_no in range(2):
                for row in range(8, 12):
                    for segment in range(8):
                        add Solid("#74797385") xpos (83 + page_no * 631 + segment * 61) ypos (58 + row * 44 + (segment % 2)) xysize (39 + (row + segment) % 4 * 4, 3)
                        add Solid("#74797365") xpos (86 + page_no * 631 + segment * 61) ypos (63 + row * 44) xysize (31 + (row * 2 + segment) % 4 * 5, 2)

init offset = 0

# ============================================================================
# 第 71 节 | 新宿舍与卧室背景：统一画布、灯光差分与重新取景。
# 原始PNG保持不变；所有裁切、暂用夜色均在引擎显示时处理。
# ============================================================================
# 序章init 5会构建闪回，临时夜色须先定义。
init offset = 0
define eotw_rooms_mc_night_color = SaturationMatrix(0.48) * TintMatrix("#8396B8") * BrightnessMatrix(-0.18)

init offset = 10
define eotw_rooms_light_change = {"master": Dissolve(0.35), None: Pause(0.35)}

transform eotw_rooms_bg:
    eotw_reject_bg

# 保持原立绘大小，只将家中站位稍向左移；换表情仍原地淡化。
transform eotw_rooms_girl_pose:
    eotw_ji_intro_pose(1080)
    blur 0.0
    matrixcolor IdentityMatrix()

transform eotw_rooms_girl_night_pose:
    eotw_rooms_girl_pose
    matrixcolor TintMatrix("#E1E4EF")

transform eotw_rooms_girl_dawn:
    eotw_rooms_bg
    matrixcolor SaturationMatrix(0.92) * BrightnessMatrix(-0.075)

transform eotw_rooms_girl_paper_bg:
    eotw_rooms_bg
    blur 2.0
    matrixcolor BrightnessMatrix(-0.08)

# 新宿舍源1920×1080。只看顶灯、风扇和上墙，坐起时回原全景。
image bg eotw_rooms_dorm_ceiling_day = Transform("images/bg/dorm_day.png",
    crop=(810, 0, 480, 270), xysize=(1920, 1080))

# 纪明烛卧室源3840×2160，左侧为真实的玻璃门与阳台栏杆。
image bg eotw_rooms_girl_balcony_day = Transform("images/bg/girl_room_day.png",
    crop=(0, 450, 1920, 1080), xysize=(1920, 1080))

# 夜间阅读聚焦右侧台灯与书桌；不凭空添加笔记、摆件或新的CG内容。
image bg eotw_rooms_girl_desk_lamplight = Transform("images/bg/girl_room_lamplight.png",
    crop=(2176, 864, 1536, 864), xysize=(1920, 1080))

# 已躺下/关灯时看熄灭的顶灯，台灯不在取景范围内。
image bg eotw_rooms_girl_ceiling_dark = Transform("images/bg/girl_room_lamplight.png",
    crop=(1540, 0, 960, 540), xysize=(1920, 1080),
    matrixcolor=TintMatrix("#C5CEE3") * BrightnessMatrix(-0.06))

init offset = 0


# ============================================================================
# 第 72 节 | 纪明烛前传第四天：试探伪装、把记录改写成故事。
# 仅第四天显式调用；同一本笔记翻到新页，不提前揭示次日结果。
# ============================================================================
init offset = 10

define eotw_extra_fourth_ink = {"screens": Dissolve(0.16), None: Pause(0.16)}

# 只处理当前背景，不修改master层；回全景时明确恢复rooms_bg。
transform eotw_extra_fourth_paper_night:
    eotw_rooms_bg
    blur 2.0
    matrixcolor BrightnessMatrix(-0.06)

# 与第二、三天的笔记尺寸/纸色一致。页码、标题、道具图案不另作设定。
# stage为已读到的故事句数；0是空白新页，4保留末句句号直到落笔那句。
# H/×隐藏、保存回退跟随Ren'Py screen参数；没有timer、全局变量或点击遮挡。
screen eotw_extra_fourth_note(stage=0, finished=False):
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        fixed:
            id "extra_fourth_notebook"
            xpos 330
            ypos 100
            xysize (1260, 630)
            add Solid("#10151C50") xpos 12 ypos 14 xysize (1260, 630)
            add Solid("#52666F") xysize (1260, 630)
            add Solid("#EDE7DA") xpos 7 ypos 7 xysize (623, 616)
            add Solid("#F7F1E6") xpos 630 ypos 7 xysize (623, 616)
            add Solid("#B7AD9E") xpos 627 ypos 7 xysize (3, 616)
            add Solid("#DAD0BF") xpos 630 ypos 7 xysize (10, 616)
            for page_x in (35, 666):
                add Solid("#C7979240") xpos (page_x + 26) ypos 30 xysize (1, 570)
                for line_no in range(12):
                    add Solid("#AAB3B84D") xpos page_x ypos (74 + line_no * 44) xysize (557, 1)
            if stage >= 1:
                text "勇者被召唤到了异世界。":
                    id "extra_fourth_story_1"
                    style "eotw_extra_fourth_handwriting"
                    ypos 93
            if stage >= 2:
                text "可他已经不记得自己是勇者。":
                    id "extra_fourth_story_2"
                    style "eotw_extra_fourth_handwriting"
                    ypos 181
            if stage >= 3:
                text "魔王篡改了他的记忆，\n让他为自己效忠。":
                    id "extra_fourth_story_3"
                    style "eotw_extra_fourth_handwriting"
                    ypos 269
            if stage >= 4:
                text ("每当他察觉自己的身份，\n魔王便会再改写一次他的记忆" + ("。" if finished else "")):
                    id "extra_fourth_story_4"
                    style "eotw_extra_fourth_handwriting"
                    ypos 401

style eotw_extra_fourth_handwriting is default:
    font gui.text_font
    size 29
    color "#263B45"
    outlines []
    xpos 707
    xsize 510
    line_spacing 15
    slow_cps False

init offset = 0

# ============================================================================
# 第 73 节 | 纪明烛外传第五天：确认记录、返校试探与重新认识程溯。
# 本场显式调用；姿势原位淡化，尺寸沿用正文初遇。
# ============================================================================
init offset = 10

# 注意到熟悉背影时，只有环境有一次很小的推近，不拿正面立绘代替背影。
# 开始交谈前恢复完整背景；没有master层缩放或持续循环。
transform eotw_extra_fifth_notice:
    eotw_rooms_bg
    ease 0.80 zoom 1.035

transform eotw_extra_fifth_ji:
    eotw_ji_intro_pose(1280)
    blur 0.0
    matrixcolor IdentityMatrix()

# 保留chengsu自身image定义中的1.11倍及偏移，只统一外层站位。
transform eotw_extra_fifth_cheng:
    eotw_ji_intro_pose(520)
    blur 0.0
    matrixcolor IdentityMatrix()

# 纪明烛视角的申请信息，只在她重新看自己手机时出现。
# 不照搬主线手机中的“纪明烛”，也不添加通过/已读等剧情没有的状态。
screen eotw_extra_fifth_friend():
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        frame:
            id "extra_fifth_friend_card"
            xpos 270
            ypos 560
            xsize 500
            padding (1, 1)
            background Solid("#496572B8")
            frame:
                xfill True
                padding (26, 22)
                background Solid("#F7FAFCF5")
                vbox:
                    spacing 14
                    text "好友申请":
                        font gui.interface_text_font
                        size 24
                        color "#607A88"
                        outlines []
                    add Solid("#C7D7DE") xsize 446 ysize 1
                    text "程溯":
                        id "extra_fifth_friend_name"
                        font gui.interface_text_font
                        size 34
                        color "#304F60"
                        outlines []

init offset = 0

# ============================================================================
# 第 74 节 | 纪明烛外传：天台独处、打听超忆症与走廊测试。
# 固定构图；走廊沿用正文同一事件的CG与差分，普通人物不叠在CG上。
# ============================================================================
init offset = 10

# 天台1980×1080：按高度铺满1920×1080，左右各裁30px。
# 与前场共用完整归零，防止默认cg缩放、旧镜头裁切或夜色矩阵残留。
transform eotw_extra_roof_cg:
    eotw_rooms_bg

# 教室仍是前场的正常人物大小。夜晚室内仅有很轻的冷色，不压暗眼睛。
transform eotw_extra_roof_ji:
    eotw_ji_intro_pose(1280)
    blur 0.0
    matrixcolor TintMatrix("#EFF0F7")

transform eotw_extra_roof_classmate:
    eotw_ji_intro_pose(520)
    blur 0.0
    matrixcolor TintMatrix("#EFF0F7")

# 只在走廊入口看见程溯；CG出现时由scene一并清除。
transform eotw_extra_roof_cheng:
    eotw_extra_fifth_cheng
    matrixcolor TintMatrix("#D7E2F0")

init offset = 0

# ============================================================================
# 第 75 节 | 纪明烛外传：藏起练习册、伪装笔记与楼梯口的备用纸条。
# 只在本场显式调用；铁柜/消防柜在现有画面之外，不捏造道具特写。
# ============================================================================
init offset = 10

transform eotw_extra_hide_quiet:
    eotw_rooms_bg
    ease 0.80 zoom 1.025

transform eotw_extra_hide_corridor_ji:
    eotw_ji_intro_pose(1280)
    blur 0.0
    matrixcolor TintMatrix("#D7E2F0")

# 只虚化当前背景。纸条移开时用rooms_bg恢复，不改master层状态。
transform eotw_extra_hide_paper_bg:
    eotw_rooms_bg
    blur 2.0
    matrixcolor BrightnessMatrix(-0.08)

# 一张从同一本笔记撕下的纸。两句只引用原文；stage由脚本推进，
# 不用计时器自动揭字，快进/回退/隐藏UI时与当前台词保持同步。
screen eotw_extra_hide_note(stage=0):
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        fixed:
            id "extra_hide_loose_page"
            xpos 510
            ypos 110
            xysize (900, 590)
            add Solid("#10151C60") xpos 10 ypos 12 xysize (900, 590)
            add Solid("#EDE7DA") xysize (900, 590)
            add Solid("#F7F1E6") xpos 4 ypos 4 xysize (892, 582)
            add Solid("#C7979260") xpos 80 ypos 24 xysize (1, 540)
            for row in range(10):
                add Solid("#AAB3B84D") xpos 38 ypos (78 + row * 48) xysize (828, 1)
            if stage >= 1:
                text "八月的最后一天，\n炼金术的秘典已经降临。":
                    id "extra_hide_note_first"
                    style "eotw_extra_hide_handwriting"
                    ypos 102
            if stage >= 2:
                text "为避开观测者，\n我将它们封印在教室前方的铁柜之中。":
                    id "extra_hide_note_second"
                    style "eotw_extra_hide_handwriting"
                    ypos 294

style eotw_extra_hide_handwriting is default:
    font gui.text_font
    size 34
    color "#263B45"
    outlines []
    xpos 114
    xsize 740
    line_spacing 14
    slow_cps False

init offset = 0

# ============================================================================
# 第 76 节 | 纪明烛外传：复习册的集体改口、新书与共同见证者。
# 仅本场显式调用；沿用正文同场站位与NPC，不替未证实的猜测制作事实闪回。
# ============================================================================
init offset = 10

# 取正文复习册场的1260站位；换姿势和表情不改变位置、大小或光线。
transform eotw_extra_books_ji:
    eotw_ji_intro_pose(1260)
    blur 0.0
    matrixcolor IdentityMatrix()

# 暂时从眼前同学转入她的推测，只有背景轻度失焦；老师接话时归零。
transform eotw_extra_books_inner_bg:
    eotw_rooms_bg
    blur 0.65
    matrixcolor SaturationMatrix(0.94) * BrightnessMatrix(-0.035)

# “为什么我还记得？”的一次微推，结束后静止；注意到程溯时恢复全景。
transform eotw_extra_books_isolated_bg:
    eotw_rooms_bg
    ease 0.85 zoom 1.025

init offset = 0

# ============================================================================
# 第 77 节 | 纪明烛外传：教务处核实与走廊上未说出的请求。
# 复用正文走廊转场与既有立绘基准；本场只增加一次看向登记表的轻微环境推近。
# ============================================================================
init offset = 10

# 无独立登记表CG，不凭空补写内容；保留办公室原图，下午回班时完整复位。
transform eotw_extra_anchor_office_focus:
    eotw_rooms_bg
    ease 0.70 zoom 1.025

init offset = 0

# ============================================================================
# 第 78 节 | 纪明烛外传：消失的藏书、两张纸条与夜间的记录。
# 沿用第75节散页及第72节笔记本版式；所有可读文字均来自本段原文。
# ============================================================================
init offset = 10

# 校内沿用前场1260/.75，不因这一次反应改变人物大小。
transform eotw_extra_empty_school_ji:
    eotw_extra_books_ji
    matrixcolor TintMatrix("#EFF0F7")

# 第一张是共同记忆者，第二张是藏书消失；每张从空白开始。
# stage随阅读推进，不用timer，不改任何全局剧情状态。
screen eotw_extra_empty_note(record="witness", stage=0):
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        use eotw_extra_hide_note(0)
        fixed:
            id "extra_empty_loose_page"
            xpos 510
            ypos 110
            xysize (900, 590)
            if stage >= 1:
                text ("九月的第一天，\n秘典已从众人的记忆中消失。" if record == "witness" else "九月的第一天，重访封印之地，\n秘典已不知所踪。"):
                    id "extra_empty_note_first"
                    style "eotw_extra_hide_handwriting"
                    ypos 102
            if stage >= 2:
                text ("名为‘溯’者仍记得旧日，\n尚未随众人遗忘。" if record == "witness" else "观测者若能夺走记忆，\n会不会也能抹去秘典降临的痕迹？"):
                    id "extra_empty_note_second"
                    style "eotw_extra_hide_handwriting"
                    ypos 294

# 家中同一本笔记：左页沿用不辨字句的旧笔迹，右页只展示被划掉的NPC。
# 后来改写成故事的内容没有逐字给出，所以只增加抽象笔迹，不补写新情报。
screen eotw_extra_empty_notebook(stage="crossed"):
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        use eotw_extra_fourth_note(0)
        fixed:
            id "extra_empty_notebook"
            xpos 330
            ypos 100
            xysize (1260, 630)
            for row in range(8):
                for segment in range(8):
                    add Solid("#74797385") xpos (83 + segment * 61) ypos (58 + row * 44 + (segment % 2)) xysize (39 + (row + segment) % 4 * 4, 3)
                    add Solid("#74797365") xpos (86 + segment * 61) ypos (63 + row * 44) xysize (31 + (row * 2 + segment) % 4 * 5, 2)
            text "{s}NPC{/s}":
                id "extra_empty_crossed_npc"
                style "eotw_extra_fourth_handwriting"
                size 36
                ypos 181
            if stage == "coded":
                fixed:
                    id "extra_empty_coded_ink"
                    xpos 707
                    ypos 322
                    xysize (510, 200)
                    for row in range(5):
                        for segment in range(7):
                            add Solid("#74797385") xpos (segment * 65) ypos (row * 44 + segment % 2) xysize (38 + (row + segment) % 4 * 4, 3)
                            add Solid("#74797365") xpos (3 + segment * 65) ypos (5 + row * 44) xysize (30 + (row * 2 + segment) % 4 * 5, 2)

init offset = 0

# ============================================================================
# 第 79 节 | 纪明烛外传：门边观察、水瓶验证与双手电引路。
# 门边机位始终固定。只补本段反向视角，不改变第31节主线的既有镜头。
# ============================================================================
init offset = 10

define eotw_extra_observer_lights_out = {"master": Dissolve(0.24), None: Pause(0.24)}
define eotw_extra_observer_beam_on = {"master": Dissolve(0.12), None: Pause(0.12)}
define eotw_extra_observer_door_open = {"master": Dissolve(0.38), None: Pause(0.38)}

init python:
    def eotw_extra_observer_view(second_phone=False, door=False):
        # 背景坐标保持不变。光仅恢复脚下地砖，不让窗和顶灯在熄灯后仍然发亮。
        room = Transform("images/bg/library_day.png", xysize=(1920, 1080),
            matrixcolor=TintMatrix("#889ab5"))
        layers = [
            (1920, 1080),
            (0, 0), Solid("#05080e", xysize=(1920, 1080)),
            (0, 0), AlphaMask(room, eotw_observer_pool(960, 730, 790, 340)),
        ]
        if second_phone:
            layers.extend([(0, 0), AlphaMask(room,
                eotw_observer_pool(520, 700, 1150, 650))])
        if door:
            # 门在观察者身旁：暖光从左下前景铺进大厅，不在远端画一个亮出口。
            warm_room = Transform("images/bg/library_day.png", xysize=(1920, 1080),
                matrixcolor=TintMatrix("#d9cfb6"))
            layers.extend([(0, 0), AlphaMask(warm_room,
                eotw_observer_pool(-750, 660, 2450, 1000))])
        return Composite(*layers)

image bg eotw_extra_observer_phone = eotw_extra_observer_view()
image bg eotw_extra_observer_two_phones = eotw_extra_observer_view(second_phone=True)
image bg eotw_extra_observer_door = eotw_extra_observer_view(second_phone=True, door=True)

# 远景直接引用同一张原图，避免常规半身立绘的内层 -128 偏移被继承。
# 仍用 chengsu 标签显示；回到门外时 scene 清场，再恢复常规立绘定义。
image eotw_extra_observer_cheng = "images/ch1/NPC/chengsu.png"

transform eotw_extra_observer_cheng_far(dark=True):
    anchor (0.5, 1.0)
    pos (1320, 905)
    offset (0, 0)
    zoom 0.2331
    rotate 0
    rotate_pad False
    alpha 1.0
    blur 0.0
    crop None
    mesh None
    shader None
    matrixcolor (TintMatrix("#8190aa") if dark else IdentityMatrix())

transform eotw_extra_observer_cheng_approach:
    eotw_extra_observer_cheng_far
    ease 1.80 xpos 1190 ypos 1080 zoom 0.333

transform eotw_extra_observer_cheng_arrived:
    eotw_extra_observer_cheng_far
    pos (1190, 1080)
    zoom 0.333

init offset = 0

# ============================================================================
# 第 80 节 | 纪明烛外传：第四份记录与停电后的校园传说。
# 只供本段显式调用；纸面沿用先前单页样式，Q版画面沿用第33节同场构图。
# ============================================================================
init offset = 10

define eotw_extra_record_ink = {"screens": Dissolve(0.16), None: Pause(0.16)}

transform eotw_extra_record_thought_bg:
    eotw_rooms_bg
    blur 0.6
    matrixcolor BrightnessMatrix(-0.03)

# stage跟随阅读推进，回退会还原当时的纸面；隐藏对话界面时也隐藏文字和纸。
screen eotw_extra_record_note(stage=0):
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        use eotw_extra_hide_note(0)
        fixed:
            id "extra_record_loose_page"
            xpos 510
            ypos 110
            xysize (900, 590)
            if stage >= 1:
                text "九月的第二天，\n名为‘溯’者踏入了无光的藏书塔。":
                    id "extra_record_note_first"
                    style "eotw_extra_hide_handwriting"
                    ypos 102
            if stage >= 2:
                text "另一双眼睛守着塔门。\n这一次，他循着微光走了出来。":
                    id "extra_record_note_second"
                    style "eotw_extra_hide_handwriting"
                    ypos 294

init offset = 0

# ============================================================================
# 第 81 节 | 纪明烛外传：夜间消息、曝光与未写完的记录。
# UI只展示已读到的信息，参数由剧情驱动；没有输入控件、计时器或自动发送。
# ============================================================================
init offset = 10

define eotw_extra_crisis_insert = {"master": Dissolve(0.26), "screens": Dissolve(0.26), None: Pause(0.26)}

transform eotw_extra_crisis_drowsy:
    eotw_rooms_bg
    ease 0.60 blur 1.6 matrixcolor BrightnessMatrix(-0.04)

transform eotw_extra_crisis_heavy:
    eotw_rooms_bg
    blur 1.6
    matrixcolor BrightnessMatrix(-0.04)
    ease 0.65 blur 3.6 matrixcolor BrightnessMatrix(-0.10)

transform eotw_extra_crisis_fall:
    eotw_rooms_bg
    zoom 1.035
    blur 3.6
    matrixcolor BrightnessMatrix(-0.10)
    ease 0.45 yoffset -12 blur 7.0 matrixcolor BrightnessMatrix(-0.20)

transform eotw_extra_crisis_page(fatigue=0):
    offset (0, 0)
    alpha 1.0
    blur (fatigue * 1.5)
    matrixcolor BrightnessMatrix(-0.05 * fatigue)

style eotw_extra_crisis_text is default:
    font gui.interface_text_font
    size 28
    color "#EDF0F8"
    outlines []
    line_spacing 9
    slow_cps False

style eotw_extra_crisis_muted is eotw_extra_crisis_text:
    size 23
    color "#B5BDCF"

# 沿用前文740×680手机特写比例；不显示原文未给出的钟点、头像或旧聊天内容。
screen eotw_extra_crisis_phone(stage="notice", notice=False):
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        fixed:
            id "extra_crisis_phone_body"
            add Solid("#090E2038")
            frame:
                id "extra_crisis_phone_panel"
                xpos 590
                ypos 82
                xysize (740, 680)
                padding (3, 3)
                background Solid("#9A91B4")
                frame:
                    xfill True
                    yfill True
                    padding (30, 24)
                    background Solid("#1C2133")
                    fixed:
                        text ("程溯" if stage in ("cheng", "sent", "unread") else "班级群" if stage == "video" else "沈照月"):
                            id "extra_crisis_contact"
                            style "eotw_extra_crisis_text"
                            size 34
                        add Solid("#62667C") ypos 64 xysize (674, 1)

                        if stage == "notice":
                            text "新消息" id "extra_crisis_notice_only" style "eotw_extra_crisis_muted" xalign 0.5 ypos 260
                        elif stage in ("cheng", "sent", "unread"):
                            # 切换到程溯时先不给内容；发出的中二原文未给出，以笔迹式短划代替。
                            if stage in ("sent", "unread"):
                                frame:
                                    id "extra_crisis_coded_message"
                                    xpos 140
                                    ypos 138
                                    xysize (534, 166)
                                    padding (24, 25)
                                    background Solid("#48516D")
                                    fixed:
                                        for row in range(3):
                                            for part in range(6):
                                                add Solid("#BBC2D9") xpos (part * 73) ypos (row * 37) xysize (47 + (row + part) % 3 * 6, 3)
                                if stage == "unread":
                                    text "未读" id "extra_crisis_unread" style "eotw_extra_crisis_muted" color "#D7BECA" xpos 578 ypos 328
                                else:
                                    text "已发送" id "extra_crisis_sent" style "eotw_extra_crisis_muted" xpos 578 ypos 328
                        elif stage == "video":
                            text "沈照月" id "extra_crisis_video_sender" style "eotw_extra_crisis_muted" ypos 102
                            frame:
                                id "extra_crisis_video_card"
                                ypos 148
                                xysize (530, 254)
                                padding (24, 22)
                                background Solid("#343B50")
                                fixed:
                                    # 静态消息卡不伪造视频帧，也没有可点击的播放操作。
                                    text "▶" style "eotw_extra_crisis_text" size 54 xalign 0.5 ypos 42
                                    text "视频" style "eotw_extra_crisis_muted" xalign 0.5 ypos 147
                        elif stage in ("truth", "wait_draft"):
                            frame:
                                id "extra_crisis_truth_message"
                                ypos 110
                                xsize 570
                                padding (24, 20)
                                background Solid("#343B50")
                                text "还是得跟大家说清楚。我去群里说一声，你也解释一下吧。" style "eotw_extra_crisis_text" xsize 522
                            if stage == "wait_draft":
                                use eotw_extra_crisis_draft
                        else:
                            frame:
                                id "extra_crisis_accusation"
                                ypos 100
                                xsize 570
                                padding (24, 18)
                                background Solid("#343B50")
                                text "你怎么把书都给藏起来了。" style "eotw_extra_crisis_text" xsize 522
                            if stage in ("apology", "reply"):
                                frame:
                                    id "extra_crisis_apology"
                                    xpos 104
                                    ypos 220
                                    xsize 570
                                    padding (24, 18)
                                    background Solid("#48516D")
                                    text "对不起，是我闹着玩的，给你们添麻烦了。" style "eotw_extra_crisis_text" xsize 522
                            if stage == "reply":
                                frame:
                                    id "extra_crisis_reply"
                                    ypos 382
                                    xsize 570
                                    padding (24, 18)
                                    background Solid("#343B50")
                                    text "没事，你跟大家说一声，把书还回去就好了。" style "eotw_extra_crisis_text" xsize 522
                            if stage == "draft":
                                use eotw_extra_crisis_draft
                        if notice:
                            frame:
                                id "extra_crisis_incoming_shen"
                                ypos 464
                                xysize (674, 128)
                                padding (24, 18)
                                background Solid("#444B61")
                                vbox:
                                    spacing 10
                                    text "沈照月" style "eotw_extra_crisis_text"
                                    text "新消息" style "eotw_extra_crisis_muted"

# 草稿的具体字句原文没有给出，短划不当作已发送气泡；所有控件均不可交互。
screen eotw_extra_crisis_draft():
    frame:
        id "extra_crisis_draft"
        ypos 475
        xysize (674, 130)
        padding (24, 18)
        background Solid("#292F43")
        fixed:
            text "草稿" style "eotw_extra_crisis_muted"
            for part in range(5):
                add Solid("#AAB2C7") xpos (part * 75) ypos 65 xysize (44 + part % 2 * 9, 3)

# 同一本展开的笔记：既有内容不补写新句子，当前行始终只有三小段，困倦后不再增加。
screen eotw_extra_crisis_note(fatigue=0):
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        fixed:
            id "extra_crisis_notebook_body"
            at eotw_extra_crisis_page(fatigue)
            use eotw_extra_fourth_note(0)
            fixed:
                xpos 330
                ypos 100
                xysize (1260, 630)
                for page_no in range(2):
                    for row in range(9 if page_no == 0 else 6):
                        for part in range(7):
                            add Solid("#727A7E85") xpos (83 + page_no * 631 + part * 65) ypos (60 + row * 44 + part % 2) xysize (35 + (row + part) % 4 * 5, 3)
                            add Solid("#727A7E65") xpos (85 + page_no * 631 + part * 65) ypos (65 + row * 44) xysize (25 + (row * 2 + part) % 4 * 4, 2)
                fixed:
                    id "extra_crisis_unfinished_line"
                    xpos 714
                    ypos 368
                    add Solid("#263B45") xysize (38, 3)
                    add Solid("#263B45") xpos 49 ypos 2 xysize (32, 3)
                    add Solid("#263B45") xpos 93 ypos 0 xysize (13, 3)

init offset = 0

# ============================================================================
# 第 82 节 | 纪明烛外传：轮回清晨与无法核对的笔记。
# 复用第69节的同一本笔记。日期没有新增钟点，醒来只清晰一次，不循环晃动。
# ============================================================================
init offset = 10

transform eotw_extra_loopnote_wake:
    eotw_rooms_girl_dawn
    blur 1.0
    ease 0.70 blur 0.0

# 沿用前文手机特写比例；只有原文确认的日期，不补时间、星期或闹钟设置。
screen eotw_extra_loopnote_date():
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        frame:
            id "extra_loopnote_date_panel"
            xpos 590
            ypos 82
            xysize (740, 680)
            padding (3, 3)
            background Solid("#9A91B4")
            frame:
                xfill True
                yfill True
                padding (30, 24)
                background Solid("#1C2133")
                text "9月2日":
                    id "extra_loopnote_date_text"
                    font gui.interface_text_font
                    size 66
                    color "#EDF0F8"
                    outlines []
                    align (0.5, 0.43)
                    slow_cps False

init offset = 0

# ============================================================================
# 第 83 节 | 纪明烛外传：天台迟疑、陌生的同学与家徽追问。
# 所有普通校服均无家徽。门口交谈固定构图，只在原文走近时移动程溯一次。
# ============================================================================
init offset = 10

# 1920×1080原图的书架局部，范围完全在源图内；不是入馆或旧轮回的回放。
image bg eotw_extra_loopencounter_shelves = Transform("images/bg/library_day.png",
    crop=(790, 130, 1120, 630), xysize=(1920, 1080))

transform eotw_extra_loopencounter_cheng_wait:
    eotw_extra_fifth_cheng
    xpos eotw_dialogue_x(455)

transform eotw_extra_loopencounter_cheng_step:
    eotw_extra_loopencounter_cheng_wait
    ease 0.65 xpos eotw_dialogue_x(520)

# 仅略收弱陪衬人物，瞳孔、身体大小和站位保持不变。
transform eotw_extra_loopencounter_cheng_listen:
    eotw_extra_fifth_cheng
    matrixcolor SaturationMatrix(0.94) * BrightnessMatrix(-0.035)

init offset = 0

# ============================================================================
# 第 84 节 | 纪明烛外传9月3日清晨：收到WNRE纸条。
# 纸色沿用正文同一张纸；仅接收者近看时出现，不添加日期、署名或其他信息。
# ============================================================================
init offset = 10

screen eotw_extra_day3_note():
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        frame:
            xpos 690
            ypos 292
            xysize (560, 280)
            padding (0, 0)
            background Solid("#252A3440")
        frame:
            id "extra_day3_note_paper"
            xpos 680
            ypos 280
            xysize (560, 280)
            padding (28, 28)
            background Solid("#F4F0E8")
            text "WNRE":
                id "extra_day3_note_text"
                align (0.5, 0.5)
                size 80
                color "#303844"
                outlines []
                font gui.interface_text_font
                slow_cps False

init offset = 0

# ============================================================================
# 第 85 节 | 纪明烛外传9月3日天台：困倦、失焦与楼梯黑场。
# 仅本场显式使用：改变背景而不改变camera/master，字幕和菜单保持清晰。
# ============================================================================
init offset = 10

define eotw_extra_collapse_blackout = {"master": Dissolve(0.50), None: Pause(0.50)}

# 随每句推进的固定档位，不因读字久而循环眨眼或持续加重。
transform eotw_extra_collapse_bg(stage=1):
    eotw_rooms_bg
    zoom (1.025 if stage >= 3 else 1.0)
    blur ([0.0, 1.4, 2.4, 3.6, 6.0, 9.0][stage])
    matrixcolor SaturationMatrix([1.0, 0.96, 0.92, 0.88, 0.82, 0.72][stage]) * BrightnessMatrix([0.0, -0.03, -0.055, -0.08, -0.12, -0.22][stage])

# 抓栏杆时的一次轻晃，放大留白后垂直6像素，0.32秒内回原位。
# 既不旋转也不模拟滚落；固定终点由紧接的show显式接管。
transform eotw_extra_collapse_sway:
    eotw_extra_collapse_bg(3)
    easeout 0.12 yoffset 6
    easein 0.20 yoffset 0

init offset = 0

# ============================================================================
# 第 86 节 | 纪明烛外传再次9月3日：惊醒与“出来”纸条。
# 纸条沿用第84节的接收者近景，新增screen不改变正文或旧WNRE纸条。
# ============================================================================
init offset = 10

transform eotw_extra_reintro_wake:
    eotw_rooms_girl_dawn
    blur 2.4
    ease 0.55 blur 0.0

screen eotw_extra_reintro_note():
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        frame:
            xpos 690
            ypos 292
            xysize (560, 280)
            padding (0, 0)
            background Solid("#252A3440")
        frame:
            id "extra_reintro_note_paper"
            xpos 680
            ypos 280
            xysize (560, 280)
            padding (28, 28)
            background Solid("#F4F0E8")
            text "出来":
                id "extra_reintro_note_text"
                align (0.5, 0.5)
                size 80
                color "#303844"
                outlines []
                font gui.interface_text_font
                slow_cps False

init offset = 0

# ============================================================================
# 第 87 节 | 纪明烛外传琴房：空琴凳、夕照与琴面上的双手。
# 仅原画运行时裁切；不修改植物、琴盖、琴键或双手，不增加动画。
# music_day = 3510x2482; 0903ming5 = 2727x1523.
# 过门沿用 eotw_extra_first_* 过渡；音频由本场脚本控制。
# ============================================================================
init offset = 10

# 空琴键与无人琴凳同时入画。源图2:1裁切等比放至1920x960；
# 下方120像素使用暗底，位于对白框内，不拉伸或伪造原图边缘。
image bg eotw_extra_piano_empty = Composite(
    (1920, 1080),
    (0, 0), Solid("#17151B"),
    (0, 0), Transform("images/bg/music_day.png",
        crop=(1840, 1680, 1600, 800), xysize=(1920, 960)))

# 偏右构图避开左前景大盆栽；保留原画右侧绿植和打开的琴盖。
# 因此不可用它证明绿植消失或琴盖合拢。
image bg eotw_extra_piano_warm = Transform("images/bg/music_day.png",
    crop=(1320, 700, 2176, 1224), xysize=(1920, 1080))

# 双手均来自同一原CG；手部位于y802对白框上沿之前。
# 原裁切30:13等比放至1920x832，下方248像素暗底落在对白区域。
# 此镜头只用于已经坐下演奏后的29-30句，不提前表现坐下或消失的手。
image cg eotw_extra_piano_hands = Composite(
    (1920, 1080),
    (0, 0), Solid("#17151B"),
    (0, 0), Transform("images/cg/main/0903ming5.png",
        crop=(550, 850, 1500, 650), xysize=(1920, 832)))

# 原背景的无人窗景；不合成天空，也不改变窗外事实。
image bg eotw_extra_piano_window = Transform("images/bg/music_day.png",
    crop=(2590, 80, 912, 513), xysize=(1920, 1080))

# 暖色只适用于琴房内尚未坐下的站姿，保留原有高光与稳定姿态。
transform eotw_extra_piano_ji:
    eotw_extra_fifth_ji
    matrixcolor TintMatrix("#FFF2E7")

init offset = 0

# ============================================================================
# 第 88 节 | 纪明烛外传9月4日午休：记录、四张旧纸与留给后来的自己的小纸条。
# 四张旧纸保留原尺寸和折线；纸面只呈现正文已读到的原文。
# ============================================================================
init offset = 10

define eotw_extra_oldnotes_lines = (
    "8月31日：程溯说晚上发过化学复习册，第二天整批不见了，其他人却说没发过。",
    "9月1日：程溯说图书馆停电，里面的路走不出去，最后是班主任来接人。",
    "9月2日：程溯经历了两次周二，记忆都在。日期到下一天，写WNRE。",
    "9月3日：我看见琴房内外的光线不同。夜里关了体育场的灯，湖中满月还在。",
    "9月4日：班主任说周一晚上没去过图书馆。")

define eotw_extra_oldnotes_fragments = (
    "八月的最后一天，炼金术的秘典已经降临。为避开观测者，我将它们封印在教室前方的铁柜之中。",
    "九月的第一天，秘典已从众人的记忆中消失。名为‘溯’者仍记得旧日，尚未随众人遗忘。",
    "九月的第一天，重访封印之地，秘典已不知所踪。",
    "名为‘溯’者踏入了无光的藏书塔。另一双眼睛守着塔门。这一次，他循着微光走了出来。")

define eotw_extra_oldnotes_message = "若后来者已读不懂这些秘语，去寻名为‘溯’者。他会替你记得。"

# 只改变当前背景，纸面和对白不受虚化；不动camera或master层。
transform eotw_extra_oldnotes_paper_bg:
    eotw_rooms_bg
    blur 1.6
    matrixcolor BrightnessMatrix(-0.055)

transform eotw_extra_oldnotes_low_bg:
    eotw_rooms_bg
    matrixcolor SaturationMatrix(0.90) * BrightnessMatrix(-0.035)

transform eotw_extra_oldnotes_place(px, py, scale=1.0):
    anchor (0.0, 0.0)
    pos (px, py)
    offset (0, 0)
    zoom scale
    rotate 0
    rotate_pad False
    alpha 1.0

# 所有散页逻辑尺寸相同；小景只辨认数量/折线，阅读时单独放大同一张。
# 旧纸内容从被看到时起即固定；折叠状态不透出尚未读到的字。
screen eotw_extra_oldnotes_sheet(kind=-1, stage=5, folded=False, stain=False, creased=False):
    fixed:
        id ("extra_oldnotes_sheet_%d" % kind)
        xysize (900, 590)
        add Solid("#10151C50") xpos 10 ypos 12 xysize (900, 590)
        add Solid(("#B3B6B5", "#D9DBD8", "#BEC1BF", "#E5E6E2")[kind] if kind >= 0 else "#EDE7DA") xysize (900, 590)
        add Solid("#F1F2EF" if kind >= 0 else "#F7F1E6") xpos 4 ypos 4 xysize (892, 582)
        add Solid("#A7AFAD45" if kind >= 0 else "#C7979250") xpos 80 ypos 24 xysize (1, 540)
        for row in range(10):
            add Solid("#AAB3B84D") xpos 38 ypos (78 + row * 48) xysize (828, 1)
        if not folded:
            if kind == -1:
                for row in range(stage):
                    text eotw_extra_oldnotes_lines[row]:
                        id ("extra_oldnotes_record_%d" % row)
                        font gui.text_font
                        size 28
                        color "#263B45"
                        outlines []
                        xpos 114
                        ypos (36 + row * 103)
                        xsize 740
                        line_spacing 6
                        slow_cps False
            else:
                text eotw_extra_oldnotes_fragments[kind]:
                    id ("extra_oldnotes_fragment_%d" % kind)
                    font gui.text_font
                    size 36
                    color "#36404B"
                    outlines []
                    xpos 114
                    ypos 108
                    xsize 682
                    line_spacing 12
                    slow_cps False
        # 五张纸共用折线位置；折线不在读字时闪烁或移动。
        if folded or kind >= 0 or stain or creased:
            add Solid("#8C949230" if kind >= 0 else "#A6967D30") xpos 449 ypos 8 xysize (2, 574)
            add Solid("#8C949230" if kind >= 0 else "#A6967D30") xpos 8 ypos 294 xysize (884, 2)
            add Solid("#FFFFFF25") xpos 452 ypos 8 xysize (2, 574)
        if stain:
            # 小面积墨晕只在眼泪落纸之后出现，不遮字，不暗示内容被抹除。
            text "●" font gui.text_font size 22 color "#41536924" outlines [] xpos 746 ypos 518
            text "●" font gui.text_font size 14 color "#4153691C" outlines [] xpos 758 ypos 522

screen eotw_extra_oldnotes_papers(mode="record", stage=0, selected=0, stain=False):
    zorder -1
    modal False
    if not extra_ui_hidden and not _windows_hidden:
        if mode == "record":
            fixed:
                at eotw_extra_oldnotes_place(510, 110)
                xysize (900, 590)
                use eotw_extra_oldnotes_sheet(-1, stage, stain=stain)
        elif mode == "folded":
            for index, point in enumerate(((448, 122), (1020, 145), (472, 422), (998, 407))):
                fixed:
                    at eotw_extra_oldnotes_place(point[0], point[1], 0.45)
                    xysize (900, 590)
                    use eotw_extra_oldnotes_sheet(index, folded=True)
        elif mode == "old":
            fixed:
                at eotw_extra_oldnotes_place(510, 110)
                xysize (900, 590)
                use eotw_extra_oldnotes_sheet(selected)
        elif mode == "compare":
            # 四旧一新，尺寸和折线完全一致。新的这张也已在第9句折好。
            for index, point in enumerate(((280, 120), (750, 136), (1220, 116), (515, 424), (985, 416))):
                fixed:
                    at eotw_extra_oldnotes_place(point[0], point[1], 0.46)
                    xysize (900, 590)
                    use eotw_extra_oldnotes_sheet(index if index < 4 else -1, creased=True)
        elif mode == "message":
            # 仅在写下这句话时显式调用；前面的旧纸、折纸和对照镜头不使用它。
            fixed:
                at eotw_extra_oldnotes_place(570, 238)
                xysize (780, 330)
                add Solid("#10151C50") xpos 10 ypos 12 xysize (780, 330)
                add Solid("#C5C9C7") xysize (780, 330)
                add Solid("#F6F7F4") xpos 3 ypos 3 xysize (774, 324)
                text eotw_extra_oldnotes_message:
                    id "extra_oldnotes_message"
                    font gui.text_font
                    size 36
                    color "#36404B"
                    outlines []
                    xpos 56
                    ypos 72
                    xsize 668
                    line_spacing 12
                    slow_cps False

init offset = 0
