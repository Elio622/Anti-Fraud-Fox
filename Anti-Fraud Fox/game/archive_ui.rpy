# game/archive_ui.rpy
#
# 「结局分支图谱 & 骗术档案」与「防诈口诀手册」双标签界面
# 纯代码实现，记录全 15 关 102 个结局探索进度，支持中英文实时切换。

init python:
    if persistent.endings is None:
        persistent.endings = {}

    ## 全 15 关结局分支清单：(ending_id, stars, 结局简称)
    ## stars: 3/2/1 为通关星级，0 为被骗失败结局
    CHAPTER_ENDINGS = {
        1: [
            ("ch1_A", 3, "直接拒绝并拉黑举报"),
            ("ch1_B1", 3, "求助妈妈核实真假"),
            ("ch1_C1", 3, "验证码前临危醒悟"),
            ("ch1_B2", 2, "识破外部钓鱼页止损"),
            ("ch1_B3", 1, "泄露账号后及时改密"),
            ("ch1_C2", 1, "轻信外链后悬崖勒马"),
            ("ch1_C3", 0, "填密码验证码被盗号"),
        ],
        2: [
            ("ch2_skip", 3, "直接划走不贪小利"),
            ("ch2_refuse", 3, "识破垫资要求果断拒绝"),
            ("ch2_ask_mom", 2, "发给妈妈求证避险"),
            ("ch2_ask_teacher", 2, "先问班主任识破骗局"),
            ("ch2_report", 1, "被骗后告知父母报警"),
            ("ch2_tell_teacher", 1, "被骗后主动求助老师"),
            ("ch2_hide", 0, "被骗后删记录隐瞒逃避"),
        ],
        3: [
            ("ch3_A", 3, "当面/电话核实拆穿盗号"),
            ("ch3_B1", 3, "求助妈妈辨别假同学"),
            ("ch3_C1", 3, "转账前猛然醒悟停手"),
            ("ch3_B2", 2, "坚持视频核实逼退骗子"),
            ("ch3_B3", 1, "泄露验证码后紧急挂失"),
            ("ch3_C2", 1, "小额试转被骗后报案"),
            ("ch3_C3", 0, "轻信借钱转出800元"),
        ],
        4: [
            ("ch4_A", 3, "拿刮刮卡问妈妈直接扔掉"),
            ("ch4_B1", 3, "关掉客服找妈妈核实"),
            ("ch4_C1", 3, "扫码付款前醒悟举报"),
            ("ch4_B2", 2, "坚持货到付款逼退骗子"),
            ("ch4_B3", 1, "泄露住址后及时止损"),
            ("ch4_C2", 1, "付运费后识破连环收费"),
            ("ch4_C3", 0, "连付运费公证费被拉黑"),
        ],
        5: [
            ("ch5_A", 3, "找妈妈核实官方退费渠道"),
            ("ch5_B1", 3, "拒绝陌生APP并告知家长"),
            ("ch5_C1", 3, "大额垫资前悬崖勒马"),
            ("ch5_B2", 2, "发现非官方APP及时卸载"),
            ("ch5_B3", 1, "注册填资料后及时改密"),
            ("ch5_C2", 1, "被冻结后醒悟找妈妈报警"),
            ("ch5_C3", 0, "垫付3000元压岁钱被拉黑"),
        ],
        6: [
            ("ch6_A", 3, "直接退出并举报假粉丝群"),
            ("ch6_B1", 3, "向妈妈核实拆穿假抽奖"),
            ("ch6_C1", 3, "交费前识破陷阱及时收手"),
            ("ch6_B2", 2, "拒绝提供身份证与人脸"),
            ("ch6_B3", 1, "提交信息后及时补救"),
            ("ch6_C2", 1, "付小额会费后及时止损"),
            ("ch6_C3", 0, "连缴清关认证费被拉黑"),
        ],
        7: [
            ("ch7_A", 3, "无视高价收号直接举报"),
            ("ch7_B1", 3, "找爸爸确认官方交易规则"),
            ("ch7_C1", 3, "缴解冻金前醒悟止损"),
            ("ch7_B2", 2, "坚持走官方平台拒绝外链"),
            ("ch7_B3", 1, "填完账密后紧急找回账号"),
            ("ch7_C2", 1, "小额缴费后察觉骗局报警"),
            ("ch7_C3", 0, "交解冻金且账号被盗空"),
        ],
        8: [
            ("ch8_A", 3, "识破异常低价举报假店"),
            ("ch8_B1", 3, "找妈妈比价走正规网店"),
            ("ch8_C1", 3, "二次加价前醒悟拒绝付款"),
            ("ch8_B2", 2, "坚持平台交易拒绝私转"),
            ("ch8_B3", 1, "私转50元定金被拉黑报警"),
            ("ch8_C2", 1, "部分付款受骗后主动报案"),
            ("ch8_C3", 0, "私下连转650元人财两空"),
        ],
        9: [
            ("ch9_A", 3, "立刻挂断并拨打96110"),
            ("ch9_B1", 3, "打破「保密」告诉妈妈"),
            ("ch9_C1", 3, "下载APP前识破假安全账户"),
            ("ch9_B2", 2, "识破PS通缉令挂断拉黑"),
            ("ch9_B3", 1, "视频笔录险泄验证码被拦"),
            ("ch9_C2", 1, "仅报卡号后醒悟挂失补卡"),
            ("ch9_C3", 0, "开屏幕共享被转走48000元"),
        ],
        10: [
            ("ch10_A", 3, "严词拒绝并拉黑举报"),
            ("ch10_B1", 3, "果断退出游戏求助妈妈"),
            ("ch10_C1", 3, "面对勒索不妥协立刻报警"),
            ("ch10_B2", 2, "坚决拒绝删好友退游"),
            ("ch10_B3", 1, "发生活照遭威胁及时上报"),
            ("ch10_C2", 1, "转500元仍遭加码后报警"),
            ("ch10_C3", 0, "瞒着大人转1000元遭持续勒索"),
        ],
        11: [
            ("ch11_A", 3, "识破刷单兼职直接举报"),
            ("ch11_B1", 3, "求助妈妈看穿垫资套路"),
            ("ch11_C1", 3, "连单垫资前猛然醒悟"),
            ("ch11_B2", 2, "拿到小利后及时收手拉黑"),
            ("ch11_B3", 1, "下APP做高级单受损后报警"),
            ("ch11_C2", 1, "侥幸垫付后及时止损报案"),
            ("ch11_C3", 0, "垫付2000元压岁钱被封号"),
        ],
        12: [
            ("ch12_A", 3, "拒绝零门槛借贷并举报"),
            ("ch12_B1", 3, "找爸爸坦白预算需求"),
            ("ch12_C1", 3, "缴解冻金前醒悟停止转账"),
            ("ch12_B2", 2, "拒绝上传证件照及时止损"),
            ("ch12_B3", 1, "上传证件后及时报警防范"),
            ("ch12_C2", 1, "交会员费遇恐吓主动求助"),
            ("ch12_C3", 0, "怕违约金连转2600元被套牢"),
        ],
        13: [
            ("ch13_A", 3, "直接关闭假中奖弹窗"),
            ("ch13_B1", 3, "拿中奖页面问妈妈识破"),
            ("ch13_C1", 3, "缴公证费前清醒拒绝"),
            ("ch13_B2", 2, "拒绝缴费及时退出页面"),
            ("ch13_B3", 1, "填身份信息后及时改密"),
            ("ch13_C2", 1, "付公证费遭加税后报警"),
            ("ch13_C3", 0, "连付880元各类费用被拉黑"),
        ],
        14: [
            ("ch14_A", 3, "挂断视频回拨爸爸本人"),
            ("ch14_B1", 3, "联系爸妈双核实拆穿AI换脸"),
            ("ch14_C1", 3, "输密码前醒悟锁屏回拨"),
            ("ch14_B2", 2, "用家庭安全暗号逼出马脚"),
            ("ch14_B3", 1, "险些输错密码被妈妈及时拦住"),
            ("ch14_C2", 1, "先转2000元应急受损后报警"),
            ("ch14_C3", 0, "输对密码转出2万元被拉黑"),
        ],
        15: [
            ("ch15_end3", 3, "满分通关 · 连环局全破"),
            ("ch15_end2", 2, "有失有守 · 及时止损"),
            ("ch15_end1", 1, "惊险守门 · 险保底线"),
            ("ch15_R4fail", 0, "报出验证码 · 连环局沦陷"),
        ],
    }

    ## 全 15 关「骗子三板斧」话术拆解（每关 3 步）
    SCAM_TRICKS = {
        1: (
            "① 冒充游戏福利客服私信，拿「限定皮肤 0 元领」钩住贪心",
            "② 伪造高仿官网与到账截图，用「仅剩最后名额」制造紧迫感",
            "③ 套取账号密码和短信验证码，瞬间顶号洗空道具并拉黑",
        ),
        2: (
            "① 用「点赞关注就能领零花钱」做诱饵，先返几元小额甜头",
            "② 诱导升级「高价任务」，要求先垫付 38 元解锁权限",
            "③ 收款后立刻拉黑失联，并利用孩子怕挨骂的心理促使其隐瞒",
        ),
        3: (
            "① 盗取或高仿同学账号，编造「急用钱/弄坏东西」紧急借钱",
            "② 以「不方便」「声音哑」拒接语音和视频核实",
            "③ 发送陌生私人收款码催促转账，得手后继续加码再销号",
        ),
        4: (
            "① 往快递包裹塞入「人人必中大奖」的假刮刮卡引流扫码",
            "② 晒伪造签收图，以「好运运费」「保价费」名义要求先交钱",
            "③ 付款后不断叠加公证费、关税押金，层层收割直到拉黑",
        ),
        5: (
            "① 冒充倒闭网课机构客服主动联系，声称可以全额办理退费",
            "② 拉入满是托儿的假退费群，诱导下载非官方「退费 APP」",
            "③ 以「买理财/做任务返现退费」为名，套取大额垫资后卷款消失",
        ),
        6: (
            "① 在假明星/动漫粉丝群发布「周年庆免费抽奖」二维码",
            "② 宣布「中奖」后索要身份证号、人脸视频等高危隐私信息",
            "③ 接连收取会费、邮费、清关费与未成年认证金后解散群聊",
        ),
        7: (
            "① 在游戏大厅发布「高价收号/租号」广告吸引想要零花钱的玩家",
            "② 拒绝官方渠道，发送高仿钓鱼交易平台链接骗取账号密码",
            "③ 以「账户冻结」「违约金」为由连环催缴解冻金，同时盗走游戏号",
        ),
        8: (
            "① 用远低于市场价的「限量周边/低价漫画」吸引学生私聊",
            "② 借口「平台抽成高/发货更快」诱导脱离平台私下微信转账",
            "③ 收取定金后不断加收物流保证金、审核费，收完直接拉黑删店",
        ),
        9: (
            "① 报出警号与个人信息冒充公检法，编造「洗钱案」制造极度恐慌",
            "② 发 PS 假通缉令并以「国家机密」威胁禁止告诉父母",
            "③ 诱导下载假办案 APP 开启屏幕共享，借「安全账户」掏空银行卡",
        ),
        10: (
            "① 伪装同龄游戏好友长期陪玩套近乎，发假网图骗取信任",
            "② 用「绝交」和「送皮肤号」威逼利诱索要隐私照片",
            "③ 得手后立刻翻脸，以发给班级群和学校相威胁实施无底洞勒索",
        ),
        11: (
            "① 抛出「动动手指日赚 100」兼职广告，前两单如约返现建立信任",
            "② 诱导下载刷单 APP 接「三连大额垫资单」，投入越滚越大",
            "③ 在最后一单制造「操作超时冻结」，逼迫继续充值解冻直至跑路",
        ),
        12: (
            "① 用「零门槛、秒放款、学生专享」诱导未成年人申请网贷",
            "② 索要身份证与手持照，再以会员费、解冻金、保险费名义提前收费",
            "③ 借款从未到账，反以「高额违约金」「通知学校父母」恐吓收钱",
        ),
        13: (
            "① 弹出「恭喜中手机/888 元现金红包」假网页，伪造实时中奖名单",
            "② 先套取姓名电话与银行卡，再要求缴纳公证费、个人所得税",
            "③ 威胁「放弃将列入失信名单」，层层加码榨干零花钱后拉黑",
        ),
        14: (
            "① 利用 AI 换脸和语音合成冒充父母，卡在孩子独处时打来视频",
            "② 编造「撞人私了」「急需救命钱」等突发危机，要求瞒着另一方",
            "③ 含糊敷衍细节、不断倒计时催促，直奔支付密码与大额转账",
        ),
        15: (
            "① 拼接泄露档案精准报出名次，双线抛出假礼包与假老师收费",
            "② 动用托儿群假呼应 + AI 换脸视频 + 假警察假 APP 步步隔离",
            "③ 最后用 AI 假妈妈语音背书 + 倒计时施压，专攻短信验证码收网",
        ),
    }

    def record_ending(ch, ending_id):
        if TeacherDemo.enabled:
            return
        d = {k: list(v) for k, v in dict(persistent.endings).items()}
        key = str(ch)
        lst = d.get(key, [])
        if ending_id not in lst:
            lst.append(ending_id)
            d[key] = lst
            persistent.endings = d
            renpy.save_persistent()
        check_badges(notify=True)

    def chapter_ending_counts(ch):
        total = len(CHAPTER_ENDINGS.get(ch, []))
        if TeacherDemo.enabled:
            return (total, total)
        unlocked = set(persistent.endings.get(str(ch), []))
        valid = [eid for eid, _, _ in CHAPTER_ENDINGS.get(ch, []) if eid in unlocked]
        return (len(valid), total)

    def total_ending_counts():
        total = sum(len(v) for v in CHAPTER_ENDINGS.values())
        if TeacherDemo.enabled:
            return (total, total)
        got = 0
        for ch, items in CHAPTER_ENDINGS.items():
            unlocked = set(persistent.endings.get(str(ch), []))
            got += sum(1 for eid, _, _ in items if eid in unlocked)
        return (got, total)

    def is_ending_unlocked(ch, ending_id):
        if TeacherDemo.enabled:
            return True
        return ending_id in persistent.endings.get(str(ch), [])

    def ending_tier_badge(stars):
        if stars >= 3:
            return ("★★★", "#ffd54a", "#3b2f0b")
        elif stars == 2:
            return ("★★☆", "#7cc4ff", "#0f2d47")
        elif stars == 1:
            return ("★☆☆", "#ffa940", "#3d230a")
        else:
            return (_("被骗"), "#ff6b6b", "#3d1216")


