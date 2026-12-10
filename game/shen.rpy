# -*- coding: utf-8 -*-

# ============================================================
# 沈照月个人线
# 入口：9月1日，选择接受“记忆也可能出错”
# 本路线独立于纪明烛外传，不调用 extra_story 相关标签。
# ============================================================

label shen_route_0901:

    # 沈线首场：接住选项前左沈右猫的站位，食堂才重新构图。
    # 表情按情绪节拍变化；只有两处猫猫轻弹，换身体只原地溶解。
    # [沈线配乐 1/4] 从本句开始，持续至下一处指定配乐。
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    $ bgm_if("audio/bgm/萨蒂《琐碎》三首.ogg", restart=True, loop=True)
    pro_name "也是，记忆这东西谁也说不准。"

    "沈照月怔了一下，绷着的肩膀松了下来。"

    shen_name "嗯。"

    show shen armholdangle_gentle_1 at eotw_registration_shen zorder 10
    with eotw_registration_expression
    shen_name "再想下去也想不出什么了……"

    shen_name "那就先歇一歇吧"

    pro_name "确实是。"

    # 回望教务处：暂时留空镜，不用失焦或闪回来暗示新的记忆。
    hide mao
    hide shen
    with eotw_lunch_pose
    "我又看了一眼教务处。"

    "发书那一幕还是记得清清楚楚，可再去问一遍，老师大概也只会给我看同一本登记册。"

    "算了，先去吃饭。"


    show mao chinpocket_curious_2 at eotw_lunch_corridor_mao zorder 15
    show shen armholdangle_relieved_1 at eotw_lunch_corridor_shen zorder 10
    with eotw_lunch_entrance
    mao_name "诶，这就不查啦？"

    "猫猫回头看了一眼教务处，还不肯走。"

    show shen armholdangle_confident_2 at eotw_lunch_corridor_shen
    with eotw_lunch_expression
    shen_name "先休息一会儿吧。"

    shen_name "以后有别的线索，我们再来。"

    mao_name "那好吧。"

    # 新叉腰姿势按前场基准放大1.06，只轻弹8px一次。
    show mao handsonhips_cheerful_1 at eotw_registration_excited
    with eotw_lunch_pose
    mao_name "那就先不查了，干饭干饭！"

    hide mao
    hide shen
    with eotw_lunch_pose
    "一路上猫猫还在念叨吃什么，我们跟着她下楼去了食堂。"

    # 空镜先交代食堂，再落到两位同伴；配乐延续到下一指定台词。
    window hide eotw_lunch_window_out
    scene bg cafeteria_day at eotw_lunch_redo_bg
    with eotw_lunch_scene
    window show eotw_lunch_window_in
    window auto
    "食堂已经坐满了人，我们绕了一圈才找到三个挨着的空位。"

    "猫猫惦记的鸡腿也卖光了。"

    show mao leanforward_angry_1 at eotw_lunch_table_mao zorder 15
    show shen armholdangle_confident_2 at eotw_lunch_table_shen zorder 10
    with eotw_lunch_entrance
    mao_name "又没了！早知道不去调查了，我的鸡腿啊。"

    pro_name "合着查了半天，还没你那预制菜鸡腿重要？"

    show shen armholdangle_relieved_1 at eotw_lunch_table_shen
    with eotw_lunch_expression
    shen_name "好啦，今天还有卤肉饭，先吃吧。"

    show mao chinpocket_confident_2 at eotw_lunch_table_mao
    with eotw_lunch_pose
    mao_name "卤肉饭也不赖。"

    "猫猫夹起一块卤肉塞进嘴里，很快又恢复了精神。"

    # 没有持物差分，递纸巾交给正文；不让整张立绘假装伸手。
    show shen armholdangle_confident_2 at eotw_lunch_table_shen
    with eotw_lunch_expression
    "沈照月抽出两张纸巾，一张递给猫猫，一张顺手放到我旁边。"

    shen_name "慢一点，没人和你抢。"

    show mao chinpocket_happy_2 at eotw_lunch_table_mao
    with eotw_lunch_expression
    mao_name "月妈最好了。"

    show mao chinpocket_happy_1 at eotw_lunch_table_mao
    with eotw_lunch_expression
    "听她们拌嘴，我也拿起筷子，暂时没再想教务处的事。"

    "身后有人喊了猫猫一声。"

    # 朱小悠加入：淡出双人镜头再淡入三人，不让人物横滑找位置。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    with eotw_zhu_lunch_reframe_out
    show mao chinpocket_happy_1 at eotw_zhu_lunch_mao zorder 15
    show zhu wavehip_teasing_1 at eotw_zhu_lunch_zhu zorder 12
    show shen armholdangle_confident_2 at eotw_zhu_lunch_shen zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    zhu_name "哟，猫猫！这次总算让我抓到了。"

    show mao chinpocket_happy_2 at eotw_zhu_lunch_mao
    with eotw_zhu_lunch_expression
    mao_name "小悠？你怎么才来？"

    show zhu wavehip_angry_1 at eotw_zhu_lunch_zhu
    with eotw_zhu_lunch_expression
    zhu_name "老师拖堂啊，好吃的都让你们抢光了。"

    zhu_name "那老登回回拖，好像多讲十分钟我们就能听懂一样。"

    # 坐下后收掉打招呼的手势，仍用稳定的上半身叙事构图。
    show zhu handonhip_angry_1 at eotw_zhu_lunch_zhu
    with eotw_zhu_lunch_pose
    "朱小悠把餐盘放到桌上，熟练地在猫猫旁边挤出一个位置。"

    zhu_name "而且今天也太热了吧。"

    "她扯了扯系在腰间的校服外套，满脸嫌弃。"

    zhu_name "咱们学校的校服太难看了，好想改造一下啊。"

    show mao chinpocket_curious_2 at eotw_zhu_lunch_mao
    with eotw_zhu_lunch_expression
    mao_name "你有什么点子吗？"

    show zhu handonhip_happy_1 at eotw_zhu_lunch_zhu
    with eotw_zhu_lunch_expression
    zhu_name "先把外套改小点吧，套上跟麻袋似的。"

    mao_name "难怪你不穿，直接系腰上了。"

    show zhu handonhip_confident_1 at eotw_zhu_lunch_zhu
    with eotw_zhu_lunch_expression
    zhu_name "怎么样，帅不帅？"

    show mao chinpocket_laugh_1 at eotw_zhu_lunch_mao
    with eotw_zhu_lunch_expression
    mao_name "哈哈，中二少女。"

    show shen armholdangle_relieved_1 at eotw_zhu_lunch_shen
    with eotw_zhu_lunch_expression
    shen_name "这样也挺好看的呀。"

    show zhu handonhip_happy_1 at eotw_zhu_lunch_zhu
    with eotw_zhu_lunch_expression
    zhu_name "不过月妈穿校服就很好看。"

    show shen armholdangle_surprised_3 at eotw_zhu_lunch_shen
    show mao chinpocket_happy_1 at eotw_zhu_lunch_mao
    with eotw_zhu_lunch_expression
    shen_name "诶诶？怎么突然说到我了？"

    zhu_name "真的啊。领口收拾得这么齐整，袖子卷起来也好看。"

    zhu_name "月妈，你是不是都晒不黑的？"

    show mao chinpocket_happy_2 at eotw_zhu_lunch_mao
    with eotw_zhu_lunch_expression
    mao_name "就是嘛，月妈这样穿就很可爱。"

    # 拉袖口时换成握前臂的正面姿势；后面一直留在这一组，不来回转身。
    show shen armholdfront_apologetic_1 at eotw_zhu_lunch_shen
    with eotw_zhu_lunch_pose
    "沈照月拉了拉袖口，耳根都红了。"

    show shen armholdfront_speaking_1 at eotw_zhu_lunch_shen
    with eotw_zhu_lunch_expression
    shen_name "校服不都是这样穿的吗……"

    zhu_name "才不是。衣服还是要看谁穿。"

    zhu_name "月妈这么可爱，喜欢她的人肯定特别多。"

    show shen armholdangle_laugh_1 at eotw_zhu_lunch_shen
    with eotw_zhu_lunch_expression
    shen_name "你们别拿我开玩笑了。"

    zhu_name "你看，又没说我说错了。"

    show mao chinpocket_curious_2 at eotw_zhu_lunch_mao
    with eotw_zhu_lunch_expression
    mao_name "说起来，月妈喜欢什么样的人？"

    show shen armholdfront_curious_1 at eotw_zhu_lunch_shen
    with eotw_zhu_lunch_expression
    shen_name "啊？"

    show shen armholdfront_worried_1 at eotw_zhu_lunch_shen
    with eotw_zhu_lunch_expression
    "沈照月看了看猫猫，又看了看朱小悠，没敢接话。"

    show mao chinpocket_confident_2 at eotw_zhu_lunch_mao
    with eotw_zhu_lunch_expression
    mao_name "就是随便问问嘛。"

    zhu_name "你喜欢高的？还是成绩好的？还是长得帅的？"

    show zhu handonhip_confident_1 at eotw_zhu_lunch_zhu
    with eotw_zhu_lunch_expression
    zhu_name "我先说好，我喜欢帅的！"

    show zhu handonhip_happy_1 at eotw_zhu_lunch_zhu
    with eotw_zhu_lunch_expression
    zhu_name "月妈你看我都自爆了，你也讲讲嘛~~"

    # 起哄之后留给沈照月一个稍近的单人镜头。只是认真回答，灯光不转阴暗。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide zhu
    hide shen
    with eotw_zhu_lunch_reframe_out
    show shen armholdfront_speaking_2 at eotw_classlunch_pose(1120, 1.12) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    shen_name "嗯……"

    "她拨了拨餐盘里的青菜，隔了一会儿才说。"

    show shen armholdfront_speaking_1 at eotw_classlunch_pose(1120, 1.12)
    with eotw_zhu_lunch_expression
    shen_name "脾气好一点的吧。"

    mao_name "就这？"

    shen_name "嗯。"

    show shen armholdfront_speaking_4 at eotw_classlunch_pose(1120, 1.12)
    with eotw_zhu_lunch_expression
    shen_name "能好好说话，不会因为一点小事就生气，这样就很好了。"

    # 回到午饭桌边，接住朱小悠的回应，音乐随谈笑恢复。
    window hide eotw_zhu_lunch_window_out
    hide shen
    with eotw_zhu_lunch_reframe_out
    show mao chinpocket_curious_2 at eotw_zhu_lunch_mao zorder 15
    show zhu handonhip_happy_1 at eotw_zhu_lunch_zhu zorder 12
    show shen armholdfront_gentle_1 at eotw_zhu_lunch_shen zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    zhu_name "听着没什么要求，真找起来还挺难。"

    show shen armholdfront_speaking_1 at eotw_zhu_lunch_shen
    with eotw_zhu_lunch_expression
    shen_name "是啊，也不是谁都能做到的。"

    show mao chinpocket_happy_2 at eotw_zhu_lunch_excited
    show shen armholdfront_gentle_1 at eotw_zhu_lunch_shen
    with eotw_zhu_lunch_expression
    mao_name "没关系，以后我帮你把关！"

    # 下一句显式恢复猫猫静态基准，快进也不会把轻弹带到后场。
    show mao chinpocket_happy_1 at eotw_zhu_lunch_mao
    show shen armholdfront_laugh_1 at eotw_zhu_lunch_shen
    with eotw_zhu_lunch_expression
    shen_name "最不让人放心的就是你吧。"

    show mao chinpocket_laugh_1 at eotw_zhu_lunch_mao
    show zhu handonhip_laugh_1 at eotw_zhu_lunch_zhu
    with eotw_zhu_lunch_expression
    "猫猫自己先笑了，我也没忍住。"

    hide mao
    hide zhu
    hide shen
    with eotw_zhu_lunch_pose
    "吃完饭，朱小悠回了自己班。我们也赶在午休结束的铃声里回了教室。"

    # 本次演出止于午饭结束；后面的晚自习正文和分支保持原样。

    window auto


    # 沈线掌机小场：晚自习空镜，接住午饭末尾的日期与音乐。
    window hide eotw_lunch_window_out
    scene bg classroom_night at eotw_lunch_redo_bg
    with eotw_lunch_scene
    window show eotw_lunch_window_in
    window auto
    "下午几节课上完，又到了晚自习。"

    "老师没来，前排渐渐聊了起来，后排已经趴倒了一片。"

    show mao chinpocket_speaking_1 at eotw_classroom_care_mao zorder 15
    with eotw_lunch_entrance
    mao_name "憨子，帮我看一下门口。"

    pro_name "你又准备干什么？"

    # 抽屉和掌机的动作由旁白交代；此时先看她藏不住的得意。
    show mao chinpocket_confident_2 at eotw_classroom_care_mao
    with eotw_classroom_care_expression
    "猫猫从抽屉里摸出一台旧掌机，往桌上一放。"

    pro_name "这东西带进来，被老师看见还得了？"

    mao_name "这是月妈的。"

    pro_name "啊？"

    # “月妈的”说完才揭示沈的停笔反应，留一点被供出来的停顿。
    show shen armholdangle_attentive_1 at eotw_classroom_care_shen zorder 10
    with eotw_lunch_entrance
    "沈照月手里的笔停在半空。"

    "她抬眼看向猫猫。"

    show shen armholdangle_apologetic_1 at eotw_classroom_care_shen
    with eotw_classroom_care_expression
    shen_name "你怎么这么快就把我供出来了？"

    mao_name "憨子是自己人，没事的。"

    show mao chinpocket_speaking_1 at eotw_classroom_care_mao
    with eotw_classroom_care_expression
    mao_name "而且这游戏也太难了，我研究半天都没打过第一关。"

    show shen armholdangle_questioning_2 at eotw_classroom_care_shen
    with eotw_classroom_care_expression
    shen_name "你一直在研究这个？"

    mao_name "是啊，超级难打。"

    show shen armholdangle_thoughtful_1 at eotw_classroom_care_shen
    with eotw_classroom_care_expression
    "沈照月叹了口气，没再拦她。"

    # 低头重来时切到猫猫前倾；没有操作CG，游戏本身留在画外。
    show mao leanforward_annoyed_2 at eotw_classroom_care_mao
    with eotw_classroom_care_pose

    "猫猫赶紧低头，重新进了刚才那一关。"

    "屏幕里的角色冲向怪物，不到十秒便再次倒在地上。"

    show mao leanforward_angry_1 at eotw_classroom_care_mao
    with eotw_classroom_care_expression

    mao_name "这怪开挂了？为什么每次都能打到我？"

    show shen armholdangle_confident_2 at eotw_classroom_care_shen
    with eotw_classroom_care_expression
    shen_name "你冲早了。"

    show mao leanforward_curious_1 at eotw_classroom_care_mao
    with eotw_classroom_care_expression
    mao_name "那我要什么时候冲？"

    shen_name "等它出完招，抓后摇。"

    mao_name "什么后摇？"

    show shen armholdangle_questioning_2 at eotw_classroom_care_shen
    with eotw_classroom_care_expression
    shen_name "……给我吧。"

    # 接掌机后换头肩近景，握前臂的旧手势不进入操作镜头。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    with eotw_zhu_lunch_reframe_out

    show shen armholdangle_attentive_1 zorder 10:
        eotw_classlunch_game_closeup(1180)
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "沈照月终于放下笔，从猫猫手里接过掌机。"

    "怪物挥下武器，角色向旁边一闪。紧接着踩来的几脚，也被她接连躲开。"

    "等怪物停手，她才按出一串攻击。"

    "不到五分钟，刚才追着猫猫满地图跑的怪物就倒了，角色的血条还是满的。"

    # 两人凑近观看：切成同等大小的双人近景，不把立绘滑到一起。
    window hide eotw_zhu_lunch_window_out
    hide shen
    with eotw_zhu_lunch_reframe_out
    show mao leanforward_curious_1 zorder 15:
        eotw_classlunch_game_closeup(520)
    show shen armholdangle_attentive_1 zorder 10:
        eotw_classlunch_game_closeup(1400)
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "猫猫凑近了些，我也跟着看过去。"

    # 猫猫得意地夸别人，只轻弹5px一次；沈仍停在通关后的专注表情。

    show mao leanforward_confident_2 zorder 15:
        eotw_classlunch_game_closeup(520)
        pause 0.04
        easeout 0.12 yoffset -75
        easein 0.20 yoffset -70
    with eotw_classroom_care_expression
    mao_name "看见没！这就是月妈的真正实力！"

    show mao leanforward_confident_2 zorder 15:
        eotw_classlunch_game_closeup(520)
    pro_name "你刚才闪哪去了？我眼睛都没跟上……"

    show shen armholdangle_surprised_3 zorder 10:
        eotw_classlunch_game_closeup(1400)
    with eotw_classroom_care_expression
    "沈照月抬起头，看见我们都凑在旁边，手指停在了按键上。"

    show shen armholdangle_awkward_2 zorder 10:
        eotw_classlunch_game_closeup(1400)
    with eotw_classroom_care_expression

    shen_name "只是以前玩得比较多。"

    mao_name "这个boss好强的，月妈一次过。"

    shen_name "这才第一关……我当时也在这里卡了好久。"

    show mao leanforward_angry_1 zorder 15:
        eotw_classlunch_game_closeup(520)
    with eotw_classroom_care_expression
    mao_name "诶诶诶！才第一关吗！这游戏好难！"

    show shen armholdangle_gentle_1 zorder 10:
        eotw_classlunch_game_closeup(1400)
    with eotw_classroom_care_expression
    shen_name "我刚开始也打不过的。"

    show mao leanforward_triumphant_2 zorder 15:
        eotw_classlunch_game_closeup(520)
    with eotw_classroom_care_expression
    mao_name "那我今天也得把第一关过了！"

    show mao leanforward_confident_1 zorder 15:
        eotw_classlunch_game_closeup(520)
    with eotw_classroom_care_expression
    pro_name "……这不是前两年很火的《黑马楼》吗？"

    pro_name "我记得是电脑上的，掌机也能玩？"

    show shen armholdangle_confident_2 zorder 10:
        eotw_classlunch_game_closeup(1400)
    with eotw_classroom_care_expression
    shen_name "我试着改装了一下，没想到跑得还挺顺。"

    # 视线落到机身：无准确道具图，展示动作与改装接口保留在画外。
    hide mao
    hide shen
    with eotw_classroom_care_empty

    "她把掌机翻过来给我看。"

    "外壳边缘已经磨花了，接口旁多出一块不像原装的零件。"

    pro_name "这是？"

    show shen armholdangle_confident_2 zorder 10:
        eotw_classlunch_game_closeup(1180)
    with eotw_lunch_entrance

    shen_name "原来的存储空间太小，我自己扩容了一下，然后又上了条内存。"

    pro_name "你还会改机器？"

    show shen armholdangle_relieved_1 zorder 10:
        eotw_classlunch_game_closeup(1180)
    with eotw_classroom_care_expression
    shen_name "谈不上会。"

    show shen armholdangle_gentle_1 zorder 10:
        eotw_classlunch_game_closeup(1180)
    with eotw_classroom_care_expression
    shen_name "照着论坛里的教程试的，弄坏过几次，才慢慢会了。"

    # 改装话题收住，回普通双人大小，顺接后文“我决定了！”的邀约。
    window hide eotw_zhu_lunch_window_out
    hide shen
    with eotw_zhu_lunch_reframe_out
    show mao chinpocket_confident_1 at eotw_classroom_care_mao zorder 15
    show shen armholdangle_gentle_1 at eotw_classroom_care_shen zorder 10
    with eotw_zhu_lunch_reframe_in

    window show eotw_zhu_lunch_window_in
    window auto
    "弄坏几次还能接着拆，我可没这个胆子。"

    # 至此结束本批；两人回到520/1400、常规大小，后续邀约保持原脚本。


    # 沈线周末邀约：承接掌机场的普通双人构图，宣言先由表情带出来。

    show mao chinpocket_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "我决定了！"

    pro_name "？"

    mao_name "周末去月妈家开黑！"

    mao_name "玩那个《查查荣耀》，我把小悠也叫上。"

    mao_name "正好四个人，直接组成无敌四排车队！"

    show shen armholdangle_surprised_3 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "去我家？"

    mao_name "对啊。"

    mao_name "月妈负责带飞，我负责活跃气氛，憨子负责研究战术。"

    mao_name "然后朱小悠嘛~~"

    mao_name "我们逆风的时候甩锅给她。"

    # 猫猫把人都安排好了，镜头才发现沈迟迟没有答应。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    with eotw_zhu_lunch_reframe_out

    show shen armholdangle_worried_1 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "猫猫连小悠的活都安排好了，沈照月却迟迟没接话。"

    show shen armholdangle_hesitant_1 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_classroom_care_expression
    shen_name "一下午都待在我家……不太方便吧。"

    mao_name "我们带吃的，保证不麻烦你。"

    shen_name "我的意思是……"

    # 只在原文移开视线时侧视；不在每句台词间来回换眼珠。
    show shen armholdangle_glance_worried_1 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_classroom_care_expression
    "她看了我一眼，又移开了视线。"

    "她把耳边的头发拢好，脸有点红。"

    "我这才反应过来。"

    pro_name "确实。"

    pro_name "我一个男生跑到女生家里待一下午，好像不太合适。"

    show shen armholdangle_glance_apologetic_1 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_classroom_care_expression
    shen_name "嗯……家里人或者邻居问起来，不太好解释。"

    pro_name "我知道。"

    # 猫猫插话把气氛拉回日常；重新同框，沈也恢复正向视线。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    with eotw_zhu_lunch_reframe_out
    show bg classroom_night at eotw_lunch_redo_bg
    show mao chinpocket_curious_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdangle_gentle_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto

    mao_name "有吗？不就是一起打游戏嘛。"

    pro_name "你一天到晚都往别人家里钻。"

    show mao chinpocket_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "这说明我很受欢迎。"

    shen_name "大家都已经放弃拦你了。"

    show shen armholdangle_relieved_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    show mao chinpocket_huff_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    "沈照月说完自己也笑了，猫猫还一脸不服气。"

    pro_name "要不这样。"

    pro_name "学校附近不是有一家开封菜吗？"

    pro_name "二楼最里面平时没什么人，找个位置坐呗。"

    pro_name "点点吃的，边吃边玩。"

    # 听见吃炸鸡的提案，前倾加一次5px轻弹；下一句固定住。
    show mao leanforward_confident_2 zorder 15:
        eotw_classlunch_pose(520, 1.0)
        pause 0.04
        easeout 0.12 yoffset (CH_DOWN - 5)
        easein 0.20 yoffset CH_DOWN
    with eotw_classroom_care_pose
    mao_name "好主意！"

    show mao leanforward_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    mao_name "一边吃炸鸡一边上分，这才是高三学生应有的周末生活！"

    pro_name "上分、高三，你到底是怎么把这两个词联系到一起的……"

    shen_name "在外面的话，确实方便一点。"

    show shen armholdangle_thoughtful_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "沈照月想了想，又看向猫猫。"

    # 接管安排时换正面动作，只在原位交叉淡化。
    show shen armholdfront_speaking_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_pose
    shen_name "不过，一下午都拿来打游戏啊？"

    show mao leanforward_curious_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "月妈，你怎么也开始说这种话了？"

    shen_name "都高三了，作业也总得写吧。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "别啊，好不容易凑那么多人一起周末开黑..."

    show shen armholdfront_speaking_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "没有。"

    shen_name "我的意思是吃完先开个学习会，写完再玩。"

    # 学习会的包袱落地：猫猫叉腰抗议，闭眼夸张口型只停这一拍。
    show mao handsonhips_protest_1 at eotw_classlunch_pose(520, 1.06) zorder 15
    with eotw_classroom_care_pose
    mao_name "惹啊！"

    show mao handsonhips_pout_2 at eotw_classlunch_pose(520, 1.06) zorder 15
    with eotw_classroom_care_expression
    "猫猫盯着沈照月，嘴都快撇到一边去了。"

    "不过，有游戏等着，她说不定真能把作业写完。"

    pro_name "我赞成。"

    shen_name "不会的题也带来，我们一起看看。"

    shen_name "写完就玩，不用学一下午。"

    show mao handsonhips_questioning_1 at eotw_classlunch_pose(520, 1.06) zorder 15
    with eotw_classroom_care_expression
    mao_name "那要学多久？"

    pro_name "至少两个小时吧。"

    show mao handsonhips_surprised_2 at eotw_classlunch_pose(520, 1.06) zorder 15
    with eotw_classroom_care_expression
    mao_name "两个小时？"

    show mao handsonhips_protest_2 at eotw_classlunch_pose(520, 1.06) zorder 15
    with eotw_classroom_care_expression
    mao_name "两个小时，我怕我人都没了……"

    show shen armholdfront_speaking_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "那这样好了。"

    shen_name "看你写多快，写完了就能玩。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_pose
    mao_name "也就是说，只要我写得够快，就能早点开黑？"

    pro_name "只要不乱写就行。"

    show mao leanforward_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "成交！"

    show shen armholdfront_speaking_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "不会的先空着，到时候一起看。"

    pro_name "理科不会的可以问我。"

    shen_name "语文和英语也可以一起整理。"

    show shen armholdfront_speaking_4 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "写完以后，我带你飞。"

    "猫猫一听“带你飞”，马上把手机拿了出来。"

    show mao leanforward_surprised_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "真的？"

    show shen armholdfront_speaking_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "嗯，我什么时候骗过你。"

    # “带你飞”让猫猫重新来劲，第二次也是最后一次轻弹。
    show mao leanforward_confident_2 zorder 15:
        eotw_classlunch_pose(520, 1.0)
        pause 0.04
        easeout 0.12 yoffset (CH_DOWN - 5)
        easein 0.20 yoffset CH_DOWN
    with eotw_classroom_care_expression
    mao_name "那还等什么，就这么决定了！"

    show mao leanforward_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    "她点开了和朱小悠的聊天。"

    mao_name "我现在就问小悠。"

    # 看聊天界面：人物让出画面，朱只以原文中的手机消息出现。
    hide mao
    hide shen
    show bg classroom_night:
        eotw_lunch_redo_bg
        blur 2.0
        matrixcolor BrightnessMatrix(-0.12)
    with eotw_classroom_care_empty

    "很快，她把聊天界面举到了我们面前。"

    zhu_name "学习会加开黑？"

    zhu_name "走！不要怂。"

    zhu_name "先说好，打坑了不准笑我。不会的题也不准说我笨。"

    pro_name "退路都想好了。"

    mao_name "很好，全员通过！"

    "下一秒，我的手机震动了一下。"

    "猫猫新建了一个四人群聊。"

    # 群名保留原来的centered显示方式，先收对白框，避免两套文字叠在一起。
    window hide eotw_zhu_lunch_window_out
    centered "超神，并且一次不（4）"

    # 看完群名再抬眼回到两人；全部背景效果在这里复原。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    with eotw_zhu_lunch_reframe_out
    show bg classroom_night at eotw_lunch_redo_bg
    show mao chinpocket_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdfront_gentle_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto

    pro_name "这又是什么鬼名字。"

    mao_name "提醒你们一下，这可是开黑群。"

    show shen armholdfront_speaking_4 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "后面这个（4）……还挺有创意。"

    show mao chinpocket_laugh_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "嘿嘿，我就说我是天才嘛。"

    show shen armholdfront_confident_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "沈照月抿着嘴笑起来，把掌机重新收进书包。"

    # 铃响后收住笑点。复用已有单次铃声，快进时不会启动。

    $ eotw_denial_bell()
    "放学的铃声很快响了起来。"

    # 收拾书包留在画外，以教室空镜结束；接下来才切走廊。
    hide mao
    hide shen
    with eotw_classroom_care_empty
    "四周的椅子响成一片，猫猫也开始往书包里塞东西。"

    # 本批结束：音效通道、背景和窗口复位，BGM继续承接后续走廊。
    $ eotw_empty_stop()

    window auto



    # 放学走廊：先留两句空镜，让朱的招呼成为入画的理由。
    window hide eotw_zhu_lunch_window_out
    scene bg corridor_night at eotw_lunch_redo_bg
    with eotw_lunch_scene
    window show eotw_zhu_lunch_window_in
    window auto
    "走廊里挤满了刚刚放学的学生。"

    "我们顺着人流往楼梯口走，没走多远，就看见朱小悠靠在栏杆旁边。"

    show zhu wavehip_cheerful_2 at eotw_classlunch_pose(1400, 1.0) zorder 12
    with eotw_classroom_care_pose
    zhu_name "在这在这。"

    show mao chinpocket_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_pose
    mao_name "小悠，群名怎么样？"

    show zhu wavehip_laugh_1 at eotw_classlunch_pose(1400, 1.0) zorder 12
    with eotw_classroom_care_expression
    zhu_name "谁起的，太傻了哈哈哈。"

    show mao chinpocket_huff_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "你居然质疑队长的起名天赋！"

    # 开始并肩往前走，朱收下招呼的手；动作只在原位淡化。
    show zhu handonhip_happy_1 at eotw_classlunch_pose(1400, 1.0) zorder 12
    with eotw_classroom_care_pose
    zhu_name "队长都当上了？到时候可别坑我。"

    show mao chinpocket_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "群是我建的，我当然是队长。"

    pro_name "那班级群要是你建的，班主任也得听你的？"

    show zhu handonhip_wry_1 at eotw_classlunch_pose(1400, 1.0) zorder 12
    with eotw_classroom_care_expression
    zhu_name "人机哥言之有理。"

    show mao leanforward_angry_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_pose
    mao_name "你们想干什么，架空我吗！"

    # 沈要接话，构图才扩成三人；先淡出再重新落位，不横移立绘。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide zhu
    hide shen
    with eotw_zhu_lunch_reframe_out
    show mao leanforward_angry_1 at eotw_classlunch_pose(360, 1.0) zorder 15
    show zhu handonhip_happy_1 at eotw_classlunch_pose(960, 1.0) zorder 12
    show shen armholdangle_attentive_1 at eotw_classlunch_pose(1560, 1.0) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "两个人并排往前走，还在争谁当队长。沈照月听了半天，插了一句。"

    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1560, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "不过，《查查荣耀》一队不是需要五个人吗？"

    # 五个人的缺口同时让两人卡住；接下来的两句省略号保持静止。
    show mao leanforward_surprised_1 at eotw_classlunch_pose(360, 1.0) zorder 15
    show zhu handonhip_questioning_1 at eotw_classlunch_pose(960, 1.0) zorder 12
    with eotw_classroom_care_expression

    "前面争论的两个人同时停了下来。"

    mao_name "……"

    zhu_name "……"

    pro_name "队长都选上了，人还没凑齐啊。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(360, 1.0) zorder 15
    with eotw_classroom_care_expression

    mao_name "没关系。"

    show mao leanforward_confident_2 at eotw_classlunch_pose(360, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "先打匹配嘛，再排一个路人。"

    show zhu handonhip_wry_1 at eotw_classlunch_pose(960, 1.0) zorder 12
    with eotw_classroom_care_expression
    zhu_name "然后输掉以后把所有责任推给路人。"

    mao_name "看来你已经完全理解这个游戏了。"

    show shen armholdangle_apologetic_1 at eotw_classlunch_pose(1560, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "这样对路人是不是不太公平……"

    show mao chinpocket_confident_2 at eotw_classlunch_pose(360, 1.0) zorder 15
    with eotw_classroom_care_pose
    mao_name "有月妈在，我们怎么可能输？"

    mao_name "对了，月妈，你平时玩什么位置？"

    show shen armholdangle_gentle_1 at eotw_classlunch_pose(1560, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "我都可以。"

    show mao chinpocket_huff_1 at eotw_classlunch_pose(360, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "又是都可以。"

    shen_name "是真的都可以。"

    show zhu handonhip_happy_1 at eotw_classlunch_pose(960, 1.0) zorder 12
    with eotw_classroom_care_expression
    zhu_name "懂了，我们挑剩下的都归月妈。"

    show shen armholdangle_attentive_1 at eotw_classlunch_pose(1560, 1.0) zorder 10
    with eotw_classroom_care_expression
    "沈照月愣了一下，没反驳。"

    "大家好像都默认，她能把剩下的事接过去。"

    # 终于问到她自己的选择：画面留给沈，不加压暗或悲伤音效。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide zhu
    hide shen
    with eotw_zhu_lunch_reframe_out
    show shen armholdangle_attentive_1 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    pro_name "那你自己最想玩什么？"

    show shen armholdangle_surprised_3 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_classroom_care_expression
    shen_name "我吗？"

    show shen armholdangle_thoughtful_1 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_classroom_care_expression
    "她认真想了几秒。"

    show shen armholdangle_confident_2 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_classroom_care_expression
    shen_name "打野吧。"

    mao_name "野王月妈！"

    show shen armholdangle_relieved_1 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_classroom_care_expression
    shen_name "没有那么夸张。"

    show shen armholdangle_gentle_1 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_classroom_care_expression
    shen_name "打野能多留意几路的情况。"

    shen_name "哪边需要人，就过去帮一下。"

    pro_name "听起来确实很适合你。"

    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_classroom_care_expression
    shen_name "适合我？"

    pro_name "哪里出问题，你就往哪里跑。"

    show shen armholdangle_gentle_1 at eotw_classlunch_pose(1180, 1.08) zorder 10
    with eotw_classroom_care_expression
    shen_name "可能是习惯了吧。"

    # 选位置的闲聊恢复三人同框；猫猫的欢呼已在画外接完。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide zhu
    hide shen
    with eotw_zhu_lunch_reframe_out
    show mao chinpocket_confident_1 at eotw_classlunch_pose(360, 1.0) zorder 15
    show zhu handonhip_happy_1 at eotw_classlunch_pose(960, 1.0) zorder 12
    show shen armholdangle_gentle_1 at eotw_classlunch_pose(1560, 1.0) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    zhu_name "那我玩法师。"

    # 只在抢射手这一句轻弹5px，结束即停；下一个场景显式恢复静态。
    show mao leanforward_confident_2 zorder 15:
        eotw_classlunch_pose(360, 1.0)
        pause 0.04
        easeout 0.12 yoffset (CH_DOWN - 5)
        easein 0.20 yoffset CH_DOWN
    with eotw_classroom_care_pose
    mao_name "我要射手！"

    # 原文已走到宿舍前岔口，背景也离开走廊；沿用正常三人大小。
    window hide eotw_zhu_lunch_window_out
    scene bg road_night at eotw_lunch_redo_bg
    show mao leanforward_confident_2 at eotw_classlunch_pose(360, 1.0) zorder 15
    show zhu handonhip_happy_1 at eotw_classlunch_pose(960, 1.0) zorder 12
    show shen armholdangle_gentle_1 at eotw_classlunch_pose(1560, 1.0) zorder 10
    with eotw_lunch_scene
    window show eotw_zhu_lunch_window_in
    window auto
    "一路聊到宿舍楼前，我们在岔路口停下。男生宿舍往另一边走。"

    show mao leanforward_curious_1 at eotw_classlunch_pose(360, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "月妈，回宿舍以后先带我打一把？"

    show shen armholdfront_speaking_2 at eotw_classlunch_pose(1560, 1.0) zorder 10
    with eotw_classroom_care_pose
    shen_name "先写作业。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(360, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "回去就写。"

    show shen armholdfront_speaking_1 at eotw_classlunch_pose(1560, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "明天第一节是化学，今天发的卷子别忘了。"

    show mao leanforward_triumphant_2 at eotw_classlunch_pose(360, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "知道啦知道啦。"

    # 猫猫拉沈往女生宿舍去：两人一起淡出，后面的招呼从画外传来。
    hide mao
    hide shen
    with eotw_classroom_care_empty
    "猫猫挽住沈照月，往女生宿舍那边拽。"

    "她们住同一间，沈照月在上铺，猫猫在她对面的下铺。"

    mao_name "周末看我带你们飞！"

    mao_name "对啦小悠，一会儿把你的号借月妈用用。"

    mao_name "她自己的段位太高了，我怕排到的人打不过。"

    # 朱在原位挥手答应借号，接完最后一句再离场。
    show zhu wavehip_cheerful_2 at eotw_classlunch_pose(960, 1.0) zorder 12
    with eotw_classroom_care_pose
    zhu_name "包的。战绩打好看点，我截图发空间，就说是我打的。"

    # 岔口告别结束，清理角色与瞬时状态，再接原有宿舍独处段。
    hide mao
    hide shen
    hide zhu
    with eotw_classroom_care_empty
    $ eotw_empty_stop()

    window auto

    # 宿舍夜聊：回到男主自己的房间，消息中的三人均留在画外。
    window hide eotw_zhu_lunch_window_out
    scene bg dorm_night at eotw_rooms_bg
    with eotw_lunch_scene
    window show eotw_zhu_lunch_window_in
    window auto
    "回宿舍洗漱完，我把化学卷子从口袋里拿出来，补完最后两道大题。"

    "明天第一节就要讲，得收好，那个化学老师看着就很凶的样子，可不能丢了。"

    # 拿起手机，房间稍微失焦；照片内容交给原旁白，不拿别的CG代替。
    show bg dorm_night:
        eotw_rooms_bg
        blur 1.6
        matrixcolor BrightnessMatrix(-0.04)
    with eotw_classroom_care_empty
    "枕边的手机震了一下，刚建的四人群里来了消息。"

    show screen eotw_aftercare_notice("22:10")
    with eotw_reject_screen
    "猫猫发来了一张照片。"

    hide screen eotw_aftercare_notice
    with eotw_reject_screen
    "照片里，沈照月靠墙坐在上铺，腿上垫着小木板，正在写化学卷子。"

    "旁边露出一张窄窄的褐色长桌。两个室友挨着坐。"

    "一个写题，一个看单词册，桌上几乎没了空地方。"

    "写题的女生我有印象，开学这两天常见她去问老师问题。"

    "我们学校成绩再差，也有这么认真学的人。"

    # 群消息由原角色推进，上一条消息随当前气泡一起显示。
    # 每页留下上一条消息，不自动滚动，也不添加额外点击。
    mao_name "憨子你看月妈又在偷偷卷。" (screen="eotw_shen_dorm_sms", show_previous=None)

    shen_name "这不是明天就要讲的卷子吗……" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '憨子你看月妈又在偷偷卷。'))

    mao_name "呜呜呜，说的我好焦虑。" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '这不是明天就要讲的卷子吗……'))

    zhu_name "为什么不去桌子上写？" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '呜呜呜，说的我好焦虑。'))

    shen_name "有人用着呢。" (screen="eotw_shen_dorm_sms", show_previous=('朱小悠', '为什么不去桌子上写？'))

    mao_name "对啊，再坐一个就挤死了。" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '有人用着呢。'))

    mao_name "大家都在努力学习呢。" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '对啊，再坐一个就挤死了。'))

    pro_name "你们那边还挺安静，我们宿舍都在打游戏。" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '大家都在努力学习呢。'))

    shen_name "那你睡觉怎么办？" (screen="eotw_shen_dorm_sms", show_previous=('程溯', '你们那边还挺安静，我们宿舍都在打游戏。'))

    pro_name "没事，我一躺下他们就不说话了。" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '那你睡觉怎么办？'))

    shen_name "那还挺好的。" (screen="eotw_shen_dorm_sms", show_previous=('程溯', '没事，我一躺下他们就不说话了。'))

    mao_name "月妈，那我们一会儿打游戏也在群里说，别吵她们。" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '那还挺好的。'))

    pro_name "但你这样写脖子不会累吗？" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '月妈，那我们一会儿打游戏也在群里说，别吵她们。'))

    shen_name "偶尔活动一下就好了。" (screen="eotw_shen_dorm_sms", show_previous=('程溯', '但你这样写脖子不会累吗？'))

    mao_name "翻译：会累，但月妈不说。" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '偶尔活动一下就好了。'))

    pro_name "不过你们宿舍都在学习，就你在水群？" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '翻译：会累，但月妈不说。'))

    mao_name "我就再玩这一个星期，下周开始收心。" (screen="eotw_shen_dorm_sms", show_previous=('程溯', '不过你们宿舍都在学习，就你在水群？'))

    pro_name "又找借口了……" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '我就再玩这一个星期，下周开始收心。'))

    mao_name "刚开学，总要适应一下嘛。" (screen="eotw_shen_dorm_sms", show_previous=('程溯', '又找借口了……'))

    mao_name "你们别不信，我认真起来也是很厉害的。" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '刚开学，总要适应一下嘛。'))

    shen_name "好，那先写卷子吧。" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '你们别不信，我认真起来也是很厉害的。'))

    # 月妈一句话让群里静下来，保留最后的催作业消息供旁白接住。
    show screen eotw_shen_dorm_phone(who="沈照月", what="好，那先写卷子吧。", previous=("茂灿星", "你们别不信，我认真起来也是很厉害的。"))
    "群里安静了几秒。"

    hide screen eotw_shen_dorm_phone
    mao_name "知道啦。" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '好，那先写卷子吧。'))

    # 放下手机读单词，屏幕让回房间；夜聊BGM保持同一低音量。
    show bg dorm_night at eotw_rooms_bg
    with eotw_classroom_care_empty

    "我放下手机，拿出英语单词小册子开始看。"

    "沈照月没再发消息，大概继续写题去了。"

    # 只换同机位的熄灯差分，保留原图台灯，不额外照亮整间寝室。
    window hide eotw_zhu_lunch_window_out
    scene bg dorm_dark at eotw_rooms_bg
    with eotw_rooms_light_change

    window show eotw_zhu_lunch_window_in
    window auto
    "过了一会儿，熄灯时间到了。"

    # 原文已调成静音，后面的消息完全不用提示音。
    show bg dorm_dark:
        eotw_rooms_bg
        blur 1.6
        matrixcolor BrightnessMatrix(-0.04)
    with eotw_classroom_care_empty

    "我把手机调成静音，正准备睡觉，屏幕却亮了一下。"

    mao_name "月妈睡了吗？" (screen="eotw_shen_dorm_sms", show_previous=None)

    shen_name "还没有。" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '月妈睡了吗？'))

    mao_name "来一把？" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '还没有。'))

    shen_name "你卷子写完了？" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '来一把？'))

    # 一分钟由文字与未获回复的提问表现，不要求玩家实际等待。
    show screen eotw_shen_dorm_phone(who="沈照月", what="你卷子写完了？", previous=("茂灿星", "来一把？"))

    "隔了足有一分钟，猫猫才回复。"

    hide screen eotw_shen_dorm_phone

    mao_name "也写了。" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '你卷子写完了？'))

    shen_name "写完了？" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '也写了。'))

    mao_name "差不多。" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '写完了？'))

    shen_name "差不多是多少？" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '差不多。'))

    mao_name "月妈，就一把，求你了。" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '差不多是多少？'))

    shen_name "说好只玩一把。" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '月妈，就一把，求你了。'))

    mao_name "好！" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '说好只玩一把。'))

    # 两人开始打游戏，消息画面暂时退去；留一拍熄灯后的空房间。
    show bg dorm_dark at eotw_rooms_bg
    with eotw_classroom_care_empty

    "群里再次安静下来。"

    # 十五分钟压缩成一次短转场，结果按正文先后揭晓。
    window hide eotw_zhu_lunch_window_out
    scene bg dorm_dark:
        eotw_rooms_bg
        blur 1.6
        matrixcolor BrightnessMatrix(-0.04)
    with eotw_reject_elapsed

    window show eotw_zhu_lunch_window_in
    window auto
    "大约十五分钟后，群里弹出一张战绩截图。"

    # 原centered“胜利”先单独出现，下一句才看猫猫的数字。
    window hide eotw_zhu_lunch_window_out
    centered "【胜利】"

    show screen eotw_shen_dorm_phone(mode="result", result_round=1, reveal=1)
    with eotw_reject_screen
    window auto
    "猫猫的战绩是2—9—6。"

    show screen eotw_shen_dorm_phone(mode="result", result_round=1, reveal=2)
    with eotw_reject_screen
    "沈照月使用的打野英雄则是17—0—11。"

    hide screen eotw_shen_dorm_phone
    mao_name "你们看！" (screen="eotw_shen_dorm_sms", show_previous=None)

    mao_name "我这战绩都能赢啊！" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '你们看！'))

    zhu_name "你管这个叫你能赢？" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '我这战绩都能赢啊！'))

    zhu_name "替月妈心疼一秒。" (screen="eotw_shen_dorm_sms", show_previous=('朱小悠', '你管这个叫你能赢？'))

    pro_name "你对这场胜利最大的贡献是开了这把游戏。" (screen="eotw_shen_dorm_sms", show_previous=('朱小悠', '替月妈心疼一秒。'))

    mao_name "少瞧不起人！" (screen="eotw_shen_dorm_sms", show_previous=('程溯', '你对这场胜利最大的贡献是开了这把游戏。'))

    mao_name "不行，我也要C一把。" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '少瞧不起人！'))

    mao_name "下一把让我玩射手！" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '不行，我也要C一把。'))

    shen_name "很晚了。" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '下一把让我玩射手！'))

    mao_name "再来一把，求求你了。" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '很晚了。'))

    zhu_name "你到底有没有写化学卷子？" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '再来一把，求求你了。'))

    mao_name "写了。" (screen="eotw_shen_dorm_sms", show_previous=('朱小悠', '你到底有没有写化学卷子？'))

    shen_name "真的写了？" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '写了。'))

    mao_name "真的。" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '真的写了？'))

    # 第二局又开了：回到同一房间，不重复一整套胜利宣告。
    show bg dorm_dark at eotw_rooms_bg
    with eotw_classroom_care_empty

    "群里又没了动静，她们大概已经开了下一局。"

    window hide eotw_zhu_lunch_window_out
    scene bg dorm_dark:
        eotw_rooms_bg
        blur 1.6
        matrixcolor BrightnessMatrix(-0.04)
    with eotw_reject_elapsed

    window show eotw_zhu_lunch_window_in
    window auto
    "这局结束得更快。"

    show screen eotw_shen_dorm_phone(mode="result", result_round=2, reveal=1)
    with eotw_reject_screen
    "猫猫这次拿到了射手位，战绩是4—7—3。"

    # 第二局原文只给了沈的MVP，不编造她的击杀/死亡/助攻。
    show screen eotw_shen_dorm_phone(mode="result", result_round=2, reveal=2)
    with eotw_reject_screen
    "沈照月依旧是MVP。"

    hide screen eotw_shen_dorm_phone
    mao_name "看见没，进步巨大！" (screen="eotw_shen_dorm_sms", show_previous=None)

    pro_name "死亡次数确实少了两次。" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '看见没，进步巨大！'))

    zhu_name "月妈燃尽了。" (screen="eotw_shen_dorm_sms", show_previous=('程溯', '死亡次数确实少了两次。'))

    mao_name "下一把一定能C。" (screen="eotw_shen_dorm_sms", show_previous=('朱小悠', '月妈燃尽了。'))

    shen_name "最后一把。" (screen="eotw_shen_dorm_sms", show_previous=('茂灿星', '下一把一定能C。'))

    mao_name "好！最后一把！" (screen="eotw_shen_dorm_sms", show_previous=('沈照月', '最后一把。'))

    # “最后一把”之后才亮出23:20，让时间本身接最后的包袱。
    show screen eotw_shen_dorm_phone(mode="clock")
    with eotw_reject_screen

    "我看了一眼时间，十一点二十分。"

    "她第一次喊“就一把”的时候，我还没躺下。"

    # 这句是男主对着房间自言自语，恢复普通对白，不当作群消息发送。
    hide screen eotw_shen_dorm_phone
    with eotw_reject_screen
    show bg dorm_dark at eotw_rooms_bg
    with eotw_classroom_care_empty
    pro_name "明早看你怎么起。"

    "我把手机扣在枕边，闭上了眼睛。"

    # 入睡后清理本场界面，原9/2跳转与课堂文本继续执行。
    hide screen eotw_aftercare_notice
    hide screen eotw_shen_dorm_phone
    window hide eotw_zhu_lunch_window_out
    scene black
    with eotw_reset_sleep
    $ eotw_empty_stop()
    window auto


    jump shen_route_0902


