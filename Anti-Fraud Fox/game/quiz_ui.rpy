# game/quiz_ui.rpy
#
# 「反诈小侦探：60 秒真假消息快问快答」独立挑战模式
# 纯代码实现：100 道真实校园/日常题库（60 诈骗 + 40 正规通知）、60 秒倒计时、
# 连击计分、历史最高记录（persistent.quiz_best）与局后错题解析复盘，支持中英文实时切换。

init python:
    import random
    import time

    QUIZ_DURATION = 60.0
    QUIZ_UNLOCK_LEVELS = 3

    if persistent.quiz_best is None or not isinstance(persistent.quiz_best, dict):
        persistent.quiz_best = {
            "score": 0,
            "streak": 0,
            "accuracy": 0,
            "plays": 0,
            "correct": 0,
        }

    ## 渠道配色与展示名：(渠道名称, 顶部色, 标签底色, 标签文字色)
    QUIZ_CHANNELS = {
        "sms":    ("手机短信", "#1d4ed8", "#1e3a8a", "#bfdbfe"),
        "chat":   ("私信聊天", "#059669", "#064e3b", "#a7f3d0"),
        "friend": ("好友申请", "#7c3aed", "#4c1d95", "#ddd6fe"),
        "group":  ("群聊通知", "#0d9488", "#134e4a", "#99f6e4"),
        "popup":  ("系统弹窗", "#d97706", "#78350f", "#fde68a"),
        "call":   ("来电语音", "#334155", "#1e293b", "#cbd5e1"),
    }

    ## 100 道精选真假消息题库（60 道诈骗 + 40 道正规通知，避免“一刀切全当骗子”）
    ## 元组结构：(qid, channel, sender, tag, content, is_scam, reason)
    QUIZ_QUESTIONS = [
        # ---- 60 道诈骗消息 (is_scam = True) ----
        (
            "q01", "chat", "福利发放员 · 小K", "陌生私信",
            "恭喜抽中限定传说皮肤！点链接填游戏账号、密码和短信验证码，3分钟自动发到邮箱。",
            True,
            "官方活动绝不会索要账号密码和短信验证码，填了就会被瞬间盗号。"
        ),
        (
            "q02", "friend", "兼职导师 · 欣欣", "好友申请",
            "同学你好！短视频点关注点赞一单3元，先加群做任务，垫付200元连单立刻返280元！",
            True,
            "所有「先垫钱再返利」的点赞刷单都是诈骗，前期小利只是诱饵。"
        ),
        (
            "q03", "chat", "同桌 · 小宇", "好友私信",
            "急死我了！我妈住院差600元，我微信限额了，你先扫这个表哥的二维码帮我转，明天双倍还你！",
            True,
            "熟人突然借钱并要求转向陌生账户时，务必电话或当面核实，谨防盗号诈骗。"
        ),
        (
            "q04", "sms", "170****9204", "陌生短信",
            "【快递中奖通知】您已被抽中扫地机器人一台！扫码填写家庭住址并支付29元运费即可发货。",
            True,
            "莫名中奖却要求先付运费、税费或公证费，是典型的快递刮刮卡/中奖连环骗局。"
        ),
        (
            "q05", "sms", "1069****4418", "陌生短信",
            "【网课退费中心】您报名的课程启动专项清退，请点击短链下载「退费宝APP」并购买国债返还学费。",
            True,
            "正规机构退费会原路退回，要求下载陌生APP或「买国债/垫资返利」的全是诈骗。"
        ),
        (
            "q06", "group", "官方后援会管理", "陌生群聊",
            "恭喜你中了爱豆签名照！因涉及海外清关，请私聊财务缴纳99元认证金，20分钟内不交作废！",
            True,
            "以「明星福利」「超时作废」催促交认证费或清关费，专盯青少年追星心理行骗。"
        ),
        (
            "q07", "chat", "高价收号中介", "陌生私信",
            "兄弟你的游戏号出吗？2000元高价秒收！不过要走我们指定交易网站，先交300元解冻金才能提现。",
            True,
            "高价收号并诱导去陌生网站交「解冻金」「保证金」，最终只会钱号两空。"
        ),
        (
            "q08", "chat", "潮流球鞋代购", "陌生私信",
            "限量款球鞋只要专柜两折！为了省手续费别走平台了，直接微信转账我今天发顺丰。",
            True,
            "明显低于市场价并诱导脱离官方平台私下转账，一旦收钱就会立刻拉黑。"
        ),
        (
            "q09", "call", "0085****1109", "境外来电",
            "我是市公安局张警官，你父母涉嫌洗钱！马上反锁房门不要告诉任何人，下载会议软件开启屏幕共享！",
            True,
            "公检法绝不会通过电话办案、要求保密隔离，更不会让人开屏幕共享或转「安全账户」。"
        ),
        (
            "q10", "chat", "游戏CP · 暖阳", "好友私信",
            "我都送你皮肤了，发几张你的隐私照片看看嘛，不发我就把你的聊天记录和定位发到你学校群！",
            True,
            "索要隐私照或以此威胁转账属于违法敲诈，切勿妥协发照或转钱，应保留证据立刻告诉家长报警。"
        ),
        (
            "q11", "sms", "171****6630", "陌生短信",
            "【学生极速贷】0利息免担保，凭学生证和身份证照片5分钟放款5000元，买手机无压力！",
            True,
            "国家明令禁止向未成年人违规放贷，所谓「零门槛校园贷」往往伴随高额手续费与套路贷陷阱。"
        ),
        (
            "q12", "popup", "浏览器弹窗", "未知弹窗",
            "恭喜成为第10000位幸运访客！您已获得最新款旗舰手机，请180秒内缴纳188元公证费领取！",
            True,
            "网页弹窗用倒计时催缴「公证费」「税费」，是经典的虚假中奖连环收割骗局。"
        ),
        (
            "q13", "call", "爸爸（视频来电）", "异常视频",
            "画面模糊、嘴型对不上，催促说：「爸爸在外面撞车急需交押金，别问家庭暗号了，快拿妈妈手机转5000！」",
            True,
            "AI换脸/变声常伴随画面僵硬、回避暗号和极度催促，必须挂断后拨打本人常用手机号核实。"
        ),
        (
            "q14", "group", "班主任（未实名新号）", "群聊通知",
            "各位家长，学校临时收教辅资料费380元，请大家在半小时内直接扫描下方个人收款码缴费，不用在群里问。",
            True,
            "冒充老师在群里发个人收款码催交费用时，务必通过学校官方通知或电话向班主任本人核实。"
        ),
        (
            "q15", "sms", "1068****3092", "陌生短信",
            "【银行风控】您的银行卡因异常交易即将冻结，请在2小时内点此链接输入卡号、密码与验证码解除。",
            True,
            "银行绝不会发陌生链接让你输入密码和验证码，收到此类短信应拨打银行官方客服电话核实。"
        ),
        (
            "q16", "popup", "安全警告弹窗", "未知弹窗",
            "检测到您的手机已感染8个高危病毒！立即点击下载「极速杀毒专版.apk」并授予全部无障碍权限！",
            True,
            "网页伪造中毒警告诱导下载未知安装包并索要高危权限，极易植入木马窃取短信验证码。"
        ),
        (
            "q17", "friend", "官方游戏客服007", "好友申请",
            "检测到你疑似未成年人违规充值，请立刻加我QQ配合人脸识别退款，否则将永久封号并通知家长！",
            True,
            "骗子常以「违规封号」「家长不知情」恐吓孩子，诱导偷拿家长手机扫码转账。"
        ),
        (
            "q18", "chat", "同城租号老板", "陌生私信",
            "高价租你的高段位游戏号一晚80元，把登录密码和手机验证码发我，保证不乱动你的装备！",
            True,
            "将账号密码与验证码交给陌生人「租号」，不仅会被洗劫装备，账号还可能被用来诈骗他人。"
        ),
        (
            "q31", "chat", "皮肤兑换专员", "陌生私信",
            "你的游戏账号检测到未成年限制，拿家长手机扫这个微信收款码「认证年龄」即可免费领皮肤，扫码不会扣钱！",
            True,
            "凡是诱导拿家长手机扫收款码「认证年龄」「解除限制」的都是诈骗，扫码就会直接转走钱款。"
        ),
        (
            "q32", "friend", "钻石修改器作者", "好友申请",
            "免费送无限点券外挂工具！点我发的网盘链接安装插件，再登录你的游戏账号就能自动刷10000钻石！",
            True,
            "所谓「外挂/刷钻工具」不仅违反游戏规则，更常捆绑盗号木马，一登录账号就会被偷走。"
        ),
        (
            "q33", "chat", "国服免费代打", "陌生私信",
            "看你段位卡住了，我免费帮你打上王者！把账号密码和登录验证码发过来就行，绝不收费。",
            True,
            "陌生人主动「免费代打」并索要密码和验证码，往往是为了窃取账号、倒卖装备或冒充你骗好友。"
        ),
        (
            "q34", "popup", "防沉迷破解助手", "未知弹窗",
            "一键解除未成年人防沉迷！只需支付50元激活费并上传家长身份证正反面照片，永久不限时畅玩！",
            True,
            "国家防沉迷系统无法被任何私人软件破解，这类弹窗既骗钱又窃取家长身份证隐私。"
        ),
        (
            "q35", "group", "游戏周年福利群", "陌生群聊",
            "周年庆888元现金红包已到账你的活动钱包！只需先支付18.8元「激活手续费」，马上提现到微信！",
            True,
            "真正的中奖和红包从不需要「先交激活费/手续费才能提现」，交完第一笔往往还有连环收费。"
        ),
        (
            "q36", "chat", "游戏风控核查员", "陌生私信",
            "系统检测到你的账号涉嫌违规交易，即将永久封停！请立刻向指定财务账户转500元「核验保证金」，核验完原路退还。",
            True,
            "官方客服绝不会用「封号」恐吓并要求向私人账户转「保证金」，这是典型的冒充客服恐吓诈骗。"
        ),
        (
            "q37", "friend", "豪气土豪哥", "好友申请",
            "加我送你全套稀有宠物！只要你打开视频通话，把妈妈手机上的微信付款码对着镜头让我扫一下就行。",
            True,
            "微信/支付宝付款码相当于现金，对着视频镜头展示或截图发给别人会被瞬间盗刷。"
        ),
        (
            "q38", "sms", "1068****7741", "陌生短信",
            "【游戏充值中心】限时十倍点券返利！放弃应用商店，点击短链买充值卡立省90%，名额仅剩3个！",
            True,
            "脱离官方商城与正规应用商店的低价代充短链，多为钓鱼支付页，付完钱既不到账还可能泄露银行卡。"
        ),
        (
            "q39", "group", "演唱会转票黄牛", "陌生群聊",
            "内场前排原价转票！官方票务APP太慢了，直接加我私聊支付宝转账，转完我马上把电子票截图发你。",
            True,
            "演唱会门票多实行强实名制，脱离正规票务平台私下转账买「内部票」「截图票」极易钱票两空。"
        ),
        (
            "q40", "chat", "明星私人小号", "陌生私信",
            "嘘，我是你喜欢的偶像本人，这是我的秘密小号。现在遇到点困难，能帮我买几张充值卡发卡密吗？保密哦。",
            True,
            "明星绝不会用私人小号向未成年粉丝借钱或索要充值卡密，切勿被追星热情冲昏头脑。"
        ),
        (
            "q41", "friend", "明星工作室法务", "好友申请",
            "你涉嫌泄露艺人隐私已被立案调查！不想影响学籍就别告诉父母，立刻拿家长手机扫码配合「清白认证」！",
            True,
            "以「粉丝涉案」「影响学籍」「不许告诉家长」威逼恐吓孩子扫码转账，是近年来高发的追星类诈骗。"
        ),
        (
            "q42", "chat", "潮玩盲盒主播", "陌生私信",
            "直播间抢不到隐藏款？加我私下转199元，我直接从仓库挑一个保底隐藏款盲盒顺丰寄给你！",
            True,
            "脱离直播平台担保、诱导私下转账买「保底隐藏款」，收款后往往发假货或直接拉黑失联。"
        ),
        (
            "q43", "group", "周边免费派送群", "陌生群聊",
            "免费领正版动漫大礼包！不要钱，只要填详细家庭住址、父母手机号，再转38元「包装报关费」即可包邮。",
            True,
            "以免费送周边为饵收集家庭隐私信息并收取包装费、报关费，属于常见的青少年引流诈骗。"
        ),
        (
            "q44", "popup", "应援投票领现金", "未知弹窗",
            "为你喜欢的偶像投满10票即可瓜分500元现金！点击链接绑定家长银行卡并输入验证码即可实时到账。",
            True,
            "投票应援绝不需要绑定银行卡或提供短信验证码，这是伪装成应援活动的钓鱼窃卡页面。"
        ),
        (
            "q45", "chat", "同学小轩（新号）", "好友私信",
            "我大号被封了这是新号！在车站买票差300元，先转我急用，千万别告诉我爸妈和班里同学，回校还你！",
            True,
            "自称熟人换新号借钱、又反复叮嘱「别告诉别人」高度可疑，必须通过原手机号或当面核实。"
        ),
        (
            "q46", "sms", "165****3308", "陌生短信",
            "孩子，爸爸手机掉水里开不了机了，借同事手机给你发短信。这边急交1200元修车押金，快拿妈妈手机转到这个卡号！",
            True,
            "陌生号码冒充父母称手机损坏急需转账，务必立刻拨打父母常用手机号或联系另一位家长核实。"
        ),
        (
            "q47", "call", "陌生号（疑似奶奶）", "异常来电",
            "电话里传来酷似奶奶的哭声：「乖孙，奶奶摔伤住院急交3000元手术费，别问你爸妈，快把钱转给旁边护工！」",
            True,
            "AI声音克隆可模仿亲人哭腔制造恐慌，遇到「亲人出事+急转陌生账户+不让通知家人」必须挂断核实。"
        ),
        (
            "q48", "group", "李老师（高仿头像）", "群聊通知",
            "通知：明天研学旅行临时补缴保险费260元，请各位家长15分钟内扫下方个人收款码缴费并备注学生姓名。",
            True,
            "骗子常潜入班级群换上老师头像和昵称发个人收款码，缴费前一定要核对老师账号并电话确认。"
        ),
        (
            "q49", "chat", "学习搭子 · 阿哲", "好友私信",
            "我在做一个二维码识别小作业，你能不能把你妈妈微信里的「收付款」条形码截个图发我测试一下？",
            True,
            "付款条形码和二维码可直接扣款，哪怕对方以「测试作业」为借口也绝对不能截图发给任何人。"
        ),
        (
            "q50", "call", "170****5120", "陌生来电",
            "请问是学生家长吗？我是学校医务室老师，孩子体育课突发意外送医院了，请马上向医生个人账户转5000元押金！",
            True,
            "冒充校医或老师谎称孩子出意外催转个人账户是经典紧急恐吓骗局，应立刻联系班主任或学校核实。"
        ),
        (
            "q51", "chat", "表姐（海外留学）", "好友私信",
            "国内转账太慢了，我把4000元转你妈妈卡里的截图发你了（24小时到账），你先帮我转给这个机票代理吧！",
            True,
            "「伪造延时到账截图 + 催促先代付机票款」是高发冒充海外亲友骗局，没看到真实到账且未视频核实绝不转账。"
        ),
        (
            "q52", "call", "0063****8812", "境外来电",
            "您好，您网购的练习册快递丢失，我们提供三倍理赔！请下载屏幕共享软件打开支付宝，我教您领理赔款。",
            True,
            "境外来电冒充快递「多倍理赔」并要求开启屏幕共享，目的是偷看支付密码和短信验证码转走资金。"
        ),
        (
            "q53", "sms", "1069****8190", "陌生短信",
            "【医保中心】您的学生医保电子凭证今晚24时到期失效，请点击短链填写身份证与家长银行卡号重新激活。",
            True,
            "医保电子凭证不会发陌生短链要求填写银行卡号和密码，这类短信是窃取金融信息的钓鱼诈骗。"
        ),
        (
            "q54", "call", "0088****4021", "境外来电",
            "这里是通信管理局反诈科，你名下手机号群发诈骗短信即将被捕！请将家里的存款转入「资金清查专户」自证清白！",
            True,
            "通信管理局不会跨国来电抓人，也不存在「资金清查专户」，遇到境外号恐吓直接挂断并拨打96110。"
        ),
        (
            "q55", "sms", "170****2291", "陌生短信",
            "【高速ETC中心】您家车辆的ETC认证已过期暂停使用，请在今天内点击链接输入银行卡密码及短信验证码恢复。",
            True,
            "假冒ETC过期短信诱导点开高仿网页套取银行卡号、密码和验证码，正规ETC业务应在官方渠道办理。"
        ),
        (
            "q56", "popup", "微信百万保障提醒", "未知弹窗",
            "您的「微信百万保障」免费期已结束，今晚起每月自动扣费800元！请立即拨打屏幕上的私人客服电话取消！",
            True,
            "微信「百万保障」永久免费、不会自动扣费！凡是声称到期扣费并引导联系客服、开屏幕共享的全是诈骗。"
        ),
        (
            "q57", "call", "171****9045", "陌生来电",
            "您好，您家明天的航班因机械故障取消，航空公司赔付300元延误金，请下载会议APP开启屏幕共享领取！",
            True,
            "机票退改签应通过航空公司官方APP或购票平台核实，主动来电发赔付金并让开屏幕共享的一定是骗子。"
        ),
        (
            "q58", "sms", "1068****6532", "陌生短信",
            "【助学补贴发放】您符合2000元中小学生教育补贴领取资格，请点链接输入家长银行卡号与取款密码申领。",
            True,
            "官方教育补贴由学校或政务平台统一发放，绝不会通过陌生短信链接索要银行卡密码。"
        ),
        (
            "q59", "friend", "配音兼职HR", "好友申请",
            "招学生在家有声书配音，一小时200元日结！只需先交128元「声卡押金和培训费」，录满3单全额退！",
            True,
            "面向青少年的「高薪配音/打字兼职」只要要求先交押金、培训费或会费，基本都是割韭菜骗局。"
        ),
        (
            "q60", "group", "高薪电话客服群", "陌生群聊",
            "日赚300元轻松兼职！不用说话，只要用两部手机架在一起帮我们拨打「营销推广电话」，按小时结算！",
            True,
            "架设两部手机转接语音（简易GOIP）是在帮境外诈骗团伙拨打诈骗电话，属于违法帮信行为，千万不能碰！"
        ),
        (
            "q61", "chat", "微商推广收号", "陌生私信",
            "每天100元高价租用你的微信或QQ号发游戏广告，你不用操作，把账号密码和好友辅助验证发我就行！",
            True,
            "出租出借个人微信、QQ、电话卡或银行卡会被骗子用于实施诈骗和洗钱，不仅封号还可能触犯法律。"
        ),
        (
            "q62", "sms", "1069****1153", "陌生短信",
            "【问卷赚零花】学生课余填问卷每份50元！点击链接下载「任务宝」APP，先充值100元激活提现通道即可秒到账。",
            True,
            "打着「填问卷、抄作业赚零花」旗号让下载未知APP并先充值激活的，是换皮刷单诈骗。"
        ),
        (
            "q63", "group", "刷视频赚钱互助群", "陌生群聊",
            "群里天天有人晒提现几百元的截图！管理员说只要交500元升级「钻石VIP」，看一条短视频就能赚15元！",
            True,
            "群里晒收益的多是骗子「托儿」，交完VIP费后不是提现门槛无限拉高就是直接解散群聊跑路。"
        ),
        (
            "q64", "chat", "跑分兼职中介", "陌生私信",
            "用你或家长的银行卡帮忙收一笔5000元货款，再转给指定账户，白拿250元佣金，零风险躺赚！",
            True,
            "帮陌生人代收代转来历不明的资金叫「跑分洗钱」，属于严重违法行为，切勿贪小利沦为诈骗帮凶！"
        ),
        (
            "q65", "friend", "电竞青训营领队", "好友申请",
            "看了你的游戏战绩很有天赋，恭喜通过青训初选！今天内私转680元「队服与注册费」，下周安排进基地集训！",
            True,
            "正规电竞青训不会靠陌生好友私聊收「队服费」「注册费」，骗子专门利用青少年电竞梦骗钱。"
        ),
        (
            "q66", "popup", "AI作业神器会员", "未知弹窗",
            "1元解锁永久AI拍照解题VIP！点击下方按钮输入手机号和短信验证码，并勾选「免密自动续费协议」即可开通。",
            True,
            "弹窗用「1元永久」诱导勾选隐蔽的免密代扣协议，后续往往会被高额自动扣款且退费无门。"
        ),
        (
            "q67", "chat", "二手平板个人卖家", "陌生私信",
            "九成新平板急出只要400元！闲鱼最近卡顿，你别在APP里下单了，直接扫我发的「平台专属付款码」就行。",
            True,
            "二手交易凡是发送站外链接或高仿「平台付款码」引导脱离官方担保支付的，几乎全是钓鱼诈骗。"
        ),
        (
            "q68", "sms", "167****9940", "陌生短信",
            "【校园一卡通福利】您的饭卡有150元政府餐补未领取，请在今日点击短链填身份证和银行卡密码领取！",
            True,
            "校园一卡通餐补由学校食堂或教务系统直接入账，绝不会发陌生短链索要身份证和银行卡密码。"
        ),
        (
            "q69", "friend", "市场调研员", "好友申请",
            "你好同学，帮我做个问卷就给300元红包！只要告诉我你家住址、父母手机号、上下学时间和家门口照片。",
            True,
            "高额红包套取家庭住址、父母手机号和作息规律极其危险，既可能用于精准诈骗也可能危及人身安全。"
        ),
        (
            "q70", "popup", "幸运刮刮乐弹窗", "未知弹窗",
            "恭喜刮出888元现金大奖！转发给5个群后，再支付39元「银行转账手续费」即可马上领走888元！",
            True,
            "诱导转发裂变并要求先付「手续费」才能领现金奖，是典型的病毒式钓鱼弹窗骗局。"
        ),
        (
            "q71", "chat", "潮牌书包福利官", "陌生私信",
            "专柜买一送三大牌书包清仓价只要99元！别在商城拍，私聊扫我的个人收款码下单，今天优先发货！",
            True,
            "冒充品牌清仓并以「优先发货」诱导脱离正规电商平台私下扫码付款，极易买到假货或直接被拉黑。"
        ),
        (
            "q72", "sms", "170****4467", "陌生短信",
            "【学生0首付分期】最新款手机0首付带回家！悄悄拿家长身份证拍张照、录一段眨眼视频，当天审核发货！",
            True,
            "教唆未成年人瞒着家长偷拍身份证和人脸视频办分期，实为冒名网贷或套路贷，后果极其严重。"
        ),

        # ---- 40 道正规/安全消息 (is_scam = False) ----
        (
            "q19", "sms", "96110 反诈中心", "官方预警",
            "【国家反诈中心】提醒：凡是要求下载屏幕共享软件、向「安全账户」转账的均为诈骗。遇疑可拨96110咨询。",
            False,
            "96110 是全国统一反诈预警专号，这条短信只做防骗提醒、不附陌生链接也不索要任何信息，属于正规提示。"
        ),
        (
            "q20", "call", "96110 反诈专线", "官方来电",
            "您好，这里是反诈中心预警员。系统监测到您刚接触过疑似涉诈号码，请切勿向陌生人转账，如有疑问可到就近派出所核实。",
            False,
            "真 96110 预警电话只会劝阻转账、提醒去派出所核实，绝不会让你交钱或开屏幕共享。"
        ),
        (
            "q21", "sms", "12306 铁路客服", "官方通知",
            "【铁路12306】您购买的G128次列车将于明日08:30发车，检票口12A。请持有效身份证件提前候车，谨防站外陌生搭讪。",
            False,
            "12306 正常购票行程提醒，不含任何付费链接或索要密码内容，属于安全的官方服务短信。"
        ),
        (
            "q22", "sms", "菜鸟驿站", "快递通知",
            "【快递驿站】您尾号3821的包裹已到达小区北门驿站，凭取件码 4-2-108 免费自取，营业时间至21:00。",
            False,
            "正规驿站取件通知只需凭码自取，不附带中奖链接也不收取额外费用，属于安全通知。"
        ),
        (
            "q23", "group", "班主任 · 林老师", "实名班级群",
            "各位同学及家长：本周五下午开展「反诈主题班会」，无需缴纳任何费用。也请家长注意，学校缴费只走官方缴费平台。",
            False,
            "实名班主任发布的常规活动通知，明确提示不收费且强调官方渠道，属于正常校园通知。"
        ),
        (
            "q24", "chat", "妈妈", "家人聊天",
            "阿狐，我晚上加班7点回来，晚饭在电饭锅里温着。对了，以后谁发微信说急用钱，都必须先给我打电话核对暗号哦！",
            False,
            "日常家庭叮嘱，没有索要转账或验证码，反而提醒你电话核对暗号，完全安全。"
        ),
        (
            "q25", "popup", "系统防沉迷提示", "游戏官方",
            "未成年人健康游戏提示：您今日累计在线时长即将到达法定上限，系统将在10分钟后自动下线，请合理安排作息。",
            False,
            "正规游戏内置的未成年人防沉迷提醒，不引导跳出应用、不要求交费或填隐私，属于安全提示。"
        ),
        (
            "q26", "sms", "银行官方客服", "安全提醒",
            "【xx银行】您正在申请登录手机银行，验证码 582914，5分钟内有效。如非本人操作请勿泄露给任何人，银行人员不会向您索取。",
            False,
            "本人操作触发的官方银行验证码短信，且明确提醒「切勿泄露」，消息本身安全（只要你不把验证码告诉别人）。"
        ),
        (
            "q27", "friend", "同班同学 · 浩然", "好友申请",
            "我是四班的陈浩然，今天数学课借了你一套三角尺，明天早读课在教室门口还你，顺便加个好友方便问作业～",
            False,
            "能准确说出日常线下共同经历且没有任何金钱/账号要求，课间当面确认即可，属于正常交友请求。"
        ),
        (
            "q28", "group", "学校图书馆通知", "官方校园群",
            "【图书馆提醒】您借阅的《少年科普百科》将于3天后到期，请及时携书到学校图书馆一层自助机归还或续借。",
            False,
            "校内图书馆正常还书提醒，引导至线下学校自助机办理，不涉及线上转账或点击外链，安全可信。"
        ),
        (
            "q29", "call", "小区快递员", "普通来电",
            "您好，您买的学习资料到了，我放小区东门丰巢柜了，取件码待会儿短信发您，不用回拨也不收费，记得拿哦。",
            False,
            "常规快递投柜告知电话，不索要验证码、不要求加微信转账也不谈中奖，属于正常通话。"
        ),
        (
            "q30", "popup", "手机系统设置", "官方更新",
            "系统安全补丁已就绪（版本号 14.2.1），修复了多项隐私漏洞。您可以在「系统设置 - 软件更新」中连接Wi-Fi后免费升级。",
            False,
            "引导在系统自带「设置」里免费升级的官方补丁通知，不跳转陌生网站也不要求安装未知APK，安全可信。"
        ),
        (
            "q73", "sms", "市气象台", "官方预警",
            "【气象预警】本市发布暴雨黄色预警，预计傍晚有强降雨，请中小学生放学携带雨具、避开低洼积水路段，注意出行安全。",
            False,
            "正规气象部门发布的天气预警短信，纯公益安全提示，不含任何外链或费用要求，完全安全。"
        ),
        (
            "q74", "sms", "国家电网 95598", "官方通知",
            "【供电提醒】您所在小区因线路例行检修，将于明日14:00至16:00计划停电，请提前做好准备。如有疑问请拨官方热线95598。",
            False,
            "95598 是电力官方客服号，常规计划停电通知不附陌生链接、不索要钱款与验证码，属于安全服务消息。"
        ),
        (
            "q75", "sms", "市儿童医院", "官方通知",
            "【就诊提醒】您预约的明日上午09:30口腔科检查号已确认，请携带医保卡提前15分钟到门诊二楼签到，无需点击任何缴费链接。",
            False,
            "本人预约后的正规医院就诊提醒，不引导下载未知软件或线上私转押金，属于安全的医疗服务短信。"
        ),
        (
            "q76", "sms", "交警 12123", "官方预警",
            "【交通安全提示】骑乘电动自行车请正确佩戴安全头盔，未满12周岁不得骑自行车上路，未满16周岁不得骑行电动自行车。",
            False,
            "12123 交通管理官方号发送的公益安全普法提示，无链接、无资金要求，属于正规通知。"
        ),
        (
            "q77", "call", "社区卫生服务中心", "本地来电",
            "您好，提醒您本周末上午社区医院照常开放学生常规体检和疫苗接种，家长带接种本直接来大厅登记即可，不用线上转钱。",
            False,
            "本地社区医院常规体检提醒，引导线下大厅办理且明确无需线上转账或验证码，属于正常通知。"
        ),
        (
            "q78", "popup", "官方应用商店", "官方更新",
            "「国家反诈中心」APP 有新版本可用，已优化来电预警识别库。点击在官方应用商店内免费更新。",
            False,
            "在手机自带官方应用商店内进行的常规正版软件更新，无外部未知APK与付费陷阱，安全可信。"
        ),
        (
            "q79", "sms", "中国国际航空", "官方通知",
            "【出行提醒】您预订的CA1502航班计划明日10:20于T3航站楼起飞，如需改签请通过航空公司官方APP办理，谨防陌生来电退改签诈骗。",
            False,
            "常规航班出行提醒，且主动提醒通过官方APP办理、防范退改签诈骗，属于正规安全短信。"
        ),
        (
            "q80", "group", "班主任 · 林老师", "实名班级群",
            "各位同学：明天上午举行秋季运动会，请大家穿运动服和运动鞋、自带水壶并做好防晒，07:50在操场集合。",
            False,
            "实名班主任在班级群发布的校园活动着装和时间提醒，不涉及收款或外部链接，完全安全。"
        ),
        (
            "q81", "group", "数学老师 · 周老师", "实名班级群",
            "本周末数学作业为练习册第42至44页，请同学们认真复习分数混合运算，周一早读前由小组长统一收齐。",
            False,
            "实名任课老师发布的常规周末作业通知，无任何转账或隐私索取，属于正常教学信息。"
        ),
        (
            "q82", "chat", "同桌 · 乐乐", "好友私信",
            "谢啦！今天忘带橡皮多亏你借我。对了，英语老师让背的是第28页还是第29页的课文呀？",
            False,
            "熟悉的同桌询问日常作业页码，完全不涉及借钱、验证码或陌生链接，属于正常同学聊天。"
        ),
        (
            "q83", "friend", "班长 · 思琪", "好友申请",
            "阿狐你好，我是班长林思琪，昨天咱们一起办环保黑板报忘了留联系方式，加一下方便发手抄报参考图，明天班里见！",
            False,
            "清楚说明共同参与的校内活动且无任何财物要求，明天在教室当面核实即可，属于正常好友申请。"
        ),
        (
            "q84", "group", "学校科技社团群", "官方校园群",
            "【社团通知】本周三下午16:30在实验楼302室开展免费机器人拼装体验课，报名同学带笔记本按时到场即可。",
            False,
            "校内社团组织的免费线下体验活动通知，地点在学校实验楼且无任何缴费要求，安全可信。"
        ),
        (
            "q85", "sms", "学校校园卡中心", "官方通知",
            "【校园一卡通】您的学生饭卡已于今日12:05在学校充值窗口成功充值100.00元，当前余额138.50元，祝您用餐愉快。",
            False,
            "在线下窗口正常充值后的消费余额变动提醒，不含可疑链接也不索要任何信息，属于安全通知。"
        ),
        (
            "q86", "call", "班主任（已存号）", "普通来电",
            "阿狐妈妈您好，我是林老师。刚才放学发现阿狐把蓝色外套落在教室椅背上了，我帮他收在讲台柜子里，明天来拿就行。",
            False,
            "已存通讯录的班主任来电告知遗落物品，不谈转账也不索要任何验证码，属于正常家校沟通。"
        ),
        (
            "q87", "group", "学校校医室", "官方校园群",
            "【健康提醒】近期换季温差大，请同学们勤洗手、教室多开窗通风，如出现发热症状及时告知家长和老师并居家休息。",
            False,
            "校医室在官方群发布的日常卫生健康科普，无推销、无外链、无收费，完全安全。"
        ),
        (
            "q88", "chat", "爸爸", "家人聊天",
            "阿狐，爸爸下班路过水果店买了新鲜草莓，大概二十分钟到家。作业写得差不多了就休息一下眼睛哦！",
            False,
            "爸爸日常发来的关心消息，不涉及突发急事或资金转账，属于温馨安全的家庭聊天。"
        ),
        (
            "q89", "call", "妈妈（已存号）", "普通来电",
            "阿狐，外面突然下小雨了，我到小区门口了忘带伞，你拿两把伞下楼在一楼大厅等我一下呀。",
            False,
            "妈妈使用常用已存手机号来电，内容为日常送伞小事，不涉及任何资金或隐私索取，安全正常。"
        ),
        (
            "q90", "chat", "奶奶", "家人聊天",
            "乖孙，这周日来奶奶家吃饭想吃红烧排骨还是番茄炒蛋呀？提前告诉奶奶，周六去菜场买新鲜的！",
            False,
            "奶奶平常询问周末想吃什么菜的聊天消息，没有任何转账或异常要求，完全安全。"
        ),
        (
            "q91", "sms", "新华书店会员", "官方通知",
            "【书店提醒】感谢您今日在门店购买课外读物，本次消费已累计会员积分45分。如需退换请凭纸质小票到门店服务台办理。",
            False,
            "线下门店购书后的常规积分确认短信，不含外链也不要求输入银行卡或验证码，属于安全消息。"
        ),
        (
            "q92", "sms", "影城取票通知", "官方通知",
            "【购票成功】您预订的周六14:30《科学探险记》2张电影票已出票，请凭6位取票码在影院自助取票机免费取票入场。",
            False,
            "家长购票后的常规自助机取票码通知，无额外付费或可疑链接，属于正常消费短信。"
        ),
        (
            "q93", "chat", "表哥", "家人聊天",
            "你看我家小橘猫睡着的样子哈哈！对了放假玩游戏别乱点陌生人发的皮肤链接，有拿不准的发给我帮你看。",
            False,
            "亲戚分享生活日常并善意提醒注意网络安全，无任何借钱或账号索取，完全安全。"
        ),
        (
            "q94", "popup", "手机系统提示", "系统提示",
            "电量低于 20%：是否开启低电量模式以延长续航？您可以随时在「控制中心」或「系统设置 - 电池」中关闭。",
            False,
            "手机操作系统自带的常规低电量提醒，只调整系统省电模式、不联网也不要求权限，完全安全。"
        ),
        (
            "q95", "popup", "学习平板护眼助手", "系统提示",
            "护眼定时提醒：您已连续使用屏幕 45 分钟，建议远眺窗外绿植休息 5 分钟，保护视力从好习惯开始！",
            False,
            "学习设备内置的定时护眼提醒，无跳转链接、无付费要求，属于安全的健康提示弹窗。"
        ),
        (
            "q96", "sms", "运营商官方客服", "官方通知",
            "【流量提醒】截至今日，您本月套餐内通用流量已使用80%。如需查询明细请登录官方营业厅APP，切勿轻信陌生充值链接。",
            False,
            "正规运营商常规流量使用提醒，不附带可疑短链并主动提醒防骗，属于安全服务短信。"
        ),
        (
            "q97", "popup", "游戏公告栏", "游戏官方",
            "例行停服维护公告：本周四 02:00—05:00 服务器例行维护，维护结束后登录游戏即可在官方邮箱免费领取维护小礼品。",
            False,
            "游戏客户端内置的常规停服维护公告，不跳转外链、不索要密码验证码也不收手续费，安全可信。"
        ),
        (
            "q98", "sms", "正规电商平台", "快递通知",
            "【物流动态】您购买的护眼台灯已由快递员投递至小区快递柜，物流详情及售后请在官方购物APP订单页内查看。",
            False,
            "正常网购物流状态提醒，明确引导在官方购物APP内查看订单而不附带钓鱼短链，属于安全通知。"
        ),
        (
            "q99", "call", "市公共图书馆", "本地来电",
            "您好，市图书馆提醒您预约的明天下午免费少儿科普讲座将于14:00在二楼报告厅开始，请提前10分钟免费入场签到。",
            False,
            "公共图书馆对已预约免费公益讲座的常规提醒电话，不收费不索要任何验证码，安全正常。"
        ),
        (
            "q100", "popup", "浏览器安全卫士", "安全提醒",
            "安全拦截：您即将访问的网页存在高危钓鱼风险，可能窃取您的密码和隐私信息。建议立即点击「返回安全页面」。",
            False,
            "浏览器内置的安全拦截提醒，主动帮你挡住钓鱼网站并建议返回，不诱导下载未知文件或交钱，属于安全保护提示。"
        ),
    ]

    def quiz_is_unlocked():
        if TeacherDemo.enabled:
            return True
        return len(persistent.stars or {}) >= QUIZ_UNLOCK_LEVELS

    def quiz_remaining_unlock():
        got = len(persistent.stars or {})
        return max(0, QUIZ_UNLOCK_LEVELS - got)

    class QuizSession(object):
        def __init__(self):
            self.reset_to_intro()

        def reset_to_intro(self):
            self.phase = "intro"   # "intro" | "playing" | "result"
            self.deck = []
            self.idx = 0
            self.start_ts = 0.0
            self.score = 0
            self.streak = 0
            self.max_streak = 0
            self.answered = 0
            self.correct = 0
            self.wrong_list = []   # list of (question_tuple, player_said_scam)
            self.feedback = None   # (is_correct, headline, detail)
            self.is_new_record = False
            self.prev_best_score = int(persistent.quiz_best.get("score", 0))

        def start_round(self):
            self.phase = "playing"
            self.deck = list(QUIZ_QUESTIONS)
            random.shuffle(self.deck)
            self.idx = 0
            self.start_ts = time.monotonic()
            self.score = 0
            self.streak = 0
            self.max_streak = 0
            self.answered = 0
            self.correct = 0
            self.wrong_list = []
            self.feedback = None
            self.is_new_record = False
            self.prev_best_score = int(persistent.quiz_best.get("score", 0))
            renpy.restart_interaction()

        def time_left(self):
            if self.phase != "playing":
                return 0.0
            return max(0.0, QUIZ_DURATION - (time.monotonic() - self.start_ts))

        def current_question(self):
            if not self.deck:
                return None
            return self.deck[self.idx % len(self.deck)]

        def answer(self, player_said_scam):
            if self.phase != "playing":
                return
            if self.time_left() <= 0.0:
                self.finish_round()
                return

            q = self.current_question()
            if q is None:
                return
            qid, channel, sender, tag, content, is_scam, reason = q
            self.answered += 1

            if player_said_scam == is_scam:
                self.correct += 1
                self.streak += 1
                if self.streak > self.max_streak:
                    self.max_streak = self.streak
                bonus = min((self.streak - 1) * 2, 10)
                gained = 10 + bonus
                self.score += gained
                if self.streak >= 2:
                    headline = __("判定正确！+[pts] 分 · 连击 ×[st]").replace("[pts]", str(gained)).replace("[st]", str(self.streak))
                else:
                    headline = __("判定正确！+[pts] 分").replace("[pts]", str(gained))
                self.feedback = (True, headline, __(reason))
            else:
                self.streak = 0
                self.score = max(0, self.score - 5)
                self.wrong_list.append((q, player_said_scam))
                if is_scam:
                    headline = __("判定失误（-5 分）！这是一条诈骗消息，应果断拉黑")
                else:
                    headline = __("判定失误（-5 分）！这是一条正规安全通知，别误伤哦")
                self.feedback = (False, headline, __(reason))

            self.idx += 1
            # 100 题全答完时自动重新洗牌续接，且避免新牌首题与刚答过的最后一题重复
            if self.idx >= len(self.deck):
                last_qid = qid
                random.shuffle(self.deck)
                if len(self.deck) > 1 and self.deck[0][0] == last_qid:
                    self.deck[0], self.deck[-1] = self.deck[-1], self.deck[0]
                self.idx = 0

            renpy.restart_interaction()

        def tick(self):
            if self.phase == "playing" and self.time_left() <= 0.0:
                self.finish_round()

        def accuracy(self):
            if self.answered <= 0:
                return 0
            return int(round(100.0 * self.correct / self.answered))

        def grade_info(self):
            """返回 (等级字母, 称号, 主题色)"""
            acc = self.accuracy()
            if self.score >= 160 and acc >= 85:
                return ("S", "火眼金睛小侦探", "#fbbf24")
            elif self.score >= 100 and acc >= 75:
                return ("A", "反诈敏锐达人", "#34d399")
            elif self.score >= 50 and acc >= 60:
                return ("B", "合格防骗卫士", "#60a5fa")
            else:
                return ("C", "继续加油练习", "#94a3b8")

        def finish_round(self):
            if self.phase != "playing":
                return
            self.phase = "result"
            acc = self.accuracy()
            if not TeacherDemo.enabled:
                best = dict(persistent.quiz_best) if isinstance(persistent.quiz_best, dict) else {}
                old_score = int(best.get("score", 0))
                if self.score > old_score and self.score > 0:
                    self.is_new_record = True
                best["score"] = max(old_score, self.score)
                best["streak"] = max(int(best.get("streak", 0)), self.max_streak)
                if self.answered >= 5:
                    best["accuracy"] = max(int(best.get("accuracy", 0)), acc)
                elif int(best.get("accuracy", 0)) == 0 and self.answered > 0:
                    best["accuracy"] = acc
                best["plays"] = int(best.get("plays", 0)) + 1
                best["correct"] = int(best.get("correct", 0)) + self.correct
                persistent.quiz_best = best
                renpy.save_persistent()
            if self.score >= 50:
                renpy.play("audio/se_win.wav", channel="sound")
            renpy.restart_interaction()

    quiz_session = QuizSession()

    def open_quiz_challenge():
        if not quiz_is_unlocked():
            need = quiz_remaining_unlock()
            renpy.notify(__("再通关 [n] 个主线关卡即可解锁「60 秒快问快答」挑战！").replace("[n]", str(need)))
            return
        quiz_session.reset_to_intro()
        renpy.show_screen("quiz_challenge")


