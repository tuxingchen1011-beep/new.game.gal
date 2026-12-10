# -*- coding: utf-8 -*-

# =========================================================
# 纪明烛外传脚本
# 说明：
# 1. 该文件默认与 script_main_paths_fixed_0831_updated.rpy 一起使用
# 2. 已沿用正传里的角色定义、站位、背景、date_badge、bgm_if、voice_if 等
# 3. 这里只补充外传专用 CG 与剧情 label；立绘由 character_images.rpy 统一定义
# =========================================================

define ming_me = Character("纪明烛")

init python:
    def eotw_ji_route_music(filename):
        # 日期独立入口补齐当前阶段；连续阅读同一首时不重新起播。
        renpy.music.set_pause(False, channel="music")
        renpy.music.set_volume(1.0, delay=0.0, channel="music")
        bgm_if("audio/bgm/" + filename)

label extra_story_enter:
    if not in_extra_story:
        $ extra_history_log = []
    $ in_extra_story = True
    $ extra_ui_hidden = False
    return

label extra_story_exit:
    $ stop_bgm()
    $ renpy.music.set_pause(False, channel="music")
    $ in_extra_story = False
    $ extra_ui_hidden = False
    $ extra_history_log = []
    hide screen extra_history_panel
    hide screen extra_hidden_overlay
    hide screen extra_select
    $ renpy.full_restart()
    return

# ---- 轻微演出：呼吸起伏 / 情绪发颤 ----
transform breath_once:
    alpha 1.0
    linear 0.12 zoom 0.765
    linear 0.12 zoom 0.75
    alpha 1.0

transform micro_shake:
    alpha 1.0
    linear 0.03 xoffset -6
    linear 0.03 xoffset 6
    linear 0.03 xoffset -4
    linear 0.03 xoffset 4
    linear 0.03 xoffset 0
    alpha 1.0

# =========================
# 外传新增 CG
# 路径：game/images/cg/main/
# =========================
image cg 0801ming1 = "images/cg/main/0801ming1.png"
image cg 0801ming2 = "images/cg/main/0801ming2.png"
image cg 0831ming5 = "images/cg/main/0831ming5.png"
image cg 0903ming5 = "images/cg/main/0903ming5.png"


# 外传立绘统一见 character_images.rpy，使用 ji chinside_sailor_* 水手服差分。

# =========================================================
# 前传入口
# =========================================================
label extra_ming_intro:
    call extra_story_enter from _call_extra_story_enter
    $ day_label = "暑假"
    show screen date_badge

    # 外传前传·第一天：正常日常 → 反复确认 → 留下记录。
    # 表演集中在注意力改变处；在家只用 ji1-3 的 JK，独白不逐句开合嘴。
    window hide
    scene black
    with eotw_extra_first_scene
    window auto
    $ eotw_ji_route_music("海上孤舟.ogg")
    "我们原不过是梦构成的材料，而短短一生，也终究被睡梦般的虚无包围。"

    window hide
    scene bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_neutral_1 at eotw_extra_first_pose
    with eotw_extra_first_scene
    window auto
    "暑假里，我总觉得自己忘了什么，可怎么也想不起到底是什么事。"

    show ji chinside_sailor_serious_1 at eotw_extra_first_pose
    with eotw_extra_first_expression
    "我想先不管了，又怕真漏了什么要紧事。"

    show ji chinside_sailor_thoughtful_3 at eotw_extra_first_pose
    with eotw_extra_first_expression
    "有时明明在做别的事，却又不自觉地想起这一茬。"

    "没等我想明白，倒先撞上了另一件怪事。"

    # 先无字看完整CG，建立脸、手和栏杆的位置；普通点击和快进可跳过短停。
    window hide
    scene cg 0801ming1 at eotw_extra_first_frame
    with eotw_extra_first_scene
    pause 0.55
    window auto
    "那次我弯腰捡东西，顺手扶了一下楼道里的木栏杆。"

    "手上一用力，指甲竟像是陷进了木头里。"

    "...木头裂了？还是我按得太重？"

    # 低头检查：宽幅手部特写把指尖留在对话框上方。
    scene eotw_extra_first_hand at eotw_extra_first_frame
    with eotw_extra_first_cut
    "我赶紧挪开手，凑近一看，栏杆光溜溜的，别说裂口，连道划痕都没有。"

    "刚才光顾着捡东西，没看仔细，说不定是看错了。再试一下。"

    scene cg 0801ming1 at eotw_extra_first_frame
    with eotw_extra_first_cut
    "我把手放回原处，这回盯紧了指尖，一点点往下按。"

    # 同一构图再现，强调这次是核实，而非新的闪回或新一次故障。
    scene eotw_extra_first_hand at eotw_extra_first_frame
    with eotw_extra_first_cut
    "指甲又陷了进去，指尖却不疼，也没有扎进木头的感觉。"

    "手一挪开，栏杆上仍旧连个印子都没有。"

    "那从另一边摸呢？"

    "我伸手绕到栏杆另一侧，想摸摸刚才按过的地方。"

    # 画面停住；不画出原素材没有的屏障或穿模动作。
    pause 0.22
    "手却停在了半空，离栏杆只差一点，怎么也伸不过去。"

    "眼前明明是空的，摸着却像隔了层什么。"

    "空气墙？"

    "我转了转手腕，换个角度往前探，还是伸不过去。"

    "我索性弯下腰，把手放低了再试，指尖还是停在同一个地方。"

    scene eotw_extra_first_face at eotw_extra_first_frame
    with eotw_extra_first_reaction
    "我慢慢站直，后背一阵发凉。"

    "刚才还能说是看错了，可手怎么会被挡住？"

    # 夜间记录直接承接原文地点变化；现有桌前CG也是同一套JK。
    window hide
    scene cg 0801ming2 at eotw_extra_first_frame
    with eotw_extra_first_night
    pause 0.25
    window auto
    "晚上回到房间，我翻出笔记本，想把今天的事记下来。"

    "今天碰到了一件没法解释的怪事。"

    show cg 0801ming2 at eotw_extra_first_doubt
    "写到这里，我停了笔。"

    "白天明明试了好几次，手就是伸不过去。可现在回想起来，连我自己都觉得荒唐。"

    # =========================
    # 第二天
    # =========================
    # 外传第二天：醒来先看空房间，直到坐到桌前才出现JK立绘。
    $ day_label = "第二天"
    show screen date_badge
    window hide
    hide screen eotw_extra_second_note
    scene bg eotw_extra_second_ceiling at eotw_extra_second_wake
    with eotw_extra_first_scene
    window auto
    "第二天醒来，我刚想起床，又停了下来。"

    "昨晚睡前好像还惦记着什么要紧事，可我望着天花板想了一会儿，连是什么事都记不起来。"

    window hide
    scene bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_neutral_1 at eotw_extra_first_pose
    with eotw_extra_first_reaction
    window auto
    "也许只是个梦。我起身坐到桌前，翻开笔记本。"

    scene bg girl_room_day at eotw_extra_second_paper_bg
    show screen eotw_extra_second_note("knowledge")
    with eotw_extra_second_note_cut
    "我什么时候抄了这么多东西？"

    "一页页全是知识点。我平时明明都直接记在教材上。"

    "再仔细看，确实是我的字。"

    # 复用昨夜同一桌前CG，承接她主观上确实记得的画面。
    hide screen eotw_extra_second_note
    scene cg 0801ming2 at eotw_extra_second_memory
    with eotw_extra_second_note_cut
    "昨晚在桌前抄这些东西的事，我也记得清清楚楚。"

    scene bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_wry_1 at eotw_extra_first_pose
    with eotw_extra_second_memory_cut
    "我有这么闲吗...翻一下书就有的东西，干吗费劲抄这么多？"

    # 合上再打开：纸面内容保持一致，避免把她的验证演成已经发生改写。
    scene bg girl_room_day at eotw_extra_second_paper_bg
    show screen eotw_extra_second_note("closed")
    with eotw_extra_second_note_cut
    pause 0.18
    show screen eotw_extra_second_note("knowledge")
    with eotw_extra_second_note_cut
    "我把本子合上，又翻开。还是那些字。"

    hide screen eotw_extra_second_note
    scene bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_skeptical_1 at eotw_extra_first_pose
    with eotw_extra_second_note_cut
    "难道有人动过这个本子？"

    pause 0.18
    "那我怎么还记得自己写过？总不能连这段记忆都是假的吧。"

    show ji chinside_sailor_worried_1 at eotw_extra_first_pose
    with eotw_extra_first_expression
    "...早上想不起的那件事，会不会也跟这个有关？"

    "也许我昨晚想记下的，根本不是这些知识点。"

    # 她捏住页角，不再翻页；同一页停住，留给推理和犹疑。
    scene bg girl_room_day at eotw_extra_second_paper_bg
    show screen eotw_extra_second_note("knowledge")
    with eotw_extra_second_note_cut
    "我捏着页角，又看了一遍那些字。"

    "可昨晚坐在这里抄写的情形，我明明记得。"

    hide screen eotw_extra_second_note
    scene bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_serious_1 at eotw_extra_first_pose
    with eotw_extra_second_note_cut

    scene bg girl_room_day at eotw_extra_second_paper_bg
    show screen eotw_extra_second_note("ready")
    with eotw_extra_second_note_cut
    "我拿起笔，在那几行知识点下面添了一句。"

    # 提醒只在原文写下此句时出现，全文一致；不提前揭露第三天结果。
    show screen eotw_extra_second_note("reminder")
    with eotw_extra_second_note_cut
    "看到这些知识点，先想想自己的记忆有没有被改过。"

    "我放下笔。也许是我想多了，可不弄清楚总觉得不踏实。"

    hide screen eotw_extra_second_note
    scene bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_serious_1 at eotw_extra_first_pose
    with eotw_extra_second_note_cut
    "明早起来先翻开看看，这句话要是还在，就接着查。"

    show ji chinside_sailor_worried_1 at eotw_extra_first_pose
    with eotw_extra_first_expression
    "要是连这句话也被换掉了呢？"

    "...我又不爱抄这些东西，明天再看见，总该还会觉得不对劲吧。"

    # 外传下一天继续原流程，清除本场专用纸面。
    hide screen eotw_extra_second_note

    # =========================
    # 第三天
    # =========================
    # 第三天：沿用前一天醒来的取景，五点的房间略暗，先不出现站姿。
    $ day_label = "第三天"
    show screen date_badge
    window hide
    hide screen eotw_extra_second_note
    hide screen eotw_extra_third_note
    scene bg eotw_extra_second_ceiling at eotw_extra_third_dawn
    with eotw_extra_first_scene
    window auto
    "第三天醒来时才五点，闹钟都还没响。"

    "...我是不是打算起来做什么来着？"

    window hide
    scene bg girl_room_day at eotw_extra_third_dawn
    with eotw_extra_first_reaction
    window auto
    "我坐在床边想了半天，还是没想起来，索性先去洗漱。"

    show ji chinside_sailor_thoughtful_3 at eotw_extra_first_pose
    with eotw_extra_first_reaction
    "可能又做梦了吧。"

    "快高三了，连觉都睡不踏实。"

    # 提醒已在昨夜被替换；打开即是结果，不在眼前播放擦字或改写。
    scene bg girl_room_day at eotw_extra_third_paper_bg
    show screen eotw_extra_third_note
    with eotw_extra_second_note_cut
    "起都起来了，复习一会儿吧。我翻开桌上的笔记本。"

    pause 0.20
    "我有复习就打开笔记本的习惯吗？"
    "突然一股寒意爬上了我的脊背。"
    
    pause 0.20
    "...怎么抄了这么多知识点，密密麻麻好几页，还全是课本上最基础的东西？"

    "我从初中起就按老师教的，直接在教材上记笔记，干吗又单独抄一遍？"

    # 只是她记得自己曾在这里写字；沿用同一CG，不新增虚构经历。
    hide screen eotw_extra_third_note
    scene cg 0801ming2 at eotw_extra_second_memory
    with eotw_extra_second_note_cut
    "但...这确实是我的字。"
    "就连昨晚坐在这里抄笔记这件事，我也记得。"

    scene bg girl_room_day at eotw_extra_third_dawn
    show ji chinside_sailor_skeptical_1 at eotw_extra_first_pose
    with eotw_extra_second_memory_cut
    "而且前天在这儿抄知识点的事我也记得，可就是想不起为什么要抄。"

    show ji chinside_sailor_wry_1 at eotw_extra_first_pose
    with eotw_extra_first_expression
    "还连着抄了两天...我到底图什么？"


    # 从抱怨转入推理，人物位置与目光保持稳定。
    show ji chinside_sailor_serious_1 at eotw_extra_first_pose
    with eotw_extra_first_expression
    "昨天看到这些，我就没觉得奇怪？"
    "可我只记得昨晚一直在抄笔记，却想不起来刚翻开本子时是什么反应是什么样的。"

    "前天会不会是想记下什么要紧事，免得自己忘了？"

    "要是昨天看到的也是这些知识点，我应该也会觉得不对劲吧。"

    show ji chinside_sailor_thoughtful_3 at eotw_extra_first_pose
    with eotw_extra_first_expression
    "那我会不会也写了句话，提醒自己这本子不对劲？"

    # 推出昨天也写过提醒时，仍只给今天实际看见的纸面。
    scene bg girl_room_day at eotw_extra_third_paper_bg
    show screen eotw_extra_third_note
    with eotw_extra_second_note_cut
    "要是真留过提醒，它大概也变成了这些知识点。"

    "我试着回想，想起的却还是坐在桌前抄写的情形。"

    hide screen eotw_extra_third_note
    scene bg girl_room_day at eotw_extra_third_dawn
    show ji chinside_sailor_wry_1 at eotw_extra_first_pose
    with eotw_extra_second_note_cut
    "我还是不信自己会没事抄这东西抄两天。"

    show ji chinside_sailor_worried_1 at eotw_extra_first_pose
    with eotw_extra_first_expression
    pause 0.18
    "可最开始想记的是什么"
    "我还是一点头绪都没有。"

    scene bg girl_room_day at eotw_extra_third_paper_bg
    show screen eotw_extra_third_note
    with eotw_extra_second_note_cut
    "前天写了，昨天也写了，会不会是因为写了什么？"
    "那今天先不写试试？"

    "我看着那几页字，有点不敢再往下写了。"

    "要是记忆也跟着变了，我就又只会记得自己在抄知识点。"
    "如果那时候我连做这件事都不感到违和"
    "那就完蛋了。"

    # 决定只记在心里；不给落笔动作，也不添加新的纸面文字。
    hide screen eotw_extra_third_note
    scene bg girl_room_day at eotw_extra_third_dawn
    show ji chinside_sailor_serious_1 at eotw_extra_first_pose
    with eotw_extra_second_note_cut
    "那今天就什么都不做吧。"

    "明天醒来再看看还能记得多少。"

    show ji chinside_sailor_worried_1 at eotw_extra_first_pose
    with eotw_extra_first_expression
    "可要是没用呢？"

    # 结尾再看一次同页，保持静止，留住“明天是否还会忘记”的疑虑。
    scene bg girl_room_day at eotw_extra_third_paper_bg
    show screen eotw_extra_third_note
    with eotw_extra_second_note_cut
    "我又看了一眼那几页笔记。"

    "希望那时候的自己能够解决这些谜团吧。"

    # 离开第三天时清理纸面，第四天沿用原来的日期和剧情。
    hide screen eotw_extra_third_note
    hide screen eotw_extra_second_note

    # =========================
    # 第四天
    # =========================
    # 第四天：确认昨日仍在；沿用醒来取景，先不给站姿。
    $ day_label = "第四天"
    show screen date_badge
    window hide
    hide screen eotw_extra_second_note
    hide screen eotw_extra_third_note
    hide screen eotw_extra_fourth_note
    scene bg eotw_extra_second_ceiling at eotw_rooms_girl_dawn
    with eotw_extra_first_scene
    window auto
    "第四天。"

    pause 0.25
    "...还在。"

    # 仍坐在床边，用空房间承接回想，起身后才出现人物。
    scene bg girl_room_day at eotw_rooms_girl_dawn
    with eotw_extra_first_reaction
    "我坐在床边回想昨天的事。"
    "没费什么劲就全想起来了，这才松了一口气。"

    show bg girl_room_day at eotw_rooms_bg
    with eotw_extra_first_reaction
    "昨天没在本子上写东西。会是这个原因吗？"

    # 前两天留下的知识点仍在，不播任何文字改写。
    scene bg girl_room_day at eotw_rooms_girl_paper_bg
    show screen eotw_extra_third_note
    with eotw_extra_second_note_cut
    "我起身翻开桌上的笔记本，字一点没变，那两天抄知识点的记忆也还在。"

    hide screen eotw_extra_third_note
    scene bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_skeptical_1 at eotw_rooms_girl_pose
    with eotw_extra_second_note_cut
    "看着就烦。可现在还得靠它们提醒我。"

    # 翻到新页，但笔又放下；这一页必须一直是空白。
    scene bg girl_room_day at eotw_rooms_girl_paper_bg
    show screen eotw_extra_fourth_note(0)
    with eotw_extra_second_note_cut
    "我翻到空白处，拿起笔又犹豫着放下。"
    "写下来可能会出事，以后不能想到什么就记什么了。"

    hide screen eotw_extra_fourth_note
    scene bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_worried_1 at eotw_rooms_girl_pose
    with eotw_extra_second_note_cut
    "可要是哪天又忘了，总得给自己留点什么吧。"

    "要是前两天也写“记忆出了问题”这件事，恐怕也出问题了。"

    show ji chinside_sailor_thoughtful_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "要不换个写法？自己看得懂，别人翻到也只当我在胡扯。"

    show ji chinside_sailor_wry_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "...这不就是中二病吗？"


    show ji chinside_sailor_serious_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "试试看吧。"

    window hide
    scene bg mall_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto
    "要装就装像点。"

    show ji chinside_sailor_neutral_1 at eotw_rooms_girl_pose
    with eotw_extra_first_reaction
    "下午我去商场挑了几个小摆件和手办。"

    show ji chinside_sailor_wry_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "开学就把这些摆到课桌上，想不被注意都难。"

    "我也可以学班里同学那样，在校服后背画点动漫图案。"

    show ji chinside_sailor_confident_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "有了这些，再往本子里写点奇怪设定，别人多半只会觉得我中二病犯了。"

    # 自嘲收住：她是在给自己设提醒，不是真的相信这套人设。
    show ji chinside_sailor_serious_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    pause 0.18
    "不过，我可得记清楚自己为什么要这样做。"

    "就算记忆再出问题，看到桌上摆着这么一堆东西，总该犯嘀咕吧。"

    show ji chinside_sailor_thoughtful_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
  

    window hide
    scene bg girl_room_night at eotw_rooms_bg
    with eotw_extra_first_night
    window auto
    "晚上回到房间，我把新买的手办摆上书桌。"
    "又翻出校服，学班里同学那样在后背画了个动漫图案。"

    show ji chinside_sailor_wry_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_reaction
    "一想到明天要穿这件校服，课桌上还得摆着手办，我就有点想反悔。"

    show ji chinside_sailor_serious_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "算了。丢点脸也无所谓，总比下次醒来什么都发现不了强。"

    # 改用书桌的台灯，打开空白新页。不能照写的词只在旁白出现。
    scene bg girl_room_lamplight at eotw_extra_fourth_paper_night
    show screen eotw_extra_fourth_note(0)
    with eotw_extra_second_note_cut
    "我重新翻开笔记本。这回还是别直接写“异常”“空白”“记录会出问题”这些话了。"

    # 纸面按四条原文逐句出现，不先把谜底摆满。
    "我想了想，编了一个关于勇者的故事。"

    show screen eotw_extra_fourth_note(1)
    with eotw_extra_fourth_ink
    "勇者被召唤到了异世界。"

    show screen eotw_extra_fourth_note(2)
    with eotw_extra_fourth_ink
    "可他已经不记得自己是勇者。"

    show screen eotw_extra_fourth_note(3)
    with eotw_extra_fourth_ink
    "魔王篡改了他的记忆，让他为自己效忠。"

    show screen eotw_extra_fourth_note(4)
    with eotw_extra_fourth_ink
    "每当他察觉自己的身份，魔王便会再改写一次他的记忆。"

    "看起来只是几句故事设定。这样写会不会出问题呢？"

    "哪天再读到这个故事，我会怀疑自己吗？"

    "就算这几句也留不住，桌上的这些手办...或许还能提醒我一下。"

    hide screen eotw_extra_fourth_note
    scene bg girl_room_lamplight at eotw_rooms_bg
    show ji chinside_sailor_worried_1 at eotw_rooms_girl_night_pose
    with eotw_extra_second_note_cut
    pause 0.20
    "可谁知道呢，一切只能等到明天才能告诉我答案。"

    # 到原文真正落句号时才补齐标点；没有把故事改成知识点的假预演。
    scene bg girl_room_lamplight at eotw_extra_fourth_paper_night
    show screen eotw_extra_fourth_note(4, finished=True)
    with eotw_extra_second_note_cut
    "..."
   

    hide screen eotw_extra_fourth_note
    scene bg girl_room_lamplight at eotw_rooms_bg
    show ji chinside_sailor_worried_1 at eotw_rooms_girl_night_pose
    with eotw_extra_second_note_cut
    "我把笔搁下，才发现指尖有点抖。"

    show ji chinside_sailor_worried_4 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "万一明早，这里又只剩下知识点呢？"

    scene bg girl_room_lamplight at eotw_extra_fourth_paper_night
    show screen eotw_extra_fourth_note(4, finished=True)
    with eotw_extra_second_note_cut
    "这几句话、刚买的东西，还有校服上的图案，我又看了一遍。"

    "希望明天还能留下来。"

    hide screen eotw_extra_fourth_note
    scene bg eotw_rooms_girl_desk_lamplight at eotw_extra_fourth_paper_night
    show screen eotw_extra_second_note("closed")
    with eotw_extra_second_note_cut
    "..."
    

    # 收束前传并清理纸面；后续原有解锁分支与第五天保持原样。
    hide screen eotw_extra_fourth_note
    hide screen eotw_extra_third_note
    hide screen eotw_extra_second_note
    scene bg eotw_rooms_girl_desk_lamplight at eotw_rooms_bg
    with eotw_extra_second_note_cut

    # 前传结束后，正文 8/31 尚未通关时停止继续播放。
    if (getattr(persistent, "main_time", 0) or 0) < 1:
        "（请通关正文部分再来看纪明烛视角吧）"
        jump extra_story_exit
    jump extra_0831