define eotw_shen_math_note = (
    "刚才谢谢你。",
    "还困吗？",
    "有一点。",
    "昨晚我自己也打上头了。",
    "那你今天早点睡。",
)

label shen_route_0902:

    $ day_label = "9月2日"
    show screen date_badge

    # 9/2化学课。沿用前场画布大小，先建立清晨教室，再让猫猫冲进画面。
    window hide eotw_zhu_lunch_window_out
    $ eotw_empty_stop()
    scene bg classroom_day at eotw_lunch_redo_bg
    with eotw_classlunch_scene
    window show eotw_zhu_lunch_window_in
    window auto
    # [沈线配乐 2/4] 从本句开始，持续至下一处指定配乐。
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    $ bgm_if("audio/bgm/开端.ogg", restart=True, loop=True)
    "离上课没几分钟了，猫猫才冲进教室。"

    # 只有冲进教室这一处横向入场；表情、身体切换不附带滑动。
    show mao leanforward_hesitant_1 zorder 15:
        eotw_classlunch_pose(520, 1.0)
        xoffset -22
        alpha 0.0
        easeout 0.24 xoffset 0 alpha 1.0
    with eotw_classroom_care_pose
    mao_name "让一下让一下，要迟到了！"

    pro_name "昨晚最后几点睡的？"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "不知道。"

    pro_name "我就知道。"

    show mao leanforward_awkward_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "输了想赢回来，赢了又不舍得下……"

    show mao leanforward_wry_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    pro_name "……"

    # 回头才看见后排的沈；保持猫猫在原来的邻座位置。
    show shen armholdangle_neutral_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_pose
    "沈照月坐在后面，低头整理着桌上的卷子。"

    show shen armholdangle_gentle_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "昨晚是玩得太晚了。"

    show mao leanforward_pleading_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "呜呜呜……下次不敢了。"

    shen_name "嗯。"

    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "那卷子呢？昨晚答应写完的。"

    show mao leanforward_panic_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression

    mao_name "卧槽！"

    # 铃声打断辩解，先收掉同学，再切到讲台；快进时既有cue不会播放。
    $ eotw_empty_cue("bell")
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    window show eotw_zhu_lunch_window_in
    window auto
    "上课铃就在这时候响了。"

    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    show huaxue at eotw_chem_teacher zorder 12
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "化学老师夹着一叠资料走进教室，把保温杯往讲台上一放。"

    chem_name "昨天的卷子都拿出来。"

    chem_name "今天直接讲。"

    "教室里顿时响起一片翻卷子的声音。"

    # 讲台交代完，镜头回到邻座。老师之后的讲题暂时作为画外声。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    show mao leanforward_worried_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "猫猫赶紧翻书包，摸了半天才摸到卷子。"

    mao_name "……"

    "她把卷子抽出来，慢慢摊开。"

    "只有前几道选择题写了答案，后面全是空的。"

    pro_name "这就是你说的写了？"

    show mao leanforward_awkward_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "我确实写了。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "但剩下的不会啊。"

    "老师一转身写题号，猫猫就把我的卷子抽了过去。"

    pro_name "你干什么？"

    show mao leanforward_pleading_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "让我看看！"

    pro_name "……"

    show mao leanforward_panic_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "求求你了，救我救我。"

    show mao leanforward_sad_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    "她把两张卷子并排挤在桌上，一边瞄我的答案，一边往自己的卷子上填。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "A、C、B、D。"

    chem_name "第一题该选什么。"

    show mao leanforward_worried_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    "班级里鸦雀无声..."

    chem_name "这道题送分都有人不要。"

    chem_name "看清楚，题目问的是错误选项。"

    "老师写完方程式，拿着卷子走进了过道。"

    "猫猫赶紧接着抄。"

    show mao leanforward_curious_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "第七题是B还是D？"

    pro_name "B。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "你这个B写得像D。"

    pro_name "还抄选择题？后面的大题怎么办？"

    # 拍卷子只让猫猫惊一下：3px单次短颤，随后明确复位，不使用循环抖动。
    show mao leanforward_panic_1 zorder 15:
        eotw_classlunch_pose(520, 1.0)
        easeout 0.05 xoffset -3
        ease 0.07 xoffset 3
        easein 0.10 xoffset 0
    with eotw_classlunch_reaction
    "她刚填完最后一道选择题，后排突然“啪”的一声。"

    # 老师只有一张立绘。用独立讲台镜头承接训话，不靠放大抖动代替表情。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    show huaxue at eotw_chem_teacher zorder 12
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "化学老师把一张空白卷子重重拍在桌面上。"

    chem_name "一个字都没写？"

    "被叫起来的男生低着头，没有说话。"

    chem_name "为啥没写！"

    studenta_name "忘了。"

    chem_name "忘了？"

    chem_name "爹妈花钱让你上学你咋不忘？"

    chem_name "都高三了，还觉得自己的时间多得用不完是不是？"

    # 训话之后让空教室停两句，保持无配乐；不额外染黑日景。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    window show eotw_zhu_lunch_window_in
    window auto
    "聊天声全停了，没人再抬头看老师。"

    chem_name "还有谁没写，现在自己站起来。"

    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    show mao leanforward_sad_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "我瞥了一眼猫猫的卷子。选择题填满了，大题那一面还是空白。"

    show mao leanforward_pleading_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "完了。"

    show mao leanforward_sad_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    "化学老师拿着那张空白卷子，挨桌往前查，离我们只剩两三排。"

    "这点工夫，抄也抄不完了。"

    # 沈开口把注意力接走。没有举手差分，由原文承担动作，立绘原位淡入。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    show shen armholdangle_serious_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "沈照月举起了手。"

    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "老师。"

    show shen armholdangle_serious_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "化学老师停下脚步。"

    chem_name "什么事？"

    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "老师，第六题这里我没想明白。"

    shen_name "算完反应后的量，还要怎么判断温度对平衡的影响？"

    show shen armholdangle_serious_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "老师看了看她，又低头翻到第六题。"

    chem_name "这个地方确实容易弄混。"

    chem_name "都看第六题，先把这里讲清楚。"

    # 老师回讲台，两人的低声交流才重新同框。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    show mao leanforward_sad_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdangle_serious_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto

    "老师转身往讲台走，猫猫立刻扭头看沈照月。"

    show mao leanforward_pleading_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "月妈，救命恩人……"

    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "快快快。"

    show shen armholdangle_questioning_3 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "先写方程式和已知条件，字写大点，别还空着。"

    show mao leanforward_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "收到。"

    # 两人回头看黑板、低头补题，留空镜完成这段时间，不伪造持笔/举手动作。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    window show eotw_zhu_lunch_window_in
    window auto
    "猫猫赶紧动笔，沈照月已经抬头去看黑板了。"

    "我往后看了一眼她的卷子，第六题写得清清楚楚，答案也对。"

    window hide eotw_zhu_lunch_window_out
    scene bg classroom_day at eotw_lunch_redo_bg
    with eotw_chem_time
    window show eotw_zhu_lunch_window_in
    window auto
    "等老师讲完，猫猫总算把后面几道大题也填上了几行。"

    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    show huaxue at eotw_chem_teacher zorder 12
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "老师接着往下讲，查到我们这里时，看了看卷子就走了过去。"

    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    show mao leanforward_happy_3 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "猫猫这才松了口气。"

    # 课后换成平静的双人构图。没有趴桌图，不让站姿上下沉降来冒充趴下。
    $ eotw_empty_cue("bell")
    window hide eotw_zhu_lunch_window_out
    scene bg classroom_day at eotw_lunch_redo_bg
    show mao leanforward_happy_3 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdangle_neutral_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_chem_scene
    window show eotw_zhu_lunch_window_in
    window auto
    "下课铃一响，老师夹着卷子出了门。猫猫等他走远，才往桌上一趴。"

    show mao leanforward_happy_4 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "活下来了。"

    # 劫后余生的夸张感谢，只轻弹5px一次，下一句恢复静止。
    show mao leanforward_happy_4 zorder 15:
        eotw_classlunch_pose(520, 1.0)
        pause 0.04
        easeout 0.12 yoffset (CH_DOWN - 5)
        easein 0.20 yoffset CH_DOWN
    mao_name "月妈，从今天开始，你就是我亲妈。"

    show mao leanforward_happy_3 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdangle_questioning_3 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "你昨晚不是说卷子已经写了吗？"

    show mao leanforward_awkward_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "我确实写了，但没写完。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "好多题不会，本来想早点来问你的。"

    show mao leanforward_worried_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "结果忘了……"

    shen_name "你说“差不多”，我还以为只剩几道。"

    show shen armholdangle_questioning_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "不会的等下给我看，今天得补完。"

    show mao leanforward_apologetic_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "呜呜呜月妈我对不起你。"

    show shen armholdangle_relieved_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "喊“再来一把”的时候，倒没见你忘。"

    show shen armholdangle_attentive_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "沈照月忍着笑，把猫猫那张卷子从桌上拿起来。"

    show shen armholdangle_questioning_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "晚上睡觉前自己再做一遍，拍照给我看。"

    show mao leanforward_curious_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "还要拍照检查？"

    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "你这张是抄的呀。把答案遮住，还会不会做？"

    show mao leanforward_worried_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    "猫猫缩了缩脖子。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "好吧。"

    mao_name "月妈突然变得好严格……"

    show mao leanforward_worried_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdangle_serious_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "猫猫拿起笔，低头翻起卷子。"

    # 她靠近说悄悄话，才给一个稍近单人镜头。原位淡出再落位，不滑动。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    show shen armholdangle_worried_1 at eotw_classlunch_pose(1180, 1.06) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "沈照月往我这边靠了靠，压低声音。"

    show shen armholdangle_hesitant_1 at eotw_classlunch_pose(1180, 1.06) zorder 10
    with eotw_classroom_care_expression
    shen_name "昨晚我应该确认一下的。"

    pro_name "她自己没写完，怎么又怪到你头上了？"

    shen_name "是我答应陪她继续玩的。"

    show shen armholdangle_worried_1 at eotw_classlunch_pose(1180, 1.06) zorder 10
    with eotw_classroom_care_expression
    pro_name "你总不能每天检查她的作业吧。"

    # 猫猫主动认错，把她接回画面，沈的担心暂时留住，不立即切笑脸。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    hide huaxue
    with eotw_zhu_lunch_reframe_out
    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdangle_worried_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    mao_name "这个真不能怪月妈。"

    mao_name "我没写完，还骗你说差不多了。"

    show mao leanforward_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "今天不玩了，我把这张卷子弄会。"

    show shen armholdangle_confident_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "那就说好了。"

    show mao leanforward_happy_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "说好了。"

    show mao leanforward_happy_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    "猫猫伸出小拇指。"

    show shen armholdangle_glance_gentle_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "沈照月笑了笑，和她勾住小拇指。"

    show mao leanforward_worried_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    "旁边几个人凑过来聊刚才那顿训，猫猫赶紧低下头装忙。"

    # 课堂收束为空镜；餐厅的原场景/原台词从下一段接入。
    hide mao
    hide shen
    hide huaxue
    with eotw_classroom_care_empty
    $ eotw_empty_stop()

    "剩下几节课，猫猫倒是安分了不少。"

    # 结束时无人物、瞬时动作或铃声残留。
    window auto


    # 9/2午饭。沿用上场人物画布基准，背景仅固定覆盖，不推拉或晃动。
    window hide eotw_zhu_lunch_window_out
    $ eotw_empty_stop()
    scene bg cafeteria_day at eotw_lunch_redo_bg
    with eotw_lunch_scene
    window show eotw_zhu_lunch_window_in
    window auto
    "中午，我们照常去了食堂。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdangle_attentive_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_pose
    "吃到一半，猫猫突然把手机掏了出来。"

    show mao leanforward_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "对了，昨晚最后那一波真不能怪我。"

    # 手机录屏没有对应素材；由原文交代内容，镜头留在围看手机的两人。
    show mao leanforward_confident_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdangle_neutral_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "猫猫打开昨晚保存的录屏，把手机横着放到我们中间。"

    "录屏里，猫猫的角色刚出草丛就顿了一下，紧接着吃满了对面的技能。"

    show mao leanforward_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "你们看，就是这里。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "我想大五个呢，结果卡了。"

    show mao leanforward_worried_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    pro_name "延迟没涨啊。"

    "我拖回去又看了一遍，卡住的时候，右上角的数字也没怎么变。"

    pro_name "会不会是手机卡了？"

    show mao leanforward_curious_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "刚买的也卡？"

    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "嗯...你昨晚一直开着录屏？"

    show mao leanforward_awkward_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "对啊，万一我C了，就发群里给你们看。"

    show shen armholdangle_serious_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "沈照月把手机拿近，先看视频信息，又点开录屏设置。"

    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "2K，一百二十帧……码率也拉满了？"

    show mao leanforward_curious_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "这样不是更清楚吗？"

    show shen armholdangle_questioning_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "但游戏和录屏一起开，不一定带得动啊。"

    mao_name "录个屏还能让游戏变卡？"

    show mao leanforward_neutral_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    pro_name "录屏也得编码。"

    pro_name "有硬件帮忙，也不是一点资源都不占。"

    shen_name "你游戏画质也全拉满了。"

    shen_name "刚开始可能还好，玩久了发热，帧数就可能掉。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "可是我的手机是新买的。"

    show shen armholdangle_relieved_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "新手机也要散热。"

    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "你昨晚还一边充电一边玩，对不对？"

    show mao leanforward_pleading_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "……你怎么知道？"

    show shen armholdangle_gentle_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "回宿舍就找充电宝的不是你吗？"

    # 猫猫自以为得出结论时，才收回前倾姿势。身体换图保持原位淡变。
    show mao chinpocket_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_pose
    mao_name "懂了，打游戏不能充电。"

    show mao chinpocket_confident_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    pro_name "你怎么又只听一半。录屏和画质也得看啊。"

    show shen armholdangle_serious_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "沈照月又点进游戏设置，把手机侧过来给猫猫看。"

    show shen armholdangle_questioning_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "分辨率先降一档，阴影和特效也调低一点。角色细节先留着。"

    shen_name "先试试这些，看技能范围还清不清楚。"

    # 没有接上话的落差放在同框里：沈收住语气，猫猫仍困惑，不压暗背景。
    show mao chinpocket_curious_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdangle_hesitant_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "猫猫只盯着她手指点的地方。沈照月说着说着，声音小了下来。"

    shen_name "……大概就是这样。"

    mao_name "完全没听懂。"

    pro_name "不过你的手机配置比月妈的高吧？"

    show mao chinpocket_confident_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "当然，我这个是今年的新款。"

    show mao chinpocket_confident_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    pro_name "月妈，你自己的手机怎么调的？"

    # 程溯主动问她自己的兴趣，才给沈正面稍近的镜头；先淡出再落位，没有滑动。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    with eotw_zhu_lunch_reframe_out
    show shen armholdfront_neutral_1 at eotw_classlunch_pose(1180, 1.06) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto
    "沈照月把手机放回猫猫面前，伸手去拿筷子，听见我问又停住了。"

    show shen armholdfront_speaking_1 at eotw_classlunch_pose(1180, 1.06) zorder 10
    with eotw_classroom_care_expression
    shen_name "我改过一些东西。"

    show shen armholdfront_neutral_1 at eotw_classlunch_pose(1180, 1.06) zorder 10
    with eotw_classroom_care_expression
    "她拿出自己的手机，点开一个文件夹，里面装了好几个我没见过的工具。"

    pro_name "这些是看调度、后台唤醒的？你还研究这个？"

    show shen armholdfront_curious_1 at eotw_classlunch_pose(1180, 1.06) zorder 10
    with eotw_classroom_care_expression
    shen_name "你知道这些？"

    pro_name "在哪儿听过，想不起来了。"

    # 被听懂后才重新展开。使用同一组明亮眼神，不在技术台词间反复转动视线。
    show shen armholdfront_speaking_1 at eotw_classlunch_pose(1180, 1.06) zorder 10
    with eotw_classroom_care_expression
    shen_name "我手机预装的东西多，有些关掉了，过一会儿又被叫起来。"

    shen_name "后来回家连电脑，用ADB把几个用不上的软件包停用了。"

    show shen armholdfront_confident_2 at eotw_classlunch_pose(1180, 1.06) zorder 10
    with eotw_classroom_care_expression
    "她把屏幕转给我，指了指其中几项，话也说得快了些。"

    mao_name "听起来好麻烦。"

    # 猫猫先从画外插一句，再请求帮忙时切回双人；沈保留正面姿势，不来回换身体。
    window hide eotw_zhu_lunch_window_out
    hide mao
    hide shen
    with eotw_zhu_lunch_reframe_out
    show mao chinpocket_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdfront_neutral_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_zhu_lunch_reframe_in
    window show eotw_zhu_lunch_window_in
    window auto

    mao_name "月妈，我这个你先帮我调好吧，就游戏里的，我怕越改越卡。"

    "沈照月收起自己的手机，把猫猫的录屏帧率也调了下来。"

    show shen armholdfront_speaking_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "先录三十帧试试，够你发群里了。"

    shen_name "还有，下次先充好电再玩。"

    show mao chinpocket_curious_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "那手机没电了怎么办？"

    show shen armholdfront_speaking_4 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "写作业。"

    # “写作业”的笑点让反应停住即可，不强制等满两秒。自然闭眼笑，不用漫画无高光眼。
    show shen armholdfront_happy_3 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression

    "猫猫沉默了两秒。"

    show mao chinpocket_huff_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression

    mao_name "月妈，你是不是绕了一大圈，最后还是想让我学习？"

    show shen armholdfront_speaking_4 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "被你发现了。"

    # 玩笑落到实际补题。回到前场教室的同一大小和机位，留一句空镜完成换场。
    window hide eotw_zhu_lunch_window_out
    scene bg classroom_day at eotw_lunch_redo_bg
    with eotw_lunch_scene
    window show eotw_zhu_lunch_window_in
    window auto
    "回教室，猫猫还是得把那张化学卷子摊开。"

    show mao leanforward_curious_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdangle_attentive_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_pose
    mao_name "为什么物质的量浓度还要乘体积……"

    show shen armholdangle_questioning_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "因为你要求的是物质的量。"

    show mao leanforward_apologetic_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "又是物质的量，它到底是什么啊……"

    show mao leanforward_worried_2 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    "嘴上抱怨，猫猫还是拿起笔重算。"

    show shen armholdangle_attentive_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "沈照月拿笔点了点她写错的那一步，等她自己改。"

    "算到同一个地方又卡住，她就把前面的式子指给猫猫看。"

    show mao leanforward_confident_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    "猫猫最后补上单位，把卷子推过去。"

    show shen armholdangle_questioning_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "对，这次会算了吧？"

    # 终于算会的高兴仅轻弹5px一次；下一句固定恢复位置，后续无循环动作。
    show mao leanforward_happy_4 zorder 15:
        eotw_classlunch_pose(520, 1.0)
        pause 0.04
        easeout 0.12 yoffset (CH_DOWN - 5)
        easein 0.20 yoffset CH_DOWN
    with eotw_classroom_care_expression
    mao_name "我终于学会了，累死我了。"

    show mao leanforward_happy_3 at eotw_classlunch_pose(520, 1.0) zorder 15
    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "晚上还要重新整理。"

    show mao leanforward_hesitant_1 at eotw_classlunch_pose(520, 1.0) zorder 15
    with eotw_classroom_care_expression
    mao_name "啊，又来。"

    show shen armholdangle_questioning_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    shen_name "晚上遮住答案再做一遍，这样才能说你学会了。"

    # 补题结束：保留原清场语义与瞬时状态，BGM平稳接入数学课。
    hide mao
    hide shen
    with eotw_classroom_care_empty
    $ eotw_empty_stop()

    window auto


    # 9/2下午：补题结束后回到课堂空镜，沿用同一背景和立绘大小。
    window hide eotw_zhu_lunch_window_out
    hide screen eotw_reawake_note
    hide screen eotw_shen_dorm_phone
    $ eotw_empty_stop()
    scene bg classroom_day at eotw_lunch_redo_bg
    with eotw_classlunch_scene

    window show eotw_zhu_lunch_window_in
    window auto
    "下午第一节是数学课。"

    "黑板上是一道立体几何题。我建好坐标系，往后看了一眼。"

    # 只有这一次缓慢垂下5px；保留眼睛高光，不循环点头。
    show shen armholdangle_sleepy_1 zorder 10:
        eotw_classlunch_pose(1400, 1.0)
        pause 0.08
        ease 0.75 yoffset (CH_DOWN + 5)
    with eotw_classroom_care_pose
    "沈照月还握着笔，头却一点点往下垂。"

    "昨晚也不知道她们又打了几把。"

    # 老师仍在画外，注意力留在还没回神的沈照月身上。
    "老师放下粉笔，朝这边看过来。我赶紧碰了碰沈照月的桌角。"

    # 被提醒后仅从垂下的位置抬回来，不抖屏、不弹跳。
    show shen armholdangle_questioning_2 zorder 10:
        eotw_classlunch_pose(1400, 1.0)
        yoffset (CH_DOWN + 5)
        easeout 0.14 yoffset CH_DOWN
    with eotw_classroom_care_expression
    "她一下坐直，抬头看黑板。"

    show shen armholdangle_questioning_2 at eotw_classlunch_pose(1400, 1.0) zorder 10
    shen_name "……讲到哪里了？"

    show shen armholdangle_attentive_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    pro_name "求二面角。"

    "我把自己的草稿本往后推了一点。"

    show shen armholdangle_neutral_1 at eotw_classlunch_pose(1400, 1.0) zorder 10
    with eotw_classroom_care_expression
    "她很快补上了漏掉的步骤。"

    "过了一会儿，她从后面递来一张折好的纸条。"

    # 两人轮流在同一张纸上续写，每次只显示已经写下的几行。
    show screen eotw_reawake_note(lines=eotw_shen_math_note[:1])
    with eotw_reject_screen
    shen_name "刚才谢谢你。"

    show screen eotw_reawake_note(lines=eotw_shen_math_note[:2])
    pro_name "还困吗？"

    show screen eotw_reawake_note(lines=eotw_shen_math_note[:3])
    shen_name "有一点。"

    show screen eotw_reawake_note(lines=eotw_shen_math_note[:4])
    shen_name "昨晚我自己也打上头了。"

    "我看着这句话，忍不住笑了，提笔回她。"

    show screen eotw_reawake_note(lines=eotw_shen_math_note[:5])
    pro_name "那你今天早点睡。"

    # 十点多的宿舍沿用前一晚熄灯后的背景；纸条和人物均在换场前收掉。
    window hide eotw_zhu_lunch_window_out
    hide screen eotw_reawake_note
    hide shen
    scene bg dorm_dark:
        eotw_rooms_bg
        blur 1.2
        matrixcolor BrightnessMatrix(-0.03)
    with fade
    window show eotw_zhu_lunch_window_in
    window auto
    # 卷子照片没有对应CG，只用原文描述，不冒用前一晚写题的照片。
    "晚上十点多，群聊里弹出了一张照片。"

    "照片里，重写的化学卷子铺在床上，旁边还摆着一支笔。"

    # 同一四人群聊沿用前场阅读界面；消息没有额外提示音或自动翻页。
    mao_name "任务完成！月妈来两把。" (screen="eotw_shen_dorm_sms", show_previous=None)

    shen_name "不行。" (screen="eotw_shen_dorm_sms", show_previous=("茂灿星", "任务完成！月妈来两把。"))

    mao_name "啊？我都写完了啊。" (screen="eotw_shen_dorm_sms", show_previous=("沈照月", "不行。"))

    shen_name "你今天答应不玩的。" (screen="eotw_shen_dorm_sms", show_previous=("茂灿星", "啊？我都写完了啊。"))

    mao_name "呜呜呜。" (screen="eotw_shen_dorm_sms", show_previous=("沈照月", "你今天答应不玩的。"))

    # 保留猫猫最后一条消息，空下来的回复位置接住群里静下来的旁白。
    show screen eotw_shen_dorm_phone(who="茂灿星", what="呜呜呜。", previous=("沈照月", "你今天答应不玩的。"))

    "猫猫连发了几个打滚的表情。没人接话，群里总算安静了。"

    hide screen eotw_shen_dorm_phone
    with eotw_reject_screen
    show bg dorm_dark at eotw_rooms_bg
    with eotw_classroom_care_empty

    "我退出群聊，准备睡觉。"

    "中午我提起那些工具时，沈照月一下接了好多话；下午却困得连讲到哪儿都不知道。"

    "“昨晚我自己也打上头了。”"

    "看来昨晚那一局又一局，她自己也没少惦记。"

    "不知道她还折腾过什么。周末见面，可以让她再讲讲。"

    # 不在独白里反复插人物或闪回，让注意力留在刚刚认识的那一面。
    "我把手机调成静音，放到枕边躺下。"

    # 日末清理界面后沿原跳转进入9/3；配乐延续到下一指定台词。
    hide screen eotw_reawake_note
    hide screen eotw_shen_dorm_phone
    hide screen date_badge
    window hide eotw_zhu_lunch_window_out
    scene black
    with eotw_reset_sleep
    $ eotw_empty_stop()
    window auto

    jump shen_route_0903