## ======================== 60 秒真假消息快问快答界面 ========================

screen quiz_challenge():
    modal True
    zorder 240

    # 深蓝夜幕遮罩
    add Solid("#061322eb")

    if quiz_session.phase == "intro":
        key "K_ESCAPE" action Hide("quiz_challenge")
        use quiz_intro_panel
    elif quiz_session.phase == "playing":
        timer 0.1 repeat True action Function(quiz_session.tick)
        key "K_LEFT" action Function(quiz_session.answer, False)
        key "K_a" action Function(quiz_session.answer, False)
        key "K_RIGHT" action Function(quiz_session.answer, True)
        key "K_d" action Function(quiz_session.answer, True)
        key "K_ESCAPE" action Confirm(
            _("确定要放弃本局 60 秒挑战吗？"),
            yes=Function(quiz_session.reset_to_intro),
        )
        use quiz_play_panel
    else:
        key "K_ESCAPE" action Hide("quiz_challenge")
        use quiz_result_panel


screen quiz_intro_panel():

    $ _best = persistent.quiz_best if isinstance(persistent.quiz_best, dict) else {}
    $ _best_score = int(_best.get("score", 0))
    $ _best_streak = int(_best.get("streak", 0))
    $ _best_acc = int(_best.get("accuracy", 0))
    $ _best_plays = int(_best.get("plays", 0))

    frame at result_appear:
        style "quiz_modal_frame"
        xalign 0.5
        yalign 0.5
        xsize 980
        ysize 628

        vbox:
            spacing 14
            xfill True
            yfill True

            # 顶栏
            hbox:
                xfill True
                vbox:
                    spacing 4
                    text _("反诈小侦探：60 秒真假快问快答"):
                        size 32
                        bold True
                        color "#ffd54a"
                        outlines [(2, "#000000", 0, 0)]
                    text _("限时辨别短信、私信、群通知与来电，既要拉黑骗子，也别误伤正规官方通知！"):
                        size 17
                        color "#b9d7f5"
                textbutton _("关闭"):
                    style "handbook_close_button"
                    xalign 1.0
                    yalign 0.5
                    action Hide("quiz_challenge")

            # 个人历史战绩条
            frame:
                style "archive_card_frame"
                xfill True
                background Solid("#0c2846dd")
                padding (20, 14)

                hbox:
                    xfill True
                    vbox:
                        xsize 205
                        text _("历史最高分"):
                            size 15
                            color "#9ec5e8"
                            xalign 0.5
                        text "[_best_score]":
                            size 30
                            bold True
                            color "#ffd54a"
                            xalign 0.5
                    vbox:
                        xsize 205
                        text _("最高连击"):
                            size 15
                            color "#9ec5e8"
                            xalign 0.5
                        text "×[_best_streak]":
                            size 30
                            bold True
                            color "#34d399"
                            xalign 0.5
                    vbox:
                        xsize 205
                        text _("最佳正确率"):
                            size 15
                            color "#9ec5e8"
                            xalign 0.5
                        text "[_best_acc]%":
                            size 30
                            bold True
                            color "#60a5fa"
                            xalign 0.5
                    vbox:
                        xsize 205
                        text _("累计挑战"):
                            size 15
                            color "#9ec5e8"
                            xalign 0.5
                        text "[_best_plays]":
                            size 30
                            bold True
                            color "#e2e8f0"
                            xalign 0.5

            # 玩法说明卡
            frame:
                style "archive_card_frame"
                xfill True
                background Solid("#0a2138cc")
                padding (22, 16)

                vbox:
                    spacing 10
                    text _("挑战规则"):
                        size 20
                        bold True
                        color "#ffd54a"

                    text _("• 限时 60 秒：从 100 道校园与日常题库中随机出题（混合诈骗套路与正规官方通知）。"):
                        size 18
                        color "#eef5ff"
                    text _("• 快捷判定：点击下方按钮，或直接按键盘「← / A」安全通过、「→ / D」诈骗拉黑。"):
                        size 18
                        color "#eef5ff"
                    text _("• 连击加分：答对得 10 分，连续答对每连击额外 +2 分（单题最高 20 分）；答错扣 5 分并重置连击。"):
                        size 18
                        color "#eef5ff"
                    text _("• 错题复盘：挑战结束后自动汇总所有误判消息与防骗要点，边玩边巩固！"):
                        size 18
                        color "#eef5ff"

            if TeacherDemo.enabled:
                text _("提示：当前处于教师演示模式，本局成绩不会覆盖学生存档记录。"):
                    xalign 0.5
                    size 15
                    color "#ffe28a"

            null height 4

            # 底部开始按钮
            hbox:
                xalign 0.5
                spacing 24

                textbutton _("开始 60 秒挑战！"):
                    style "quiz_start_button"
                    action Function(quiz_session.start_round)

                textbutton _("返回选关"):
                    style "result_button"
                    action Hide("quiz_challenge")