# =========================================================
# 8月31日 番外（解锁条件：正文8/31通关 -> persistent.main_time >= 1）
# =========================================================
label extra_0831:
    call extra_story_enter from _call_extra_story_enter_1
    $ eotw_ji_route_music("海上孤舟.ogg")
    $ day_label = "8月31日"
    show screen date_badge
    # 第五天早晨：醒来先确认记忆，笔记在伸手拿到之后才入画。
    window hide
    hide screen eotw_extra_second_note
    hide screen eotw_extra_third_note
    hide screen eotw_extra_fourth_note
    hide screen eotw_extra_fifth_friend
    scene bg girl_room_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto
    "第五天。8月31日。"

    pause 0.18
    "...昨天的事，我还记得。"

    # 四句故事完整保留下来，与昨晚落完句号的那页逐字一致。
    scene bg girl_room_day at eotw_rooms_girl_paper_bg
    show screen eotw_extra_fourth_note(4, finished=True)
    with eotw_extra_second_note_cut
    "我赶紧拿过笔记本，翻到昨晚写的故事。"

    pause 0.25
    "我没忘掉。"

    hide screen eotw_extra_fourth_note
    scene bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_content_1 at eotw_rooms_girl_pose
    with eotw_extra_second_note_cut
    "计划通...我神月夜才是唯一的神。"

    "再看纸上，那几句话也都还在，看来可以接着试试这种写法。"

    # 得意只留在自嘲；想到直接开口的风险，笑意才收住。
    show ji chinside_sailor_thoughtful_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "可我还是不太敢当面跟人说。"
    "要是那些笔记真被改过，直接说出来会不会也出一样的问题？"

    show ji chinside_sailor_serious_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "好不容易才记住这些，我可不敢拿来冒险，还是继续保持这种状态吧。"

    window hide
    scene bg school_gate at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto
    "今天返校，得去看分班表。"

    show ji armscrossed_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "我挤到公告栏前，在高三（2）班的名单里找到了自己的名字。"

    # 课堂验证：同一本设定本，不提前展示她尚未写下的其他内容。
    window hide
    scene bg classroom_day at eotw_rooms_bg
    with eotw_extra_first_scene
    scene bg classroom_day at eotw_rooms_girl_paper_bg
    show screen eotw_extra_fourth_note(4, finished=True)
    with eotw_extra_second_note_cut
    window auto
    "找到教室后，我收拾好座位，故意把写着那些设定的本子摊在桌角。"

    "前排有同学路过时看了一眼，先是愣住，接着笑着问我是不是最近番看多了。"

    hide screen eotw_extra_fourth_note
    show screen eotw_extra_second_note("closed")
    with eotw_extra_second_note_cut
    "我顺着嗯了一声，把本子合上。"

    hide screen eotw_extra_second_note
    scene bg classroom_day at eotw_rooms_bg
    show ji chinside_happy_1 at eotw_extra_fifth_ji
    with eotw_extra_second_note_cut
    "看样子，他只当我最近迷上了动画。我悄悄松了口气。"

    window hide
    scene bg corridor_day at eotw_rooms_bg
    with eotw_extra_first_scene
    # 校园段沿用当前阶段配乐。
    window auto
    show ji chinside_thoughtful_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "离下午报到还早，我就去校园里转了转，想找点不对劲的地方。"

    show ji chinside_worried_4 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "可直到中午，也没发现什么，倒觉得自己像个闲得没事的老大爷。算了，先回班吧。"

    window hide
    scene bg school_gate at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto
    "经过公告栏时，我看见一个男生站在分班表前。"

    # 人还没有转过来。留住环境和她的迟疑，声音退下，避免用正脸冒充背影。
    show bg school_gate at eotw_extra_fifth_notice
    with None
    pause 0.22
    "我停了下来。"

    show ji armscrossed_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "这个背影...我见过吧？"

    show ji armscrossed_talk_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "明明觉得自己认识他，我张了张嘴想叫一声，却不知道该叫什么。"

    show ji armscrossed_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.25
    "我又想了一会儿，还是没想起名字。"

    "我刚要走过去，就听见他在小声念名单，连自己的名字也念了出来。程溯。"

    # 正式搭话才揭示程溯正面，双人站位随后固定。
    show bg school_gate at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    show ji armscrossed_gentle_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "见他又从头看起，我凑了过去看看到底是怎么回事。"

    show ji armscrossed_teasing_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "你是高三（2）班的，对吧？"

    cheng "你怎么知道？"

    show ji armscrossed_gentle_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "他一下闭了嘴，又解释说，有几个名字没印象。"

    show ji chinside_happy_1 at eotw_extra_fifth_ji
    with eotw_extra_first_cut
    "我报上名字，他也跟着介绍了自己，像是头一回见我。"
    "有点不对劲..."
    "我为什么有一种之前认识他的感觉？"

    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.18
    "难道我们以前认识，却都忘了对方？"

    "至少这次得把名字留下。"

    # 借还手机靠原文交代，不移动托腮立绘去假装伸手。
    show ji chinside_thoughtful_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "我借来他的手机，用自己的手机扫了他的二维码，发完好友申请就把手机还给了他。"

    show ji chinside_reassuring_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "这样就不会再忘掉了吧。"

    show screen eotw_extra_fifth_friend
    with eotw_extra_fourth_ink
    "我低头看了眼刚发出的好友申请。"
    "程溯，好熟悉的名字..."

    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "不过刚说上几句话，就找人家要手机，是不是太自来熟了？"

    "他看起来有点没反应过来，还有点呆。"
    "算了，至少以后还能找到他。"

    hide screen eotw_extra_fifth_friend
    show ji chinside_thoughtful_1 at eotw_extra_fifth_ji
    with eotw_extra_second_note_cut
    "我想问问他，是不是也遇到过什么怪事。"

    pause 0.20
    "可说出来会不会也出问题？还是换个说法，装作在念动画台词好了。"

    # 故弄玄虚仍是一句轻声试探，不压黑、不抖动、不突然放大。
    show ji chinside_talk_calm_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression

    ming_me "我们都是迷路的羔羊，可问题是，连牧羊人也不记得回家的路了。"

    show ji chinside_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "他有些不知所措，但还是道了谢，说要先回班占个座位。"
    "果然第一次在别人面前说这些台词有点尴尬啊..."

    show ji chinside_happy_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "先聊到这儿吧，晚自习再和他聊聊好了。"
    "到时候可不能说的那么隐晦了。"

    window hide
    hide screen eotw_extra_fifth_friend
    scene bg corridor_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto
    "我带他走进教学楼，到楼梯口给他指了教室的方向，自己上了另一边的楼梯。"

    # 分开以后留下空走廊，让名字成为本场的落点。
    pause 0.28
    "走了几步，我又默念了一遍他的名字。"
    "程溯，这种熟悉的感觉到底是怎么回事..."

    # 纸面、申请卡和人物已收起；后面的天台CG与原文保持原样。
    hide screen eotw_extra_fourth_note
    hide screen eotw_extra_second_note
    hide screen eotw_extra_fifth_friend

    # 天台：先给空景，再看见独自整理思绪的她。
    window hide
    scene bg sky_day at eotw_rooms_bg
    with eotw_extra_first_scene
    pause 0.18
    window auto
    "我上了天台。"

    window hide
    scene cg 0831ming5 at eotw_extra_roof_cg
    with eotw_jic_cg_reveal
    pause 0.20
    window auto
    "门刚推开，风就把头发吹到了脸上。我拨开头发，走到栏杆边。"

    "这里没人，楼下的说话声也听不清了。"

    # 原画中的笔记已在手里；静持，不另贴与本场不一致的纸面。
    pause 0.16
    "我翻开笔记本，用手按住被风吹起的纸页，想再看看昨晚留下的那几句话。"

    "纸上又是勇者，又是魔王。难怪那同学要问我是不是番看多了。"

    "不过能记得昨晚为什么这样写已经很不错了。"

    pause 0.18
    "虽说有些尴尬，但还是先这样吧。"

    # 合本之后回到空景，不让举着开本的姿势继续抢占注意力。
    scene bg sky_day at eotw_rooms_bg
    with eotw_extra_first_reaction
    "风又掀起了纸页，我合上本子。"

    pause 0.20
    "我又想起了刚刚遇到的那个男生，程溯。"
    "我们以前到底认不认识，那么熟悉的名字到底是怎么回事。"

    window hide
    scene bg classroom_night at eotw_rooms_bg
    with eotw_extra_first_night
    window auto
    "又是无聊的晚自习。"

    show ji chinside_neutral_1 at eotw_extra_roof_ji
    with eotw_extra_first_reaction
    "我摊开练习册，侧过身，向同桌打听起来了程溯。"

    show lstudentA at eotw_extra_roof_classmate
    show ji chinside_thoughtful_1 at eotw_extra_roof_ji
    with eotw_extra_first_cut
    studenta_name "他啊？听说有超忆症。"

    studenta_name "看过的东西基本都记得住。"

    studenta_name "这你都忘啦？以前班里天天有人说。"

    studenta_name "长得又帅还是学神，酸死我了。"

    # 听完四句再回应，不让她跟着同桌的每句话开合嘴。
    show ji chinside_talk_calm_1 at eotw_extra_roof_ji
    with eotw_extra_first_expression
    pause 0.20
    ming_me "...超忆症。"

    # 注意力回到她自己；站位与大小不变。
    hide lstudentA
    with eotw_extra_first_cut
    ming_me "看过就记得住啊..."

    show ji chinside_confident_1 at eotw_extra_roof_ji
    with eotw_extra_first_expression
    "要是他也在场，我忘了的事，他会不会还记得？"

    "真能记住的话，有些我不敢一个人去查的事，或许就能靠他。"
    "等下课再问问吧。"

    show ji chinside_skeptical_1 at eotw_extra_roof_ji
    with eotw_extra_first_expression
    pause 0.20
    "可他中午不是说，有几个名字没印象吗？"
    "这到底是怎么回事..."

    window hide
    scene bg corridor_night at eotw_rooms_bg
    with eotw_jic_scene
    show chengsu at eotw_extra_roof_cheng
    with eotw_jic_entrance
    window auto
    "课间，我在走廊找到他。他正靠着栏杆发呆，被我一叫，还吓了一跳。"

    # 与正文同一场学号测试：从这里到返回教室，全程保留走廊CG。
    window hide
    scene eotw_jic_matte
    show cg 0831ming2 at eotw_jic_cg zorder 10
    with eotw_jic_cg_reveal
    window auto
    ming_me "来做个小测试，我的学号是多少？"

    show cg 0831ming1 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    cheng "12号。"

    show cg 0831ming2 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    ming_me "答对了。"

    # 下一问还没有出口。闭口差分保持到想清楚，不连续变焦或闪暗。
    show cg 0831ming1 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    pause 0.18
    "他连想都没想就答了出来。我差点就直接了当地问他最近身边有没有发生什么奇怪的事。"
    "就像是消失的记忆，被替换的事件这种。"

    pause 0.25
    "还是先别问了。万一直接说出来会出现什么问题呢，还是先谨慎一点好了。"

    "而且，我还不知道为什么他之前一直看着名单。"
    "好像是忘掉了什么东西一样..."
    "这个举动还是很奇怪的，在调查清楚他之前还是不要轻举妄动吧。"

    show cg 0831ming2 at eotw_jic_cg zorder 10
    with eotw_jic_expression
    "他又问起校服上的图案，我就顺着话头聊起记忆的事，可他还是没听懂。"

    # 铃声把试探打断；回到座位时清掉CG及其夜色底衬。
    play sound "<to 1.35>audio/sfx/eotw_school_bell_twice.wav" volume 0.28
    window hide
    scene bg classroom_night at eotw_rooms_bg
    with eotw_jic_scene
    window auto
    "上课铃响了，我先回了教室。"

    stop sound fadeout 0.20
    show lstudentA at eotw_extra_roof_classmate
    show ji chinside_thoughtful_1 at eotw_extra_roof_ji
    with eotw_extra_first_cut
    "我又问了问同桌，这才知道程溯暑假昏倒住过院，醒来后忘了些事。"

    show ji chinside_serious_1 at eotw_extra_roof_ji
    with eotw_extra_first_expression
    pause 0.22
    "原来还有这回事。我没有再追问。"
    "但还是不得不感叹高中生的情报网。"

    # 交回原有化学课入口：无普通人物、CG或铃声；恢复原段BGM7。
    hide ji
    hide lstudentA
    with eotw_extra_first_cut
    stop sound

    # 化学老师交代规矩。沿用正文教师大小，纸笔留在手里。
    show huaxue at eotw_chem_teacher
    with eotw_extra_first_cut
    chem_name "今晚不能带回家，就把书给我放桌子上，就给我放在右上角。"

    "复习册传到我手上时，前后几张桌子上也都摆了一本。"

    hide huaxue
    show ji chinside_thoughtful_1 at eotw_extra_roof_ji
    with eotw_extra_first_reaction
    "要是明天这些书不在桌上，会怎么样？"

    show ji chinside_serious_1 at eotw_extra_roof_ji
    with eotw_extra_first_expression
    "我又想起那些变掉的笔记。换成全班的书，会发生什么事情呢。"
    "到时候顺便看看程溯的反应，也顺带测试一下他的超忆症到底是怎么回事。"
    "如果明天他还能记住，那就能帮大忙了，当然这是最好的情况下。"
    "那么最坏的情况就是有关这些事的记忆被清空。"
    "如果程溯还记得那还好，如果不记得..."
    "那只能看明天的我能不能根据蛛丝马迹还愿真相了。"
    "不管了，我宁愿犯错，也不愿什么也不做。"

    # 时间过去，先留下空教室。收书的动作交给叙述，不用站姿假装搬书。
    window hide
    scene bg classroom_night at eotw_rooms_bg
    with eotw_extra_first_night
    window auto
    "放学后，我故意又写了几道题，等其他人先走。"

    pause 0.25
    "最后一个人出了门，走廊里的脚步声也渐渐远了。"

    # 空景只有一次很小的推近；不把电视设备架当成铁柜特写。
    show bg classroom_night at eotw_extra_hide_quiet
    pause 0.16
    "我沿着过道，把每张桌上的复习册收起来，分几趟抱到前面的铁柜里，往最里面塞。"

    pause 0.18
    "确定书都塞到了里面，我才关上柜门。"

    show bg classroom_night at eotw_rooms_bg
    show ji chinside_confident_1 at eotw_extra_roof_ji
    with eotw_extra_first_reaction
    "藏在这么里面，找书的时候应该不会先翻到吧。"

    # 沿用前几日同一本笔记的纸色与尺寸；无从得知的字迹不另编正文。
    hide ji
    show bg classroom_night at eotw_extra_hide_paper_bg
    show screen eotw_extra_second_note("knowledge")
    with eotw_extra_second_note_cut
    "我翻开笔记本，把刚才藏书的事写成一场“封印秘典”的仪式。"
    "别人就算翻到，多半也只会笑我几句。自己能看懂就行。"

    hide screen eotw_extra_second_note
    show bg classroom_night at eotw_rooms_bg
    show ji chinside_worried_1 at eotw_extra_roof_ji
    with eotw_extra_second_note_cut
    pause 0.18
    "我松开笔，才发现手心里都是汗。"

    # 门外是另一处空间。离开时清掉人物、笔记及背景虚化。
    window hide
    scene bg corridor_night at eotw_rooms_bg
    with eotw_jic_scene
    window auto
    "我合上笔记本，背着书包离开教室。"

    show ji chinside_worried_1 at eotw_extra_hide_corridor_ji
    with eotw_extra_first_reaction
    "刚出门，我又停了下来。要是连本子里的记录也没了呢？"

    # 原背景左侧有楼梯；消防柜在取景外，不用门框冒充柜缝。
    hide ji
    with eotw_extra_first_cut
    "走到楼梯拐角，我看见消防柜和墙之间有道窄缝。"

    pause 0.16
    "这道缝不显眼，平时应该没人特意往里看。"

    show bg corridor_night at eotw_extra_hide_paper_bg
    show screen eotw_extra_hide_note(0)
    with eotw_extra_second_note_cut
    "我从本子上撕下一页，想再留一份藏书的记录，又不敢写得太明白。万一真有什么在盯着呢？"

    pause 0.16
    "复习册...就叫炼金术的秘典吧。"

    # 字句随这一句阅读才出现，不提前显示另一句藏书位置。
    show screen eotw_extra_hide_note(1)
    with eotw_extra_fourth_ink
    "八月的最后一天，炼金术的秘典已经降临。"

    show screen eotw_extra_hide_note(2)
    with eotw_extra_fourth_ink
    "为避开观测者，我将它们封印在教室前方的铁柜之中。"

    # 纸条收起后，走廊恢复清晰，保持画面干净到“看不出来”。
    hide screen eotw_extra_hide_note
    show bg corridor_night at eotw_rooms_bg
    with eotw_extra_second_note_cut
    "我把纸折了两次，往缝隙深处塞好，又退开看了一眼。"

    pause 0.22
    "看不出来。"

    show ji chinside_worried_1 at eotw_extra_hide_corridor_ji
    with eotw_extra_first_reaction
    "哪天要是连藏书的事都忘了，但愿还能找见它。"

    show ji chinside_serious_1 at eotw_extra_hide_corridor_ji
    with eotw_extra_first_expression
    pause 0.20
    "明天上课就要用书了。到时候就能看看他们的反应了。"

    # 在原解锁分支之前清理本场：纸条、人物、背景效果和声音不带到次日。
    hide screen eotw_extra_second_note
    hide screen eotw_extra_hide_note
    hide ji
    hide huaxue
    show bg corridor_night at eotw_rooms_bg
    with eotw_extra_second_note_cut
    stop sound

    # 正文 9/1 尚未通关时，不允许从外传内部绕过解锁条件。
    if (getattr(persistent, "main_time", 0) or 0) < 2:
        "（请通关正文部分再来看纪明烛视角吧）"
        jump extra_story_exit
    jump extra_0901


# =========================================================
# 9月1日 番外（解锁条件：正文9/1通关 -> persistent.main_time >= 2）
# =========================================================
label extra_0901:
    $ day_label = "9月1日"
    call extra_story_enter from _call_extra_story_enter_2
    $ eotw_ji_route_music("海上孤舟.ogg")
    show screen date_badge

    # 新的一天先给家中空景，再让她确认昨天的记忆。
    window hide
    scene bg girl_room_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto
    "9月1日。"

    show ji chinside_sailor_skeptical_1 at eotw_rooms_girl_pose
    with eotw_extra_first_reaction
    "我醒来时，第一件事就是检查昨天的记忆还在不在。"

    show ji chinside_sailor_serious_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "昨天藏书的经过还记得，给笔记作伪装的办法也没忘。"
    "看来事情没我想的那么糟糕。"

    pause 0.14
    "那就继续。"

    show ji chinside_sailor_thoughtful_3 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "藏起来的那批复习册，今天就该用了。会是谁先发现不对劲呢？"

    # 教室与正文同一场事件：教师大小、站位和日间光线保持一致。
    window hide
    scene bg classroom_day at eotw_rooms_bg
    with eotw_workbook_scene
    show huaxue at eotw_workbook_teacher
    with eotw_workbook_entrance
    window auto
    chem_name "怎么回事？我叫大家拿复习册，怎么一个个的都没动静？"

    hide huaxue
    show ji chinside_worried_1 at eotw_extra_books_ji
    with eotw_workbook_attention
    pause 0.16
    "...来了。"

    "大家翻着书包和桌斗，却没有人拿出复习册。"

    show ji chinside_serious_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "书是我藏的。昨晚怎么塞进柜子，我还记得清清楚楚。"

    # 起身之后换成正文中的抱臂姿势；原位交叠，不用上下滑动模拟站起。
    show ji armscrossed_neutral_1 at eotw_extra_books_ji
    with eotw_workbook_attention
    "老师拍了拍我的桌子，叫我起来。我只好站起身。"

    show ji armscrossed_talk_calm_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    ming_me "老师，是不是您忘了发了。"

    show ji armscrossed_questioning_3 at eotw_extra_books_ji
    with eotw_extra_first_expression
    ming_me "你看，大家没有一个人拿出来本子的，是不是还在教务处？"

    show ji armscrossed_worried_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "话一出口，我就有点后悔了。"

    pause 0.24
    "大家都看着我，连翻书包的声音也停了。"

    "我等着有人反驳，却迟迟没人说话。"

    pause 0.16
    "我正想补一句“可能是我记错了”，赶紧把话圆回来。"

    # 后排接话；只做视线切换，两名同学的原文仍保留为原来的旁白引语。
    hide ji
    with eotw_workbook_attention
    "后排忽然有人接了话。"

    show lstudentA at eotw_workbook_student_left
    with eotw_workbook_entrance
    "“对对对，好像确实没发过。”"

    show lstudentB at eotw_workbook_student_right
    with eotw_workbook_entrance
    "“是啊，要是发了我肯定早拿回去了。”"

    "“那不就是还没发嘛！”"

    hide lstudentA
    hide lstudentB
    show ji armscrossed_worried_1 at eotw_extra_books_ji
    with eotw_workbook_quiet
    pause 0.22
    ming_me "..."

    show ji chinside_skeptical_1 at eotw_extra_books_ji
    with eotw_workbook_attention
    "刚才还在找书，怎么这会儿又都说没发过？他们是真不记得，还是在跟着我起哄？"

    # 她还不知道答案。环境轻微退到后面，人物不放大，不做故障效果。
    show bg classroom_day at eotw_extra_books_inner_bg
    show ji chinside_thoughtful_1 at eotw_extra_books_ji
    with eotw_workbook_attention
    # 全班改口后的静默持续到新书真的出现。
    "要是现在就把柜子打开，他们看见里面的书，又会怎么说？"

    "可要是教务处也拿不出书呢？老师又会怎么说？"

    show ji chinside_worried_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    pause 0.22
    "心跳越来越快。"

    show ji chinside_confident_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "我不敢再接话，却又想看看他们还能把这件事说成什么样。"

    # 老师的安排打断推测，恢复正常教室构图。
    hide ji
    show bg classroom_day at eotw_rooms_bg
    show huaxue at eotw_workbook_teacher
    with eotw_workbook_attention
    chem_name "快上来俩男的，跟我一起下去教务处问问领一批上来，快点。"

    hide huaxue
    show ji chinside_skeptical_1 at eotw_extra_books_ji
    with eotw_workbook_attention
    "还要领？昨晚不是说丢了就不补吗，难道还有多的？"

    show ji chinside_questioning_3 at eotw_extra_books_ji
    with eotw_extra_first_expression
    pause 0.16
    "我看着他们出了教室。"

    # 与正文同样用空教室略过取书时间，不把举拳或插袋立绘当成抱书动作。
    window hide
    scene bg classroom_day at eotw_rooms_bg
    with eotw_workbook_time
    window auto
    "没过多久，那两个男生真抱着新书回来了。"

    pause 0.28
    "我盯着他们手里的书。还真有？"

    show ji chinside_worried_1 at eotw_extra_books_ji
    with eotw_workbook_quiet
    "可昨晚我明明藏了那么多本。"

    show ji chinside_thoughtful_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "总不能真是凭空冒出来的吧。"

    "也许老师只是随口吓唬我们，其实教务处还留了些。"

    show ji chinside_skeptical_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "可也太巧了。我刚说完没发，大家就全这么说，还真又领来一批。"

    show ji chinside_serious_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    pause 0.18
    "光坐在这儿猜也没用，得找机会去教务处问问到底备了多少册。"
    "放学再检查一下柜子，看看昨晚藏的那批还在不在。"

    show ji armscrossed_worried_1 at eotw_extra_books_ji
    with eotw_workbook_attention
    "先是那些莫名其妙的笔记，现在连昨晚发书的事也没人认了。"

    "这到底是怎么回事啊？"

    show ji armscrossed_serious_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    pause 0.16
    "我回头想看看有没有谁也觉得奇怪，可已经没人再提这件事了。"

    # 视线回到全班。此刻只写到同学翻书，不用两张站姿重复冒充动作。
    hide ji
    with eotw_workbook_quiet
    "我又看向刚才接话的几个同学。"
    "他们已经翻起新发的复习册，谁也没问昨天那本去了哪，好像真是头一回领到。"

    show ji chinside_worried_1 at eotw_extra_books_ji
    with eotw_workbook_quiet
    "假如他们真不记得昨晚发过书..."

    # 最孤立的一问只让环境略微靠近，人物及眼睛保持原位。
    show bg classroom_day at eotw_extra_books_isolated_bg
    pause 0.22
    "为什么我还记得？"

    "我连昨晚怎么藏书的都记得。总不能就漏了我一个吧？"

    "他们该不会...真的像游戏里的NPC一样吧？"

    # 转向程溯时解除主观取景。现有立绘只用于辨认人物，不另加低头动画。
    hide ji
    show bg classroom_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    with eotw_workbook_quiet
    "不对，程溯呢？他没跟着翻书，还低着头盯着桌面。"

    pause 0.18
    "他是不是也觉得不对劲？"

    hide chengsu
    show ji chinside_gentle_1 at eotw_extra_books_ji
    with eotw_workbook_quiet
    "我盯着他看了一会儿，心里稍微踏实了点。"

    "哪怕再有一个人记得也好。"

    show ji chinside_thoughtful_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "可他一直没抬头，我也看不出什么。"

    "他记性那么好，是不是就不会跟着别人忘？"

    show ji chinside_serious_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    pause 0.18
    "得找机会问问他还记不记得昨晚发书的事。"

    # 交回原有上午课间段，只留下正常教室与纪的校服立绘。
    hide huaxue
    hide lstudentA
    hide lstudentB
    hide chengsu
    show bg classroom_day at eotw_rooms_bg
    stop sound

    hide chengsu
    with dissolve



    # 延续复习册场的站位。她仍在等，不移动人物来表现反复张望。
    show ji chinside_worried_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "几次下课，我都以为程溯要过来了。他却只是朝这边看了看。"
    "不主动的男生真是麻烦..."

    hide ji
    with eotw_ji_anchor_empty
    "午休铃响后，他和那两个女生一起出了教室。"

    # 教务处老师没有具名，也没有登记表特写素材；让办公室空景承接原旁白。
    window hide
    scene bg office_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto
    "我也去教务处打听了昨天领书的事，问还有没有剩下的。"

    "老师却说，我们班昨天根本没来领，今天早上才拿走四十本。"

    show bg office_day at eotw_extra_anchor_office_focus
    pause 0.16
    "她指了指登记表，上面只有今天领书的那一条。"

    pause 0.22
    "不记得也就罢了，怎么连昨天领书的那条记录都找不到？"

    # 下午回班，恢复完整教室和相同的立绘大小。
    window hide
    scene bg classroom_day at eotw_rooms_bg
    with eotw_extra_first_scene
    show ji chinside_thoughtful_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    window auto
    "下午回到教室，我还在等程溯开口。"

    show ji chinside_worried_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "一直等到下午放学他也没来。难道真打算就这么算了？"
    "还是说他也不记得了？"
    "想到这里一股空虚和无助的感觉席卷全身。"
    "不行，我要主动出击..."

    show ji chinside_serious_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "但藏书和笔记的事还是先别告诉他吧。"
    "先说自己也记得练习册这件事，再看看他的反应。"

    # 时间跳到晚自习课间。先看到程溯，不把静态立绘做成靠栏杆的假动作。
    window hide
    scene bg corridor_night at eotw_rooms_bg
    with eotw_ji_anchor_scene
    show chengsu at eotw_extra_fifth_cheng
    with eotw_ji_anchor_empty
    window auto
    "第一节晚自习结束，我等门口的人散了才出去。程溯还靠在栏杆边。"

    # 用抱臂的轻笑开场；这里只是试探，还没有说出担忧。
    show ji armscrossed_teasing_1 at eotw_extra_books_ji
    with eotw_ji_anchor_pose
    ming_me "不卷了？在这站着有事？"

    cheng "我在等你。"

    cheng "你每次都会等人群差不多散了才出来。"

    show ji armscrossed_neutral_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    pause 0.16
    "等了一天，原来他也在等我。"

    show ji armscrossed_teasing_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "他果然问起了复习册。我没急着回答，先绕着问了几句，想知道他到底信不信自己的记忆。"

    # 拦住他是语气骤然认真，不把身体平移当成伸手阻拦。
    show ji armscrossed_talk_serious_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    ming_me "昨天发书的事，我也记得。"
    cheng "你也记得？那我得去跟猫猫她们说..."
    ming_me "先别跟别人说我也记得。"

    "还好程溯记得，要不然我真的要孤军奋战了。"
    "但这件事还是不要让太多人知道，总有一个预感..."
    "如果这件事和他们的记忆冲突了，会有更大的麻烦。"
    ming_me "能不能先替我记住今天这段话。"
    ming_me "我要是哪天也说，昨天根本没发过书..."
    ming_me "你就拿今天的话来问我，看看我还能不能想起来。"

    # 从提醒别人转向自己的需要。整段走廊只在这里换一次身体姿势。
    show ji chinside_teasing_1 at eotw_extra_books_ji
    with eotw_ji_anchor_pose
    "我还给这件事起了个名字，叫“观测者之门计划”。他听完，仍站在旁边等我往下说。"

    show ji chinside_thoughtful_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    pause 0.28
    "还有句话也想让他记着，可到了嘴边，还是有点说不出口。"

    # 与正文的同一句相接：先侧看，眼睛仍带高光；开口说出最坏的可能。
    show ji chinside_talk_worried_4 at eotw_extra_books_ji
    with eotw_extra_first_expression
    ming_me "还有，如果哪天...我也不见了。"

    ming_me "连身边的人都说，不记得有我这个人。"

    # 只在“你记得我”时回看一次，后两句保持同一表情和视线。
    show ji chinside_talk_worried_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    ming_me "只要你还记得我，就别当我从来没存在过。"

    ming_me "以后要是跟人说起我，记得把我讲得厉害一点。"

    # 没说出口的话留在她的表情里，不加闪白、故障或大幅推镜。
    show ji chinside_worried_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    pause 0.30
    "可不可以来找我？这句，我到底没问出口。"

    "我连藏书和笔记的事都还瞒着，哪好意思再让他答应这个。"

    # 等程溯答话时给他一个反应镜头，人物仍是原位、原大小。
    hide ji
    with eotw_ji_anchor_empty
    pause 0.24
    "程溯看着我，没有马上接话。"

    cheng "等等，你为什么会觉得自己会..."

    # 铃声直接接住尚未说完的提问，不预先停顿。
    play sound "<to 1.35>audio/sfx/eotw_school_bell_twice.wav" volume 0.28
    "上课铃响了。"

    # 临走把认真藏回浅笑；没有走路差分，就用原位淡换交代转身。
    hide chengsu
    show ji chinside_gentle_3 at eotw_extra_books_ji
    with eotw_ji_anchor_pose
    "我先转身回了教室，没等他问完。"

    hide ji
    with eotw_ji_anchor_empty
    pause 0.18
    "但愿今天这些话他都能记住。"

    # 接回原有写纸条场，走廊已清场。
    show bg corridor_night at eotw_rooms_bg
    stop sound

    # 从走廊回到座位。沿用前一晚散页版式，不把站姿当成伏案动作。
    window hide
    scene bg classroom_night at eotw_rooms_bg
    with eotw_extra_first_scene
    show bg classroom_night at eotw_extra_hide_paper_bg
    show screen eotw_extra_empty_note("witness", 0)
    with eotw_extra_second_note_cut
    window auto
    "坐回去以后，我又撕下一张纸，把刚才的事记下来。"

    show screen eotw_extra_empty_note("witness", 1)
    with eotw_extra_fourth_ink
    "九月的第一天，秘典已从众人的记忆中消失。"

    show screen eotw_extra_empty_note("witness", 2)
    with eotw_extra_fourth_ink
    "名为‘溯’者仍记得旧日，尚未随众人遗忘。"

    hide screen eotw_extra_empty_note
    show bg classroom_night at eotw_rooms_bg
    with eotw_extra_second_note_cut
    "我先把纸折好收起来。等到下个课间，才把它塞进消防柜后面那道缝里。"

    # 放学后的同一间教室。铁柜不在画面里，不把背景里的电视架当成它。
    window hide
    scene bg classroom_night at eotw_rooms_bg
    with eotw_extra_first_night
    window auto
    "放学后，我等同学都走了，才打开藏书的柜子。"

    # 书已经不在，先让空景停住；不提前给惊吓表情或故障画面。
    pause 0.38
    "书没了。"

    show bg classroom_night at eotw_extra_hide_quiet
    "我把旁边的东西都挪开，又伸手摸了摸柜子最里面。一本也没有。"

    show bg classroom_night at eotw_rooms_bg
    show ji chinside_worried_1 at eotw_extra_empty_school_ji
    with eotw_extra_first_reaction
    pause 0.18
    "昨晚明明是我亲手放进去的。书怎么也没了？"

    # 第二张纸是在离开教学楼之前写的。先清空纸面，不沿用第一张的字。
    window hide
    scene bg corridor_night at eotw_rooms_bg
    with eotw_extra_first_scene
    show bg corridor_night at eotw_extra_hide_paper_bg
    show screen eotw_extra_empty_note("erasure", 0)
    with eotw_extra_second_note_cut
    window auto
    "离开教学楼以前，我又写了一张纸条。"

    show screen eotw_extra_empty_note("erasure", 1)
    with eotw_extra_fourth_ink
    "九月的第一天，重访封印之地，秘典已不知所踪。"

    show screen eotw_extra_empty_note("erasure", 2)
    with eotw_extra_fourth_ink
    "观测者若能夺走记忆，会不会也能抹去秘典降临的痕迹？"

    hide screen eotw_extra_empty_note
    show bg corridor_night at eotw_rooms_bg
    with eotw_extra_second_note_cut
    "我把这张也折好，塞进消防柜后面。"

    play sound "<to 1.35>audio/sfx/eotw_school_bell_twice.wav" volume 0.22
    "封校铃响了。我确认纸条已经塞好，赶紧往校门走。"

    # 原文明说还没换校服。坐下的动作留在空房，不让站姿滑向床铺。
    stop sound fadeout 0.20
    window hide
    scene bg girl_room_night at eotw_rooms_bg
    with eotw_extra_first_night
    window auto
    "回到家，我连校服都没换就坐到了床边。"

    show bg girl_room_night at eotw_rooms_girl_paper_bg
    show screen eotw_extra_second_note("knowledge")
    with eotw_extra_second_note_cut
    "我翻开笔记本，又看了一遍昨晚藏书的记录。"

    # 从纸面切回她的思考，保持家中既有位置与大小。
    hide screen eotw_extra_second_note
    show bg girl_room_night at eotw_rooms_bg
    show ji chinside_worried_1 at eotw_rooms_girl_night_pose
    with eotw_extra_second_note_cut
    "同学说没发过，教务处昨天也没登记，连我藏的书都不见了。"

    show ji chinside_serious_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "就像是只发生了一个小插曲而已，然后这个世界照常运行。"

    show ji chinside_thoughtful_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "书是谁搬走的？还是说，根本就不用谁来搬？"

    # 只写原文明示的三个字母；划掉的是猜测，纸面没有新增结论。
    hide ji
    show bg girl_room_night at eotw_rooms_girl_paper_bg
    show screen eotw_extra_empty_notebook("crossed")
    with eotw_extra_second_note_cut
    "我在纸上写了“NPC”，盯着看了片刻，又把它划掉。"

    "他们改口快得吓人，我话才说完，就有人跟着说没发过。"
    "可就凭这几句话，我还是没法把那些同学当成一群假的人。"

    hide screen eotw_extra_empty_notebook
    show bg girl_room_night at eotw_rooms_bg
    show ji chinside_serious_1 at eotw_rooms_girl_night_pose
    with eotw_extra_second_note_cut
    "程溯也没忘。我们两个到底和别人有什么不一样？"

    show ji chinside_worried_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "可今天记得，明天呢？"

    show ji chinside_uneasy_2 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    pause 0.18
    "明明记得自己抄了那些知识点，我却连为什么要抄都说不清。"

    # 顶灯熄灭、台灯留下。新记录没有逐字正文，只画不可读的笔迹。
    window hide
    hide ji
    scene bg girl_room_lamplight at eotw_rooms_bg
    with eotw_rooms_light_change
    show bg girl_room_lamplight at eotw_rooms_girl_paper_bg
    show screen eotw_extra_empty_notebook("coded")
    with eotw_extra_second_note_cut
    window auto
    "我重新编了几句，把今天的事和那些猜测都藏进故事里。"

    pause 0.18
    "我又读了一遍，生怕写得太绕，明天连自己都看不懂。"

    hide screen eotw_extra_empty_notebook
    show bg girl_room_lamplight at eotw_rooms_bg
    show ji chinside_worried_1 at eotw_rooms_girl_night_pose
    with eotw_extra_second_note_cut
    pause 0.22
    "可明天的我，会不会又以为这是闲着没事编的？"

    show ji chinside_serious_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "到时候可别顺手撕了啊。好歹多看两眼。"

    # 合本、关灯、躺下之后只留同一房间的暗天花板。
    window hide
    scene bg eotw_rooms_girl_ceiling_dark at eotw_rooms_bg
    with eotw_extra_first_night
    window auto
    "我合上本子，关灯躺下。"

    pause 0.40
    "过了好一会儿，手才从封面上挪开。"

    # 在原通关门槛前清理本场展示；不修改锁定提示、重启或次日跳转。
    hide screen eotw_extra_empty_note
    hide screen eotw_extra_empty_notebook
    hide screen eotw_extra_second_note
    hide ji
    stop sound

    if (getattr(persistent, "main_time", 0) or 0) < 3:
        "（请通关正文部分再来看纪明烛视角吧）"
        jump extra_story_exit
    jump extra_0902


