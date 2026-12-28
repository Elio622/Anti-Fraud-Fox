# game/ch02.rpy
#
# 关卡2：短视频点赞关注返利诈骗

define l2_tip = "点赞返利都是坑，先给甜头再垫付，网络兼职先交钱，直接拉黑找爸妈！"


label ch2:

    # === 前置剧情 ===
    scene l2_bedroom with scene_fade
    n "周末午后两点，居民楼里的普通家庭卧室。阳光透过半拉的蓝白格子窗帘斜照进来，在地板上投出条状光斑。"
    n "书桌上摊着刚写完的英语作业本、半块卡通橡皮、一杯喝了一半的橙汁，桌边靠着阿狐的双肩书包。房间里安安静静，只有窗外偶尔传来几声蝉鸣。"
    n "阿狐写完作业，后背靠在椅背上伸了个懒腰，随手拿过桌上的手机刷起了短视频，整个人松弛放松，没什么防备心。"

    scene l2_video with scene_dissolve
    n "指尖漫不经心地滑动手机屏幕，短视频画面快速切换。突然，一条亮黄色封面的视频弹了出来，上面用粗体白字标着「学生专属！零门槛兼职，点赞关注轻松赚零花钱」。"
    think laugh "还有这种兼职？不用出门，点点赞就能赚钱？刚好想攒钱买新出的文具套装。"
    n "视频里反复念着「无押金、无门槛、做完就结、专门给学生做的」，结尾弹出一行字幕：想接单的同学，直接私信客服领任务。"

    # === 第一处选择 ===
    menu:
        "点进私信，主动问客服怎么接单赚钱":
            jump ch2_msg
        "截图保存视频，发给妈妈问问是否靠谱":
            jump ch2_ask_mom
        "直接划走视频，天上不会掉馅饼，肯定是骗人的":
            jump ch2_skip


# ============ 分支1-1：私信客服 · 进入第二处选择 ============
label ch2_msg:
    scene l2_msg with scene_dissolve
    n "阿狐依旧坐在卧室书桌前，手机竖放在作业本上，屏幕亮着聊天界面，阳光落在手机边框上。"
    n "阿狐点进私信按钮，发了一句「怎么接单赚钱？」。不到五秒，一个头像是穿校服的学姐、昵称叫「兼职小助手 - 桐桐」的账号就秒回了消息。"
    fraud laugh "同学你好呀！我们是正规的短视频任务平台，专门给初中生、高中生提供兼职，只要给指定视频点赞、关注，一条就能赚 2 块钱，满 5 块马上就能提现到微信，没有任何门槛！"
    scene l2_forward_req with scene_dissolve
    n "客服很快发过来三条短视频链接，让阿狐依次点赞关注，截图发回去就能结算。"
    scene l2_forward with scene_dissolve
    n "阿狐飞快划动屏幕做完任务，把截图发过去，对方立刻转了 6 块钱。"
    scene l2_transfer with scene_dissolve
    n "阿狐点开提现页面，钱真的马上就到了微信余额里。"
    think laugh "这么简单，还能马上提现，应该不是骗人的吧。"
    fraud laugh "同学，基础任务赚得少！现在开通高级任务权限，一单能赚 20 到 50 块，每天花十几分钟，一周就能攒好几百零花钱！只要先垫付 38 块钱激活费，激活之后马上全额退给你，还能优先接高价单！"

    menu:
        "马上转账 38 元，赶紧解锁高佣金任务":
            jump ch2_pay
        "心里没底，截图找班主任老师问问是不是真的":
            jump ch2_ask_teacher
        "有点怀疑，先不转钱，明确拒绝垫付":
            jump ch2_refuse


# ============ 分支1-2：发妈妈求证 · 二星 ============
label ch2_ask_mom:
    scene l2_mom_phone with scene_dissolve
    n "阿狐拿不准真假，把视频和文案截图发给了在客厅做家务的妈妈。"
    n "没两分钟，妈妈擦着手推开卧室门走了进来，眉头微微皱着，表情很认真。"
    mom serious "孩子，这种点赞赚钱的都是诈骗套路，上周社区反诈宣传栏刚贴过，学校也应该讲过吧。先给你几块钱当甜头，后面肯定会让你先垫钱，最后直接把你拉黑，专门骗你们这些想赚零花钱的学生。"
    mc confused "可是它说不用交钱、零门槛啊？"
    mom serious "骗子就是抓你们想轻松赚钱的心理，先给点小好处勾着你。咱们不贪这点小钱，先把对方拉黑，别跟他们联系。"

    scene l2_block with scene_dissolve
    n "阿狐听完半信半疑地拉黑了客服账号，但心里还惦记着「轻松赚钱」的事。"
    scene l2_mom_explain with scene_dissolve
    n "当天晚饭过后，妈妈特意翻出社区发的反诈宣传手册，翻到「刷单返利诈骗」那一页指给阿狐看——上面的案例和今天遇到的一模一样，骗子都是先用小额任务骗信任，再找理由让受害人垫钱。"
    think serious "原来真的是骗子啊，还好我没接着做。"
    mom normal "以后再看到这种「动动手指就赚钱」的，直接划走，拿不准就问家长和老师。"

    police laugh "你虽然一开始对兼职动了心，但懂得主动求助家长，在反诈宣传的佐证下彻底认清骗局。拿不准就求助长辈，是最靠谱的反诈方式！"
    police laugh "想明白了就好。记住这句顺口溜——「[l2_tip]」"

    $ clear_chapter(2, 2)
    $ quick_menu = False
    $ record_ending(2, "ch2_ask_mom")
    call screen level_clear(2, 2, l2_tip)
    $ quick_menu = True
    jump after_level_clear