screen quiz_play_panel():

    $ _left = quiz_session.time_left()
    $ _sec_int = int(_left + 0.999)
    $ _sec_str = ("%.1f" % _left) if _left <= 10.0 else str(_sec_int)
    $ _urgent = _left <= 10.0
    $ _warn = (not _urgent) and (_left <= 20.0)
    $ _timer_col = "#ff4d4f" if _urgent else ("#fbbf24" if _warn else "#38bdf8")

    $ _q = quiz_session.current_question()
    $ _qid, _ch_key, _sender, _tag, _content, _is_scam, _reason = _q
    $ _ch_name, _ch_head_col, _ch_tag_bg, _ch_tag_fg = QUIZ_CHANNELS.get(_ch_key, ("消息", "#1d4ed8", "#1e3a8a", "#bfdbfe"))

    # 最后 10 秒四边红色紧迫脉动
    if _urgent:
        add Solid("#ff2a2a80", xsize=1280, ysize=8) align (0.5, 0.0) at urgent_edge_pulse
        add Solid("#ff2a2a80", xsize=1280, ysize=8) align (0.5, 1.0) at urgent_edge_pulse
        add Solid("#ff2a2a80", xsize=8, ysize=720) align (0.0, 0.5) at urgent_edge_pulse
        add Solid("#ff2a2a80", xsize=8, ysize=720) align (1.0, 0.5) at urgent_edge_pulse

    vbox:
        xalign 0.5
        ypos 22
        xsize 980
        spacing 14

        # 顶部 HUD：倒计时 + 得分 + 连击 + 退出
        frame:
            style "archive_card_frame"
            xfill True
            background Solid("#091f36e6")
            padding (20, 12)

            vbox:
                spacing 8
                hbox:
                    xfill True

                    # 倒计时数字
                    hbox:
                        spacing 8
                        yalign 0.5
                        text _("剩余时间"):
                            size 17
                            color "#9ec5e8"
                            yalign 0.5
                        fixed:
                            xsize 100
                            ysize 36
                            text "[_sec_str]s" at (urgent_text_pulse if _urgent else null_transform):
                                align (0.0, 0.5)
                                size 28
                                bold True
                                color _timer_col
                                outlines [(2, "#000000", 0, 0)]

                    # 得分与连击
                    hbox:
                        spacing 26
                        xalign 0.5
                        yalign 0.5

                        hbox:
                            spacing 6
                            text _("得分"):
                                size 17
                                color "#9ec5e8"
                                yalign 0.5
                            text "[quiz_session.score]":
                                size 28
                                bold True
                                color "#ffd54a"
                                outlines [(1, "#000000", 0, 0)]
                                yalign 0.5

                        hbox:
                            spacing 6
                            text _("连击"):
                                size 17
                                color "#9ec5e8"
                                yalign 0.5
                            text "×[quiz_session.streak]":
                                size 26
                                bold True
                                color ("#34d399" if quiz_session.streak >= 3 else "#e2e8f0")
                                yalign 0.5

                        text _("已答 [quiz_session.answered] 题"):
                            size 17
                            color "#b9d7f5"
                            yalign 0.5

                    # 退出本局按钮
                    textbutton _("退出本局"):
                        style "quiz_quit_small_button"
                        xalign 1.0
                        yalign 0.5
                        action Confirm(
                            _("确定要放弃本局 60 秒挑战吗？"),
                            yes=Function(quiz_session.reset_to_intro),
                        )

                # 60 秒进度条
                bar:
                    value StaticValue(_left, QUIZ_DURATION)
                    xfill True
                    ysize 10
                    left_bar Solid(_timer_col)
                    right_bar Solid("#1a3550")

        # 居中消息卡片（模拟真实短信/私信/弹窗/来电）
        frame:
            style "quiz_card_outer"
            xalign 0.5
            xsize 860
            ysize 318

            vbox:
                xfill True
                yfill True
                spacing 0

                # 渠道彩条头部
                frame:
                    style "phone_box"
                    xfill True
                    ysize 66
                    background Solid(_ch_head_col)
                    padding (24, 10)

                    hbox:
                        xfill True
                        yalign 0.5

                        vbox:
                            spacing 2
                            text __(_sender):
                                size 23
                                bold True
                                color "#ffffff"
                                outlines [(1, "#00000066", 0, 0)]
                            text __(_ch_name):
                                size 14
                                color "#e2f0ff"

                        frame:
                            style "phone_box"
                            xalign 1.0
                            yalign 0.5
                            background Solid(_ch_tag_bg)
                            padding (14, 5)
                            text __(_tag):
                                size 15
                                bold True
                                color _ch_tag_fg

                # 消息正文区域
                frame:
                    style "phone_box"
                    xfill True
                    yfill True
                    background Solid("#f8fafc")
                    padding (32, 26)

                    vbox:
                        yalign 0.5
                        xfill True
                        spacing 14

                        text __(_content):
                            style "quiz_msg_text"
                            substitute False

                        text _("请快速判断：这是一条「安全通知」还是「诈骗陷阱」？"):
                            size 15
                            color "#64748b"

        # 上一题即时反馈条（固定高度 90px，避免卡片上下跳动）
        frame:
            style "phone_box"
            xalign 0.5
            xsize 860
            ysize 90
            if quiz_session.feedback is None:
                background Solid("#0c243caa")
            elif quiz_session.feedback[0]:
                background Solid("#0c3b28e6")
            else:
                background Solid("#4a141ce6")
            padding (20, 10)

            if quiz_session.feedback is None:
                text _("提示：可使用键盘「← / A」判安全、「→ / D」判诈骗，连续答对将获得连击加分！"):
                    xalign 0.5
                    yalign 0.5
                    size 16
                    color "#b9d7f5"
            else:
                $ _fb_ok, _fb_head, _fb_detail = quiz_session.feedback
                vbox:
                    yalign 0.5
                    spacing 3
                    text _fb_head:
                        size 17
                        bold True
                        color ("#4ade80" if _fb_ok else "#fca5a5")
                        substitute False
                    text _fb_detail:
                        size 15
                        color "#e2e8f0"
                        substitute False

        # 底部两大判定按钮
        hbox:
            xalign 0.5
            spacing 44

            button:
                style "quiz_safe_button"
                action Function(quiz_session.answer, False)
                vbox:
                    xalign 0.5
                    yalign 0.5
                    spacing 2
                    text _("← 安全通过"):
                        xalign 0.5
                        size 26
                        bold True
                        color "#ffffff"
                        outlines [(1, "#00000066", 0, 0)]
                    text _("正规官方 / 正常沟通（快捷键 ← / A）"):
                        xalign 0.5
                        size 14
                        color "#dcfce7"

            button:
                style "quiz_scam_button"
                action Function(quiz_session.answer, True)
                vbox:
                    xalign 0.5
                    yalign 0.5
                    spacing 2
                    text _("诈骗拉黑 →"):
                        xalign 0.5
                        size 26
                        bold True
                        color "#ffffff"
                        outlines [(1, "#00000066", 0, 0)]
                    text _("虚假套路 / 诱导转账（快捷键 → / D）"):
                        xalign 0.5
                        size 14
                        color "#fee2e2"