# =========================================================
# 9月2日 番外
# =========================================================
label extra_0902:
    $ day_label = "9月2日"
    show screen date_badge
    call extra_story_enter from _call_extra_story_enter_3
    $ eotw_ji_route_music("海上孤舟.ogg")

    # 清晨先看房间，再翻昨晚的同一本笔记。沿用家中光线与取景。
    window hide
    scene bg girl_room_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto
    "9月2日。"

    show bg girl_room_day at eotw_rooms_girl_paper_bg
    show screen eotw_extra_empty_notebook("coded")
    with eotw_extra_second_note_cut
    "我翻开本子，又从头想了一遍昨天的事。"

    hide screen eotw_extra_empty_notebook
    show bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_thoughtful_1 at eotw_rooms_girl_pose
    with eotw_extra_second_note_cut
    "明明才过了一晚，我却得逐句看过去，生怕漏了什么。"

    show ji chinside_sailor_serious_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "还好，昨晚写下的这些，都还记得。"

    window hide
    scene bg classroom_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto
    "第一节课开始时，班主任提起了程溯他们昨晚的事。"

    # 主线同一位班主任、同一尺寸。原文仍按纪明烛听见的引语呈现。
    show laoban at eotw_aftercare_pose(960)
    with eotw_extra_first_cut
    "“昨晚去趟图书馆，把你们几个折腾得够呛吧？”"

    # 视线离开讲台。笔停下时先留空景，下一句才显出她的反应。
    hide laoban
    show bg classroom_day at eotw_extra_books_inner_bg
    with eotw_extra_first_cut
    "底下还有人笑。我把笔停了下来。"

    pause 0.20
    show ji chinside_serious_1 at eotw_extra_books_ji
    with eotw_extra_first_reaction
    "...图书馆。"

    show ji chinside_thoughtful_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "他们昨晚去过那里？下课得听听他们怎么说。"

    # 她在一旁听到聊天，两位同学各自停在固定位置，不让立绘追着台词移动。
    window hide
    scene bg corridor_day at eotw_rooms_bg
    show mao leanforward_neutral_1 at eotw_aftercare_pose(520)
    show zhu wavehip_confident_1 at eotw_aftercare_pose(1400)
    with eotw_extra_first_scene
    window auto
    "课间走到走廊上，正好听见茂灿星和朱小悠在聊昨晚的事。"

    show mao leanforward_confused_1 at eotw_aftercare_pose(520)
    with eotw_extra_first_expression
    mao_name "然后就出不去了啊。我们在里面转了半天。"

    show zhu wavehip_surprised_1 at eotw_aftercare_pose(1400)
    with eotw_extra_first_expression
    zhu_name "我就说嘛，昨天中午那瓶水，我又没使多大劲，怎么滚了那么远。"

    show zhu wavehip_teasing_1 at eotw_aftercare_pose(1400)
    with eotw_extra_first_expression
    zhu_name "我看啊，就是那本诅咒之书闹的。"

    # 从旁听切到她心里串起的两条线索，不把猜测做成已发生的闪回。
    hide mao
    hide zhu
    show bg corridor_day at eotw_extra_books_inner_bg
    with eotw_extra_first_reaction
    "瓶子滚得蹊跷，人也在里面绕不出来。"

    show ji chinside_thoughtful_1 at eotw_extra_books_ji
    with eotw_extra_first_cut
    "这两件事会不会有关？"

    # 时间到了午休，思考落成行动；同姿势原地淡化，恢复走廊全景。
    window hide
    scene bg corridor_day at eotw_rooms_bg
    show ji chinside_serious_1 at eotw_extra_books_ji
    with eotw_extra_first_scene
    window auto
    "午休一到，我就往图书馆走。"
    "程溯多半也会来，他连那批书都放不下，更何况昨晚的事。"

    # 与主线同事件一致：仍在图书馆门外的走廊，先看见程溯。
    window hide
    scene bg corridor_day at eotw_rooms_bg
    with eotw_extra_first_scene
    show chengsu at eotw_extra_fifth_cheng
    with eotw_extra_first_cut
    window auto
    "到了图书馆门口，我看见程溯正隔着玻璃往里看。"

    ming_me "你果然会来。"

    # “你果然会来”从画外说出；他回头才切到她带家徽的侧身姿势。
    show ji lookback_emblem_smirk_1 at eotw_extra_books_ji
    with eotw_extra_first_reaction
    "他回过头。"

    cheng "吃饭时间跑这儿来，你不饿啊？"

    show ji lookback_emblem_speaking_3 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "他果然还在想昨晚为什么没走出去。"

    # 玩笑收住。他记得昨天的事，才让她敢提出这次试验。
    show ji lookback_emblem_neutral_1 at eotw_extra_books_ji
    show bg corridor_day at eotw_extra_books_inner_bg
    with eotw_extra_first_cut
    pause 0.18
    "也是奇怪，区区图书馆怎么会迷路呢。"

    show ji lookback_emblem_serious_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "也许昨晚大家都顾着找路，没留意别人走到了哪儿。"
    "这回我就守在门口给他指路，让他自己走，兴许能看出哪里不对。"

    # 与主线一样，开始说明方案才转正面；换身体只做原位淡化。
    show bg corridor_day at eotw_rooms_bg
    show ji chinfront_confident_3 at eotw_extra_books_ji
    with eotw_extra_first_cut
    "我叮嘱他，学校里这些怪事先别到处说。要是真有人在动手脚，我不想让他们知道我们还记得。"
    cheng "你是说，有人在改大家的记忆？"
    ming_me "我怀疑是这样。可还不知道是谁，也不知道他们怎么做到的。"
    "那些动漫台词也是为了遮掩，真有人听见那当我中二病犯了就好。"
    "他的超忆症看起来还真挺靠谱。哪天我要是忘了，也许还能让他再提醒我一次。"

    # 推门行动交给旁白；保留门外空景，由后面的原场景切换进入馆内。
    hide ji
    hide chengsu
    with eotw_extra_first_reaction
    "他听完半信半疑。我按下门把，带他进去。"

    # 接回原水瓶实验：纸面与背景焦点均已复位。
    hide screen eotw_extra_empty_notebook
    show bg corridor_day at eotw_rooms_bg

    # 纪明烛外传／9月2日：先用客观插入镜头看瓶子；不把地面倾斜画成事实。
    window hide
    scene bg eotw_observer_floor at eotw_rooms_bg
    show eotw_observer_bottle still at eotw_observer_bottle_place
    with eotw_observer_scene
    pause 0.16
    show eotw_observer_bottle rolling at eotw_observer_bottle_roll
    $ eotw_observer_roll_sound()
    window show eotw_observer_window_in
    "我把水瓶横放在地上，它果然朝大厅中央滚出去好远才停下。"

    show eotw_observer_bottle settled at eotw_observer_bottle_settled
    $ renpy.music.stop(channel="eotw_bottle_fx", fadeout=0.12)
    with eotw_observer_expression
    "他蹲到瓶子旁边，侧着头看地面，随后又望向四周的书架。"

    scene bg library_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    show ji armscrossed_neutral_1 at eotw_extra_books_ji
    with eotw_observer_scene
    cheng "也许中间有点下凹，站着看不出来，瓶子才会往那边滚。"

    "他猜是地面和书架让人弄错了方向，说着又提起昨晚贴墙走时留下的手帕。"

    show ji armscrossed_skeptical_1 at eotw_extra_books_ji
    with eotw_observer_expression
    "他们贴着墙走，却又看见了自己放下的手帕。光说书架长得像，还是解释不通。"

    show ji chinfront_serious_1 at eotw_extra_books_ji
    with eotw_observer_pose_change
    "听起来还挺有道理，不过我还是想亲自试一次。"

    "我留在门边，让他从大厅中间走过来。真有哪里不对我应该也看得见。"

    "更何况我在门边，一出事我就开灯，实在不行再叫老师。"

    # 前两句是在想方案，到实际执行前仍是亮着灯的大厅。
    show ji chinfront_speaking_3 at eotw_extra_books_ji
    with eotw_observer_expression
    ming_me "来试一下。我拉窗帘、关灯。你站到大厅中间，我留在门边。"

    ming_me "我们都开手电。我一直照着你，你面朝我，听我指路，走到门口来。"

    show ji chinfront_neutral_1 at eotw_extra_books_ji
    with eotw_observer_expression
    cheng "你这是又要搞什么？"

    show ji chinfront_confident_3 at eotw_extra_books_ji
    with eotw_observer_expression
    ming_me "观测者之门计划。"

    ming_me "一个人走，一个人看。"

    window hide eotw_observer_window_out
    scene bg library_day at eotw_rooms_bg
    show eotw_extra_observer_cheng as chengsu at eotw_extra_observer_cheng_far(False)
    with eotw_observer_scene
    window show eotw_observer_window_in
    "他叹了口气，拿着手机走到大厅中间。"

    # 遮帘、带门省略在避开窗户的书架切镜中；不伪造程溯拿手机的手势。
    scene bg eotw_observer_shelf at eotw_rooms_bg
    with eotw_observer_soft
    "我带上门，拉好窗帘，再回到门边关灯。"

    window hide eotw_observer_window_out
    scene bg eotw_observer_dark at eotw_rooms_bg
    with eotw_extra_observer_lights_out
    window show eotw_observer_window_in
    "灯一灭，窗户那边也黑了，连刚才窗帘边透进来的光都没了。"

    show bg eotw_extra_observer_phone at eotw_rooms_bg
    show eotw_extra_observer_cheng as chengsu at eotw_extra_observer_cheng_far
    with eotw_extra_observer_beam_on
    "我赶紧打开手电，照向程溯。"

    # 第二支手电只在近地面补一片光，不在空手上添加发光道具。
    show bg eotw_extra_observer_two_phones at eotw_rooms_bg
    with eotw_observer_expression
    "他也开了手电，却站着没动。"

    "我忍住开灯的念头，举着手机没动。他还在那儿，我看得见。"

    ming_me "往我这边走。"

    # 她留在门边：背景完全不动，只让走来的程溯有限靠近。
    show eotw_extra_observer_cheng as chengsu at eotw_extra_observer_cheng_approach
    "他朝我走过来，我站在门边没动，手机的光一直照着他。"

    show eotw_extra_observer_cheng as chengsu at eotw_extra_observer_cheng_arrived
    show bg eotw_extra_observer_door at eotw_rooms_bg
    with eotw_extra_observer_door_open
    "到了门边，我让开一点。"
    "他伸手拧开门，走廊里的光一下子照了进来。"

    window hide eotw_observer_window_out
    scene bg corridor_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    with eotw_observer_scene
    window show eotw_observer_window_in
    cheng "呼...出来了。"

    ming_me "..."

    # 只重新开灯，没有重新拉帘；取不含窗户的室内局部，随后回到门外。
    scene bg eotw_observer_shelf at eotw_rooms_bg
    with eotw_observer_soft
    "我伸手开了灯。程溯已经站到走廊里，回头等着我。"

    scene bg corridor_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    show ji armscrossed_speaking_2 at eotw_extra_books_ji
    with eotw_observer_scene
    ming_me "这次倒是很顺利。"

    show ji armscrossed_talk_serious_1 at eotw_extra_books_ji
    with eotw_observer_expression
    "他说昨晚大家都被困在图书馆里了。我便把自己的猜测告诉他。"
    ming_me "会不会有人一直看着，这里的路就没法变了？"
    ming_me "毕竟只有观测人，人才能被观测。"

    show ji armscrossed_neutral_1 at eotw_extra_books_ji
    with eotw_observer_expression
    cheng "只是这种事情，还不能说明是“观测”起了作用吧。"

    show ji armscrossed_worried_4 at eotw_extra_books_ji
    with eotw_observer_expression
    "我看了眼门口，这次走的确实不是他们昨晚那条路。"

    show ji armscrossed_worried_1 at eotw_extra_books_ji
    with eotw_observer_expression
    "可灯灭的时候，连窗帘边的光都没了。这个又该怎么解释？"

    "算了，等再遇上的时候，就先照今天的办法试。能把人带出来就好。"

    show ji chinside_talk_worried_1 at eotw_extra_books_ji
    with eotw_observer_pose_change
    ming_me "以后要是又走不出去，先看看外面还有没有人在看着你。"
    ming_me "有的话...让他留在那儿。别让他也跟着你走。"

    "我跟着他出了图书馆，顺手带上门。午休也快结束了。"

    # 本次实验止于嘱咐：清掉人物、瓶子及局部灯光，再交给原楼梯纸条段。
    window hide eotw_observer_window_out
    $ renpy.music.stop(channel="eotw_bottle_fx", fadeout=0.0)
    scene bg corridor_day at eotw_rooms_bg
    with eotw_observer_scene
    window show eotw_observer_window_in
    window auto

    # 纪明烛外传／第四份记录：沿用无人楼梯口，不补画原文未展示的柜后空间。
    window auto hide eotw_ghost_window_out
    scene bg corridor_day at eotw_rooms_bg
    show ji chinfront_serious_1 at eotw_extra_hide_corridor_ji
    with eotw_ghost_in
    window auto show eotw_ghost_window_in
    "和程溯分开后，我又去了那个没人的楼梯拐角，想趁着还记得，先把刚才的事记下来。"

    window auto hide eotw_ghost_window_out
    hide ji
    show bg corridor_day at eotw_extra_hide_paper_bg
    with eotw_ghost_pose_change
    show screen eotw_extra_record_note(0)
    with eotw_extra_record_ink
    window auto show eotw_ghost_window_in
    "我撕下纸，想了想，把图书馆换成了故事里的藏书塔。"

    show screen eotw_extra_record_note(1)
    with eotw_extra_record_ink
    "九月的第二天，名为‘溯’者踏入了无光的藏书塔。"

    show screen eotw_extra_record_note(2)
    with eotw_extra_record_ink
    "另一双眼睛守着塔门。这一次，他循着微光走了出来。"

    hide screen eotw_extra_record_note
    with eotw_extra_record_ink
    show bg corridor_day at eotw_rooms_bg
    with eotw_ghost_pose_change
    "我把纸条折好，塞进消防柜后面的缝隙。"

    "这是我留在这里的第四份记录。"

    # 叙述抵达的已经是停电后的晚自习，不在这里再演一次灯管闪烁。
    window auto hide eotw_ghost_window_out
    scene bg classroom_dark at eotw_rooms_bg
    with eotw_ghost_scene
    window auto show eotw_ghost_window_in
    "下午倒没再出什么事，晚自习却又停了电。"

    "昨晚是图书馆，今晚连教室也黑了。"

    # 和主线同一晚、同一张Q版CG；尺度、位置沿用主线，画面不当作传说的实证。
    window auto hide eotw_ghost_window_out
    show cg 0902mao8 at eotw_ghost_cg
    with eotw_ghost_cg_reveal
    window auto show eotw_ghost_window_in
    "我坐到后排听茂灿星他们讲校园传说，想看看有没有跟这几天的事对得上的。"

    "..."

    # “点名册上消失”才引出她的反应。三人的站位随后保持固定。
    window auto hide eotw_ghost_window_out
    hide cg
    show mao chinpocket_speaking_1 at eotw_ghost_pose(360) zorder 16
    show zhu wavehip_confident_2 at eotw_ghost_pose(960) zorder 14
    show ji chinfront_uneasy_2 at eotw_ghost_pose(1560) zorder 16
    with eotw_ghost_cg_reveal
    window auto show eotw_ghost_window_in
    "听她说那个摔断腿的体育生连名字都从点名册上消失了，我忍不住抬起头。"

    show mao chinpocket_confident_2 at eotw_ghost_pose(360) zorder 16
    show zhu wavehip_teasing_1 at eotw_ghost_pose(960) zorder 14
    with eotw_ghost_expression
    "可她已经和朱小悠笑闹起来，话题又转到了湖里的满月。"

    show ji chinfront_serious_1 at eotw_ghost_pose(1560) zorder 16
    with eotw_ghost_expression
    "怎么忽然就讲到满月了？我还想听听体育生那件事是从哪儿传出来的。"

    # 从同学的打趣收回到她自己的疑问；人物不向画面中央滑动。
    hide mao
    hide zhu
    show bg classroom_dark at eotw_extra_record_thought_bg
    with eotw_ghost_pose_change
    "要是真的，连名字都能从点名册上消失...倒跟那些书有点像。"

    "等哪天有空，得问问她是听谁说的。"

    # 下一场沿用原本回家与收消息的节奏；纸条和课堂人物在这里收束。
    window auto hide eotw_ghost_window_out
    hide screen eotw_extra_record_note
    hide cg
    hide mao
    hide zhu
    hide ji
    with eotw_ghost_out
    # 清理本场画面，阶段配乐连续播放。
    window auto

    # 纪明烛外传／当晚：先留在空房间，手机与人物反应交替，不以站姿假装躺卧持机。
    window auto hide eotw_ghost_window_out
    scene bg girl_room_night at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "刚回到家，我往床上一躺，手机屏幕就亮了。"

    show bg girl_room_night at eotw_rooms_girl_paper_bg
    show screen eotw_extra_crisis_phone("notice")
    with eotw_extra_crisis_insert
    "是沈照月发来的消息。昨天还见她和程溯走在一起，怎么突然来找我？我点开对话，一下愣住了。"

    show screen eotw_extra_crisis_phone("accusation")
    with eotw_extra_fourth_ink
    pause 0.16
    "“你怎么把书都给藏起来了。”"

    "..."

    hide screen eotw_extra_crisis_phone
    show bg girl_room_night at eotw_rooms_bg
    show ji chinside_sailor_worried_1 at eotw_rooms_girl_night_pose
    with eotw_extra_crisis_insert
    "她竟然知道那批书的事，还知道是我藏的？"

    show ji chinside_sailor_thoughtful_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "大家都说没发过，她却追到了我这里。难道她也跟程溯一样，还记得发书的事？"

    "可就算记得，也不该知道是我藏的。那天我等到教室里的人都走光了才动手。"

    show ji chinside_sailor_serious_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "...还有监控。可今天是星期二，零点应该已经清掉上一周的录像了，除非他们昨晚就拷出来了。"

    "可值班阿姨那么难说话，他们怎么进的监控室？"

    show ji chinside_sailor_worried_2 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "他们查到哪一步了，我居然一点也不知道。"

    "先把她稳住再说。"

    hide ji
    show bg girl_room_night at eotw_rooms_girl_paper_bg
    show screen eotw_extra_crisis_phone("draft")
    with eotw_extra_crisis_insert
    "我在手机上慢慢敲下一行字。"

    show screen eotw_extra_crisis_phone("apology")
    with eotw_extra_fourth_ink
    "“对不起，是我闹着玩的，给你们添麻烦了。”"

    "对面很快回了消息。"

    show screen eotw_extra_crisis_phone("reply")
    with eotw_extra_fourth_ink
    "“没事，你跟大家说一声，把书还回去就好了。”"

    hide screen eotw_extra_crisis_phone
    show bg girl_room_night at eotw_rooms_bg
    show ji chinside_sailor_content_1 at eotw_rooms_girl_night_pose
    with eotw_extra_crisis_insert
    "她没再追问，我稍微松了口气。"

    show ji chinside_sailor_worried_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "还书..."

    "书昨天就不见了，我拿什么还？私下道歉还能拖一拖，可她要我向全班解释。"

    show ji chinside_sailor_worried_2 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "昨天我一说没发书，大家就跟着改了口。总感觉会出事..."

    show ji chinside_sailor_serious_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_expression
    "先把这件事给程溯说一下吧。"
    "趁他有超忆症，就算出事了也能靠他想起来之前的推论。"

    hide ji
    show bg girl_room_night at eotw_rooms_girl_paper_bg
    show screen eotw_extra_crisis_phone("cheng")
    with eotw_extra_crisis_insert
    "我赶紧点开程溯的聊天框。"

    show screen eotw_extra_crisis_phone("sent")
    with eotw_extra_fourth_ink
    "但我又不敢直说，我只好又用上那些中二台词，把这几天想到的都发给他。"

    show screen eotw_extra_crisis_phone("unread")
    with eotw_extra_fourth_ink
    "我等着，消息旁边却一直写着“未读”。"

    # 此条只有转述，用通知标明来信人，不补写沈照月的问话原文。
    show screen eotw_extra_crisis_phone("unread", notice=True)
    with eotw_extra_fourth_ink
    "沈照月又发来一条消息，问我到底打算怎么办。"

    show screen eotw_extra_crisis_phone("unread")
    with eotw_extra_fourth_ink
    "我又切回程溯那边。还是未读。"

    show screen eotw_extra_crisis_phone("unread", notice=True)
    with eotw_extra_fourth_ink
    "下一条消息还是沈照月发来的。"

    show screen eotw_extra_crisis_phone("truth")
    with eotw_extra_fourth_ink
    "“还是得跟大家说清楚。我去群里说一声，你也解释一下吧。”"

    show screen eotw_extra_crisis_phone("wait_draft")
    with eotw_extra_fourth_ink
    "我赶紧给沈照月打字，想让她先等等。"

    # 只有视频消息卡，不借用其他日期的CG伪造监控内容。
    show screen eotw_extra_crisis_phone("video")
    with eotw_extra_fourth_ink
    "还没发出去，她已经把一段视频发进了班级群。"

    hide screen eotw_extra_crisis_phone
    show bg girl_room_night at eotw_rooms_bg
    show ji chinside_sailor_worried_2 at eotw_rooms_girl_night_pose
    with eotw_extra_crisis_insert
    "我点开视频。画面里，抱着复习册的人是我。"

    hide ji
    show bg girl_room_night at eotw_rooms_girl_paper_bg
    show screen eotw_extra_crisis_phone("unread")
    with eotw_extra_crisis_insert
    "我又看了眼程溯的聊天框，消息还是未读。不能再等了，先写下来。"

    # 终于离开聊天框。后续始终是同一本笔记，仅有几笔新痕迹。
    window auto hide eotw_ghost_window_out
    hide screen eotw_extra_crisis_phone
    scene bg eotw_rooms_girl_desk_lamplight at eotw_rooms_bg
    show screen eotw_extra_crisis_note(0)
    with eotw_extra_crisis_insert
    window auto show eotw_ghost_window_in
    "我跑到桌前，翻开笔记本，想把今天的事也藏进故事里。"

    show bg eotw_rooms_girl_desk_lamplight at eotw_extra_crisis_drowsy
    show eotw_reject_eye at eotw_reject_eye_amount(0.20) zorder 30
    show screen eotw_extra_crisis_note(1)
    with eotw_extra_crisis_insert
    "才写了几个字，眼皮忽然沉得抬不起来。"

    show bg eotw_rooms_girl_desk_lamplight at eotw_extra_crisis_heavy
    show eotw_reject_eye at eotw_reject_eye_amount(0.42) zorder 30
    show screen eotw_extra_crisis_note(2)
    with eotw_extra_crisis_insert
    "我撑住桌沿，想把那一行写完。"

    # 没有新增墨迹，也不循环抖动；让“停住”本身成为一拍。
    pause 0.18
    "笔尖却停在纸上，不动了。"

    hide screen eotw_extra_crisis_note
    show bg eotw_rooms_girl_desk_lamplight at eotw_extra_crisis_fall
    show eotw_reject_eye at eotw_reject_eye_amount(0.78) zorder 30
    with eotw_extra_crisis_insert
    "身子往前一倒。额头碰到了桌面。"
    "好疼......."

    window auto hide eotw_ghost_window_out
    scene black
    with eotw_reject_blackout
    window auto show eotw_ghost_window_in
    "..."

    # 原解锁条件及轮回入口保持原样；两种出口都不携带手机、纸面或失焦层。
    hide screen eotw_extra_crisis_phone
    hide screen eotw_extra_crisis_note
    window auto

    # 只有正文的 9/2 轮回段也已通关，才继续对应外传。
    if (getattr(persistent, "main_time", 0) or 0) < 4:
        "（请通关正文部分再来看纪明烛视角吧）"
        jump extra_story_exit
    jump extra_0902_loop


