# game/ch_96110.rpy
#
# 特别番外关：扮演「96110 反诈小小接线员」（全通 15 关或开启演示模式解锁）
# 复用现有警局/家庭场景、7 角色动态微表情立绘、纯代码来电/微信界面与 8 秒限时危机抉择。

define l_96110_tip = "96110来电一定接，遇事冷静别慌乱；不点外链不共享，断网留证速报警！"

## 警情三专属新角色：涉险学生家长「周叔叔」（非阿狐爸爸）
## TODO：待生成新角色立绘 uncle_worried.webp / uncle_laugh.webp 后，将下方 Null() 替换为 At("images/uncle_xxx.webp", portrait_xxx)
define caller_uncle = Character("周叔叔", who_color="#ffffff", who_outlines=[(2, "#000000", 0, 0)], image="uncle")
image side uncle = Null()
image side uncle worried = Null()
image side uncle laugh = Null()


label ch_96110:

    $ clear_timed_choice()
    $ op_score = 0
    $ op_saved = 0
    $ op_c1_ok = False
    $ op_c2_ok = False
    $ op_c3_ok = False

    # ======================== 序幕：上岗 96110 预警中心 ========================
    scene l2_police_station with scene_fade
    n "周六下午，顺利通过全部十五关反诈试炼的阿狐，受邀来到市反诈中心参加「96110 一日小小志愿接线员」体验。"
    n "值班大厅里大屏闪烁着实时预警地图，电话座机和接警耳机整齐地摆在桌前。"

    police laugh "欢迎上岗，阿狐！以前都是你面对骗子保护自己，今天换个角色——坐上 96110 接警台，帮遇险的同学和家长识破骗局！"
    mc laugh "哇！终于轮到我当反诈接线员了，我一定会认真守好每一通来电！"

    police serious "先记住 96110 接警三准则：第一，先稳住求助人的情绪；第二，一针见血拆穿骗子套路；第三，给出能立刻照做的止损步骤。"
    think serious "稳情绪、拆套路、给步骤——我记牢了！"

    n "话音刚落，控制台一号线路突然亮起红灯，急促的来电提示音响了起来！"
    police normal "第一起警情来了！戴上耳机，交给你主接，我在副线随时支援。"

    # ======================== 警情一：小兔同学求助（假明星法务恐吓） ========================
    $ quick_menu = False
    call screen phone_call(
        caller="求助来电 · 小兔",
        number="138****2046 · 本地校园求助",
        call_type="voice",
        avatar="images/rabbit_worried.webp",
        time_str="14:05"
    )
    $ quick_menu = True

    scene l1_police with scene_dissolve
    mc serious "您好，这里是 96110 反诈中心志愿坐席，请问您现在遇到什么情况？别着急，慢慢说。"
    rabbit worried "呜呜……是阿狐吗？太好了！我刚才加了一个明星应援群，有个自称「工作室法务」的人私聊我，说我转发了未公开照片已经违法立案了！"
    rabbit sad "他发来一张盖红章的「传票」，说只要我偷偷拿妈妈手机扫个二维码做「清白认证」就撤案，还威胁我绝对不许告诉爸妈和老师，不然要开除我学籍……"

    mc serious "小兔先深呼吸，千万别动妈妈的手机！你把对方发来的聊天记录截屏传到 96110 核验端，我立刻帮你看！"

    $ quick_menu = False
    call screen phone_chat(
        title="96110 核验端 · 小兔上传截图",
        subtitle="疑似假冒明星法务恐吓",
        time_str="14:06",
        messages=[
            phone_sys("14:02 · 陌生好友「星耀法务-陈律师」"),
            phone_left("你已涉嫌侵犯艺人肖像权，律师函已发往你学校！", sender="陈律师", avatar="images/fraud_serious.webp"),
            phone_card("电子撤案认证通道", "未成年人需在15分钟内借用家长微信扫码验证，超时将冻结学籍并起诉家长！", tag="高危伪造卡片", accent="#dc2626", sender="陈律师", avatar="images/fraud_serious.webp"),
            phone_left("此事涉密！绝对不许告诉父母，否则直接从重处罚！", sender="陈律师", avatar="images/fraud_suspicious.webp"),
        ]
    )
    $ quick_menu = True

    rabbit worried "阿狐，我手都在抖……他给的倒计时只剩几分钟了，我到底该怎么办呀？"
    think serious "熟悉的恐吓套路！现在必须立刻给小兔最正确的处置指导。"

    menu:
        "先按对方说的扫个小额二维码认证，免得真闹到学校":
            jump ch_96110_c1_bad
        "稳住小兔：正规法务绝不会私聊逼孩子瞒着家长扫码，马上拉黑并告诉妈妈":
            jump ch_96110_c1_good
        "让小兔先别挂断，在聊天里好好跟对方解释求情":
            jump ch_96110_c1_weak