# ============ 分支1-3：直接划走 · 三星 ============
label ch2_skip:
    scene l2_skip with scene_dissolve
    n "阿狐扫了一眼视频封面，没多停留，手指一滑就刷走了视频，继续看自己感兴趣的科普内容。"
    think serious "哪有这么轻松就能赚钱的事，一看就是骗人的，还是老老实实看视频吧。"

    police laugh "你从一开始就识破了诈骗噱头，全程没有接触骗局，反诈意识非常强，从源头守住了财产安全！"
    police laugh "满分！这句顺口溜，比兼职攻略管用——「[l2_tip]」"

    $ clear_chapter(2, 3)
    $ quick_menu = False
    $ record_ending(2, "ch2_skip")
    call screen level_clear(2, 3, l2_tip)
    $ quick_menu = True
    jump after_level_clear


# ============ 分支2-1：转账垫付 · 被骗 → 第三处选择 ============
label ch2_pay:
    scene l2_pay with scene_dissolve
    n "阿狐满脑子都是高价单的收益，想都没想就点开转账界面，指尖停在「确认支付」按钮上，屏幕蓝光映着他有点兴奋的脸。"
    n "阿狐付了 38 块钱。可转账刚显示成功，再发消息就弹出红色感叹号。"

    scene l2_blocked with shock_flash
    with vpunch
    n "阿狐刷新页面才发现自己已经被拉黑了，所有任务链接也都点不开了。他一下子慌了，手指反复点着屏幕，身子往前探着，眼眶都有点红了。"
    mc worried "怎么回事？怎么把我拉黑了？我的钱怎么办啊？"
    n "阿狐试了好几次重新加好友，都没有回应，确认自己被骗了。他瘫坐在椅子上，手机倒扣在作业本上，心里又慌又后悔，不知所措。"

    menu:
        "自认倒霉，删掉所有记录，瞒着家人不敢说":
            jump ch2_hide
        "马上告诉爸爸妈妈，在家长陪同下去派出所报警":
            jump ch2_report
        "先告诉班主任老师，问问老师该怎么办":
            jump ch2_tell_teacher


# ============ 分支2-2：找班主任 · 二星 ============
label ch2_ask_teacher:
    scene l2_teacher_call with scene_dissolve
    n "阿狐犹豫着拿不定主意，把聊天记录截图发给了班主任。老师很快打来了语音电话，语气严肃又着急。"
    teacher serious "这是典型的刷单返利诈骗！咱们上周班会课刚讲过，凡是点赞关注做任务、让你先垫钱的，全是骗子！前面给你的几块钱就是钓鱼的诱饵。"
    think serious "原来是这样啊，还好我没转钱，差点就上当了！"
    teacher serious "马上把对方拉黑删掉，以后再看到这种轻松赚钱的兼职，千万别信，拿不准就问老师和家长。"

    scene l2_block with scene_dissolve
    n "阿狐立刻拉黑了客服，删掉了所有相关链接。"

    police laugh "你在即将转账前及时求助老师，成功止损，掌握了基础的反诈辨别方法！"
    police laugh "想明白了就好。记住这句顺口溜——「[l2_tip]」"

    $ clear_chapter(2, 2)
    $ quick_menu = False
    $ record_ending(2, "ch2_ask_teacher")
    call screen level_clear(2, 2, l2_tip)
    $ quick_menu = True
    jump after_level_clear


# ============ 分支2-3：拒绝垫付 · 三星 ============
label ch2_refuse:
    scene l2_refuse with scene_dissolve
    n "阿狐皱着眉盯着手机，手指在屏幕上来回划，迟迟没点转账。看着「垫付 38 元」几个字，心里开始打鼓，意识到先交钱肯定有问题，果断回复了对方。"
    mc serious "我不解锁高级任务，也不会垫付任何钱，以后别发了。"
    scene l2_retain with scene_dissolve
    n "发完消息，客服并没有罢休，一连发了好多条消息游说：一会儿说激活费可以降到 18 元，一会儿发别人赚了几百块的截图，一会儿又说「仅限今天的福利，错过就没了」。"
    think serious "越是催我交钱，越说明是骗局，绝对不能上钩。"
    scene l2_block with scene_dissolve
    n "阿狐始终没有动摇，见对方一直骚扰，直接一键拉黑了客服，删掉了所有任务链接。"

    police laugh "你在已经拿到小额返利的情况下，依然能识破垫付陷阱，顶住诱惑果断终止任务，反诈判断十分精准，牢牢守住了自己的财产安全！"
    police laugh "满分！这句顺口溜，比兼职攻略管用——「[l2_tip]」"

    $ clear_chapter(2, 3)
    $ quick_menu = False
    $ record_ending(2, "ch2_refuse")
    call screen level_clear(2, 3, l2_tip)
    $ quick_menu = True
    jump after_level_clear