# =========================================================
# 9月2日轮回 番外
# =========================================================
label extra_0902_loop:
    call extra_story_enter from _call_extra_story_enter_4
    $ day_label = "{s}9月2日{/s}"
    show screen date_badge

    # 轮回清晨：先留在她睁眼看到的天花板，日期正常，疑问还没有答案。
    window auto hide eotw_ghost_window_out
    scene bg eotw_extra_second_ceiling at eotw_extra_loopnote_wake
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    $ eotw_ji_route_music("月落荒寺.ogg")
    "..."

    "醒来时，太阳穴一跳一跳地疼。我闭着眼按了一会儿，才伸手去摸手机。"

    show screen eotw_extra_loopnote_date
    with eotw_extra_fourth_ink
    "9月2日。还没到闹钟响的时候。"

    hide screen eotw_extra_loopnote_date
    with eotw_extra_fourth_ink
    "我躺着想了想昨天的事。"

    "上课，做题，新领了复习册。"

    pause 0.18
    "放学以后呢？"

    "回家，洗漱，睡觉。都能想起来。"

    "好像没什么不对。"

    "可我还躺在那里，一件件往回想，总觉得漏了什么。"

    "我以前也这样吗？一醒来，就非得把昨天干过什么想一遍。"

    # 起身后才回到房间全景，不用站姿假装躺卧或坐在床上。
    window auto hide eotw_ghost_window_out
    scene bg girl_room_day at eotw_rooms_bg
    with eotw_extra_first_reaction
    window auto show eotw_ghost_window_in
    "总不能一直躺着想。我掀开被子，坐了起来。"
    "高三了，可不能想其他乱七八糟的事情了，还是要以学习为重"

    show ji chinside_sailor_thoughtful_1 at eotw_rooms_girl_pose
    with eotw_extra_first_reaction
    "洗漱完，我拎起书包出了门，说是不要瞎想，但一路上还惦记着那件怎么也想不起来的事。"

    window auto hide eotw_ghost_window_out
    scene bg classroom_day at eotw_rooms_bg
    show ji chinfront_neutral_1 at eotw_extra_books_ji
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "我一到教室坐下，就从书包里抽出笔记本。"

    hide ji
    show bg classroom_day at eotw_rooms_girl_paper_bg
    show screen eotw_extra_second_note("knowledge")
    with eotw_extra_second_note_cut
    pause 0.18
    "翻开本子，连着几页都是抄得整整齐齐的知识点，我的手一下停住了。"

    "这些翻教材就能找到的东西，我为什么要另抄一遍？"

    "我凑近一看，确实是我的字。"
    "奇怪..."

    "更怪的是，我还记得自己坐在桌前抄写，写累了就停下来转转笔，再接着抄。"

    "往前翻也一样，每一页我都记得自己是怎么写的。"

    hide screen eotw_extra_second_note
    show bg classroom_day at eotw_rooms_bg
    show ji chinfront_serious_1 at eotw_extra_books_ji
    with eotw_extra_second_note_cut
    "我到底为什么要抄这些？说是复习，可我早就会了。"

    # 返回同一版式、同一笔迹；不能在她眼前变字，也不出现前一轮的提醒。
    hide ji
    show bg classroom_day at eotw_rooms_girl_paper_bg
    show screen eotw_extra_second_note("knowledge")
    with eotw_extra_second_note_cut
    "翻来翻去还是这些字，我也只记得自己在抄知识点。"


    pause 0.16


    # 只合上、再翻开一次；动作由正文推进，不使用计时器反复翻页。
    show screen eotw_extra_second_note("closed")
    with eotw_extra_fourth_ink
    pause 0.28
    show screen eotw_extra_second_note("knowledge")
    with eotw_extra_fourth_ink
    "我合上本子，没忍住，过了一会儿又翻开了。"

    # 借橡皮的女生留在镜头外，不补身份、对白或借用其他NPC立绘。
    hide screen eotw_extra_second_note
    show bg classroom_day at eotw_rooms_bg
    show ji chinfront_neutral_1 at eotw_extra_books_ji
    with eotw_extra_second_note_cut
    "前排有人回头借橡皮。我找出来递给她，她说了声谢谢，又转回去了。"

    $ eotw_denial_bell()
    show ji chinfront_serious_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "上课铃响了，后排还在说笑。我只能把本子合起来塞到桌斗里。"

    show ji chinfront_uneasy_2 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "我又把本子往外抽了抽，还是感觉怪怪的。"

    hide ji
    show bg classroom_day at eotw_rooms_girl_paper_bg
    show screen eotw_extra_second_note("closed")
    with eotw_extra_second_note_cut
    "还是放在看得见的地方吧。"

    "那节课，我没听进去几句。隔一会儿，就忍不住看看那本笔记。"

    # 把封面留到这节课结束。清掉局部界面后，衔接原有天台正文。
    window auto hide eotw_ghost_window_out
    hide screen eotw_extra_second_note
    hide screen eotw_extra_loopnote_date
    show bg classroom_day at eotw_rooms_bg
    with eotw_extra_second_note_cut
    $ eotw_empty_stop()
    window auto

    # 轮回后的天台：先给风里的空景。没有家徽，也没有恢复记忆的闪回。
    window auto hide eotw_ghost_window_out
    scene bg sky_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "下课后，我去了天台。"

    show ji lookback_neutral_1 at eotw_extra_books_ji
    with eotw_extra_first_reaction
    "风从领口灌进来，我把拉链往上拉了一点，靠着栏杆站住。"

    "先别急。也许只是前几天太累，做了件自己都觉得没必要的事。"

    show ji lookback_thoughtful_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "可一想到那几页笔记，我就没法说服自己。我明明记得抄过，怎么连自己都不信？"

    $ eotw_denial_bell()
    show ji lookback_neutral_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "直到楼下响起预备铃，我才转身下楼。"

    window auto hide eotw_ghost_window_out
    $ eotw_empty_stop()
    scene bg classroom_day at eotw_rooms_bg
    show ji chinfront_neutral_1 at eotw_extra_books_ji
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "回到座位，我摊开课本，却一个字也看不进去。"

    "第一节课班主任说，昨晚有几个人赶上图书馆停电，差点没出来。我这才想起他说的是谁。"

    # 回想早读时的笑意，只有一瞬轻笑；不把老师的话重新演成现在发生。
    show ji chinfront_happy_1 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "当时我也跟着笑了。图书馆而已，怎么还能绕不出来。"

    show ji chinfront_uneasy_2 at eotw_extra_books_ji
    with eotw_extra_first_expression
    "我朝那几个人的座位看过去，注意到了茂灿星旁边的男生。他叫什么来着？"

    "他低头跟同桌说了句话。我明明觉得他很面熟。"

    # 认得脸却叫不出名字。保持正常画面，不把程溯的脸涂黑或故障化。
    pause 0.18
    "可我连他的名字都叫不出来，这种感觉好熟悉。"

    hide ji
    show bg classroom_day at eotw_rooms_girl_paper_bg
    show screen eotw_extra_second_note("closed")
    with eotw_extra_second_note_cut
    "我又想起早上那几页笔记，心里有些发毛。"
    "难道说..."

    hide screen eotw_extra_second_note
    show bg classroom_day at eotw_rooms_bg
    show ji chinfront_serious_1 at eotw_extra_books_ji
    with eotw_extra_second_note_cut
    "光在这儿想也没用，中午去趟图书馆，看看那到底发生了什么。"

    # 她仍在门外；书架插镜只是隔着玻璃看的内容，不表示已经入馆。
    window auto hide eotw_ghost_window_out
    scene bg corridor_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "午休时，我到了图书馆门口。"

    scene bg eotw_extra_loopencounter_shelves at eotw_rooms_bg
    with eotw_extra_first_cut
    "隔着玻璃，里面的书架一排排摆着，感觉也没什么特别的。"

    "我在门口来回走了几步，总觉得来过这里，却又想不起是哪天。"

    scene bg corridor_day at eotw_rooms_bg
    show ji lookback_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_cut
    pause 0.16
    "还是进去吧。我刚要伸手开门，就听见有人叫我。"

    # 被叫名字时才看见来人；走近仅发生在24，之后固定双人站位。
    show chengsu at eotw_extra_loopencounter_cheng_wait
    with eotw_extra_first_reaction
    cheng "纪明烛。"

    "是早上那个男生。"

    show chengsu at eotw_extra_loopencounter_cheng_step
    "他走到我面前，先看了看我的脸，又往我肩后瞟。"
    "这种莫名其妙被人盯着的感觉有点让我不太舒服。"

    show ji lookback_questioning_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "为了避免尴尬，我侧过身不和他的眼神有过多接触。"

    cheng "你换校服了？"

    show ji lookback_confused_2 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "...换校服？"

    show ji lookback_speaking_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "什么意思？"

    show ji lookback_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    cheng "你不是在校服上画了动漫里的家徽嘛。昨..."

    # 对应主线同一次否认：回头转抱臂，只原位淡化，不滑动、不缩放。
    show ji armscrossed_speaking_1 at eotw_extra_fifth_ji
    with eotw_extra_first_cut
    ming_me "我不会在校服上乱画。"

    ming_me "我没事画那个干什么？又不是小孩子。"

    show ji armscrossed_annoyed_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "我说得很快。他却没笑，仍盯着我背后看。"

    pause 0.22
    ming_me "..."

    "我扯了扯肩后的衣料，想看看他到底在看什么。"

    "他这是什么意思。"

    show ji armscrossed_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "我收回手，揪住另一边的袖口。他要是在恶作剧，早该笑了，怎么反倒比我还着急？"

    # 笔记和校服的矛盾仍只是她的推想；不插旧笔记或家徽作证。
    show bg corridor_day at eotw_extra_books_inner_bg
    show chengsu at eotw_extra_loopencounter_cheng_listen
    with eotw_extra_first_reaction
    "不对劲...总感觉我漏了什么..."
    "早上那几页笔记，我也觉得自己不会去抄，可连写到一半停笔的样子都记得。"

    "现在他又说，我在校服上画过家徽，但我又不记得。"

    show ji armscrossed_worried_3 at eotw_extra_fifth_ji
    with eotw_extra_first_expression


    "难道是记忆修改？"

    # 她想掩饰颤抖，画面停住；不用连续抖动暴露她不想被看见的反应。
    pause 0.18


    show bg corridor_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    with eotw_extra_first_reaction
    "我本来想问他叫什么，开口时却换了个问题。"
    "是啊，追问人家叫什么还不如先捋清楚这些事的来龙去脉。"

    show ji armscrossed_questioning_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "那我问你。"

    ming_me "你什么时候见过那件校服？"

    # 下一句原文直接接程溯转问；保留双人构图，不提前写出回答。
    $ eotw_empty_stop()
    window auto

    # 接住家徽追问后的双人构图；本段仍是普通校服，没有恢复记忆。
    show ji armscrossed_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "他像是也有话要问，却迟迟不开口，越等我心里越没底。"

    pause 0.16

    cheng "等一下，你知道观测者吗？"

    show ji armscrossed_questioning_3 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "观测者...？"

    ming_me "这个词是谁跟你说的？还是你自己碰到了什么？"

    cheng "是你告诉我的。"

    # 听见“是你告诉我的”后无从回想，只收弱环境，不插旧轮回画面。
    show bg corridor_day at eotw_extra_books_inner_bg
    show chengsu at eotw_extra_loopencounter_cheng_listen
    show ji armscrossed_uneasy_3 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    pause 0.20
    "我？开什么玩笑，我怎么可能会说这种东西。"
    "不对...有问题。"
    "如果他说的是真的呢？"
    "那是不是说明有人抹去了我们之间的记忆？"

    "他还在等我的反应。我只能实话实说。"

    show ji armscrossed_questioning_3 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "可我...不认识你啊。"

    "但他好面熟啊，总感觉在哪里见过，但还是想不起来。"

    ming_me "我是不是忘记了什么？"

    # 她开始主动核对，画面重新回到眼前的两人。
    show bg corridor_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    show ji armscrossed_speaking_1 at eotw_extra_fifth_ji
    with eotw_extra_first_cut
    ming_me "你先按顺序讲，从我们第一次说话开始。"

    cheng "行，我从头说。"

    # 从防备转为认真听取转述，只在原位换姿，不改变大小和站位。
    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_cut
    "他叫程溯。"

    "他从分班表前那次搭话讲起，说我主动加了他的好友，带他去找教室，晚上还用学号试过他的记性。"

    cheng "12号。我当时就答出来了，你说只是确认一下。"

    show ji chinside_thoughtful_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.16
    "不想解释的时候，我确实会这么敷衍过去。"

    "他又说起没发过的复习册，还有我那些让他听不懂的话。"

    "照他这么说，我这几天没少用中二台词跟他打哑谜，连家徽都画上了。"

    show ji chinside_uneasy_3 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "真有不敢明说的事，我大概会这么干，让别人以为我在胡闹。"
    "那本子里原来写的，会不会不是知识点？"

    "我没有打断他。程溯继续讲到图书馆，说我留在门边，用手电照着他走出去。"

    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "我这才听懂。他说的“观测者”，就是那次留在门边看着他的我。"

    "可他说，那已经是上一次9月2日的事了。今天早上醒来，日期又回到了同一天。"

    # 仅在原文低头看手机时出现日期；沿用清晨的同一手机画面。
    hide ji
    hide chengsu
    show bg corridor_day at eotw_rooms_girl_paper_bg
    show screen eotw_extra_loopnote_date
    with eotw_extra_second_note_cut
    "手机上还是9月2日。我把它放下，看着程溯。"

    hide screen eotw_extra_loopnote_date
    show bg corridor_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    show ji chinside_talk_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_second_note_cut
    ming_me "再确认一下。这是你第几次过9月2日了？"

    cheng "...第二次。"

    # “第二次”坐实了记忆差异。表情保持有高光，疑惧尚未到崩溃。
    show bg corridor_day at eotw_extra_books_inner_bg
    show chengsu at eotw_extra_loopencounter_cheng_listen
    show ji chinside_worried_3 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "他两次经历的事都记得。可我连我们认识过都不知道。"

    "他讲得很细，连我怎么把话岔开的，都能复述出来。"

    "我本来还想挑出点说不通的地方。"

    show ji chinside_uneasy_3 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "可越听，越像是自己真的会做的事。"

    "要是他今天没来，我大概还在翻那本笔记，琢磨自己为什么要抄知识点。"

    show ji chinside_talk_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "我问他为什么能记得这么清楚，他说自己有超忆症，经历过的事一般都忘不掉。"

    "不过，暑假那次昏倒住院后，以前的许多事他也记不清了。"

    # 理解他也有过遗忘，注意力回到程溯本人；仍没有确信的笑容。
    show bg corridor_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    show ji chinside_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "我原以为只有自己在为忘掉的事发愁，没想到他也遇到过。"

    "我又问他，出院以后的事有没有忘过。他说没有，到现在都记得。"

    pause 0.20
    "真是有些离谱啊。"

    "假如说他说的都是真的，那么这件事就很可怕了。"
    "一个能随意修改人记忆的东西，把异常抹去换成普通的日常。"
    "然后再把这一天重新来过..."
    "换谁都不会感觉有问题吧..."

    # 以她的视点留下程溯，让松开袖口的动作在画外完成。
    # 现有托腮/抱臂素材均不是垂手姿势，不能拿来强演这个动作。

    "我松开袖口，慢慢把手放回身侧。"

    # 接回原文的世界猜测；日期画面已在28撤下，环境和程溯均恢复常态。
    $ eotw_empty_stop()
    window auto


    # 延续门口双人站位；解释与商量尽量保持同一姿态，避免频繁换动作。
    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_cut
    "我把自己的猜测说给他听。"

    show ji chinside_talk_calm_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "这个世界会不会是假的？"

    ming_me "要是真有什么东西在改我们的记忆，会不会就是不想让我们继续查？"

    ming_me "你这次还记得，但我们还得确认一下其他人是什么样的。"

    show ji chinside_talk_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "要是明天又回到9月2日，我可能还会忘。"

    # 等待会不会发生异常：走廊仍旧正常，没有头疼特效或故障闪回。
    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "话一说完，我就有点后悔。"
    "照他讲的，我原先费了那么多心思遮掩，现在倒好，什么都说了。"

    pause 0.32
    "我等了几秒。看来...好像没事？"

    # 让经过的人留在画外，用正常走廊空景承接两人的停话。
    # 没有对应NPC素材，不拿已有角色充当这个路人。
    hide ji
    hide chengsu
    with eotw_extra_first_cut
    pause 0.24
    "走廊那头有人端着饭盒经过。我们都闭了嘴，等脚步声远了，才重新看向对方。"

    show chengsu at eotw_extra_fifth_cheng
    show ji chinside_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "走廊里还是老样子，可我不敢再试了。"

    "没想清楚的晚点再说，先把今天过完。"

    show ji chinside_speaking_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "接下来先照你记得的昨天过，尽量少改。"

    ming_me "最重要的是别把这件事告诉其他人。"

    show ji chinside_talk_calm_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "我们还不知道异常触发的条件。"
    ming_me "这样做是最稳妥的方法。"

    cheng "那你呢？"

    # “那你呢？”使她无法继续只谈计划，先留一次回答不上来的停顿。
    show bg corridor_day at eotw_extra_books_inner_bg
    show chengsu at eotw_extra_loopencounter_cheng_listen
    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    pause 0.25
    "是啊，我该怎么办呢。"

    "我甚至都不知道重启前我做了什么..."
    "最大的变量居然会是自己..."
    "好无助啊..."
    "但还是不能让他看见。"

    # 只是勉强露出浅笑，仍保留睁眼和高光，不用开心大笑替代。
    show bg corridor_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    show ji chinside_gentle_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "我硬挤出一点笑，装作这不是什么难事。"

    show ji chinside_reassuring_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "哼，我还能怎么办。先看看今天有没有别的线索。"

    show ji chinside_talk_calm_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "对了，明早先给我一张纸条。"

    # WNRE仍是明早才要写的暗号；此刻不展示已经完成的纸条。
    pause 0.16
    "我让他记住“WNRE”，明天要是到了9月3日，就把这四个字母写在纸上给我。"

    "要是又回到9月2日，就写点别的，什么都行。"

    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    cheng "可你要是忘了，连字母什么意思也想不起来吧？"

    show ji chinside_reassuring_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "我还记得的话，就能核对你看到的日期。"
    ming_me "就算忘了也没关系。"

    ming_me "你当面递给我。我看不懂，应该会问你写的是什么。"

    ming_me "你就趁那时候，再把这些事告诉我。"

    # 话虽说得轻松，她仍在等待程溯应允，不机械地逐句开合嘴。
    show ji chinside_uneasy_3 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.18
    "嘴上说着没关系，我却一直等到他点头，才敢往下说。"

    show ji chinside_talk_calm_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "我让程溯再回想回想，上一次9月2日还见我做过什么。"

    show ji chinside_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "他又补了些中午做实验、晚上停电时的细节。没见到的，就直接说不知道。"

    "我一边听，一边把漏掉的地方再问一遍。"
    "最后约好，今晚放学后在教学楼后的假山附近碰面，再说说今天的事。"

    # 托付落在人身上：小开口和担忧眉，不把“再来找我”演成自信宣言。
    show ji chinside_talk_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    ming_me "程溯，哪天我又不认得你了，记得再来找我。"

    pause 0.18
    ming_me "我今天说过什么，你都帮我记着。"

    # 原文确实走开时才离场，以淡出省略不存在的转身行走动作。
    hide ji
    with eotw_extra_first_reaction
    "程溯点了点头。我这才从门边走开。"

    # 走出交谈距离后回到走廊空景，留下她没有叫出口的迟疑。
    hide chengsu
    with eotw_extra_first_reaction
    "往教室走的时候，我几次想再叫住他，确认他真的记住了暗号。"

    pause 0.18
    "还是忍住了。他连我前几天随口说过的话都记得，四个字母总不至于忘吧。"

    # 结束日间交谈，交还原文的夜间假山场；没有新增持续特效或界面。
    $ eotw_empty_stop()
    window auto



    # 与正文的同一场对账保持地点一致：教学楼后的夜间小路，假山留在画外。
    window auto hide eotw_repeat_night_window_out
    $ eotw_empty_stop()
    scene bg road_night at eotw_rooms_bg
    with eotw_extra_first_night
    show chengsu at eotw_repeat_night_ji(520)
    with eotw_extra_first_reaction
    window auto show eotw_repeat_night_window_in
    "晚上9点50分，程溯到了假山旁边。"

    # 她实际走出来时才入画；同正文用抱臂姿势，原地淡入，保持既有尺寸。
    show ji armscrossed_neutral_1 at eotw_repeat_night_ji(1280)
    with eotw_extra_first_reaction
    "我等了有一会了。"

    pause 0.18


    show ji armscrossed_questioning_1 at eotw_repeat_night_ji(1280)
    with eotw_extra_first_expression
    ming_me "现在9点50分。和上一次9月2日比，今天多做了什么，少做了什么？"

    # 连续三句复述使用同一倾听表情，不随每次换行挪动视线。
    show ji armscrossed_neutral_1 at eotw_repeat_night_ji(1280)
    with eotw_extra_first_expression
    cheng "上一次放学后，我陪猫猫去了湖边，看完月亮就回宿舍了。今晚没去，来见你了。"

    cheng "中午也不一样。上一次我们在图书馆做了实验，这次一直在说记忆的事。"

    cheng "其他时候，我尽量照着昨天过了。"

    show ji armscrossed_speaking_1 at eotw_repeat_night_ji(1280)
    with eotw_extra_first_expression
    ming_me "行，那就先这样。看看明早还会不会是9月2日。"

    ming_me "你先回宿舍吧，今晚别再去别的地方。"

    ming_me "要是明天到了9月3日，我们继续推测是什么原因造成的。"

    # 分析暂时停在这里，接下来是在确认两个人明天还会见面。
    show ji armscrossed_talk_worried_1 at eotw_repeat_night_ji(1280)
    with eotw_extra_first_expression
    pause 0.18
    ming_me "要是还在重复...那就来找我吧。"

    show ji armscrossed_neutral_1 at eotw_repeat_night_ji(1280)
    with eotw_extra_first_expression
    "他说了声“好”。"

    # 和正文一样，只在对账结束后松开抱臂；位置、大小、夜色都不变。
    show ji chinside_reassuring_1 at eotw_repeat_night_ji(1280)
    with eotw_extra_first_reaction
    ming_me "幸好你还记得。不然我可能就..."

    # 信任落在一句简单的话里，留半拍，不加推镜或夸张笑容。
    pause 0.24
    ming_me "我相信你。"

    show ji chinside_gentle_1 at eotw_repeat_night_ji(1280)
    with eotw_extra_first_expression
    pause 0.16
    # 已经各自离开：保留室外空镜承接她的回头，不拿正面立绘充当背影。
    hide ji
    hide chengsu
    with eotw_extra_first_reaction
    "说完这句，我先往校门走了。没走几步，又回头看了一眼，他正往宿舍那边去。"

    # 到“回到家”才切卧室；已经洗漱躺下，直接看新房间熄灭的顶灯。
    window auto hide eotw_repeat_night_window_out
    hide screen date_badge
    scene bg eotw_rooms_girl_ceiling_dark at eotw_rooms_bg
    with eotw_extra_first_night
    window auto show eotw_repeat_night_window_in
    "回到家，洗漱完躺下，我却一直睡不着。"
    "脑子里全是白天在图书馆门口说的那些话。"

    pause 0.22


    "我翻了个身，把眼睛闭上。"

    # 试着闭眼，并非已经睡着；担忧仍在黑暗中继续。
    scene black
    with eotw_extra_first_reaction
    "睡吧。明天他会给我纸条。"

    pause 0.24
    "可万一明天的我懒得理他，把纸条随手扔了呢？"

    # 睁眼回到原来同一块天花板，避免闪白、故障或记忆被改写的暗示。
    scene bg eotw_rooms_girl_ceiling_dark at eotw_rooms_bg
    with eotw_extra_first_reaction
    pause 0.16
    "脑子里全是程溯..."

    "...要不发个信息吧。"

    # 手机没有被点亮，也没有发出消息；保留天花板，动作留在画外。
    pause 0.20
    "我摸到床边的手机，想再说两句，又缩回了手。今天已经让他讲了那么多，这会儿还是别烦他了。"
    "可还是有些不安心..."

    # 夜里只剩听觉和默念，不凭空播放通知或陌生人的声音。
    "窗外偶尔有车经过。我听着声音远去，在心里又念了一遍那四个字母。"

    pause 0.20
    "WNRE。"

    # 同一背景轻微失焦只表示眼皮撑不住；不拆散字母，不做故障特效。
    show bg eotw_rooms_girl_ceiling_dark at eotw_rooms_girl_paper_bg
    with eotw_repeat_night_sleep
    "后来连念了几遍记不清了，不知道怎么回事就睡了过去。"

    # 原句读完后才真正睡去；完整清场，再交给原来的通关判断和9月3日。
    window auto hide eotw_repeat_night_window_out
    scene black
    with eotw_repeat_night_sleep
    $ eotw_empty_stop()
    window auto show eotw_repeat_night_window_in


    if (getattr(persistent, "main_time", 0) or 0) < 5:
        "（请通关正文部分再来看纪明烛视角吧）"
        jump extra_story_exit
    jump extra_0903