label ch_96110_c1_good:
    $ op_score += 1
    $ op_saved += 1
    $ op_c1_ok = True
    mc serious "小兔听我说，你完全没有违法！真律师和法院绝不会靠私聊发红章图，更不会逼未成年人瞒着父母扫码转钱！"
    mc serious "现在立刻做三步：第一，放下妈妈的手机；第二，截图保留聊天记录后直接拉黑举报；第三，马上把整件事告诉妈妈！"
    rabbit laugh "真的吗？呼……吓死我了！我这就放下手机去叫妈妈，刚才差点就点开扫码了，谢谢你阿狐！"
    police laugh "干得漂亮！先安抚恐慌情绪，再精准拆穿「不许告诉家长」的心理控制，小兔一分钱都没损失！"
    jump ch_96110_case2

label ch_96110_c1_bad:
    mc worried "要不……你先扫个一块钱试试看能不能撤案，省得他真联系学校？"
    police serious "停！阿狐，快切副麦！" with vpunch
    police serious "小兔同学你好，我是值班警长！千万别扫任何码！那是冒充明星法务的诈骗，扫一次就会被连环扣空家长余额！马上放下手机告诉妈妈！"
    rabbit worried "啊！多亏警长叔叔及时拦住我，我这就把骗子拉黑去找妈妈！"
    police normal "记住，面对敲诈恐吓绝不能抱「花小钱消灾」的侥幸心理，下一通警情打起精神来！"
    jump ch_96110_case2

label ch_96110_c1_weak:
    mc confused "你先别急着拉黑，在聊天里好好跟他说你不是故意的，看看他怎么回复吧……"
    police serious "阿狐，不能把孩子留在骗子的情绪操控里！我来接管一下！"
    police serious "小兔同学，对方就是专业诈骗团伙，越聊天他越会换着花样吓唬你！立刻截图拉黑，马上去告诉妈妈，一点都不用怕！"
    rabbit normal "明白了警长叔叔，我马上退出群聊告诉妈妈！"
    police normal "处理恐吓类骗局，果断切断联系、拉家长进场才是关键。继续准备接下一通！"
    jump ch_96110_case2