## ======================== 双标签弹窗：口诀手册 + 结局图谱与骗术档案 ========================

screen tips_handbook(initial_tab="tips"):

    modal True
    zorder 150

    default _tab = initial_tab
    default _sel_ch = 1

    key "game_menu" action Hide("tips_handbook")

    add Solid("#000000c0")

    frame at result_appear:
        xalign 0.5
        yalign 0.5
        xysize (1120, 656)
        padding (28, 20)
        background Solid("#0b1f36f5")

        vbox:
            spacing 12
            xfill True
            yfill True

            # 顶部标题行 + 关闭按钮
            hbox:
                xfill True

                vbox:
                    spacing 3
                    text _("防诈口诀与骗术档案"):
                        size 28
                        bold True
                        color "#ffffff"
                        outlines [(2, "#000000", 0, 0)]
                    $ _end_got, _end_total = total_ending_counts()
                    $ _bg, _bt = badge_counts()
                    text _("口诀 [unlocked_tip_count()]/[len(CHAPTER_NAMES)] · 结局 [_end_got]/[_end_total] · 勋章 [_bg]/[_bt]"):
                        size 15
                        color "#ffd54a"

                textbutton _("关闭"):
                    xalign 1.0
                    yalign 0.5
                    style "result_button"
                    xsize 110
                    ysize 40
                    action Hide("tips_handbook")

            # 独立全宽四标签切换栏
            hbox:
                xfill True
                spacing 12

                textbutton _("防诈口诀"):
                    style ("archive_tab_active" if _tab == "tips" else "archive_tab_btn")
                    xsize 257
                    action SetScreenVariable("_tab", "tips")

                textbutton _("结局与骗术"):
                    style ("archive_tab_active" if _tab == "archive" else "archive_tab_btn")
                    xsize 257
                    action SetScreenVariable("_tab", "archive")

                textbutton _("段位与勋章"):
                    style ("archive_tab_active" if _tab == "badges" else "archive_tab_btn")
                    xsize 257
                    action SetScreenVariable("_tab", "badges")

                textbutton _("能力与证书"):
                    style ("archive_tab_active" if _tab == "radar" else "archive_tab_btn")
                    xsize 257
                    action SetScreenVariable("_tab", "radar")

            # 内容区（统一高度 456px）
            if _tab == "tips":
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    pagekeys True
                    xsize 1064
                    ysize 456
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 6
                    vscrollbar_base_bar Solid("#162c46")
                    vscrollbar_thumb Solid("#4a7ab5")

                    vbox:
                        spacing 12
                        xsize 1044

                        for i in range(1, len(CHAPTER_NAMES) + 1):
                            $ _collected = (str(i) in persistent.stars) or TeacherDemo.enabled
                            $ _stars = min(persistent.stars.get(str(i), 0), 3)
                            $ _eg, _et = chapter_ending_counts(i)

                            if _collected:
                                frame:
                                    style "archive_card_frame"
                                    xfill True
                                    padding (18, 12)
                                    background Solid("#143558e0")

                                    vbox:
                                        spacing 6
                                        xfill True

                                        hbox:
                                            xfill True
                                            text (__("第 [i] 关") + " · " + __(CHAPTER_NAMES[i - 1])):
                                                size 20
                                                bold True
                                                color "#7cc4ff"
                                            hbox:
                                                xalign 1.0
                                                spacing 14
                                                text ("{color=#ffd54a}" + "★" * _stars + "{/color}" + "{color=#778899}" + "☆" * (3 - _stars) + "{/color}"):
                                                    size 18
                                                text _("结局 [_eg]/[_et]"):
                                                    size 15
                                                    color "#9fb3c8"
                                                    yalign 0.5

                                        text __(get_chapter_tip(i)):
                                            style "handbook_tip_text"

                            else:
                                frame:
                                    style "archive_card_frame"
                                    xfill True
                                    padding (18, 12)
                                    background Solid("#0c1a2bcc")

                                    vbox:
                                        spacing 4
                                        xfill True

                                        text (__("第 [i] 关") + " · " + __(CHAPTER_NAMES[i - 1])):
                                            size 20
                                            color "#7f8fa6"
                                        text _("通关第 [i] 关后收录本关防骗口诀"):
                                            size 18
                                            color "#5c6b7c"

            elif _tab == "badges":
                use badges_panel

            elif _tab == "radar":
                use radar_panel

            else:
                # 双栏：左侧 15 关导航 + 右侧「骗子三板斧」与结局分支图谱
                hbox:
                    spacing 18
                    xfill True
                    ysize 456

                    # 左栏：关卡列表
                    viewport:
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        xsize 286
                        ysize 456
                        vscrollbar_unscrollable "hide"
                        vscrollbar_xsize 6
                        vscrollbar_base_bar Solid("#162c46")
                        vscrollbar_thumb Solid("#4a7ab5")

                        vbox:
                            spacing 8
                            xsize 272

                            for i in range(1, len(CHAPTER_NAMES) + 1):
                                $ _eg, _et = chapter_ending_counts(i)
                                $ _is_sel = (_sel_ch == i)
                                button:
                                    xfill True
                                    ysize 48
                                    padding (12, 6)
                                    background Solid("#2a9df4cc" if _is_sel else "#122a45cc")
                                    hover_background Solid("#2a9df4ee" if _is_sel else "#1b3d63dd")
                                    action SetScreenVariable("_sel_ch", i)

                                    hbox:
                                        xfill True
                                        yalign 0.5
                                        text ("[i]. " + __(CHAPTER_NAMES[i - 1])):
                                            size 16
                                            bold _is_sel
                                            color ("#ffffff" if _is_sel else "#cfe2f5")
                                            yalign 0.5
                                        text ("[_eg]/[_et]"):
                                            xalign 1.0
                                            yalign 0.5
                                            size 14
                                            color ("#ffe28a" if _eg == _et and _et > 0 else ("#ffffff" if _is_sel else "#8ea8c3"))

                    # 右栏：当前选中关卡的骗术拆解 + 结局图谱
                    viewport:
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        xsize 760
                        ysize 456
                        vscrollbar_unscrollable "hide"
                        vscrollbar_xsize 6
                        vscrollbar_base_bar Solid("#162c46")
                        vscrollbar_thumb Solid("#4a7ab5")

                        vbox:
                            spacing 14
                            xsize 744

                            $ _ch_stars = min(persistent.stars.get(str(_sel_ch), 0), 3)
                            $ _ch_cleared = (str(_sel_ch) in persistent.stars) or TeacherDemo.enabled
                            $ _ch_eg, _ch_et = chapter_ending_counts(_sel_ch)

                            # 关卡概览头
                            frame:
                                style "archive_card_frame"
                                xfill True
                                padding (18, 12)
                                background Solid("#143558dd")

                                hbox:
                                    xfill True
                                    vbox:
                                        spacing 4
                                        text (__("第 [_sel_ch] 关") + " · " + __(CHAPTER_NAMES[_sel_ch - 1])):
                                            size 24
                                            bold True
                                            color "#ffffff"
                                        text _("已探索结局 [_ch_eg] / [_ch_et]"):
                                            size 15
                                            color "#9fb3c8"

                                    text ("{color=#ffd54a}" + "★" * _ch_stars + "{/color}" + "{color=#667788}" + "☆" * (3 - _ch_stars) + "{/color}"):
                                        xalign 1.0
                                        yalign 0.5
                                        size 24

                            # 骗子三板斧话术拆解
                            frame:
                                style "archive_card_frame"
                                xfill True
                                padding (18, 14)
                                background Solid("#1a2b42e0")

                                vbox:
                                    spacing 8
                                    xfill True
                                    text _("骗术档案 · 骗子三板斧"):
                                        size 18
                                        bold True
                                        color "#ffd54a"

                                    if _ch_cleared:
                                        for _step in SCAM_TRICKS[_sel_ch]:
                                            text __(_step):
                                                style "archive_trick_text"
                                    else:
                                        text _("通关本关任意结局后解锁「骗子三板斧」话术拆解"):
                                            size 16
                                            color "#7f8fa6"

                            # 结局分支图谱（双列卡片）
                            vbox:
                                spacing 8
                                xfill True

                                text _("结局分支图谱"):
                                    size 18
                                    bold True
                                    color "#7cc4ff"

                                $ _ends = CHAPTER_ENDINGS[_sel_ch]
                                $ _rows = (len(_ends) + 1) // 2
                                grid 2 _rows:
                                    spacing 10
                                    xfill True

                                    for _eid, _estars, _etitle in _ends:
                                        $ _got = is_ending_unlocked(_sel_ch, _eid)
                                        $ _badge_txt, _badge_col, _badge_bg = ending_tier_badge(_estars)

                                        frame:
                                            style "archive_card_frame"
                                            xsize 366
                                            padding (14, 10)
                                            background Solid("#143558d8" if _got else "#0d1b2acc")

                                            hbox:
                                                spacing 10
                                                yalign 0.5

                                                frame:
                                                    style "archive_card_frame"
                                                    xsize 68
                                                    padding (6, 4)
                                                    yalign 0.5
                                                    background Solid(_badge_bg if _got else "#1c2836")
                                                    text __(_badge_txt):
                                                        xalign 0.5
                                                        size 14
                                                        bold True
                                                        color (_badge_col if _got else "#64748b")

                                                if _got:
                                                    text __(_etitle):
                                                        style "archive_ending_text"
                                                        color "#ffffff"
                                                        yalign 0.5
                                                else:
                                                    text _("？？？未探索"):
                                                        size 16
                                                        color "#5c6b7c"
                                                        yalign 0.5

                                    # 奇数个结局补齐最后一个空网格格
                                    if len(_ends) % 2 == 1:
                                        null


style archive_card_frame is empty:
    xfit True
    yfit True

style archive_tab_btn is button:
    xsize 205
    ysize 42
    background Solid("#143558cc")
    hover_background Solid("#1f4e80dd")

style archive_tab_btn_text is button_text:
    size 18
    xalign 0.5
    color "#cfe2f5"

style archive_tab_active is button:
    xsize 205
    ysize 42
    background Solid("#2a9df4ee")
    hover_background Solid("#2a9df4ff")

style archive_tab_active_text is button_text:
    size 18
    bold True
    xalign 0.5
    color "#ffffff"

style archive_trick_text is gui_text:
    size 16
    color "#e2eef9"
    line_spacing 3

style archive_ending_text is gui_text:
    size 16
    line_spacing 2