# =========================================================
# 9月3日 番外
# =========================================================
label extra_0903:
    call extra_story_enter from _call_extra_story_enter_5
    $ eotw_ji_route_music("月落荒寺.ogg")
    $ day_label = "9月3日"
    show screen date_badge
    # 昨夜入睡后的同一顶灯，晨光恢复；日期确实前进，不另加手机查时画面。
    window auto hide eotw_ghost_window_out
    hide screen eotw_extra_day3_note
    $ eotw_empty_stop()
    scene bg eotw_extra_second_ceiling at eotw_rooms_girl_dawn
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "9月3日。"

    "醒来还是困，像一整夜都白躺了，脑子里却还在琢磨昨晚那些想不明白的事。"

    # 起床后才出现家中的JK，闭口疲惫，不拿站姿演躺在床上。
    scene bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_thoughtful_2 at eotw_rooms_girl_pose
    with eotw_extra_first_reaction
    "头好疼..."

    window auto hide eotw_ghost_window_out
    scene bg street_day at eotw_rooms_bg
    show ji chinfront_worried_2 at eotw_extra_fifth_ji
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "我慢慢往学校走，想着他昨天说会再来找我。"
    "当时还觉得安心，可现在又忍不住怀疑，这段记忆会不会也被动过手脚？"

    # 到路口停下，看一眼明明熟悉的街道；迟疑来自她自己，街景没有发生异常。
    hide ji
    with eotw_extra_first_reaction
    pause 0.24
    "我在路口停下。前面拐个弯就到学校了，这条路我早就走熟了。"

    show ji chinfront_worried_2 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "算了，今天就回教室上课，别去问程溯了。"

    "就这样吧...就算真查出什么，我又能怎么办？"

    pause 0.28
    "..."

    # 仅这两句无助到失去兴致时去掉高光；无故障、闪白或眩晕，仍是心理低谷。
    show bg street_day at eotw_extra_books_inner_bg
    show ji chinfront_neutral_1_non at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "我拖着步子往前走，书包带勒着肩膀，连抬手挪一下都嫌费劲。"

    "有一瞬间，甚至连活着都觉得没意思。真也好，假也好，反正我都分不清。"

    # 她被自己的念头惊住。恢复同姿态高光，靠停顿表示停步，不摇动整个人。
    show bg street_day at eotw_rooms_bg
    show ji chinfront_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    pause 0.25
    "这个念头让我一下子停住了。"

    show ji chinfront_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.20
    "不对。"

    "我还不知道自己到底忘了什么，要是真有什么东西不想让我查，我就这么认了？"

    # “回到教室，把书一翻”仍是她设想放弃后的生活，不能在这里提前换景。
    pause 0.16
    "回教室把书一翻，就当自己没睡好、在胡思乱想？"
    "可程溯说过的那些事，我哪能当没听过。"

    pause 0.20
    "我可不能放弃啊。"

    "我抬头看了看路，继续往学校走。"

    # 决定继续也没有马上恢复精神，仍保留疲惫的垂眼与正常高光。
    show ji chinfront_worried_2 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "走快几步，头又开始疼了，只好把步子放慢。"

    "先找程溯问问，他那边是不是也到9月3日了。然后再继续推测一下吧。"

    # 这时才真正来到教室；她正经过程溯座位，纸条尚未展开特写。
    window auto hide eotw_ghost_window_out
    scene bg classroom_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    show ji chinfront_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "到了教室，经过程溯座位时，他递来一张纸条。"

    # 随她低头移开人物，下一句才让读者看清纸上的暗号。
    hide ji
    hide chengsu
    show bg classroom_day at eotw_rooms_girl_paper_bg
    with eotw_extra_first_reaction
    pause 0.18
    "我低头看了一眼。"

    show screen eotw_extra_day3_note
    with eotw_extra_fourth_ink
    pause 0.24
    "上面写着四个字母，WNRE。"

    "果然。"

    pause 0.30
    "..."

    # 从暗号切回她松口气的浅笑；高光保留，纸条仍在她手里、画外。
    hide screen eotw_extra_day3_note
    show bg classroom_day at eotw_rooms_bg
    show ji chinfront_happy_2 at eotw_extra_fifth_ji
    with eotw_extra_crisis_insert
    "我心中的石头总算落了地。他也到了9月3日，而且还记得我们的约定。"

    # 收好纸条并坐回位置后使用教室空镜，不把站姿下移假装坐姿。
    hide ji
    with eotw_extra_first_reaction
    "看来他是值得信任的。"

    pause 0.18
    "可周二为什么会重复，这次又为什么过去了？"

    "我翻开书，想的却还是他昨天复述的那些话。"

    # 只是想起程溯转述的话，不制作已经证实的记忆闪回。
    show bg classroom_day at eotw_extra_books_inner_bg
    with eotw_extra_first_reaction
    pause 0.18
    "迷路的羔羊...观测者..."

    "如果真是我说的，我当时究竟知道些什么？"
    "我说这些话到底是什么意思啊..."

    "我想了半天，却只记得程溯向我复述时的样子。"

    # 早读过去，注意力回到现实教室，准备接下一场走廊邀约。
    show bg classroom_day at eotw_rooms_bg
    with eotw_extra_first_reaction
    "等我回过神，早读已经结束了。"

    hide screen eotw_extra_day3_note
    $ eotw_empty_stop()
    window auto


    # 从早读的空镜接到门口等人，普通对话保留眼睛高光。
    window auto hide eotw_ghost_window_out
    hide screen eotw_extra_day3_note
    $ eotw_empty_stop()
    scene bg corridor_day at eotw_rooms_bg
    show ji armscrossed_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "我往门口走时，正听见沈照月追问程溯：“什么U盘？”"

    "听她那意思，练习册压根没丢过，可昨天程溯明明跟我说过这件事。"

    pause 0.18
    "我停在门口等他，打算和他去天台聊聊。"

    show chengsu at eotw_extra_fifth_cheng
    with eotw_extra_first_reaction
    "他看见我，没再和沈照月争，找了个借口便走了过来。"

    show ji armscrossed_speaking_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "上去说。"

    show ji lookback_neutral_1 at eotw_extra_fifth_ji
    with eotw_rooftop_pose_change
    "我往楼梯那边走，他跟了上来。"

    # 先交代两人来到天台门边，再进入同场客观近景。
    window auto hide eotw_ghost_window_out
    scene bg sky_day at eotw_rooms_bg
    with eotw_extra_first_scene
    pause 0.18
    window auto show eotw_ghost_window_in
    "到了天台门边，我停下来。"

    "周围没人，总算能好好说话。"

    # 沿用正文同一事件的CG，人物立绘不叠在画内。
    show cg 0903ming3 at eotw_rooftop_cg
    with eotw_rooftop_cg_in
    ming_me "这次总算到周三了。"

    ming_me "WNRE。你看的日期也和我一样。"

    show cg 0903ming2 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    cheng "嗯。"

    show cg 0903ming1 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    "我提起昨晚说过的湖边。程溯第一次去了，周二就重复；昨晚没去，今天倒到了周三。"

    "可中午做的事也变了，光凭这两次，还不能说就是湖边的问题。"

    show cg 0903ming2 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    "程溯也这么说。那就今晚去看看，总比站在这里瞎猜好。"

    cheng "正好...猫猫刚才还叫我今晚别鸽她。"

    show cg 0903ming3 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    ming_me "三个人啊...那就一起去。"

    show cg 0903ming2 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    "又是她约他去湖边，倒不用另找借口了。可今天已经是9月3日，还多了个我。"
    "会不会也是个变量？"
    "两人的在一起的话需要互相观测，三个人的话可能就不一样了..."

    pause 0.20
    "先这样推测着吧，今晚的事得让程溯记清楚，回来再想想跟湖边有没有关系。"

    show cg 0903ming3 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    "我还惦记着沈照月刚才说的那些话，又问他到底怎么回事。"

    show cg 0903ming2 at eotw_rooftop_cg
    with eotw_rooftop_cg_change
    pause 0.20
    "她似乎也忘了些什么。我还想问得再细一点，楼梯口却响起了脚步声。"

    # 脚步声后的视线转到楼梯口。她在质问，尚未发生危险。
    window auto hide eotw_ghost_window_out
    scene bg corridor_day at eotw_rooms_bg
    with eotw_rooftop_cut
    show mao handsonhips_angry_2 at eotw_rooftop_mao_enter zorder 16
    pause 0.26
    show mao handsonhips_angry_2 at eotw_rooftop_pose(520, 1.06) zorder 16
    window auto show eotw_ghost_window_in
    "茂灿星从楼梯口探出头来，气还没喘匀。"

    show ji chinfront_surprised_1 at eotw_extra_fifth_ji zorder 15
    show mao leanforward_annoyed_1 at eotw_rooftop_pose(520) zorder 16
    with eotw_rooftop_pose_change
    ming_me "...什么意思？"

    show ji chinfront_speaking_3 at eotw_extra_fifth_ji zorder 15
    with eotw_extra_first_expression
    ming_me "我们在讨论实验，今晚还要去湖边看看。"

    show ji chinfront_neutral_1 at eotw_extra_fifth_ji zorder 15
    show mao leanforward_curious_1 at eotw_rooftop_mao_interest zorder 16
    with eotw_extra_first_expression
    mao_name "啥？你们要去湖边？"

    show mao leanforward_curious_1 at eotw_rooftop_pose(520) zorder 16
    "她先看我，又看程溯，等着我们往下说。"

    # 轮到程溯打断话题，给他单人反应；不让扶眼镜站姿假装看表。
    hide ji
    hide mao
    show chengsu at eotw_extra_fifth_cheng
    with eotw_extra_first_reaction
    "实验的事还没解释清楚，程溯就低头看了眼时间，说快上课了。"

    $ eotw_empty_cue("bell")
    "确实前两节都是班主任的课，预备铃就响了。"

    # 抱怨和回头各有一个落点，随后镜头跟纪明烛看向楼梯。
    hide chengsu
    show mao handsonhips_complain_2 at eotw_rooftop_pose(520, 1.06) zorder 16
    show ji lookback_neutral_1 at eotw_extra_fifth_ji zorder 15
    with eotw_rooftop_pose_change
    "茂灿星抱怨着昨晚没睡好，转身往楼下走。"
    "我跟上去，回头看了程溯一眼。"

    # 困倦此刻才突发。收起客观人物镜头，以下均是纪明烛眼前的环境。
    hide mao
    hide ji
    show bg corridor_day at eotw_extra_collapse_bg(1)
    show eotw_reject_eye at eotw_reject_eye_amount(0.18) zorder 20
    with eotw_extra_first_reaction
    $ renpy.music.set_volume(0.04, delay=0.65, channel="eotw_empty_fx")
    "刚走到楼梯边，头忽然疼得厉害，我几乎抬不起来。"

    show bg corridor_day at eotw_extra_collapse_bg(2)
    show eotw_reject_eye at eotw_reject_eye_amount(0.32) zorder 20
    with eotw_extra_first_reaction
    pause 0.18
    "明明刚才还能说话，这会儿连眼睛都快睁不开了。"

    # 只短暂晃一下视野，读字时已停稳；不摇晃字幕、不采用程溯的翻滚镜头。
    show bg corridor_day at eotw_extra_collapse_sway
    pause 0.32
    show bg corridor_day at eotw_extra_collapse_bg(3)
    "我想扶住栏杆，眼前却晃了一下。"

    show bg corridor_day at eotw_extra_collapse_bg(4)
    show eotw_reject_eye at eotw_reject_eye_amount(0.48) zorder 20
    with eotw_extra_first_reaction
    $ eotw_empty_stop()
    "台阶糊成了一片，茂灿星的身影也越来越模糊。"

    # 仍留着模糊的楼梯。她看见别人出事，自己的身体没有随之翻转。
    # 没有跌倒专用画面，不旋转扶眼镜立绘，也不补入积水或落地结果。
    pause 0.16
    "身后忽然传来动静。我勉强回过头，只见程溯的身影朝台阶下栽去。"

    show bg corridor_day at eotw_extra_collapse_bg(5)
    show eotw_reject_eye at eotw_reject_eye_amount(0.70) zorder 20
    with eotw_extra_first_reaction
    "我想过去，看看他摔到了哪里，可身体已经不听使唤。"

    pause 0.28
    "程溯...我连他的名字都没能喊出来。"

    # 全黑严格落在“彻底黑了”这句；日期和场景覆盖层随之撤下。
    hide screen date_badge
    scene black
    with eotw_extra_collapse_blackout
    $ eotw_empty_stop()
    "眼前彻底黑了下来。"

    pause 0.35
    "..."

    # 在原通关门槛之前清理，两条出口都不携带眩晕。
    hide screen eotw_extra_day3_note
    hide eotw_reject_eye
    $ eotw_empty_stop()
    window auto

    if (getattr(persistent, "main_time", 0) or 0) < 6:
        "（请通关正文部分再来看纪明烛视角吧）"
        jump extra_story_exit
    jump extra_0903_loop


# =========================================================
# 9月3日轮回 番外
# =========================================================
label extra_0903_loop:
    call extra_story_enter from _call_extra_story_enter_6
    $ eotw_ji_route_music("月落荒寺.ogg")
    $ day_label = "{s}9月3日{/s} 轮回"
    show screen date_badge
    # 接上一场真实黑场；同一晨光与顶灯，未恢复任何梦里的画面。
    window auto hide eotw_ghost_window_out
    hide screen eotw_extra_day3_note
    hide screen eotw_extra_reintro_note
    hide eotw_reject_eye
    $ eotw_empty_stop()
    scene bg eotw_extra_second_ceiling at eotw_extra_reintro_wake
    with eotw_reawake_wake_in
    show bg eotw_extra_second_ceiling at eotw_rooms_girl_dawn
    window auto show eotw_ghost_window_in
    "9月3日。"

    pause 0.10
    "啊！"

    # 她仍坐在床上：以清晰的房间全景交代坐起，不显示站姿或假造捂胸动作。
    scene bg girl_room_day at eotw_rooms_girl_dawn
    with eotw_extra_first_cut
    "我猛地坐起来，捂着胸口，半天没缓过气。"

    "心还跳得这么快，刚才是做噩梦了吧？"

    pause 0.22
    "怕得要命，偏偏又不知道在怕什么。"

    pause 0.18
    "...什么都想不起来。"

    "再坐下去就要迟到了。"

    # 下床以后才出现家中JK；心慌未消，保留闭嘴担忧与正常高光。
    show bg girl_room_day at eotw_rooms_bg
    show ji chinside_sailor_worried_1 at eotw_rooms_girl_pose
    with eotw_extra_first_reaction
    "我匆匆洗漱完，吃了几口早饭就出门了，路上还在想自己刚才到底在怕什么。"

    # 在课桌前的注意力先落在环境，纪明烛不以站姿演坐下。
    window auto hide eotw_ghost_window_out
    scene bg classroom_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "到了教室，我对着黑板看了半天。"

    pause 0.20

    # 看见前排男生时给通常的半身反应镜头；没有抛纸团或回头专用动作。
    show chengsu at eotw_extra_fifth_cheng
    with eotw_extra_first_reaction
    "一个纸团落到桌边。前排的男生正回头看我。"

    pause 0.22
    ming_me "..."

    # 展开之后才读到“出来”。版式与上一轮收到WNRE时一致，只有纸上两字。
    hide chengsu
    show bg classroom_day at eotw_rooms_girl_paper_bg
    show screen eotw_extra_reintro_note
    with eotw_extra_crisis_insert
    pause 0.20
    "我展开纸团，上面就写了“出来”两个字，也不说找我干什么。"

    pause 0.24
    "他想干什么？"

    # 抬头时纸面退出特写，先看这个当下的陌生人，不插入记忆画面。
    hide screen eotw_extra_reintro_note
    show bg classroom_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    with eotw_extra_crisis_insert
    "我抬头想问他什么意思，他却只朝教室外偏了下头，就转回去了。"

    # 他已转回去，视线停留在教室里；不旋转现有扶眼镜立绘假装背身。
    hide chengsu
    with eotw_extra_first_reaction
    "凭什么他叫我出去，我就得出去？"

    show bg classroom_day at eotw_extra_books_inner_bg
    with eotw_extra_first_reaction
    "但好面熟啊..."

    pause 0.24
    "我试着想他的名字，没想起来。"

    "怪事。"

    show bg classroom_day at eotw_rooms_bg
    with eotw_extra_first_reaction
    "我把纸条折好夹进书里，打算等早读结束再去问个明白。"

    # 早读后实际站到栏杆边，学校恢复普通校服。她仍在戒备，不用熟悉的笑容。
    window auto hide eotw_ghost_window_out
    scene bg corridor_day at eotw_rooms_bg
    show ji armscrossed_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "早读结束，我走到栏杆边，想问清那张纸条是怎么回事，也弄明白自己为什么觉得他眼熟。"

    pause 0.20
    "直到现在，也没能想起他的名字。"

    show chengsu at eotw_extra_fifth_cheng
    with eotw_extra_first_reaction
    "他很快走了过来，先叫了我的名字。"

    cheng "纪明烛..."

    # 她的问句让原本平常的邀约断开；不后退、闪白或夸张震屏。
    show ji armscrossed_questioning_2 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.24
    ming_me "你...是？"

    ming_me "叫我出来做什么？"

    show ji armscrossed_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.32
    "他愣在那儿，没接话。"

    show ji armscrossed_talk_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "我总觉得你很面熟，但想不起来你叫什么名字，真是奇怪。"

    show ji armscrossed_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "他靠在栏杆上，看了看我。"

    # 只是听程溯复述，保持两人当下的构图。
    "他叫程溯。复习册、图书馆，还有过了两遍的周二，他一件件说下来。"

    pause 0.20
    "最后他提到纸条，说WNRE是我定的暗号，只要日期到了下一天，就写给我。"

    # 听完暗号的来历才由抱臂转托腮，原地淡化；闭眼短叹，并非想起往事。
    show ji chinside_talk_closed_thoughtful_1 at eotw_extra_fifth_ji
    with eotw_rooftop_pose_change
    pause 0.18
    ming_me "...你是说，我之前就把这些事忘过一次？"

    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "他问我，对那四个字母有没有印象。"

    show ji chinside_talk_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "想不起来。照你刚才说的，日期往后走了，就给我写这几个字母，对吧？"

    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "我还问了超忆症。他说这几次重来，每一回的事都还记得。"

    # “外置硬盘”在她听来仍然陌生，不配笑脸、弹跳或喜剧音效。
    pause 0.18

    show bg corridor_day at eotw_extra_books_inner_bg
    with eotw_extra_first_reaction
    pause 0.20
    "听他讲了这么久，我还是想不起自己跟他说过什么。"

    # 回到眼前的证据。她决定继续问，记忆本身依旧空白。
    show bg corridor_day at eotw_rooms_bg
    with eotw_extra_first_reaction
    "可他记得两次周二去了哪里、说过什么，连给纸条的办法都讲得清楚。"

    show ji chinside_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.16
    "我接着问他，想弄清楚自己到底还忘了些什么。"

    # 这是同一场谈话的中点，保留两人的位置，接着问练习册。
    hide screen eotw_extra_reintro_note
    $ eotw_empty_stop()
    window auto


    # 延续上一场同一谈话：两人位置与普通校服均不重新入场。
    show bg corridor_day at eotw_rooms_bg
    show ji chinside_neutral_1 at eotw_extra_fifth_ji
    show chengsu at eotw_extra_fifth_cheng
    "他说上一次周三早上，沈照月连整批复习册丢过都不记得，可这事我也没印象。"

    "要是他记得的都是真的，出问题的可能不只我一个。"

    pause 0.18
    ming_me "..."

    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "我试着回想前一天。老师讲过什么、做过哪些题，都还记得。"

    pause 0.18
    "偏偏想不起自己跟程溯说过话。"

    "我原以为只是昨晚没睡好，才连个名字都想不起来。"

    # 她只是在听述上一次事故；不播放她没有想起的跌倒或伤腿画面。
    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "接着，他说到了周三，当时我们约定好了去周三。"

    "结果从天台往下走时，他脚下一滑，再睁眼就回到了今天早上。"

    cheng "上一次这个时候，猫猫还好好的。可这次的变量确是..."
    cheng "她摔了一跤，膝盖都摔破了..."

    cheng "会不会有什么东西不想让我们去湖边？"

    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.20
    "怎么会..."
    "我听得心里发毛，越来越搞不清楚是怎么回事了。"

    pause 0.18
    "还没到程溯上一次摔倒的时间，她已经受伤了。"

    show ji chinside_talk_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "上一轮摔的是你，这一轮她先受伤了。会不会连出事的人也会被换掉？"

    ming_me "可还没到你上次摔倒的时间，先别认定是同一件事。"

    # “修正”仍是推测，只有措辞变得迟疑，不出现故障或替换伤者的特效。
    show ji chinside_talk_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "要是真有什么在“修正”我们做过的事，会不会每次用的办法也不一样？"

    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "有点头疼啊。"

    # 不安落到她自己的信任与记忆上。保持原来的正视方向，眼睛仍有高光。
    show ji chinside_uneasy_3 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "恐惧和不安再一次爬上了我的身体。"

    show bg corridor_day at eotw_extra_books_inner_bg
    with eotw_extra_first_reaction
    "我好像产生了一些虚无的想法。"
    "连原本很确定的事都开始怀疑了。"

    "昨天到底上没上过那些课？还是我只是觉得自己上过？"

    # 低头后暂时离开人物反应镜头，留在她眼前的走廊；不假造扶栏或低头立绘。
    hide ji
    hide chengsu
    with eotw_extra_first_reaction
    pause 0.30
    "我低头看着栏杆，忽然不想再问了。"

    "要不还是回去上课吧，再在这里呆着，我都不知道自己记得的那些事是不是真的了。"

    # 她重新看向程溯时才恢复清晰，并只显示眼前等她回答的人。
    show bg corridor_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    with eotw_extra_first_reaction
    "我抬眼看向程溯，还是没说要回去。"
    "连自己为什么偏偏忘了这些事都没弄清，就这么算了，我又不甘心。"

    show ji chinside_uneasy_3 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction

    pause 0.20

    # 原文闭眼整理思路，只短留闭眼闭嘴差分，不表达记忆恢复。
    show ji chinside_thoughtful_2 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.25
    "我闭了闭眼，想了想他刚才讲的那次摔倒。那是在早读后，从天台下来的时候。"

    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "茂灿星却在来教室前就受伤了，比他上次早。"
    "两个人都摔了跤，这两件事会不会有什么关系呢。"

    pause 0.18
    "那就先等过他上次出事的时间，看看今天会怎样。只想着这一件事，我也没刚才那么慌了。"


    "程溯则是感觉茂灿星的伤和我们调查这件事有关。"

    # 从分析转到安排下一步，只在这里原位换一次身体动作，尺寸和站位保持一致。
    show ji armscrossed_talk_serious_1 at eotw_extra_fifth_ji
    with eotw_rooftop_pose_change
    ming_me "现在还不能确定，先看看过了那个时间会怎样。"

    pause 0.16
    ming_me "要是真有东西在盯着我们，刚才这些话也可能被听见。"

    ming_me "这里也别待太久。"

    show ji armscrossed_speaking_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "今晚还是去湖边。你先照顾好猫猫，要是又有什么不对劲就告诉我。"

    show ji armscrossed_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "然后再问问她是怎么摔倒的。"

    "我说了这么多，倒像真有办法似的。其实连能不能平安过完今天我都说不准。"

    pause 0.22
    "可他没有再追问，只回头看了眼楼梯。"

    show ji armscrossed_talk_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "先回教室吧。"

    # 直到她说回去后才离场，依次淡出；不拿滑动或另一套姿势代替转身动作。
    hide ji
    with eotw_extra_first_cut
    pause 0.08
    hide chengsu
    with eotw_extra_first_cut
    "我先转身往回走，他跟了上来。"

    # 坐回座位后留平稳的教室空景，不把现有站姿下移伪装成坐姿。
    window auto hide eotw_ghost_window_out
    scene bg classroom_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "我们各自坐回座位。老师开始讲课，我又看了程溯一眼，他还好好地坐在那里。"

    # 观察过了原先出事的时刻，空景短暂切时；只表达暂时无事。
    window auto hide eotw_ghost_window_out
    with eotw_reawake_time
    pause 0.18
    window auto show eotw_ghost_window_in
    "早就过了他上次摔倒的时间，教室里一直没什么异样。"

    # 下一场午休沿用当前阶段配乐。
    $ eotw_empty_stop()
    window auto


    # 午休铃落到食堂空景。
    window auto hide eotw_ghost_window_out
    play sound "<to 1.35>audio/sfx/eotw_school_bell_twice.wav" volume 0.25
    scene bg cafeteria_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "午休铃一响，程溯就往食堂跑。我以为他发现了什么，也赶紧跟过去。"

    # 追到桌边，先建立两人的反应镜头；保持前场的尺寸和左右位置。
    stop sound fadeout 0.20
    show chengsu at eotw_extra_fifth_cheng
    show ji chinfront_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "追到桌边，我气还没喘匀，就问他是不是发现了什么。"

    stop sound fadeout 0.0
    cheng "没。猫猫想吃鸡腿，我先来抢几个。"

    show ji chinfront_questioning_2 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.16
    ming_me "...就这？"

    show ji chinfront_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression


    # 想到自己也被算进午饭里，才露出很轻的笑意。
    show ji chinfront_happy_2 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.22


    # 切到她眼前的三位同伴。猫猫伤腿未愈，两人只缓慢入场，不弹跳或撑膝。
    window auto hide eotw_ghost_window_out
    hide ji
    hide chengsu
    with eotw_lunch_redo_out
    show chengsu at eotw_classlunch_pose(360)
    show mao chinpocket_surprised_1 at eotw_lunch_redo_arrive(960)
    show shen armholdfront_gentle_1 at eotw_lunch_redo_arrive(1560)
    with eotw_lunch_redo_reveal
    window auto show eotw_ghost_window_in
    "没过多久，茂灿星就被沈照月扶着来了。"

    # 到来后固定构图；没有用下移的站姿冒充坐姿，也不假造搀扶动作。
    show mao chinpocket_happy_2 at eotw_classlunch_pose(960)
    show shen armholdfront_gentle_1 at eotw_classlunch_pose(1560)
    with eotw_lunch_redo_expression
    "我问她腿还疼不疼，她倒一直看着我和程溯。"

    "她接过鸡腿，又开始跟我说话。我答一句，她能接上好几句。"

    pause 0.20
    "有她在，倒不用担心冷场。我慢慢也能跟上他们的话了。"

    # 朋友们仍在说话。这里只切她自己的反应，不让整桌跟着变脸或停住。
    hide mao
    hide shen
    hide chengsu
    show bg cafeteria_day at eotw_extra_books_inner_bg
    show ji chinfront_worried_2 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    pause 0.18
    "可明天呢？我会不会连这顿饭也忘掉？"

    "我低头拨着盘子里的青菜，没听清他们后面说了些什么。"

    pause 0.22
    "我不想明早见了程溯，又只会问他是谁。"

    # 顺着视线看向程溯。现有立绘只作人物反应镜头，笑声和用餐动作由原文承担。
    hide ji
    show bg cafeteria_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    with eotw_extra_first_cut
    "我忍不住看向程溯。他正听她们说话，也跟着笑。"

    # 烦躁没有说出口：闭嘴、紧绷，不使用冲同伴发火的张嘴差分。
    hide chengsu
    show bg cafeteria_day at eotw_extra_books_inner_bg
    show ji chinfront_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "我也想跟着笑，可早上说过的那些事总往脑子里钻。"

    "他明明记得比我还多，怎么还能这么自在？"

    pause 0.20
    "倒像只有我一个人在着急。"

    # 意识到不该迁怒后稍稍松下来；仍未完全平复，不转成开心或自信。
    show ji chinfront_neutral_1 at eotw_extra_fifth_ji
    show bg cafeteria_day at eotw_rooms_bg
    with eotw_extra_first_reaction
    "可要不是他，我现在都不知道在干什么呢。"

    "他总得吃饭，也有自己的生活。"

    pause 0.20
    "我低头把剩下的饭吃完，想出去走走，再找找线索。"

    # 吃完才离开。走廊空景接住独处，不在这里提前展示琴房或钢琴CG。
    window auto hide eotw_ghost_window_out
    scene bg corridor_day at eotw_rooms_bg
    with eotw_extra_first_scene
    # 走廊继续当前阶段配乐，在空凳画面切换至纪明烛视角版《月光》。
    window auto show eotw_ghost_window_in
    "离开食堂以后，我沿着走廊慢慢走。"

    pause 0.20
    "回教室也只会坐不住。先找个安静的地方待会儿吧。"

    # 清理残留音效，保留走廊到琴房的原有停顿。
    pause 0.50
    stop sound fadeout 0.0
    $ eotw_empty_stop()
    window auto


    # 沿用前场门外空景；不再提前播放旧版钢琴录音。
    show bg corridor_day at eotw_rooms_bg
    "走到琴房拐角，里面忽然传来钢琴声。"

    show ji lookback_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    pause 0.18
    "我停下脚步。"

    "琴房平时大多锁着，只有办活动或者检查时才开。"

    show ji lookback_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "这个时间，谁会在里面？"

    # 只有靠近门口这一次环境轻推；人物不滑行冒充走路。
    hide ji
    show bg corridor_day at eotw_extra_hide_quiet
    with eotw_extra_first_cut
    "我放轻脚步，顺着琴声向前走去。"

    "越靠近琴房，旋律就越清晰。"

    show ji lookback_worried_2 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    pause 0.28
    "走到门边，我握住门把。"

    hide ji
    with eotw_extra_first_cut
    pause 0.18
    "把门轻轻推开了一点。"

    # 先见无人琴凳与键盘；此时绝不出现已经坐下弹琴的CG。
    window auto hide eotw_ghost_window_out
    scene bg eotw_extra_piano_empty at eotw_rooms_bg
    with eotw_extra_first_reaction
    window auto show eotw_ghost_window_in
    $ eotw_ji_route_music("月光（纪明烛视角）.ogg")
    "我从门缝里看进去。琴凳是空的，琴声却没有停。"

    pause 0.18
    "琴键自己一下一下地落下又弹起"
    "可琴凳底下和钢琴旁都没人，我怎么也看不出它是怎么动起来的。"

    pause 0.22
    "是《月光奏鸣曲》第一乐章。"

    "窗外的天色也不对。"

    # 先听出曲子，再注意到门内暖暗的光线；使用原背景的窗边取景。
    scene bg eotw_extra_piano_warm at eotw_rooms_bg
    with eotw_extra_first_reaction
    "走廊里还是午后的亮光，琴房的窗外却已经暗了，天边留着一片金黄色。"

    # 回头确认门外仍是白天，画面留在原来的走廊。
    scene bg corridor_day at eotw_rooms_bg
    with eotw_extra_first_cut
    "我扶着门回头看了一眼。走廊里一点没变。"

    # 现有背景没有旧值日表/消失植物的差分，这里只呈现她观察后的反应。
    show ji lookback_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "墙角那盆快枯死的绿植不见了，连墙上的值日表都不是平时那张。"

    show ji lookback_worried_2 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.22
    "现在退出去还来得及。"

    show ji lookback_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "可我还是想进去看看。"

    # 跨门的画面短停保持原样，阶段配乐连续播放。
    window auto hide eotw_ghost_window_out
    scene bg eotw_extra_piano_warm at eotw_rooms_bg
    with eotw_extra_first_cut
    pause 0.12
    window auto show eotw_ghost_window_in
    "我扶着门框迈进去，走廊的风声一下子断了。琴声也顿了半拍，才又接着往下弹。"

    # 走近后的画面与原文保持原样，阶段配乐连续播放。
    scene bg eotw_extra_piano_empty at eotw_rooms_bg
    with eotw_extra_first_reaction
    "我慢慢走到钢琴旁，曲子还没弹完，琴键就忽然停住了。"

    pause 0.40
    "等了一会儿，也没再响。"

    # 想起的是练过的曲子，不是恢复轮回记忆。
    scene bg eotw_extra_piano_warm at eotw_rooms_bg
    show ji chinfront_neutral_1 at eotw_extra_piano_ji
    with eotw_extra_first_reaction
    "这首曲子我以前练过，还记得接下来怎么弹。"

    hide ji
    scene bg eotw_extra_piano_empty at eotw_rooms_bg
    with eotw_extra_first_cut
    pause 0.22
    "我犹豫了一下，伸手按下下一小节的第一个音。"

    # 使用当前阶段配乐，不叠加旧版钢琴录音的触键片段。
    pause 0.18
    $ renpy.music.stop(channel="sound", fadeout=0.22)
    "琴声响起来，和平时没什么两样。"

    # 到实际坐下接弹才揭示CG，人物立绘随scene清除。
    window auto hide eotw_ghost_window_out
    $ renpy.music.stop(channel="sound", fadeout=0.0)
    scene cg 0903ming5 at eotw_rooms_bg
    with eotw_extra_first_reaction
    window auto show eotw_ghost_window_in
    "我坐到琴凳上，从刚才停下的地方接着弹。"

    pause 0.22
    "弹着弹着，脑子里总算安静了一会儿。"

    # 仅取原画的琴面与双手，双手真实可见；不做手透明或凭空消失。
    scene cg eotw_extra_piano_hands at eotw_rooms_bg
    with eotw_extra_first_reaction
    "琴面映着旁边的光，却没有映出我的双手。"

    "我低头看了一眼，手明明还在琴键上。"

    scene cg 0903ming5 at eotw_rooms_bg
    with eotw_extra_first_cut
    "琴声还在响，我也没停，接着把剩下的部分弹完了。"

    # 松开手后切离仍在演奏的CG，阶段配乐不跳到旧录音尾段。
    window auto hide eotw_ghost_window_out
    scene bg eotw_extra_piano_window at eotw_rooms_bg
    with eotw_extra_first_reaction
    pause 0.45
    window auto show eotw_ghost_window_in
    "最后一个和弦的余音散去，我松开手。"

    "门外仍是下午的光，琴房里却像已经到了傍晚。"

    # 跨出去后才回到门外。原画没有合盖差分，后面不把开盖全景当合盖镜头。
    window auto hide eotw_ghost_window_out
    scene bg corridor_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "我走回门口，一跨出去，楼下的说笑声和远处的哨声就全听见了。"

    show ji lookback_worried_2 at eotw_extra_fifth_ji
    with eotw_extra_first_cut
    "我猛地回头，值日表又成了现在那张，墙角的绿植也回来了。"

    pause 0.20
    "钢琴合着盖，没再响。"

    show ji lookback_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.25
    "可我的指尖还残留着刚才弹过琴的触感。"

    # 清理试音声道；当前阶段配乐继续至下一指定切点。
    $ renpy.music.stop(channel="sound", fadeout=0.0)
    $ eotw_empty_stop()
    window auto

    # 夜湖先给空镜：天上的缺月和水里的圆光同时入画。
    # 视角属于纪明烛；猫猫与沈照月的闲聊留在画外。
    window hide
    $ renpy.music.stop(channel="sound", fadeout=0.0)
    scene bg lake_gathering_night at eotw_moon_bg_clean
    with eotw_moon_scene
    window show
    "到了晚上，我们按照原来的计划去了湖边。"

    pause 0.18
    "天上的月亮并不圆。"

    pause 0.25
    "水里却有一轮圆月，比天上的还亮。"

    "茂灿星和沈照月在旁边聊得起劲，笑声断断续续传过来。"

    show ji chinfront_serious_3 at eotw_moon_pose(1280)
    with eotw_extra_first_reaction
    "她们说了什么，我几乎没听进去。"

    # 再次比对月亮时撤掉立绘，水面证据不被人物挡住。
    hide ji
    with eotw_extra_first_cut
    pause 0.14
    "我一会儿抬头看天，一会儿看水面。"

    pause 0.18
    "真是倒影的话，不也该缺一块吗？"

    "程溯送茂灿星和沈照月回宿舍，过了一会儿又折回来。他见我还在看湖，便说自己也得走了。"

    # 上句已交代程溯送人离开又返回，此时才进入双人交谈镜头。
    show chengsu at eotw_moon_pose(520)
    show ji chinfront_questioning_2 at eotw_moon_pose(1280)
    with eotw_extra_first_reaction
    "我叫住他，问起水里的圆月。"

    cheng "湖里那个？我上次来就怀疑是体育场那盏大灯照出来的。"

    show ji chinside_serious_1 at eotw_moon_pose(1280)
    with eotw_moon_pose_change
    "角度好像对不上。可他问那是什么，我也说不出来。"

    show ji chinside_talk_serious_1 at eotw_moon_pose(1280)
    with eotw_extra_first_expression
    ming_me "不过可以试试。把灯关了，看水里还亮不亮。"

    # 配电箱没有对应素材，留在画外；用同一个球场机位完成开关前后对照。
    window hide
    scene bg playground_night at eotw_moon_bg_clean
    with eotw_moon_scene
    window show
    "到了体育场，我让他先等着，自己跑到看台旁边，打开配电箱。"

    pause 0.15
    "找到大灯的开关，我把它按了下去。"

    # 读完按开关的动作才熄灯，只改变球场受照的地面。
    window hide
    show bg playground_night at eotw_moon_field_off
    pause 0.20
    show bg playground_night at eotw_moon_field_dark
    window show
    "体育场暗了下来。"

    pause 0.30
    "如果是这些灯照出来的，湖里的光总该有变化。"

    # 原湖景原亮度：不能因为球场关灯而连水月也一起压暗。
    window hide
    scene bg lake_gathering_night at eotw_moon_bg_clean
    with eotw_moon_scene
    pause 0.25
    window show
    "我们又回到湖边。"

    pause 0.28
    "水里还是那轮圆月，亮得和刚才一样。"

    # 两人此刻都在看水面，声音在画外，不遮住圆月。
    cheng "灯都关了...它还在。"

    ming_me "嗯。"

    pause 0.20
    "我原以为关了灯，多少能看出点区别。"

    "天上的缺口还在。水里多出来的那一块，到底是哪来的？"

    # 蹲下时保持水面空镜，不用站姿立绘下移冒充下蹲。
    pause 0.18
    "我在护栏边蹲下，从栏杆间伸手拨了拨水。水里的圆月随着波纹散开，又慢慢合拢。"

    # 上句读完后才拨水；一次有限动画，快进也明确归回干净背景。
    window hide
    show bg lake_gathering_night at eotw_moon_water_once
    pause 1.25
    show bg lake_gathering_night at eotw_moon_bg_clean
    pause 0.22
    # 她仍蹲在水边，镜头内只出现提醒她回去的程溯。
    show chengsu at eotw_moon_pose(520)
    with eotw_extra_first_reaction
    window show
    "程溯又说宿舍快锁门了，我才站起来，跟着他往回走。"

    window hide
    scene eotw_moon_night_path at eotw_moon_path_view
    with eotw_moon_scene
    window show
    "回去的路上，我又叮嘱了一遍纸条的事。"
    "明天到了9月4日，就写WNRE；要是还在重复，换点别的，来找我。"

    pause 0.25
    "约好明天的事，我跟他道了别，往校门走去。"

    # 回家换JK；门锁的动作由原旁白交代，不添加不存在的门口CG或音效。
    window hide
    scene bg girl_room_night at eotw_rooms_bg
    show ji chinside_sailor_worried_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_scene
    window show
    "回到家，我关好房门上了锁，在门边站了一会儿，才走到床边。"

    # 已经躺下，不再保留站姿。顶灯已熄，取景排除仍亮着的台灯。
    window hide
    scene bg eotw_rooms_girl_ceiling_dark at eotw_rooms_bg
    with eotw_moon_sleep
    window show
    "我躺在床上，满脑子都是那张写着“出来”的纸条、没人弹的钢琴，还有那轮关灯后仍在的圆月。"

    pause 0.18
    "要不要趁现在还记得，把今天的事写下来？"

    pause 0.20
    "可今天早上，连我自己定的暗号，也得让程溯重新解释。"

    "要是今晚过后，我连为什么要记都忘了呢？"

    "就怕写下的是这些，明天翻开却成了别的。"

    pause 0.25
    "更怕明天看了，还以为自己写的本来就是那些东西。"


    pause 0.30
    "我攥了攥被角。到时候，说不定连去找程溯都想不起来了。"

    # 最后一句留在清醒的静镜中，不用黑场暗示已经睡着/失去意识。
    pause 0.35
    "明天醒来，我还能记得多少？"

    # 收夜后恢复声音状态；原解锁提示与9/4跳转逐字保留在本段之后。
    $ renpy.music.stop(channel="sound", fadeout=0.0)
    $ eotw_empty_stop()
    window auto


    if (getattr(persistent, "main_time", 0) or 0) < 7:
        "（请通关正文部分再来看纪明烛视角吧）"
        jump extra_story_exit
    jump extra_0904