# ======================== 警情二：林老师来电（高仿头像进班级群收资料费） ========================
label ch_96110_case2:
    scene l2_police_station with scene_dissolve
    n "刚记完第一份接警单，二号线路紧跟着响了起来——来电显示是学校班主任林老师！"

    $ quick_menu = False
    call screen phone_call(
        caller="求助来电 · 林老师",
        number="139****6618 · 校园紧急预警",
        call_type="voice",
        avatar="images/teacher_worried.webp",
        time_str="14:18"
    )
    $ quick_menu = True

    teacher worried "96110 吗？出大事了！有人把头像和昵称改成和我一模一样，混进了我们班家长群，正在发个人收款码收 380 元「教辅资料费」！"
    teacher serious "我已经看到有两位家长晒出转账截图了，还有好几位家长正在群里回复「马上扫」！我现在脑子一团乱，该怎么止损？"

    $ quick_menu = False
    call screen phone_chat(
        title="四年级三班家长群（实时截图）",
        subtitle="发现高仿班主任账号",
        time_str="14:17",
        messages=[
            phone_left("各位家长，学校临时统一征订教辅资料，每人380元，请15分钟内扫码缴费并备注姓名！", sender="班主任·林老师(假)", avatar="images/fraud_normal.webp"),
            phone_card("个人收款二维码", "收款方：*某个人账户（非学校对公账户）", tag="高危个人码", accent="#ea580c", sender="班主任·林老师(假)", avatar="images/fraud_normal.webp"),
            phone_sys("已有 2 位家长发送了付款截图，多人正在输入中……"),
        ]
    )
    $ quick_menu = True

    think serious "还有好几位家长正要付款，而且已经有人转钱了，处置顺序一步都不能错！"

    menu:
        "先悄悄私聊那个假号问清楚是谁，别在群里声张免得大家慌张":
            jump ch_96110_c2_bad
        "直接把整个班级群解散删除，这样谁都看不到二维码了":
            jump ch_96110_c2_weak
        "立刻发群公告揭穿假号并踢出、开启入群审核，同时指导已转账家长保留证据立刻拨打110止付":
            jump ch_96110_c2_good

label ch_96110_c2_good:
    $ op_score += 1
    $ op_saved += 1
    $ op_c2_ok = True
    mc serious "林老师别慌，按这三步立刻操作：第一，马上用您的实名号在群里连续发醒目提示，叫停所有未付款家长！"
    mc serious "第二，先截屏保存假号资料和收款码，再把假号踢出群并开启「群主确认入群」；第三，立刻联系已转账的两位家长，带转账回执拨打 110 申请紧急止付！"
    teacher laugh "太清晰了！我马上在群里喊停、截图踢人，再逐个电话通知那两位家长报案止付！太感谢 96110 了！"
    police laugh "教科书级别的群体止损！既拦住了后面差点扫码的家长，又帮警方完整保留了破案证据！"
    jump ch_96110_case3

label ch_96110_c2_bad:
    mc confused "林老师您先私聊那个假号核实一下，先别在群里发消息，免得家长们慌乱……"
    scene l1_police with shock_flash
    with vpunch
    teacher worried "不好了！就犹豫这十几秒，群里又多出三位家长付款截图了！"
    police serious "林老师立刻在群里语音加文字喊停！先把假号资料截屏再踢出群，马上通知所有已转钱家长拨打 110 止付！"
    police serious "阿狐记住：面对正在扩散的群聊诈骗，每一秒延迟都会多一个受害家庭，必须第一时间公开喊停！"
    jump ch_96110_case3

label ch_96110_c2_weak:
    mc serious "林老师，您直接把整个班级群解散掉吧，群没了大家就扫不了码了！"
    police serious "等等，千万别解散群！"
    police serious "林老师，直接解散群会把骗子的账号记录和聊天证据一起清掉，不利于警方追查资金！请先完整截图取证，在群里发布防骗警示、踢除假号，并协助已转账家长拨打 110！"
    teacher normal "明白了警长，差点把证据删了，我马上照做！"
    police normal "处置诈骗不仅要「止损」，还要「留证」。好，看大屏——最紧急的一单来了！"
    jump ch_96110_case3