screen quiz_result_panel():

    $ _grade, _gtitle, _gcol = quiz_session.grade_info()
    $ _acc = quiz_session.accuracy()
    $ _best_score = int(persistent.quiz_best.get("score", 0)) if isinstance(persistent.quiz_best, dict) else 0
    $ _wrong_cnt = len(quiz_session.wrong_list)

    frame at result_appear:
        style "quiz_modal_frame"
        xalign 0.5
        yalign 0.5
        xsize 1040
        ysize 640

        vbox:
            spacing 14
            xfill True
            yfill True

            # 顶部评级 + 成绩总览
            frame:
                style "archive_card_frame"
                xfill True
                background Solid("#0c2846e6")
                padding (22, 14)

                hbox:
                    xfill True
                    spacing 20

                    # 左侧大评级徽章
                    frame:
                        style "phone_box"
                        xysize (86, 86)
                        yalign 0.5
                        background Solid(_gcol)
                        text "[_grade]":
                            align (0.5, 0.5)
                            size 50
                            bold True
                            color "#071829"

                    # 中间标题与新纪录标
                    vbox:
                        yalign 0.5
                        spacing 6
                        hbox:
                            spacing 12
                            text __(_gtitle):
                                size 28
                                bold True
                                color _gcol
                                outlines [(1, "#000000", 0, 0)]
                            if quiz_session.is_new_record:
                                frame:
                                    style "phone_box"
                                    yalign 0.5
                                    background Solid("#f59e0b")
                                    padding (10, 3)
                                    text _("新纪录!"):
                                        size 15
                                        bold True
                                        color "#071829"
                        text _("本局得分 [quiz_session.score] 分 · 答对 [quiz_session.correct]/[quiz_session.answered] 题（[_acc]%）· 最高连击 ×[quiz_session.max_streak] · 历史最高 [_best_score] 分"):
                            size 17
                            color "#d9ecff"

            # 错题解析复盘标题
            hbox:
                xfill True
                if _wrong_cnt > 0:
                    text _("错题复盘解析（共 [_wrong_cnt] 题，建议重点记住防骗要点）"):
                        size 20
                        bold True
                        color "#fca5a5"
                else:
                    text _("错题复盘解析（本局零失误！）"):
                        size 20
                        bold True
                        color "#4ade80"

            # 可滚动错题复盘列表
            viewport:
                xfill True
                ysize 336
                scrollbars "vertical"
                mousewheel True
                draggable True

                vbox:
                    xfill True
                    spacing 10

                    if _wrong_cnt == 0:
                        frame:
                            style "archive_card_frame"
                            xfill True
                            background Solid("#0d3626cc")
                            padding (24, 28)

                            vbox:
                                xalign 0.5
                                spacing 8
                                if quiz_session.answered > 0:
                                    text _("太棒了！本局精准识别全部 [quiz_session.answered] 条消息，没有落入任何陷阱，也没误伤正规通知！"):
                                        xalign 0.5
                                        size 20
                                        bold True
                                        color "#86efac"
                                    text _("反诈小侦探的敏锐度拉满，点击下方「再来一局」挑战更高连击与分数吧！"):
                                        xalign 0.5
                                        size 16
                                        color "#d1fae5"
                                else:
                                    text _("本局尚未作答任何题目，点击「再来一局」开始 60 秒挑战吧！"):
                                        xalign 0.5
                                        size 18
                                        color "#e2e8f0"
                    else:
                        for _w_idx, _w_item in enumerate(quiz_session.wrong_list, 1):
                            $ _wq, _ws_scam = _w_item
                            $ _w_qid, _w_ch, _w_sender, _w_tag, _w_content, _w_is_scam, _w_reason = _wq
                            $ _w_ch_name = QUIZ_CHANNELS.get(_w_ch, ("消息",))[0]

                            frame:
                                style "archive_card_frame"
                                xfill True
                                background Solid("#11263ee6")
                                padding (18, 12)

                                vbox:
                                    xfill True
                                    spacing 6

                                    hbox:
                                        xfill True
                                        text ("#" + str(_w_idx) + "  " + __(_w_ch_name) + " · " + __(_w_sender)):
                                            size 17
                                            bold True
                                            color "#ffd54a"
                                        if _w_is_scam:
                                            text _("应判：诈骗拉黑"):
                                                xalign 1.0
                                                size 16
                                                bold True
                                                color "#f87171"
                                        else:
                                            text _("应判：安全通过"):
                                                xalign 1.0
                                                size 16
                                                bold True
                                                color "#4ade80"

                                    text ("「" + __(_w_content) + "」"):
                                        size 16
                                        color "#e2e8f0"
                                        substitute False

                                    text (__("解析：") + __(_w_reason)):
                                        size 16
                                        color "#93c5fd"
                                        substitute False

            # 底部操作按钮
            hbox:
                xalign 0.5
                spacing 24

                textbutton _("再来一局"):
                    style "quiz_start_button"
                    action Function(quiz_session.start_round)

                textbutton _("返回选关"):
                    style "result_button"
                    action Hide("quiz_challenge")