# =========================================================
# 9月4日 番外
# =========================================================
# =========================================================
# 9月4日 番外
# =========================================================
label extra_0904:
    call extra_story_enter from _call_extra_story_enter_7
    $ eotw_ji_route_music("月光（纪明烛视角）.ogg")
    $ day_label = "9月4日"
    show screen date_badge
    # 接上昨夜同一房间的天花板；还没坐起，不显示站姿。
    window hide
    hide screen eotw_extra_day3_note
    $ renpy.music.stop(channel="sound", fadeout=0.0)
    scene bg eotw_extra_second_ceiling at eotw_extra_second_wake
    with eotw_extra_first_scene
    window show
    "9月4日。"

    # 坐起后回到房间全景，日期仍由原文与日期角标确认。
    scene bg girl_room_day at eotw_rooms_bg
    with eotw_extra_first_reaction
    "我从床上坐起来，胸口还有点闷，先拿过手机看了看日期。"

    pause 0.18
    "周四了。我试着回想昨天，想到自己早上连程溯是谁都忘了，心里还是发怵。"

    "鸡腿、琴房、湖边，还有昨晚大家坐在湖边聊毕业的样子，我都还记得。"

    pause 0.20
    "那时我也坐在旁边，可现在回想起来，却只顾着数自己还记得几件事。"

    "别想了，先起床。"

    # 上句起床以后才给人物；同姿势同视线，先压住焦虑。
    show ji chinside_sailor_worried_1 at eotw_rooms_girl_pose
    with eotw_extra_first_reaction
    "可我还是忍不住想，万一好不容易查清楚了，回头又记成另一回事怎么办？"

    pause 0.20
    "真能离开这里的话，外面会是什么样？"

    # 镜前以她的神情作反应镜头，不凭空制造镜面倒影。
    show ji chinside_sailor_serious_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "我停在镜子前看着自己，脸倒还是老样子，可总感觉镜子里的我越看越不像我。"

    show ji chinside_sailor_wry_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "我试着笑了笑，很快又收住。"

    show ji chinside_sailor_serious_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    pause 0.15

    hide ji
    with eotw_extra_first_cut
    "再想下去就要迟到了，我把本子塞进书包，匆匆出了门。"

    window hide
    scene bg classroom_day at eotw_rooms_bg
    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_scene
    window show
    "走到教室门口时，我又看了一眼手机。"

    pause 0.20
    "9月4日，周四。"

    # 走向座位后转回她的主观视角，程溯已坐在前排，暂不以站姿代替。
    hide ji
    with eotw_extra_first_cut
    "日期没看错。我收起手机，往座位走。"

    pause 0.18
    "把书往抽屉里放时，手碰到一张折好的纸。程溯已经坐在前面了。"

    # 前文同款纸条，仅在她展开并读到WNRE时显露。
    show bg classroom_day at eotw_extra_second_paper_bg
    show screen eotw_extra_day3_note
    with eotw_extra_second_note_cut
    "上面只有四个字母：WNRE。"

    pause 0.30
    ming_me "..."

    "对，昨天回去时我还特意叮嘱他，到了下一天就写WNRE。"

    "这一次，他看到的日期也到了周四。"

    pause 0.18
    "我又在心里过了一遍，琴房的钢琴、关灯后还在的圆月，还有回去时说的话，都没忘。"

    # 夹好纸条，恢复教室清晰度；不用旧CG重演前一天的事件。
    hide screen eotw_extra_day3_note
    show bg classroom_day at eotw_rooms_bg
    with eotw_extra_second_note_cut
    "这回没有忘掉。"

    # 上身反应镜头：托腮思考，大小沿用前文，不添加起身动作。
    show ji chinside_gentle_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "我的胸口总算轻松了一些。"

    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "不过只是今天..."
    "那么明天呢？"

    pause 0.22
 

    # 低头翻本时收回主观镜头，不添加原文未写出的笔记内容。
    hide ji
    with eotw_extra_first_cut
    "我低头翻开笔记本。琴房里外不同的光线、关灯后还在的满月，总不能就这么算了。"

    pause 0.18
    "程溯上一轮摔下了楼梯，茂灿星这一轮也摔伤了，这两件事难道真有关系？"

    # 不再用愤怒或无高光表现判断：她只是决定从眼前能查的事开始。
    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "趁今天还记得，先查查再说。"

    # 与下一场原有scene衔接，纸条及局部取景都不传到下段。
    hide screen eotw_extra_day3_note
    window auto

    # 承接上句的决定，同一间教室不重新黑场；大小和视线维持前场。
    hide screen eotw_extra_day3_note
    $ renpy.music.stop(channel="sound", fadeout=0.0)
    scene bg classroom_day at eotw_rooms_bg
    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    window auto
    "先问问那批化学复习册吧。程溯说沈照月连书丢过都不记得，也许别的同学还有印象。"
    "万一还能找到和他类似的人呢..."

    "哪怕只记得发书时的一句话也行。"

    # 尽量随口搭话，先把紧绷的神情放轻一点。
    show ji chinside_gentle_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "课间，我走到前排，装作随口提起这件事。"

    show ji chinside_talk_calm_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    $ voice_if("audio/voice/ji_extra0904_001.ogg")
    ming_me "那批后来找不到的化学复习册，你还记得吗？"

    # 视线转向前排同学；现有NPC动作不贴合翻书问答，声音留在画外。
    hide ji
    with eotw_extra_first_cut
    "前排的同学抬起头。"

    "同学" "化学复习册？哪本？"

    pause 0.18
    "我照着程溯的话讲了发书的经过。他翻了翻桌上的几本书，摇头说，没听过丢了一整批。"

    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "我还想多问两句，又怕他当了真，叫别人一起找。"

    show ji chinside_talk_calm_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "哦，那可能是我记错了。"

    # 回座位时留一个空镜，程溯只是被她看了一眼，不新增回应。
    hide ji
    with eotw_extra_first_cut
    "我回座位时又看了程溯一眼。"
    "其实那晚发书的事我根本不记得，刚才问的那些全是昨天听他说的。"

    pause 0.22
    "总不能到最后，每件事都只能回头找他确认。"

    window hide
    scene bg corridor_day at eotw_rooms_bg
    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_scene
    window show
    "图书馆停电那晚，班主任专门跑去接学生，总该记得吧。"
    "当时老师也是在图书馆里的一员，会不会他也能记得？"

    hide ji
    with eotw_extra_first_cut
    "我把要问的日期又核对了一遍，往办公室走。"

    # 敲门与“进”都发生在门外；没有合适门声，保留自然的应答间隔。
    pause 0.15
    "我来到办公室门口，抬手敲了敲门。"

    pause 0.22
    ban_name "进。"

    window hide
    scene bg office_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window show
    "我推门走进去。"

    # 老师还在批作业，先看办公室环境，不拿抱臂立绘冒充写字。
    pause 0.24
    "班主任正批作业，我走到桌边，等他看完手里那一行。"

    show ji chinside_talk_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    $ voice_if("audio/voice/ji_extra0904_004.ogg")
    ming_me "老师，9月1日晚上，图书馆是不是停过电？"

    ming_me "就是周一晚上。听说有几个学生困在里面，打电话找您，最后是您去接的。"

    hide ji
    with eotw_extra_first_cut
    pause 0.20
    "班主任停下笔，疑惑地抬起头。"

    # 老师已经停笔抬头，此时才给正常的对话反应镜头。
    show laoban at eotw_aftercare_pose(960)
    with eotw_extra_first_reaction
    ban_name "你说周一晚上？我那天没去过图书馆。"

    ban_name "人都没事吧？被困的是哪几个同学，名字跟我说一下。"

    # 等她报出名字的停顿；保持普通办公室亮度和老师的距离。
    pause 0.25
    "他已经把笔放下了，等着我说是哪几个学生。"

    hide laoban
    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_cut
    "程溯说电话是他打的，班主任来了才把他们带出去，可老师现在倒像是头一回听说。"

    pause 0.20
    "再往下问，就得把程溯的名字说出来了。"

    show ji chinside_talk_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "对不起，老师，我这几天没睡好，可能把梦里的事当真了。"

    # 老师的回应是正常关心；他仍在原位，不用迫近或变暗制造威胁。
    hide ji
    show laoban at eotw_aftercare_pose(960)
    with eotw_extra_first_cut
    ban_name "是不是最近太累了？"

    ban_name "回去早点睡，别老熬夜。"

    ban_name "要是还有哪儿不舒服，就来跟我说。"

    hide laoban
    show ji chinside_talk_hesitant_1 at eotw_extra_fifth_ji
    with eotw_extra_first_cut
    $ voice_if("audio/voice/ji_extra0904_006.ogg")
    ming_me "...我知道了，谢谢老师。"

    # 门关上以后才回走廊，先让她在安静的环境里停一会儿。
    window hide
    scene bg corridor_day at eotw_rooms_bg
    with eotw_extra_first_scene
    pause 0.25
    window show
    "我关上办公室的门，在走廊里停了一会儿。"

    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "周一的事，他也不记得。"

    pause 0.18
    "看来连当时来接人的老师也忘了。"

    # 她仍在谨慎判断，还没有走到午休的绝望，不使用无高光或崩溃效果。
    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "好累啊。"

    # 不改变午休写记录及其后的演出。
    hide laoban
    window auto



    # 午休的决定仍清醒，沿用前场大小；无助留到她认出重复的痕迹之后。
    hide screen eotw_extra_oldnotes_papers
    $ renpy.music.stop(channel="sound", fadeout=0.0)
    scene bg corridor_day at eotw_rooms_bg
    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    window auto
    "午休时，我带着本子走到走廊尽头，撕下一张空白页。"

    hide ji
    show bg corridor_day at eotw_extra_oldnotes_paper_bg
    show screen eotw_extra_oldnotes_papers("record", 0)
    with eotw_extra_second_note_cut
    "先写下来，明天想不起来还能翻出来看看。"
    "我按日期从头记，听程溯说的就另作标注，免得和亲眼见过的混了。"

    show screen eotw_extra_oldnotes_papers("record", 1)
    with eotw_extra_second_note_cut
    "8月31日：程溯说晚上发过化学复习册，第二天整批不见了，其他人却说没发过。"

    show screen eotw_extra_oldnotes_papers("record", 2)
    with eotw_extra_second_note_cut
    "9月1日：程溯说图书馆停电，里面的路走不出去，最后是班主任来接人。"

    show screen eotw_extra_oldnotes_papers("record", 3)
    with eotw_extra_second_note_cut
    "9月2日：程溯经历了两次周二，记忆都在。日期到下一天，写WNRE。"

    show screen eotw_extra_oldnotes_papers("record", 4)
    with eotw_extra_second_note_cut
    "9月3日：我看见琴房内外的光线不同。夜里关了体育场的灯，湖中满月还在。"

    show screen eotw_extra_oldnotes_papers("record", 5)
    with eotw_extra_second_note_cut
    "9月4日：班主任说周一晚上没去过图书馆。"

    # 收笔、折纸和走到拐角由文字承接，纸条及时退出画面。
    hide screen eotw_extra_oldnotes_papers
    show bg corridor_day at eotw_rooms_bg
    with eotw_extra_second_note_cut
    "写完，我又补上两次摔倒和琴面没有映出双手的事，折好纸，走到楼梯拐角。"

    "消防柜和墙之间有道很窄的缝。"

    show ji chinside_thoughtful_2 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    "我没怎么找，就在这里停了下来。缝隙刚好容得下我的手。"

    hide ji
    with eotw_extra_first_cut
    "我把纸条往深处推，手背却撞在了消防柜上。"

    # 现有音效没有合适的铁柜闷响，留给原句一个短空隙。
    pause 0.18
    "铁皮柜闷响一声。"

    pause 0.24
    "紧接着，几张折好的纸条从柜子后面掉了出来。"

    show bg corridor_day at eotw_extra_oldnotes_paper_bg
    show screen eotw_extra_oldnotes_papers("folded")
    with eotw_extra_second_note_cut
    "我愣了一下，把它们一张张捡起来。"

    pause 0.22
    "一共四张，有的边角沾了灰，有的还很干净，却都和我手里这张折得一模一样。"

    # 翻过来认出笔迹时先给她的反应；下一句才看清第一张的内容。
    hide screen eotw_extra_oldnotes_papers
    show bg corridor_day at eotw_rooms_bg
    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_second_note_cut
    pause 0.20
    # 先让旧纸上的证据自行成立，不提前替她下情绪结论。
    "我把纸翻过来，认出了自己的字。可我什么时候写过这些？"

    hide ji
    show bg corridor_day at eotw_extra_oldnotes_paper_bg
    show screen eotw_extra_oldnotes_papers("old", selected=0)
    with eotw_extra_second_note_cut
    "八月的最后一天，炼金术的秘典已经降临。为避开观测者，我将它们封印在教室前方的铁柜之中。"
    "...什么秘典，什么封印？"

    show screen eotw_extra_oldnotes_papers("old", selected=1)
    with eotw_extra_second_note_cut
    "九月的第一天，秘典已从众人的记忆中消失。名为‘溯’者仍记得旧日，尚未随众人遗忘。"
    "溯。"
    "...程溯？"

    show screen eotw_extra_oldnotes_papers("old", selected=2)
    with eotw_extra_second_note_cut
    "九月的第一天，重访封印之地，秘典已不知所踪。"
    "炼金术，化学。秘典说的是那批复习册？"

    show screen eotw_extra_oldnotes_papers("old", selected=3)
    with eotw_extra_second_note_cut
    "名为‘溯’者踏入了无光的藏书塔。另一双眼睛守着塔门。这一次，他循着微光走了出来。"
    "图书馆那次，守在门边拿手电照着他的人，是我。"
    "程溯讲过的事，这上面都有。他没有骗我，也没有记错。"
    "我以前写的东西，真的留下来了。"

    show screen eotw_extra_oldnotes_papers("old", selected=0)
    with eotw_extra_second_note_cut
    "我赶紧又从第一张读起。既然是我写的，总还能想起点别的。"
    "可我能看懂的，都是程溯跟我讲过的。"
    "他没讲过的，我连一句也想不起来。"

    hide screen eotw_extra_oldnotes_papers
    show bg corridor_day at eotw_rooms_bg
    show ji chinside_uneasy_3 at eotw_extra_fifth_ji
    with eotw_extra_second_note_cut
    "书是我封进柜子里的？我为什么要藏它？"
    "早上我还到处问人，那批书是怎么没的。"
    "观测者又是谁？写下这三个字的时候，我是已经知道了，还是也在瞎猜？"
    "哪句是线索，哪句只是编来骗人的，我也分不出来。"

    pause 0.22
    "为了不让别人看懂，我写得可真用心。"
    "连我也看不懂了。"

    hide ji
    show bg corridor_day at eotw_extra_oldnotes_paper_bg
    show screen eotw_extra_oldnotes_papers("record", 5)
    with eotw_extra_second_note_cut
    "我又看了看手里刚写好的这张。日期、地点、人名，写得清清楚楚。"
    "本子前面那几页知识点，原来会不会也是我写的什么话？"
    "写明白了，怕它变成别的。写得谁也看不懂，它倒留下来了，可我也看不懂。"
    "那我到底该怎么写，明天的我才能知道？"

    show screen eotw_extra_oldnotes_papers("compare")
    with eotw_extra_second_note_cut
    "旧纸条停在了9月2日。"
    "写它的时候，我大概还想着，明天要来放第五张。"
    "第五张现在就在我手里。大小一样，折痕也一样。"

    hide screen eotw_extra_oldnotes_papers
    show bg corridor_day at eotw_rooms_bg
    show ji chinside_worried_2_non at eotw_extra_fifth_ji
    with eotw_extra_second_note_cut
    "可放前四张的那个人，心里在想什么，怕不怕，我全都不知道。"

    # 蹲下改用既有低处墙面主观镜头，不把站姿向下拖来冒充蹲姿。
    window hide
    scene bg eotw_library_breakdown_low_wall at eotw_extra_oldnotes_low_bg
    with eotw_extra_first_reaction
    pause 0.20
    window show
    "我背抵着墙蹲下去，纸还攥在手里，手指已经捏得发僵。"

    "她明明都做对了。纸没丢，字也没变，一张不少，全交到了我手上。"
    "可我接过来，像在看别人写的故事。"

    pause 0.20
    "明天要是轮到我忘了，捡起这张纸的人，也会这么看我吧。"

    # 她已蹲下，说话留在画外，不重新摆出站姿。
    pause 0.16
    ming_me "怎么会..."

    show bg eotw_library_breakdown_low_wall at eotw_extra_oldnotes_paper_bg
    show screen eotw_extra_oldnotes_papers("record", 5, stain=True)
    with eotw_extra_second_note_cut
    "手一松，几张纸滑到了脚边。我赶紧去捡，眼泪却落在今天刚写的那张上，把几个笔画洇开了。"
    # 她还认得纸上的字，却想不起当时写字的自己。
    "我连忙把纸挪开，用袖口擦眼睛。刚看清一点，视线又糊了。"
    "我低着头想忍住，喘气时却又带出哭声，只好抿紧了嘴。"

    "我现在还知道自己为什么哭。到了明天，这个也会没有的吧。"

    hide screen eotw_extra_oldnotes_papers
    show bg eotw_library_breakdown_low_wall at eotw_rooms_bg
    with eotw_extra_second_note_cut
    "我把几张纸都捡起来，手还在抖，纸角总对不齐。弄了好一会儿，才把它们一起夹进本子。"
    "本子合上了，我又重新翻开，撕下一小条。"
    "这回写什么呢。我能想到的，明天的我未必看得懂。"
    "...只有一个人，不管我忘成什么样，都还听得懂。"

    show bg eotw_library_breakdown_low_wall at eotw_extra_oldnotes_paper_bg
    show screen eotw_extra_oldnotes_papers("message")
    with eotw_extra_second_note_cut
    "若后来者已读不懂这些秘语，去寻名为‘溯’者。他会替你记得。"
    "早上还说，不想什么事都等他来告诉我。"

    hide screen eotw_extra_oldnotes_papers
    show bg eotw_library_breakdown_low_wall at eotw_rooms_bg
    with eotw_extra_second_note_cut
    "我把它折得很小，塞回那道缝的最里面。"
    "我擦了擦脸，扶着墙站了起来。"

    # 清理只属于午休的纸面，不改后面考试的原文、镜头和流程。
    hide screen eotw_extra_oldnotes_papers
    hide ji
    hide chengsu
    scene bg corridor_day at eotw_rooms_bg
    with eotw_extra_first_cut
    window auto

    hide ji

    

    hide chengsu
    with dissolve

    # 午休到下午考试：先落在教室，清掉上一场的纸条与低机位。
    hide screen eotw_extra_oldnotes_papers
    $ renpy.music.stop(channel="sound", fadeout=0.0)
    # 哀悼段已经结束；考试与继续调查有明确的新播放状态。
    window hide
    scene bg classroom_day at eotw_rooms_bg
    show laoban at eotw_aftercare_pose(960)
    with eotw_extra_first_scene
    window show
    "下午，班主任临时发了数学卷子。"

    # 进入答题时的主观视野，不用站姿假装伏案写字。
    scene bg eotw_empty_desks at eotw_exam_bg
    with eotw_extra_first_cut
    "题目我会做，笔却好几次停下来。"

    pause 0.18
    "我想专心把题做完，可草稿打着打着，就又想起中午那些纸条。"

    window hide
    scene bg classroom_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_study_elapsed
    window show
    "考完后，我走到程溯旁边。茂灿星还在附近找人对答案。"

    pause 0.20
    "我想问问他今天有没有新发现。可站了一会儿，话还是没能说出口，我又回了座位。"

    # 回座位之后再切回她的反应；程溯没有新增动作或回答。
    hide chengsu
    with eotw_extra_first_cut
    "那几张纸就在本子里，拿给他看，他多半都能给我讲明白。"
    "可写它们的时候我在想什么，他也没法告诉我。"

    show ji chinside_thoughtful_2 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "他能记住这些事，也会怕的吧。"

    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "可我不知道怎么跟他说，我已经等不起了。"

    pause 0.22
    "今天还记得藏纸条的经过。明天呢？"

    # 低头确认本子，不重新展示或改写午休已经看过的纸面。
    scene bg eotw_empty_desks at eotw_exam_bg
    with eotw_extra_first_cut
    "我又翻开本子看了一遍，那几张纸都还在。"

    window hide
    scene bg corridor_night at eotw_study_bg
    show chengsu at eotw_study_pose(520, corridor=True)
    show ji chinside_worried_1 at eotw_study_pose(1280, corridor=True)
    with eotw_extra_first_night
    window show
    "晚自习课间，我又在走廊找他。"

    show ji chinside_talk_hesitant_1 at eotw_study_pose(1280, corridor=True)
    with eotw_extra_first_reaction
    ming_me "又在想什么？"

    cheng "喝水，顺便看看风景。高三就这点娱乐了。"

    ming_me "我以为有什么异常呢。"

    show ji chinside_worried_1 at eotw_study_pose(1280, corridor=True)
    with eotw_extra_first_expression
    cheng "你是不是太敏感了...今天不都好好的吗？"

    # 喝水发生在画外，现有托腮立绘不冒充拿杯动作。
 
    pause 0.18
    "我握着水杯，一时不知道怎么接话。"

    show ji chinside_talk_hesitant_1 at eotw_study_pose(1280, corridor=True)
    with eotw_extra_first_reaction
    ming_me "可能是我想多了。"

    show ji chinside_worried_1 at eotw_study_pose(1280, corridor=True)
    with eotw_extra_first_expression
    "我低头喝了口水，没再问下去。"
    "湖里那轮圆月，我们明明都看见了，到现在也没弄清是怎么回事。"

    # 放学后的等待与课间分开；换抱臂姿势时原地淡入，不滑动。
    window hide
    scene bg corridor_night at eotw_study_bg
    show ji armscrossed_worried_2 at eotw_study_pose(1280, corridor=True)
    with eotw_study_elapsed
    pause 0.22
    window show
    "放学后，我等在栏杆边。他拖到最后才出来。"

    show chengsu at eotw_study_pose(520, corridor=True)
    show ji armscrossed_talk_hesitant_2 at eotw_study_pose(1280, corridor=True)
    with eotw_extra_first_cut
    ming_me "今天...有没有什么异常？"

    show ji armscrossed_worried_2 at eotw_study_pose(1280, corridor=True)
    with eotw_extra_first_expression
    cheng "今天没发现新的。湖里那轮月亮，也还没弄明白。"

    pause 0.18
    show ji armscrossed_talk_hesitant_2 at eotw_study_pose(1280, corridor=True)
    with eotw_extra_first_expression
    ming_me "嗯。明天再看看，有什么不对就告诉我。"
    ming_me "今天我还记得，所以会来问你。"
    ming_me "哪天我没主动问你，你就找我。"

    show ji armscrossed_worried_2 at eotw_study_pose(1280, corridor=True)
    with eotw_extra_first_expression
    "他没看我，过了一会儿才低声回答。"
    cheng "...我知道了。"

    window hide
    scene bg playground_night at eotw_resolve_bg
    with eotw_resolve_scene
    window show
    "楼下路灯旁，程溯正和茂灿星、朱小悠聊天。茂灿星见我过来，便问起了明天的比赛。"
    "我说是跳远，抽签抽到了我，想躲都躲不掉。说完，我又看向程溯。"

    scene bg road_night at eotw_resolve_bg
    with eotw_resolve_cut
    "路过通往湖边的岔路口，我还没问完，他就说过几天再说。"

    # 其他人进宿舍后，停在正文同一处树旁，才进入两人的私下对话。
    window hide
    scene bg eotw_resolve_tree at eotw_resolve_bg
    show chengsu at eotw_resolve_pose(520)
    show ji armscrossed_worried_2 at eotw_resolve_pose(1280)
    with eotw_resolve_scene
    pause 0.22
    window show
    "等那两个人进了宿舍，我终于把话问出来。"

    show ji armscrossed_talk_hesitant_2 at eotw_resolve_pose(1280)
    with eotw_resolve_expression
    ming_me "你是不是...想让我放弃？"

    show ji armscrossed_worried_2 at eotw_resolve_pose(1280)
    with eotw_resolve_expression
    cheng "...对不起。"

    cheng "中午在楼梯口，我看见你了。"

    cheng "看你那样子，我就有点怕了。再查下去，你真的受得了吗？"

    pause 0.20
    "原来他看见了，可那几张纸的事，我一时还是说不出口。"

    show ji armscrossed_serious_1 at eotw_resolve_pose(1280)
    with eotw_resolve_expression
    "可不查了，我就能好受吗？"

    # 两句请求是同一个决心，保持同一目光与开口差分。
    show ji armscrossed_talk_serious_1 at eotw_resolve_pose(1280)
    with eotw_resolve_expression
    ming_me "可我现在还是想查下去。"

    ming_me "别因为我以后忘了，就当我没说过。"

    show ji armscrossed_serious_1 at eotw_resolve_pose(1280)
    with eotw_resolve_expression
    pause 0.22

    cheng "...我记住了。你要是没来问，我就去找你。"

    show ji armscrossed_talk_hesitant_2 at eotw_resolve_pose(1280)
    with eotw_resolve_expression
    ming_me "你还愿意陪我查下去吗？"

    show ji armscrossed_serious_1 at eotw_resolve_pose(1280)
    with eotw_resolve_expression
    cheng "嗯。"

    # 等双方确认继续同行之后，承诺主题才进入。

    # 确认他还愿意帮忙，才给一次很轻的闭眼道谢。
    show ji armscrossed_talk_closed_smile_1 at eotw_resolve_pose(1280)
    with eotw_resolve_expression
    "我低声道了谢。"

    window hide
    scene bg girl_room_night at eotw_rooms_bg
    show ji chinside_sailor_neutral_1 at eotw_rooms_girl_night_pose
    with eotw_extra_first_night
    window show
    "回到家，我把本子放在床边，没再打开，只把程溯答应我的话在心里过了几遍，才躺了下去。"

    # 上句已经躺下：撤去站姿，抬眼看仍亮着的顶灯。
    scene expression Transform("images/bg/girl_room_night.png", crop=(1540, 0, 960, 540), xysize=(1920, 1080)) as bg at eotw_rooms_bg
    with eotw_extra_first_reaction
    "明天还有跳远，还得去学校，还得看一眼那些纸。"

    "可现在连关灯都嫌累。我伸手按下开关，缩回被子里。"

    # 读完按开关的第38句后再熄灯，亮暗使用相同取景。
    scene bg eotw_rooms_girl_ceiling_dark at eotw_rooms_bg
    with eotw_rooms_light_change
    "今天还有那么多事没弄明白，这会儿却连想都懒得想了。"

    pause 0.24
    "我竟然觉得这样也挺好。"

    pause 0.18
    "我才让程溯答应，哪天我没去问也得来找我。"
    "可照我现在这样，就算他来了，我会不会也说不查了？"
    "我想再理一理，眼皮却越来越沉。"
    "等睡醒了再说吧...我没再想下去，就这么睡了过去。"

    # 入睡收尾；原有通关门槛与9月5日入口留在此段之后，逐字保留。
    window hide
    scene bg eotw_resolve_closedeyes at eotw_rooms_bg
    with eotw_resolve_sleep
    window auto


    if (getattr(persistent, "main_time", 0) or 0) < 8:
        "（请通关正文部分再来看纪明烛视角吧）"
        jump extra_story_exit
    jump extra_0905


