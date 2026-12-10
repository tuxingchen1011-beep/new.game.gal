# -*- coding: utf-8 -*-

# =========================
# 纪明烛番外：无须解锁可直接游玩
# 背景：黑色
# =========================

# 视角“我”=纪明烛
define ming_me = Character("我")

# ---- 站位（沿用你之前的 1920x1080 思路；如果你已有 pose_center，可删这一段）----
transform pose_center:
    zoom 0.75
    xanchor 0.5
    xpos 960
    yanchor 0.08
    yalign 0.0
    yoffset 50

# ---- 一点点“呼吸变浅”的感觉：轻微缩放/回弹（不循环，手动触发）----
transform breath_once:
    linear 0.12 zoom 0.765
    linear 0.12 zoom 0.75

# ---- 轻微“摇头/烦躁”位移 ----
transform micro_shake:
    linear 0.03 xoffset -6
    linear 0.03 xoffset 6
    linear 0.03 xoffset -4
    linear 0.03 xoffset 4
    linear 0.03 xoffset 0

# =========================
# 纪明烛立绘（按你给的文件名）
# 路径假设：game/images/ch/xxxx.png
# =========================
image ming surprised  = "images/ch/ming_touch_surprised_o.png"
image ming sad        = "images/ch/ming_touch_sad.png"
image ming sad2       = "images/ch/ming_touch_sad_2.png"
image ming annoyed    = "images/ch/ming_touch_annoyed.png"
image ming annoyed2   = "images/ch/ming_touch_annoyed_2.png"
image ming nervous    = "images/ch/ming_touch_nervous_teeth.png"
image ming nervous2   = "images/ch/ming_touch_nervous_teeth_2.png"
image ming pained     = "images/ch/ming_touch_pained_closedeyes.png"
image ming pained2    = "images/ch/ming_touch_pained_closedeyes_2.png"
image ming talk       = "images/ch/ming_touch_talk_o.png"
image ming talk2      = "images/ch/ming_cross_talk_o.png"
image ming cold       = "images/ch/ming_cross_smirk.png"
image ming cold2      = "images/ch/ming_cross_smirk_2.png"
image ming confirm    = "images/ch/ming_cross_annoyed.png"
image ming fear       = "images/ch/ming_cross_teary_grit.png"