# ======================== 警情三（终极高压）：96110 主动外呼劝阻「假公检法 + 屏幕共享」 ========================
label ch_96110_case3:
    scene l2_police_station with shock_flash
    with vpunch
    n "突然，反诈中心大屏最上方跳出刺眼的红色高危弹窗！"
    police serious "紧急预警！系统监测到辖区一位学生家长正和境外涉诈号码通话 18 分钟，刚刚安装了屏幕共享软件，随时可能泄露短信验证码！"
    police serious "阿狐，96110 不只是等别人打进来，更要主动打出去抢在骗子前面劝阻！立刻发起 96110 预警外呼！"
    mc serious "明白！立刻外呼涉险家长！"

    $ quick_menu = False
    call screen phone_call(
        caller="96110 主动外呼 · 周叔叔",
        number="136****8805 · 正在屏幕共享中",
        call_type="safe",
        avatar=None,  # TODO: 待生成立绘后替换为 "images/uncle_worried.webp"
        outgoing=True,
        time_str="14:32"
    )
    $ quick_menu = True

    scene l1_police with scene_dissolve
    caller_uncle worried "喂……96110？可另一头自称「市公安局张警官」的人正在跟我开屏幕共享呢，他说我银行卡涉嫌洗钱，正催我念出刚收到的短信验证码做「资金清查」……"
    fraud serious "（电话背景里传来焦躁吼声）别接陌生电话！那是干扰线路！验证码马上过期，快念出来，不然立刻冻结你全家账户！"
    caller_uncle worried "哎呀两边都在说话，我脑子全懵了，验证码短信刚弹出来，我到底该信谁啊？！"

    think serious "短信已经弹在屏幕上了！只有几秒钟，必须用最果断的话把周叔叔从骗子手里拉回来！"

    $ set_timed_choice(8, "ch_96110_c3_timeout")
    menu:
        "您先把身份证号和银行卡号报给我，我帮您查查真假":
            jump ch_96110_c3_wrong
        "千万别念验证码！立刻挂断对方并关掉屏幕共享——真警察绝不会电话办案和索要验证码！":
            jump ch_96110_c3_step2
        "别着急，您明天上午带着银行卡慢慢来派出所核实就行":
            jump ch_96110_c3_wrong

label ch_96110_c3_timeout:
    scene l1_police with shock_flash
    with vpunch
    police serious "时间紧迫，我切强制扩音！周叔叔立刻捂住嘴别念验证码！对方是境外诈骗犯，立刻挂断并退出屏幕共享！"
    caller_uncle worried "啊——吓死我了！听警长这一嗓子我彻底清醒了，我刚刚把那个假警官挂掉了！"
    police normal "好险！阿狐，劝阻高危来电必须抢在验证码出口前果断发声。接下来最关键的善后一步交给你！"
    jump ch_96110_c3_followup

label ch_96110_c3_wrong:
    scene l1_police with shock_flash
    with vpunch
    caller_uncle worried "啊？你也要我身份证号，或者说明天再查？那另一头说现在就冻结我卡啊……"
    police serious "阿狐，紧急劝阻不能拖延，更不能向惊慌的群众索要银行卡号！我来接管！"
    police serious "周叔叔请听好，我是市反诈中心值班警长！公检法绝不通过电话办案、绝不开屏幕共享、绝不要验证码！马上挂断对方！"
    caller_uncle worried "天哪！我差点把验证码念出去了！我现在立刻把骗子挂掉了！"
    jump ch_96110_c3_followup

label ch_96110_c3_step2:
    $ op_score += 1
    mc serious "周叔叔您立刻停下，一个字都别念！真警察绝不会通过电话办案，更不会让您开屏幕共享和报短信验证码！"
    mc serious "那头是假冒公检法的境外骗子！您现在马上挂断他的电话，把屏幕共享关掉！"
    caller_uncle laugh "呼……听到你这么笃定我瞬间醒悟了！刚刚我死死捂住没念验证码，已经把那个假张警官拉黑挂断了！"
    police laugh "太关键了！千钧一发拦住了验证码！不过别松懈，刚才对方开过屏幕共享，还有一步善后必须叮嘱到位！"
    jump ch_96110_c3_followup

label ch_96110_c3_followup:
    caller_uncle worried "小接线员，验证码我确实没念，但我刚才一直开着屏幕共享，短信弹窗也在屏幕上闪了一下……我现在是不是就安全了？"
    think serious "开着屏幕共享时，短信通知弹窗很可能已经被骗子实时截屏看到了！必须立刻给出彻底阻断风险的指令！"

    menu:
        "既然没开口念验证码就没事了，放着不管明天再看余额就行":
            jump ch_96110_c3_f_bad
        "赶紧回拨骗子骂他一顿，警告他不许动您的银行卡":
            jump ch_96110_c3_f_bad
        "立刻断开Wi-Fi和流量、卸载屏幕共享软件，马上拨打银行官方电话挂失改密并去就近派出所核查":
            jump ch_96110_c3_f_good