# =========================================================
# 9月5日 
# =========================================================
label extra_0905:
    call extra_story_enter from _call_extra_story_enter_8
    $ eotw_ji_route_music("月光（纪明烛视角）.ogg")
    $ day_label = "9月5日"
    show screen date_badge

    # 沿用原章节入口的日期，从昨晚同一处顶棚醒来。
    hide screen eotw_extra_day3_note
    $ renpy.music.stop(channel="sound", fadeout=0.0)
    window hide
    scene bg eotw_extra_second_ceiling at eotw_extra_reintro_wake
    with eotw_extra_first_scene
    window show
    "9月5日。"

    "醒来时才5点21分,好疲惫啊。"
    "但还是费劲全身力气坐了起来，拿过床边的小镜子。"

    # 坐起后的房间环境；不把站立的JK立绘当成拿镜子或坐床沿。
    scene bg girl_room_day at eotw_rooms_girl_dawn
    with eotw_extra_first_reaction
    "头发睡乱了，眼睛下面一圈黑。我拨了两下刘海，又放下手。"

    pause 0.25
    "...无所谓了。"

    "今天运动会，我还得去比跳远，可现在只想缩回被子里。"

    # “还想出去”接窗边晨光，只换观察的取景，不演成她已走到阳台。
    scene bg eotw_rooms_girl_balcony_day at eotw_rooms_girl_dawn
    with eotw_extra_first_reaction
    "出去的办法还没找到，我倒先懒得动了。"

    "我看了眼床边的本子，又想起昨天捡到的那几张纸。"
    "明明是我的字，可我怎么一点也不记得自己藏过这些？"

    pause 0.16
    "我试着回想昨晚和程溯说过的话，还好，这些都还记得。"

    "可只凭我自己记得，还是不放心。到了学校，再跟他对一遍吧。"

    pause 0.20
    "先起来。"

    "我拍了拍脸。纪明烛，别坐在这儿发呆了。"

    # 冲澡留在画外。回来后先看床边环境，衣服尚未穿上。
    window hide
    scene expression Transform("images/bg/girl_room_day.png", crop=(2176, 864, 1536, 864), xysize=(1920, 1080)) as bg at eotw_rooms_girl_dawn
    with eotw_study_elapsed
    window show
    "冲完澡回来，我没怎么犹豫就拿起床边那套最喜欢的JK，展开来在镜子前比了一下。"

    # 椅背没有外套道具，不继续用局部特写强调空椅背；回房间全景承接。
    scene bg girl_room_day at eotw_rooms_girl_dawn
    with eotw_extra_first_cut
    "宽松的运动校服外套挂在椅背上。"

    "我什么时候开始在校服里面穿这套衣服的？"

    pause 0.22
    "想不起是从哪天开始的，可每次穿衣服，我还是会先找它。"

    "反正今天我还是想穿这套，这总不用再去问程溯了。"

    # 到“穿好衣服”才展示JK；不转动平面立绘假装绕身半圈。
    show ji chinside_sailor_neutral_1 at eotw_rooms_girl_pose
    with eotw_extra_first_reaction
    "我穿好衣服，对着镜子转了半圈。"

    show ji chinside_sailor_gentle_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "我闻着领口那股熟悉的薰衣草味，心里总算踏实了点。"

    "可学校只让穿那套又宽又大的校服，我实在喜欢不起来。"

    # 套上运动校服后换外层服装；同站位、同目光，原地交叉淡化。
    show ji chinside_serious_1 at eotw_rooms_girl_pose
    with eotw_study_pose_change
    "我把校服套在外面，又把裙摆往里掖了掖，免得露出来。"

    "光靠问也问不出什么。下午就换个办法试试。"

    pause 0.18
    "不能再光等着出事。"

    # 这里只是计划，不提前切到图书馆或制造锁门声。
    "约那个认识的学妹去图书馆，等她进去，再把门锁上。"

    "程溯说，那晚是灯灭了以后才走不出去的。我想看看，关掉灯，里面会不会又变样。"

    "我记得和她关系不错。请她帮忙拿东西，她应该会来。"

    show ji chinside_thoughtful_2 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    pause 0.18
    "可我们真的有那么熟吗？连这点印象，我也有些拿不准了。"

    show ji chinside_worried_1 at eotw_rooms_girl_pose
    with eotw_extra_first_expression
    "她要是真肯来帮忙，我却打算瞒着她把门锁上。"

    "我不再往下想，收拾好书包，出了门。"

    # 出门后到教室才换空间；抱臂组与正文同一场相合，保留常规人物比例。
    window hide
    scene bg classroom_day at eotw_rooms_bg
    show ji armscrossed_worried_2 at eotw_extra_fifth_ji
    with eotw_extra_first_scene
    window show
    "到教室时，班长已经在催人下楼。"
    "我说头疼，下午再去比跳远，坐回了位子。"

    # 接收者低头读纸：沿用外传纸色、字号和H/×守卫，不增加纸上信息。
    scene bg classroom_day at eotw_extra_hide_paper_bg
    show screen eotw_extra_day3_note
    with eotw_extra_second_note_cut
    "程溯过来，把写着WNRE的纸条递给我。"

    pause 0.20
    "我看了两遍，又问他还记不记得昨晚在宿舍楼下说过的话。"

    # 读完抬头听他复述；这次安慰来自承诺，没有恢复记忆的光效。
    hide screen eotw_extra_day3_note
    scene bg classroom_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    show ji armscrossed_worried_2 at eotw_extra_fifth_ji
    with eotw_extra_second_note_cut
    "他把我的话复述了一遍。哪天我没来问，他就主动找我。"

    show ji armscrossed_talk_calm_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "...嗯，是这些。"

    show ji armscrossed_neutral_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "我也记得。可听他再说一遍，还是踏实了些。我把纸条收好。"

    # 门口的停步留一点间隔，离场在下一句收成空镜。
    pause 0.23
    "他在门口停了一下，茂灿星拉着他下楼了。"

    scene bg eotw_empty_desks at eotw_exam_bg
    with eotw_extra_first_reaction
    pause 0.20
    "我留在教室，对着摊开的题集坐了很久，一道题也没做完。"

    # 回到原下午入口的播放状态；原hide/scene和跳远文本都在本段之外。
    hide screen eotw_extra_day3_note
    window auto


    hide chengsu
    with dissolve

    # 接清晨空课桌，先交代午后的操场；不补比赛名次和广播。
    hide screen eotw_extra_day3_note
    window hide
    scene bg playground_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window show
    "下午轮到跳远，我才下了楼。"

    # 跑道空镜承接困倦与助跑，起跳、落沙坑的动作留在文字里。
    scene bg eotw_sports_track at eotw_rooms_bg
    with eotw_extra_first_cut
    "我打着哈欠走上助跑道，跑了几步，起跳前却迟疑了一下，没跳出多远就落进沙坑。"

    pause 0.18
    "成绩很差。我听完报数，只想赶紧离开。"

    scene bg road_day at eotw_rooms_bg
    with eotw_extra_first_reaction
    "离开操场往教学楼走时，我踩到地上的细沙，脚下一滑。"

    # 膝盖落地的一次短促失衡，仅动背景，不让字幕或站姿立绘跟着跳。
    show bg road_day:
        eotw_rooms_bg
        zoom 1.02
        easeout 0.08 yoffset 8
        easein 0.20 yoffset 0
    pause 0.28
    "膝盖磕在地上，我用手撑着地，一时没能站起来。"

    pause 0.18
    "...！"

    # 已经站起，再恢复平稳视点；不用鼓腮的可爱表情表现摔伤。
    show bg road_day at eotw_rooms_bg
    with eotw_extra_first_cut
    "站起来以后，裤子蹭着膝盖，走一步就疼一下。"

    "我低头看了看地上的沙子，想起之前那两次摔倒，却没力气再往下想。"

    window hide
    scene bg corridor_day at eotw_rooms_bg
    show ji lookback_worried_2 at eotw_extra_fifth_ji
    with eotw_extra_first_scene
    window show
    "我想快点回教学楼，膝盖一弯就疼。到了走廊，只好扶着墙停下来。"

    # 他叫住她后才入画。实际脚软时轻沉一次，随后固定到原站位。
    show chengsu at eotw_extra_fifth_cheng
    show ji lookback_hesitant_2 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    show ji at eotw_bandage_unsteady(1280)
    pause 0.36
    show ji at eotw_extra_fifth_ji
    "程溯从后面叫住我。我说只是擦破点皮，还想自己走，脚下却一软，没能走开。"

    # 回教室、坐下和蹲下由空镜承接，不把站立立绘下移当成坐姿。
    window hide
    scene bg eotw_empty_desks at eotw_rooms_bg
    with eotw_extra_first_scene
    window show
    "回到教室，他让我坐在前排，自己去拿书包，然后蹲下看我的膝盖。"

    pause 0.24
    ming_me "..."

    # 复用正文同一场坐椅CG；全幅展示，不局部放大长袜或伤口。
    window hide
    scene cg 0905ming2 at eotw_bandage_cg
    with eotw_bandage_cg_reveal
    pause 0.18
    window show
    "我卷起裤腿，里面的长筒黑袜也露了出来。他愣了一下，目光还停在那里。"

    "我把袜口往下拉，脸上已经有点热了。"

    show cg 0905ming1 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    ming_me "...看够了吗？"

    show cg 0905ming2 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    "他赶紧低头翻书包。"
    cheng "我、我只是想看伤口..."

    show cg 0905ming1 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    ming_me "怎么，没见过？我就想穿自己喜欢的衣服。"
    ming_me "没什么错吧。"

    show cg 0905ming2 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    "我继续把袜口往下拉，布料一碰到伤口，就疼得停了手。"
    cheng "没，我没说不行。你先别动。"

    # 失落从这句话开始，保留眼前的照顾画面。
    pause 0.25
    "那些药膏和创可贴，原来是替茂灿星准备的。"

    pause 0.16
    "我只应了声“哦”，没再说话。"
    "纸巾刚碰到伤口，我就疼得攥紧了椅沿。他放轻了动作，等药抹好，我才松开手。"

    show cg 0905ming1 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    ming_me "照顾人倒挺熟练，刚才怎么还慌成那样？"
    cheng "啊？"
    ming_me "没什么。"

    show cg 0905ming2 at eotw_bandage_cg
    with eotw_bandage_cg_expression
    "等他贴好创可贴，我试着弯了弯腿。"

    # 包扎已经结束，退CG后面对准备离开的程溯；她仍在座位上。
    window hide
    scene bg classroom_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    with eotw_bandage_cg_out
    window show
    "我放下裤腿，朝门口看了一眼。"
    ming_me "刚才的事，还有我穿的这个。"
    ming_me "只能你知道。传出去的话..."
    "我把声音压低了些。"
    ming_me "那我就知道是谁说的了，对吧？"
    cheng "知道了，我不跟别人说。"
    ming_me "这还差不多。"

    "我让他回操场。四百米快开始了，她还等着他加油。"

    cheng "也是...那你慢点走。"
    ming_me "嗯。"
    "我回到座位翻开题集，听着他收拾东西的动静，一直没抬头。"

    # 门口安静下来才撤掉程溯。留课桌，避免用抱臂站姿代替坐着擦泪。
    scene bg eotw_empty_desks at eotw_rooms_bg
    with eotw_extra_first_reaction
    pause 0.30
    "门口没了声音，我抬手擦了下眼睛，才发现手上是湿的。"

    pause 0.22
    "明明是我让他走的。"

    "昨晚的话他记得，今天也跟过来帮我。他对我已经够好了。"

    # 字看不进去时轻微失焦，不变成昏倒黑场，也不添加未出现的纸上内容。
    show bg eotw_empty_desks at eotw_extra_oldnotes_paper_bg
    with eotw_extra_first_reaction
    "可我翻着那几页题，还是一个字也看不进去。"

    "茂灿星喊一声，他就会过去。我却连昨晚约好的事，都忍不住再问他一遍。"

    pause 0.25
    "刚才要是没催他走，他会不会多留一会儿？"

    pause 0.20
    "算了，别再想了。"

    # 擦干脸、合上题集后，目光重新清楚；留住原来的课桌构图。
    show bg eotw_empty_desks at eotw_rooms_bg
    with eotw_extra_first_reaction
    "我用手背擦干脸，把题集合上。"

    pause 0.18
    "快到和学妹约好的时间了，我得先去图书馆等她。"

    # 保留原走廊入口及图书馆计划，退掉本场CG和模糊。
    hide cg
    hide ji
    hide screen eotw_extra_day3_note
    window auto


    hide chengsu
    with dissolve

    # 9月5日赴约：计划仍是念头，先留在真实走廊，不提前表现锁门或学妹到场。
    window auto hide eotw_ghost_window_out
    scene bg corridor_day at eotw_rooms_bg
    show ji chinside_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "我跟学妹说的，只是去图书馆帮我拿点东西。"

    "等她进去，我再把门锁上。"

    "早上进教室前，我已经去图书馆拉上窗帘、关了灯，应该跟程溯说的那晚差不多了。"

    pause 0.18
    "现在只差等她来。"

    "真要再出什么怪事，我得看仔细。"

    # 她害怕再次忘记；保持同一姿态和眼神方向，只收紧表情。
    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "这回，至少让我记住一点。"

    # 困倦从这一句才发生。退去站姿，下面都是纪明烛眼前的走廊。
    hide ji
    show bg corridor_day at eotw_extra_collapse_bg(1)
    show eotw_reject_eye at eotw_reject_blink zorder 20
    with eotw_extra_first_reaction
    show eotw_reject_eye at eotw_reject_eye_amount(0.28) zorder 20
    "可刚往前走了几步，眼前忽然暗了下去。我眨了眨眼，眼前却越来越黑。"

    show bg corridor_day at eotw_extra_collapse_bg(2)
    show eotw_reject_eye at eotw_reject_eye_amount(0.40) zorder 20
    with eotw_extra_first_reaction
    "怎么这会儿困了？"

    # 屈膝只带一次很轻的视野下沉；不晃字幕、不让站姿假装倒地。
    show bg corridor_day at eotw_extra_collapse_sway
    show eotw_reject_eye at eotw_reject_eye_amount(0.54) zorder 20
    pause 0.32
    show bg corridor_day at eotw_extra_collapse_bg(3)
    "我伸手去扶墙，手还没碰到，膝盖先弯了下去。"

    show bg corridor_day at eotw_extra_collapse_bg(4)
    show eotw_reject_eye at eotw_reject_eye_amount(0.68) zorder 20
    with eotw_extra_first_reaction
    $ eotw_empty_stop()
    "门还没锁，我还得去等学妹...我努力想着接下来要做什么，念头却越来越乱。"

    show bg corridor_day at eotw_extra_collapse_bg(5)
    show eotw_reject_eye at eotw_reject_eye_amount(0.82) zorder 20
    with eotw_extra_first_reaction
    pause 0.18
    "别让我忘掉。"

    # 第二次重复只剩越来越窄的视野与安静，不添打字、闪回或未知的人声。
    show eotw_reject_eye at eotw_reject_eye_amount(0.96) zorder 20
    with eotw_extra_first_reaction
    pause 0.25
    "别让我忘掉。"

    hide screen date_badge
    scene black
    with eotw_extra_collapse_blackout
    pause 0.40
    "..."

    # 在原通关门槛前清理，拒绝提示和下一轮都不携带暗角。
    hide eotw_reject_eye
    hide screen eotw_extra_day3_note
    $ eotw_empty_stop()
    window auto


    if (getattr(persistent, "main_time", 0) or 0) < 9:
        "（请通关正文部分再来看纪明烛视角吧）"
        jump extra_story_exit
    jump extra_0905_loop