label shen_route_0903:

    $ day_label = "9月3日"
    show screen date_badge

    ######################

    # 9月3日结束。本次续写到此，不包含9月4日剧情。
    $ stop_bgm(fadeout=0.0)
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    return


# ============================================================================
# 沈线 9/1 宿舍夜聊：本线专用消息展示。通用转场仍复用 eotw_direction。
# 原Character负责推进、历史、自动与回退；这里没有计时器或交互按钮。
# ============================================================================
init offset = 10

# 沿用既有手机特写尺寸，底边762，为旁白与快捷栏留下空间。
screen eotw_shen_dorm_panel(mode="chat", who=None, what=None, previous=None, reading=False, result_round=1, reveal=0):
    add Solid("#090E2038")
    frame:
        id "shen_dorm_panel"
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
                text ("查查荣耀 · 战绩" if mode == "result" else "超神，并且一次不（4）"):
                    size 30
                    color "#F2ECFF"
                    outlines []
                    font gui.interface_text_font
                text (("第一局" if result_round == 1 else "第二局") if mode == "result" else "四人群聊"):
                    ypos 48
                    size 21
                    color "#ADA8C1"
                    outlines []
                    font gui.interface_text_font
                add Solid("#62667C") ypos 98 xsize 662 ysize 1

                if mode == "chat":
                    if previous:
                        vbox:
                            ypos 120
                            xsize 662
                            spacing 10
                            text previous[0]:
                                xalign (1.0 if previous[0] == "程溯" else 0.0)
                                size 24
                                color "#AAA9BC"
                                outlines []
                                font gui.interface_text_font
                            frame:
                                xalign (1.0 if previous[0] == "程溯" else 0.0)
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
                        ypos 310
                        xsize 662
                        spacing 12
                        if reading:
                            text who id "who":
                                xalign (1.0 if who == "程溯" else 0.0)
                                ypos 0
                                yanchor 0.0
                                size 26
                                color ({"茂灿星": "#DBBFF9", "沈照月": "#B8D9EF", "朱小悠": "#E8D49F"}.get(who, "#C9DFC9"))
                                outlines []
                                font gui.interface_text_font
                        else:
                            text who:
                                xalign (1.0 if who == "程溯" else 0.0)
                                size 26
                                color "#C7C5D5"
                                outlines []
                                font gui.interface_text_font
                        frame:
                            xalign (1.0 if who == "程溯" else 0.0)
                            xsize 610
                            padding (22, 18)
                            background Solid("#D5E5DC" if who == "程溯" else "#E3DEEE")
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

                elif mode == "result":
                    # 只展示正文已经揭晓的数字，不补英雄头像或第二局分数。
                    if reveal >= 1:
                        vbox:
                            ypos 170
                            spacing 18
                            text "茂灿星" size 28 color "#DBBFF9" outlines [] font gui.interface_text_font
                            text ("2 — 9 — 6" if result_round == 1 else "4 — 7 — 3"):
                                id "shen_dorm_mao_score"
                                size 50
                                color "#F2ECFF"
                                outlines []
                                font gui.text_font
                    if reveal >= 2:
                        add Solid("#62667C") ypos 325 xsize 662 ysize 1
                        vbox:
                            ypos 365
                            spacing 18
                            text "沈照月" size 28 color "#B8D9EF" outlines [] font gui.interface_text_font
                            text ("17 — 0 — 11" if result_round == 1 else "MVP"):
                                id "shen_dorm_shen_score"
                                size 50
                                color "#F0DDA5"
                                outlines []
                                font gui.text_font

                elif mode == "clock":
                    text "23:20":
                        id "shen_dorm_time"
                        xalign 0.5
                        ypos 250
                        size 90
                        color "#F2ECFF"
                        outlines []
                        font gui.text_font

screen eotw_shen_dorm_sms(who, what, previous=None):
    zorder 10
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_shen_dorm_panel(who=who, what=what, previous=previous, reading=True)

screen eotw_shen_dorm_phone(mode="chat", who=None, what=None, previous=None, result_round=1, reveal=0):
    zorder -1
    modal False
    if not main_ui_hidden and not _windows_hidden:
        use eotw_shen_dorm_panel(mode=mode, who=who, what=what, previous=previous, result_round=result_round, reveal=reveal)

init offset = 0