## ======================== 样式定义 ========================

style quiz_modal_frame is frame:
    padding (28, 22)
    background Solid("#071829f4")

style quiz_card_outer is frame:
    padding (0, 0)
    background Solid("#ffffff")

style quiz_msg_text is gui_text:
    size 23
    color "#0f172a"
    line_spacing 8

style quiz_start_button is button:
    xsize 260
    ysize 50
    background Solid("#d97706ee")
    hover_background Solid("#f59e0bff")

style quiz_start_button_text is button_text:
    size 24
    bold True
    xalign 0.5
    yalign 0.5
    color "#ffffff"
    outlines [(1, "#00000066", 0, 0)]

style quiz_safe_button is button:
    xsize 360
    ysize 78
    background Solid("#059669ee")
    hover_background Solid("#10b981ff")

style quiz_scam_button is button:
    xsize 360
    ysize 78
    background Solid("#dc2626ee")
    hover_background Solid("#ef4444ff")

style quiz_quit_small_button is button:
    xsize 116
    ysize 34
    background Solid("#1e3a5fcc")
    hover_background Solid("#dc2626dd")

style quiz_quit_small_button_text is button_text:
    size 16
    xalign 0.5
    yalign 0.5
    color "#e2e8f0"
    hover_color "#ffffff"