# =========================================================
# 9月5日轮回 番外
# =========================================================
label extra_0905_loop:
    call extra_story_enter from _call_extra_story_enter_9
    $ day_label = "{s}9月5日{/s} 轮回"
    show screen date_badge

    # 自然轮回和菜单独立入口都从干净的画面与声道开始。
    window auto hide eotw_ghost_window_out
    hide eotw_reject_eye
    hide screen eotw_extra_day3_note
    $ eotw_empty_stop()
    scene bg eotw_extra_second_ceiling at eotw_extra_reintro_wake
    with eotw_reawake_wake_in
    show bg eotw_extra_second_ceiling at eotw_rooms_girl_dawn
    window auto show eotw_ghost_window_in
    $ eotw_ji_route_music("记忆中的你.ogg")
    "9月5日。"

    # 原样承接昏倒前的同一句话；不凭空补回梦中人物或记忆。
    pause 0.10
    "别让我忘掉！"

    # 仍坐在床上：回房间全景交代坐起，不用JK站姿冒充床上动作。
    scene bg girl_room_day at eotw_rooms_girl_dawn
    with eotw_extra_first_cut
    "我猛地坐起来，手还抓着被子，最后那句话差点喊出了声。"

    "刚才梦见了一个人。醒过来再想，连脸都记不清了。"

    pause 0.28
    "我坐着想了很久，总觉得认识这个人，却怎么也想不起名字。"

    pause 0.16
    "不对。"

    # 想起的只是去找人的方向。景物恢复清晰明亮，仍不给出未记起的面孔。
    show bg girl_room_day at eotw_rooms_bg
    with eotw_extra_first_reaction
    "我得去学校找他。"

    "为什么是学校，我也说不清，只觉得见了面就能认出来。"

    # 后文出门时由原场景接手，不留模糊或暗角。
    hide eotw_reject_eye
    hide ji
    window auto



    # 跑向学校用主观街景衔接，不让抱臂站姿横移冒充奔跑。
    window auto hide eotw_ghost_window_out
    scene bg street_day at eotw_rooms_bg
    with eotw_extra_first_cut
    window auto show eotw_ghost_window_in
    "我一路跑向学校。"

    scene bg school_gate at eotw_rooms_bg
    with eotw_extra_first_cut
    "到校门口时嗓子已经发疼，还是没停。"

    scene bg classroom_day at eotw_rooms_bg
    with eotw_extra_first_cut
    "我跑上楼，用力推开教室门。"

    # 先看见程溯，让“认得这个人”先于“说不出名字”成立。
    show chengsu at eotw_extra_fifth_cheng
    with eotw_extra_first_reaction
    pause 0.18
    "他就在里面。"

    pause 0.22
    "只看了一眼，我就知道是他。可我还是叫不出名字。"

    # 扶门喘气没有对应动作，继续留在她看向程溯的视点。
    pause 0.18
    "我扶着门框大口喘气，脑子里明明有许多话，到了嘴边却只剩下一个字。"

    show ji chinside_upset_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "你...！"

    # 原地淡换同一姿态；不为“走到桌边”来回滑动立绘。
    show ji chinside_questioning_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "我走到他桌边，急着把梦里的事说出来。"

    ming_me "就是你。"
    "我还想往下说，梦里的事却怎么也想不起来。"

    hide ji
    with eotw_extra_first_cut
    pause 0.22
    "他站在那里，过了一会儿才开口。"

    cheng "我叫程溯。我们认识，只是你又忘了。"

    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_reaction
    pause 0.20
    "又？"

    # 坐下后切向课桌；后面的面部反应只取头肩，不把站姿往下挪来假坐。
    scene bg eotw_empty_desks at eotw_rooms_bg
    with eotw_extra_first_reaction
    "他让我坐下，把我们怎么认识、怎么调查的事重新讲了一遍。"

    # WNRE是她听到的口述，此刻没有收到纸条，也没有恢复往事画面。
    pause 0.20
    "还有每天核对的暗号，WNRE。听见这几个字母，我也没想起什么。"

    "他说得很慢，不时停下来等我。"

    scene bg eotw_exam_board at eotw_extra_oldnotes_low_bg
    show ji chinside_worried_1 at eotw_library_breakdown_detail(1250, 0, 1080)
    with eotw_library_breakdown_cut
    "听他说以前也这样跟我解释过，我心里有些发慌。"

    show ji chinside_worried_2 at eotw_library_breakdown_detail(1250, 0, 1080)
    with eotw_extra_first_expression
    "连我自己的事，也只能等他讲给我听。"

    # 无高光只落在最无助的这句；不把整场重逢都演成失神。
    show ji chinside_worried_2_non at eotw_library_breakdown_detail(1250, 0, 1080)
    with eotw_extra_first_expression
    "要是他没记住，我是不是连自己忘过这些事都不会知道？"

    # 低头时回到桌面，手与掌心留在画外，不用固定托腮画面冒充攥拳。
    scene bg eotw_empty_desks at eotw_extra_oldnotes_low_bg
    with eotw_extra_first_reaction
    pause 0.25
    "我低下头。有一会儿，连问题都不想问了。"

    pause 0.28
    "反正问完也可能再忘。"

    pause 0.12
    "指甲掐进掌心，我才发觉自己攥紧了手。"

    pause 0.16
    "可现在就停下来，我也不甘心。"

    # 抬头追问：恢复高光，保持坐着的头肩构图，未新增站起动作。
    scene bg eotw_exam_board at eotw_rooms_bg
    show ji chinside_serious_1 at eotw_library_breakdown_detail(1250, 0, 1080)
    with eotw_library_breakdown_cut
    "我抬头，让他把运动会上发生的事再讲一遍。"

    "我想帮着找，可就算那个女生从我面前走过，我也认不出来。"

    show ji chinside_talk_serious_1 at eotw_library_breakdown_detail(1250, 0, 1080)
    with eotw_extra_first_expression
    ming_me "程溯，你去找她。找到了就告诉我，我来问。"
    ming_me "留意手机，有事我联系你。"

    # 正确清理程溯图像tag；正文只说回到自己座位，不添加程溯离开教室的动作。
    hide chengsu
    scene bg eotw_empty_desks at eotw_extra_oldnotes_paper_bg
    show screen eotw_extra_second_note("knowledge")
    with eotw_extra_second_note_cut
    "他讲完，我回到座位翻了遍本子。"
    "里面全是课堂笔记，连什么时候抄的我都记得，可现在却不敢肯定自己到底抄过什么了。"

    # 收回原有课堂笔记。消息没有给出原句，保留画外阅读，不虚构聊天记录。
    hide screen eotw_extra_second_note
    show bg eotw_empty_desks at eotw_rooms_bg
    with eotw_extra_second_note_cut
    "我又翻手机里的消息。"

    pause 0.18
    "有个学妹答应今天来图书馆帮忙。"

    # 同一间教室的窗边空镜；想到图书馆不等于恢复了那晚的记忆。
    scene bg eotw_exam_window at eotw_extra_oldnotes_low_bg
    with eotw_extra_first_reaction
    "程溯刚才说过，他有一次被困在图书馆。可后来我留在门边看着他的那次，他顺利走了出来。"

    scene bg eotw_exam_board at eotw_extra_oldnotes_low_bg
    show ji chinside_serious_1 at eotw_library_breakdown_detail(1250, 0, 1080)
    with eotw_library_breakdown_cut
    "那就再试一次，看看没人盯着里面，会怎样。"

    show ji chinside_worried_1 at eotw_library_breakdown_detail(1250, 0, 1080)
    with eotw_extra_first_expression
    "我记得自己跟学妹关系不错。可我现在连这段记忆都不敢信。"

    pause 0.25
    "这么一想，拿她来试好像也没那么过分了。"

    # 收在回消息后的克制表情，不用得意笑容替她解释这个决定。
    show ji chinside_serious_1 at eotw_library_breakdown_detail(1250, 0, 1080)
    with eotw_extra_first_expression
    "我回了消息，让她按约好的时间来。"

    hide ji
    hide chengsu
    hide screen eotw_extra_second_note
    show bg eotw_exam_board at eotw_rooms_bg
    window auto


    hide chengsu
    with dissolve

    # 比赛是她心不在焉的过场：保留操场空镜，不拿站姿冒充跳远。
    window auto hide eotw_ghost_window_out
    scene bg playground_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "下午轮到跳远，我按叫号过去。"

    "跑了几步就起跳，落地时没站稳，成绩很差。"

    "有人安慰我，我点点头。"

    pause 0.20
    "早点比完也好。图书馆才是重要的事。"

    # 先从纪明烛的视点看见等在台阶旁的人，再进入双人对话。
    window auto hide eotw_ghost_window_out
    scene bg corridor_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    with eotw_stair_prevent_scene
    window auto show eotw_ghost_window_in
    "走到教学楼外的台阶旁，我看见程溯等在那里。"

    show ji chinside_talk_calm_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "...你在干嘛？"

    cheng "慢点，上面沙子多。"

    # 原图只提供台阶；沙粒和换脚动作由原文交代，不伪造证据特写。
    scene bg eotw_stair_prevent_steps at eotw_rooms_bg
    with eotw_stair_prevent_cut
    "我低头看了看，避开那片沙子，走到他面前。"

    pause 0.20
    "我还以为他在操场上找那个女生。"

    # 回到原位置、原大小；不因插镜重新播放人物走动。
    scene bg corridor_day at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    show ji chinside_talk_calm_1 at eotw_extra_fifth_ji
    with eotw_stair_prevent_cut
    ming_me "你特意在这儿等我？"

    pause 0.16
    "我又想起他早上的解释。"

    ming_me "...怕我又摔倒？"

    "他还在看我脚边的台阶。"

    # 熟悉感只是一点松动，留给温和的神情，不插入她已忘记的回忆。
    show ji chinside_gentle_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    "听他这么提醒，我差点就要嫌他管得多，好像平时也总被他念叨一样。"

    pause 0.20
    "明明早上还叫不出他的名字。"

    "他这才抬头看我。"

    cheng "嗯，你上次说踩到了沙子，我猜可能是这儿。那个着火的女生，我还是没找到。"

    # 听完“没有找到”才收回笑意，维持同一身体姿态和视线。
    show ji chinside_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression

    "也许只是去了别处。比赛还没开始，总得等到她们集合了再说。"

    pause 0.25
    "可要是一直找不到呢？"

    show ji chinside_talk_serious_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "比赛还没开始。你回操场，等她们集合的时候再看看。"

    ming_me "你记忆力好，应该能找到那个女生，然后再发我信息。"

    show ji chinside_uneasy_3 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.18
    cheng "行。"

    show ji chinside_talk_worried_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "我在想，会不会..."

    cheng "什么？"

    show ji chinside_uneasy_3 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    pause 0.25
    "话到了嘴边，我又停住了。"

    show ji chinside_talk_calm_1 at eotw_extra_fifth_ji
    with eotw_extra_first_expression
    ming_me "算了，等你看完比赛再说。"

    # 程溯离开后停在她眼前的空廊；不用静态立绘平移代替跑下楼。
    scene bg corridor_day at eotw_rooms_bg
    with eotw_stair_prevent_reveal
    pause 0.18
    "我蹭掉鞋底的沙，让他回操场。他跑下台阶，很快就看不见了。"

    scene bg eotw_stair_prevent_steps at eotw_rooms_bg
    with eotw_stair_prevent_cut
    "我转身往教学楼里走。"

    # 询问未指明具体老师，镜头留在办公室环境，不指派成某位已有NPC。
    window auto hide eotw_ghost_window_out
    scene bg office_day at eotw_rooms_bg
    with eotw_extra_first_scene
    window auto show eotw_ghost_window_in
    "操场上没找到，也许老师会认得。"
    "我先去办公室，把程溯说的长相和参赛项目告诉老师，问他们有没有印象。"

    show bg office_day at eotw_extra_books_inner_bg
    with eotw_extra_first_reaction
    pause 0.22
    "几位老师都说没印象，兴许光靠长相和参赛项目还是太笼统了。"

    pause 0.25
    "我还想补点什么，可程溯告诉我的就这些。连名字都说不出来，还能怎么问？"

    # 图书馆门外沿用正文的外廊门区，不把馆内书架当作门口。
    window auto hide eotw_ghost_window_out
    scene bg eotw_library_conflict_door at eotw_rooms_bg
    with eotw_library_conflict_scene
    window auto show eotw_ghost_window_in
    "离开办公室后，我去了图书馆。"

    pause 0.30
    "门口依旧没有人，里面也静悄悄的。"

    "我停在门边，拿出手机给程溯发了消息。"

    # 消息原句由旁白给出，不额外生成头像、回信或已读状态。
    pause 0.18
    "“图书馆门口见，马上。”"

    pause 0.20
    "发完消息，我把手机收起来，又拿出来看了一眼。"

    # 一次很轻的环境推近后停住；本场不使用无高光、故障或闪回。
    show bg eotw_library_conflict_door at eotw_extra_books_isolated_bg
    "我的记忆已经不靠谱了，只能靠他了。"

    pause 0.25
    "这次得让他在场，记住到底发生了什么。"

    # 等待结束后恢复门区全景，交给下一场原有的程溯到场。
    show bg eotw_library_conflict_door at eotw_rooms_bg
    with eotw_extra_first_cut
    window auto


    # 纪明烛视角：按已确认的新版正文重排事件与演出。
    $ voice_if(None)
    window auto hide eotw_ghost_window_out
    scene bg eotw_library_conflict_door at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    with eotw_library_conflict_cut
    window auto show eotw_ghost_window_in
    "程溯很快就到了。我把刚才想好的安排告诉他。"

    show ji chinside_talk_serious_1 at eotw_extra_fifth_ji
    with eotw_library_conflict_reveal
    ming_me "来得正好。等会儿有人过来还书，你留在外面帮我看一下。"

    cheng "看什么？"

    ming_me "你说上次我在门边看着，你就出来了。我想再试一次，把门关上。"

    "他还没听明白。我朝台阶那边看了一眼，说起等会儿要来的学妹。"

    show ji chinside_serious_1
    with eotw_library_conflict_expression
    "她只进去还几本书，我和程溯都守在门外。这样应该能发现什么线索吧。"

    cheng "你没跟她说？"

    show ji armscrossed_worried_1 at eotw_extra_fifth_ji
    with eotw_library_conflict_pose_change
    "我动了动手，钥匙碰在一起。发消息时，我确实只提了还书。"

    show ji armscrossed_talk_hesitant_2
    with eotw_library_conflict_expression
    ming_me "...没有。"

    "还没来得及解释，他先说了比赛的事。"

    hide ji
    with eotw_library_conflict_pose_change
    cheng "那个女生没来。"

    cheng "第四道换人了。我从头到尾都没看见她。"

    show ji armscrossed_talk_worried_2 at eotw_extra_fifth_ji
    with eotw_library_conflict_reveal
    ming_me "会不会没参加这一场？"

    cheng "我不知道。休息区、看台那边，我都找过了。"

    show ji armscrossed_worried_1
    with eotw_library_conflict_expression
    "我下午也没从老师那儿问出什么，可听他这么说，还是想找个理由让他再去看看。"

    cheng "不过你这是想干什么？"

    window auto hide eotw_ghost_window_out
    scene bg eotw_library_conflict_door at eotw_rooms_bg
    with eotw_library_conflict_cut
    window auto show eotw_ghost_window_in
    "我低头看着钥匙。"

    show ji armscrossed_talk_hesitant_2 at eotw_extra_fifth_ji
    with eotw_library_conflict_reveal
    ming_me "门可以马上打开。我没想让她..."

    # 学妹先在画外叫人，再进入门口；此时尚未提出自己进去。
    window auto hide eotw_ghost_window_out
    scene bg eotw_library_conflict_door at eotw_rooms_bg
    with eotw_library_conflict_cut
    window auto show eotw_ghost_window_in
    girl_name "学姐！"

    show eotw_library_junior at eotw_npc_library_pose(520) zorder 14
    with eotw_library_conflict_reveal
    "学妹抱着书跑上台阶，到门口才停下。"

    "见我没让路，她往门里看了看，又看了看我们。"

    girl_name "现在还吗？"

    # 接书时清掉仍抱书的学妹立绘，纪明烛只保留头肩近景。
    window auto hide eotw_ghost_window_out
    scene bg eotw_library_conflict_door at eotw_rooms_bg
    show ji armscrossed_worried_1 at eotw_library_breakdown_close
    with eotw_library_conflict_cut
    window auto show eotw_ghost_window_in
    "我伸手接过了书。"

    show ji armscrossed_talk_hesitant_2
    with eotw_library_conflict_expression
    ming_me "先不还了。不好意思，让你跑一趟。"

    girl_name "那我放你教室也行。"

    ming_me "不用，我拿着。你先回去吧。"

    show ji armscrossed_serious_1
    with eotw_library_conflict_expression
    "她走下台阶。我等到她走远，才把借阅证夹进书里。"

    "关门的事，从头到尾，我都没告诉她。"

    show ji armscrossed_talk_serious_1
    with eotw_library_conflict_expression
    ming_me "那我进去。"

    # 只挡门一次，动作由旁白承接；不沿用拉手或挣脱动画。
    window auto hide eotw_ghost_window_out
    scene bg eotw_library_conflict_door at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    with eotw_library_conflict_cut
    window auto show eotw_ghost_window_in
    "程溯往门前挪了一步。"

    ming_me "我都让她回去了。我自己试也不行？"

    cheng "不行。"

    window auto hide eotw_ghost_window_out
    scene bg eotw_library_conflict_door at eotw_rooms_bg
    show ji armscrossed_talk_serious_1 at eotw_library_breakdown_close
    with eotw_library_conflict_cut
    window auto show eotw_ghost_window_in
    ming_me "那怎么办！"

    show ji armscrossed_serious_1
    with eotw_library_conflict_expression
    "我抱着书等他回答。只有这个方法了...我已经..."

    pause 0.16
    show ji armscrossed_talk_serious_1
    with eotw_library_conflict_expression
    ming_me "你说啊。"

    window auto hide eotw_ghost_window_out
    scene bg eotw_library_conflict_door at eotw_rooms_bg
    show chengsu at eotw_extra_fifth_cheng
    with eotw_library_conflict_cut
    window auto show eotw_ghost_window_in
    cheng "我想不出来。"

    ming_me "那你让我等什么？"

    cheng "...先别查了。"

    window auto hide eotw_ghost_window_out
    scene bg eotw_library_conflict_door at eotw_rooms_bg
    show ji armscrossed_upset_1 at eotw_library_breakdown_close
    with eotw_library_conflict_cut
    window auto show eotw_ghost_window_in
    "我抬头看他。"

    show ji armscrossed_talk_worried_2
    with eotw_library_conflict_expression
    ming_me "什么意思。"

    show ji armscrossed_serious_1
    with eotw_library_conflict_expression
    "他避开了我的目光。"

    "果然他也厌倦了吗..."
    "也是意料之中吧..."

    show ji armscrossed_talk_serious_1
    with eotw_library_conflict_expression
    ming_me "你是来劝我放弃的。"

    cheng "...我怕你也出事。"

    ming_me "你早上跟我讲了那么多，现在又让我别管了？"

    show ji armscrossed_worried_1
    with eotw_library_conflict_expression

    cheng "你让我在外面看着，可真出了事我能做什么？"

    show ji armscrossed_talk_worried_2
    with eotw_library_conflict_expression
    ming_me "可我也不能就这么等着啊。"

    ming_me "我早上连你的名字都叫不出来。"
    ming_me "你就在我面前，我知道我认识你，可我就是叫不出来！"

    ming_me "我忘了！我忘了！"

    show ji armscrossed_worried_1
    with eotw_library_conflict_expression
    cheng "你先歇一会儿行不行？星期四中午我就看见你蹲在楼梯口，拿着几张纸..."

    # 她连那几张纸都忘了；《记忆中的你》继续陪伴至外传结束。
    show ji armscrossed_talk_hesitant_2
    with eotw_library_conflict_expression
    ming_me "什么纸？"

    show ji armscrossed_questioning_1
    with eotw_library_conflict_expression
    "我想了一遍书包里放过的东西，又想起早上翻过的本子。那些纸呢？收在哪里？"

    "一点印象也没有。"

    show ji armscrossed_talk_hesitant_2
    with eotw_library_conflict_expression
    ming_me "我那时候..."

    ming_me "为什么会这样..."

    show ji armscrossed_worried_1
    with eotw_library_conflict_expression
    "他既然看见了，总该比我多知道一点。我等着他往下说，他却摇了摇头。"

    cheng "我不知道..."

    show ji armscrossed_talk_worried_2
    with eotw_library_conflict_expression
    ming_me "你没问我？"

    cheng "...没。"

    show ji armscrossed_sigh_1
    with eotw_library_conflict_expression
    "..."

    show ji armscrossed_talk_hesitant_2
    with eotw_library_conflict_expression
    ming_me "所以你也不知道。"

    # 接书与正文同步；此后程溯只用头部近景或画外音。
    show ji armscrossed_worried_1_non
    with eotw_library_breakdown_expression
    "程溯接过我手里的书。我松开手，还在想那几张纸。"

    show ji armscrossed_talk_hesitant_1_non
    with eotw_library_breakdown_expression
    ming_me "我早上翻过自己的本子，都是上课记的那些。哪还有什么纸。"

    ming_me "我那时候可能已经发现什么了。也可能...我不知道。"

    show ji armscrossed_sigh_1
    with eotw_library_breakdown_expression
    "我还想再问，吸了口气，眼泪却掉了下来。"

    show ji armscrossed_talk_worried_1_non
    with eotw_library_breakdown_expression
    ming_me "我连自己当时在想什么，都要来问你。"

    show ji armscrossed_worried_1_non
    with eotw_library_breakdown_expression
    "程溯抱着书，没有接话。"

    # 她先蹲下，低位固定镜头承接。
    window auto hide eotw_ghost_window_out
    scene bg eotw_library_breakdown_low_wall at eotw_rooms_bg
    show ji armscrossed_worried_1_non at eotw_library_breakdown_low
    with eotw_library_breakdown_cut
    window auto show eotw_ghost_window_in
    "我擦了下脸，转向墙边，慢慢蹲下去。"

    show ji armscrossed_talk_worried_1_non
    with eotw_library_breakdown_expression
    ming_me "你要是也不知道，我还能问谁？"

    # 程溯蹲到身旁后改为平视；没有握手动作。
    window auto hide eotw_ghost_window_out
    scene bg eotw_library_breakdown_eye_wall at eotw_rooms_bg
    show ji armscrossed_worried_1_non at eotw_library_promise_close
    with eotw_library_promise_cut
    window auto show eotw_ghost_window_in

    show ji armscrossed_talk_closed_thoughtful_1
    with eotw_library_promise_expression
    ming_me "对不起，刚才不该叫那个学妹来。"

    show ji armscrossed_sigh_1
    with eotw_library_promise_expression

    show ji armscrossed_talk_closed_thoughtful_1
    with eotw_library_promise_expression
    ming_me "可我现在不做点什么，明天说不定连为什么想做都不记得了。"

    ming_me "到时候你再说别查了，我可能就真答应了..."


    show ji armscrossed_worried_1_non
    with eotw_library_promise_expression
 

    # 原图裁头肩，排除扶眼镜的手和持书区域。
    window auto hide eotw_ghost_window_out
    scene bg eotw_library_breakdown_eye_wall at eotw_rooms_bg
    show eotw_extra_observer_cheng as chengsu:
        crop (650, 80, 873, 750)
        anchor (0.0, 0.0)
        pos (0, 0)
        offset (0, 0)
        zoom 1.44
        rotate 0
        rotate_pad False
        alpha 1.0
        blur 0.0
        mesh None
        shader None
        matrixcolor IdentityMatrix()
    with eotw_library_promise_cut
    window auto show eotw_ghost_window_in
    cheng "...你要是忘了，我就把今天这些话再讲给你听。"

    window auto hide eotw_ghost_window_out
    scene bg eotw_library_breakdown_eye_wall at eotw_rooms_bg
    show ji armscrossed_worried_1_non at eotw_library_promise_close
    with eotw_library_promise_cut
    window auto show eotw_ghost_window_in
    "我还是想自己记得。那几张纸是什么，星期四我为什么会那样，我还想弄清楚。"

    show ji armscrossed_talk_hesitant_1_non
    with eotw_library_promise_expression
    ming_me "...那你记得告诉我，我现在还想查下去。"

    cheng "嗯，我记住了。"

    # 承诺说完后，继续当前主题与原有表演。

    show ji armscrossed_sigh_1
    with eotw_library_promise_expression
    "我用袖口按着眼睛，又哭了一会儿。他一直蹲在旁边。"

    "等能好好说话的时候，嗓子已经疼了。"

    pause 0.20
    show ji armscrossed_talk_hesitant_1_non
    with eotw_library_promise_expression
    ming_me "...今天先不做了。"

    ming_me "我想回去了。"

    # 起身前用scene清除近景裁切，再回到外传原有1280站位。
    window auto hide eotw_ghost_window_out
    scene bg eotw_library_conflict_door at eotw_rooms_bg
    show ji armscrossed_worried_1_non at eotw_extra_fifth_ji
    with eotw_library_return_reframe
    window auto show eotw_ghost_window_in
    "我收起钥匙，扶着墙慢慢站起来。程溯抱起墙边的书，跟着起身。"

    show ji armscrossed_talk_hesitant_1_non
    with eotw_library_return_expression
    ming_me "借阅证还在最上面那本里。"

    window auto hide eotw_ghost_window_out
    scene bg corridor_day at eotw_rooms_bg
    show ji armscrossed_worried_1_non at eotw_extra_fifth_ji
    with eotw_library_return_walk_cut
    window auto show eotw_ghost_window_in
    "往教室走了两步，我又停下来。"

    show ji armscrossed_talk_hesitant_1_non
    with eotw_library_return_expression
    ming_me "程溯。"

    cheng "嗯？"

    show ji armscrossed_worried_1_non
    with eotw_library_return_expression
    "他答应了会讲给我听。可如果下次，我连去问他的念头都没有呢？"

    show ji armscrossed_talk_hesitant_1_non
    with eotw_library_return_expression
    ming_me "下次我要是没来问，你也得来找我。"

    cheng "嗯。"

    # 走开后收束走廊画面，外传原退出逻辑留在下一段。
    window auto hide eotw_ghost_window_out
    scene bg corridor_day at eotw_rooms_bg
    with eotw_library_return_reframe
    window auto show eotw_ghost_window_in
    "我点点头，继续往教室走。身旁又响起他的脚步声。"
    stop music fadeout 1.00

    # 原有extra_story_exit负责退出外传；仅收束画面，不增加结局文字或跳转。
    window auto hide eotw_ghost_window_out
    hide screen date_badge
    scene black
    with eotw_dismissal_end
    # 快进时也先彻底停曲，再复原通道，避免放大尚未淡完的尾声。
    stop music fadeout 0.0
    $ renpy.music.set_pause(False, channel="music")
    $ renpy.music.set_volume(1.0, delay=0.0, channel="music")
    window auto



  

    # 外传全部结束，最后才返回主界面。
    jump extra_story_exit