# ============ 分支3-1：隐瞒家人 · 失败 ============
label ch2_hide:
    scene l2_delete with scene_dissolve
    n "阿狐默默把手机按黑，低着头抠着作业本的边角，房间里安静得能听见时钟滴答响。"
    n "他害怕被爸妈批评，也觉得说出去很丢人，手忙脚乱地删掉了所有聊天记录、转账记录，把短视频 APP 藏进了文件夹最深处，假装这件事从来没发生过。"
    n "可接下来的几天，阿狐一直心里发慌，上课都忍不住走神，看到手机就想起被骗的事，学校走廊贴的反诈海报，他每次都绕着走，不敢多看。"
    scene l2_mom_comfort with scene_dissolve
    n "过了一周实在憋得难受，他才趁着吃饭的时候，小声跟妈妈说了实话。"
    mom normal "孩子，被骗了要第一时间说，藏着掖着不仅找不回钱，还容易憋出心事。"

    police serious "你因贪小便宜落入骗局，造成了财产损失，还选择隐瞒逃避。被骗不可怕，可怕的是不敢说、不会维权。记住：第一时间告诉家长老师，拨打 110 或 96110！"
    police serious "这堂课不便宜，换成一句顺口溜记住它——「[l2_tip]」"

    $ quick_menu = False
    $ record_ending(2, "ch2_hide")
    call screen level_fail(2, l2_tip)
    $ quick_menu = True
    if _return == "retry":
        $ _history_list = []
        jump ch2
    else:
        jump select_level


# ============ 分支3-2：告知父母报警 · 一星（被骗但处置正确）============
label ch2_report:
    scene l2_mom_comfort with scene_dissolve
    n "阿狐深吸一口气，低着头找到妈妈，小声承认了自己被骗的事，把聊天记录和转账凭证都拿给妈妈看。"
    mc sad "妈，我错了，我信了网上的兼职，被骗了 38 块钱。"
    mom normal "知道错了就行，钱不多没关系，吃一堑长一智。咱们现在就去派出所报警，把证据交给警察叔叔，也能帮着抓骗子。"

    scene l2_police_station with scene_dissolve
    n "妈妈陪着阿狐到辖区派出所，反诈民警接待了他们，认真做了记录，还详细给阿狐讲了这类诈骗的常见套路。"
    police serious "同学，你遇到的就是典型的短视频点赞返利诈骗，专门针对你们中小学生。你能主动告诉家长、来报警，做得很对。以后记住，凡是让你先交钱的网络兼职，全是诈骗。"
    n "过了两周，班主任在班会上说，警方打掉了一个这类诈骗的小团伙，就是用「点赞赚零花钱」的名义骗学生的钱。"
    think serious "虽然损失了零花钱，但知道骗子被抓了，我报警是有意义的。"

    police laugh "你不慎落入骗局造成财产损失，但能主动告知家长、及时报警维权，既配合了警方工作，也彻底认清了诈骗套路，学会了正确的处理方式！"
    police serious "这堂课不便宜，换成一句顺口溜记住它——「[l2_tip]」"

    $ clear_chapter(2, 1)
    $ quick_menu = False
    $ record_ending(2, "ch2_report")
    call screen level_clear(2, 1, l2_tip)
    $ quick_menu = True
    jump after_level_clear


# ============ 分支3-3：告诉班主任 · 一星（被骗但处置正确）============
label ch2_tell_teacher:
    scene l2_voice_teacher with scene_dissolve
    n "阿狐慌了神，不知道该怎么办，第一时间给班主任发了语音，声音还有点发颤。"
    n "老师很快打回电话，先安抚了他的情绪，让他别着急，然后叮嘱他保留好所有聊天记录和转账截图，千万别删。"
    teacher serious "别慌，先保留好所有聊天记录和转账截图，千万别删。老师这就联系你妈妈，咱们一起处理。"

    n "当天晚上，班主任特意给阿狐妈妈打了电话，说明了情况。第二天周末，妈妈陪着阿狐去派出所报了警。"
    n "周一上学，老师专门在班级里提了这件事，没有说出阿狐的名字，只是再次提醒全班同学，绝对不能相信点赞返利的兼职，遇到问题一定要找家长和老师。"
    think normal "虽然被骗了钱，但因为老师的帮助，我很快就稳住了情绪，也记住了这次教训。"

    police serious "你被骗后没有独自慌乱，而是主动求助老师，在师长的指导下正确处理了问题。虽然有财产损失，但学会了遇到问题及时求助的正确方式！"
    police serious "这堂课不便宜，换成一句顺口溜记住它——「[l2_tip]」"

    $ clear_chapter(2, 1)
    $ quick_menu = False
    $ record_ending(2, "ch2_tell_teacher")
    call screen level_clear(2, 1, l2_tip)
    $ quick_menu = True
    jump after_level_clear