label ch_96110_c3_f_good:
    $ op_score += 1
    $ op_saved += 1
    $ op_c3_ok = True
    mc serious "千万别大意！开着屏幕共享时，弹窗里的验证码很可能已经被骗子看到了！"
    mc serious "请您立刻照做：第一，马上关闭手机 Wi-Fi 和移动数据，切断远程控制；第二，卸载那个陌生共享软件；第三，用家人手机拨打银行官方客服挂失改密，并带手机到就近派出所核查安全！"
    caller_uncle laugh "原来短信弹窗也会被看见！太谢谢你了小接线员，我马上断网卸载、去银行挂失，真救了我们全家的积蓄！"
    jump ch_96110_ending

label ch_96110_c3_f_bad:
    police serious "等等！周叔叔千万别大意，也别回拨骗子！"
    police serious "开启屏幕共享期间，手机弹出的短信验证码很可能已被对方实时看见！请您立刻断开手机网络、卸载陌生共享软件，第一时间联系银行官方客服挂失改密，并前往就近派出所核查！"
    caller_uncle worried "哎呀好险，还好警长提醒了我！我这就立刻断网挂失！"
    jump ch_96110_ending


# ======================== 番外关结算 ========================
label ch_96110_ending:
    scene l2_police_station with scene_dissolve
    n "夕阳照进反诈中心大厅，三起紧急警情终于全部处置完毕。阿狐摘下耳机，手心还微微出汗。"

    if op_score >= 4:
        police laugh "满分！三起高危警情零失误劝阻，小兔、班级家长和周叔叔全都保住了财产安全！"
        police laugh "从被保护的小狐狸成长为守护大家的 96110 小小接线员，你真了不起！这句 96110 守则送给你——「[l_96110_tip]」"
        mc laugh "原来反诈不只是保护好自己，还能把这份清醒传递给身边每一个人！"
        $ clear_bonus_96110(3)
        $ quick_menu = False
        call screen level_clear(99, 3, l_96110_tip)
        $ quick_menu = True
        jump after_bonus_96110

    elif op_score >= 2:
        police laugh "表现很不错！你成功稳住了大部分警情，只有个别紧急细节还需要更加果断。记住这句 96110 守则——「[l_96110_tip]」"
        mc normal "嗯！下次值班我一定把每一个细节都守得滴水不漏！"
        $ clear_bonus_96110(2)
        $ quick_menu = False
        call screen level_clear(99, 2, l_96110_tip)
        $ quick_menu = True
        jump after_bonus_96110

    elif op_score == 1:
        police serious "虽然在我的支援下勉强兜住了险情，但作为 96110 接线员，每一秒犹豫都可能造成真实损失。把这句守则记牢——「[l_96110_tip]」"
        mc worried "我明白了，我再练一次，一定争取零失误守护大家！"
        $ clear_bonus_96110(1)
        $ quick_menu = False
        call screen level_clear(99, 1, l_96110_tip)
        $ quick_menu = True
        jump after_bonus_96110

    else:
        police serious "别气馁，这只是一次 96110 模拟上岗演练。面对恐吓、群发收款码和屏幕共享，接线员必须第一时间喊停、留证、断网！把这句守则背熟——「[l_96110_tip]」"
        $ quick_menu = False
        call screen level_fail(99, l_96110_tip)
        $ quick_menu = True
        if _return == "retry":
            $ _history_list = []
            jump ch_96110
        else:
            jump select_level


label after_bonus_96110:
    if isinstance(_return, tuple):
        $ _act, _ch = _return
        if _act == "retry":
            $ _history_list = []
            jump ch_96110
    jump select_level