# =========================
# 番外入口 label（你在UI里 Call("extra_ming_intro") 就能进）
# =========================
label extra_ming_intro:

    scene black
    with fade

    # 旁白：夏日蝉鸣；画面淡入，室内昏黄光线
    "暑假。"

    # 我：按着太阳穴，皱眉，呼吸变浅
    show ming pained at pose_center
    with dissolve
    show ming pained at breath_once
    ming_me "这段时间，我总被一个念头像针一样扎着……"

    # 我：盯着空处发呆，像在回忆，却抓不住
    show ming sad at pose_center
    with dissolve
    ming_me "我好像忘掉了什么——不，是忘掉了某个人。"

    # 我：摇头，试图强迫自己想起来
    show ming annoyed2 at pose_center
    with dissolve
    show ming annoyed2 at micro_shake
    ming_me "这不是普通的“想不起来”。"

    # 我：指尖悬在额前，停住
    show ming nervous at pose_center
    with dissolve
    ming_me "那种空缺更像是……有人把一段记忆从我脑子里整块挖走。"

    # 我：苦笑一下，目光发冷
    show ming cold at pose_center
    with dissolve
    ming_me "更可怕的是，边缘还被磨得很圆润，让你几乎找不到撕裂的痕迹。"

    # 我：深吸一口气，像给自己下命令
    show ming confirm at pose_center
    with dissolve
    ming_me "但我一直相信，世界上没有无缘无故的结果。"

    # 我：抬起手比划“缺口”的形状
    show ming talk at pose_center
    with dissolve
    ming_me "既然缺了一块，就一定有原因。"

    # 我：把视线压低，语气更坚定
    show ming talk2 at pose_center
    with dissolve
    ming_me "既然有人能让我忘，那就一定能留下别的破绽。"

    # 我：转身拿起包/笔记本，迈步
    show ming annoyed at pose_center
    with dissolve
    ming_me "所以……我开始调查。"

    # 旁白：转场：楼道。金属栏杆反光，安静得过分
    scene black
    with fade
    "最开始出现的异常很小，小到像错觉。"

    # 我：弯腰去捡掉落物，手下意识扶住栏杆
    show ming sad2 at pose_center
    with dissolve
    ming_me "有一次我弯腰捡东西，手就那么搭上去了。"

    # 我：指尖用力的一瞬间，瞳孔骤缩
    show ming surprised at pose_center
    with dissolve
    with vpunch
    ming_me "——指甲像嵌进了金属里。"

    # 我：把手举到眼前，怀疑地看着自己的指甲
    show ming nervous2 at pose_center
    with dissolve
    ming_me "不夸张，就是一道极细微的凹痕……像针尖压在铝皮上的印子。"

    # 我：愣住两秒，尴尬地咽了下口水
    show ming annoyed at pose_center
    with dissolve
    ming_me "第一反应：我使劲太狠了？"

    # 我：迅速低头去找凹痕，指尖沿着栏杆摸
    show ming pained2 at pose_center
    with dissolve
    ming_me "可我想确认那道痕迹时……"

    # 我：停住，手指僵在半空
    show ming surprised at pose_center
    with dissolve
    ming_me "怎么也找不到了。"

    # 旁白：栏杆光滑如新，反光干净得刺眼
    "像什么都没发生过。"

    # 我：皱眉，盯着栏杆不眨眼
    show ming confirm at pose_center
    with dissolve
    ming_me "……我不信。"

    # 我：再次把指甲按上去，刻意对准同一位置
    show ming nervous at pose_center
    with dissolve
    ming_me "我又按了一次。"

    # 我：用同样角度、同样力度，像做实验
    show ming talk2 at pose_center
    with dissolve
    ming_me "同样的位置，同样的角度，同样的力度。"

    # 旁白：极细的凹痕再次出现，精准得像刻出来的
    "凹痕出现了。"

    # 我：猛地移开手，立刻低头寻找
    show ming surprised at pose_center
    with dissolve
    with hpunch
    ming_me "我移开手——再看。"

    # 我：呼吸停了一拍，手心发冷
    show ming fear at pose_center
    with dissolve
    ming_me "又消失了。"

    # 我：笑了一下，却笑不出来
    show ming cold2 at pose_center
    with dissolve
    ming_me "仿佛那一瞬间只是我的幻觉。"

    # 我：咬牙，换更“笨”的方式，绕到另一侧
    show ming annoyed2 at pose_center
    with dissolve
    ming_me "好，那我换个方法。"

    # 我：从栏杆另一边伸手过去，试图触到同一根金属
    show ming nervous2 at pose_center
    with dissolve
    ming_me "我从另一边伸手，想用指甲碰到同一处。"

    # 我：指尖停在空中，反复探，像摸到空气墙
    show ming surprised at pose_center
    with dissolve
    ming_me "……碰不到。"

    # 我：手指用力往前推，额头冒汗
    show ming pained at pose_center
    with dissolve
    show ming pained at micro_shake
    ming_me "那边像贴着一层极薄、透明的膜。"

    # 我：盯着“空无一物”的距离，声音发哑
    show ming sad at pose_center
    with dissolve
    ming_me "不是玻璃，也不是灰尘。"

    # 我：缓慢收回手，指尖微微颤抖
    show ming nervous at pose_center
    with dissolve
    ming_me "是一种没有质地的阻隔……"

    # 我：抬眼对准栏杆，像在测量
    show ming talk at pose_center
    with dissolve
    ming_me "你能看见它，能估算距离——"

    # 我：指尖再次试探，永远差一点点
    show ming nervous2 at pose_center
    with dissolve
    ming_me "但永远差一点点。"

    # 旁白：镜头推近：看不见的边界线，像规则本身
    "像被某个无形的规则拦下。"

    # 我：后背一点点发凉，吞咽困难
    show ming fear at pose_center
    with dissolve
    pause 0.3
    ming_me "……"

    # 我：眼神从困惑变成恐惧，再变成确认
    show ming confirm at pose_center
    with dissolve
    ming_me "我明白了：问题不在栏杆，也不在我。"

    # 我：环顾楼道，像第一次看清周围
    show ming surprised at pose_center
    with dissolve
    ming_me "是这个世界的材质不对。"

    # 我：低声念出结论，语气冷得像判词
    show ming cold2 at pose_center
    with dissolve
    ming_me "这个世界……是假的。"

    # 旁白：转场：房间。笔记本摊开，笔尖停在纸上
    scene black
    with fade
    "他把结论写进了笔记里。"

    # 我：写字，停顿一下，笔尖压出重重的一点
    show ming talk2 at pose_center
    with dissolve
    ming_me "“结论：世界为伪。”"

    # 我：合上笔记本，抬头望向窗外
    show ming sad2 at pose_center
    with dissolve
    ming_me "接下来……我该怎么办？"

    return