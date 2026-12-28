# game/script.rpy
#
# 《反诈狐》核心脚本：角色、图像、进度、路由。

## 加载界面（等待界面）
label splashscreen:
    scene black
    show bg title with fade
    $ renpy.pause(2.0)
    return


## 角色定义（白字 + 黑描边，仿 ForbiddenClaims 风格）
define mc = Character("阿狐", who_color="#ffffff", who_outlines=[(2, "#000000", 0, 0)], image="mc")
define think = Character("阿狐", who_color="#ffffff", who_outlines=[(2, "#000000", 0, 0)], image="mc", what_prefix="（", what_suffix="）")
define fraud = Character("客服", who_color="#ffffff", who_outlines=[(2, "#000000", 0, 0)], image="fraud")
define mom = Character("妈妈", who_color="#ffffff", who_outlines=[(2, "#000000", 0, 0)], image="mom")
define dad = Character("爸爸", who_color="#ffffff", who_outlines=[(2, "#000000", 0, 0)], image="dad")
define teacher = Character("老师", who_color="#ffffff", who_outlines=[(2, "#000000", 0, 0)], image="teacher")
define police = Character("反诈警察", who_color="#ffffff", who_outlines=[(2, "#000000", 0, 0)], image="police")
define n = Character(None)


## 背景与全屏图像（统一缩放到 1280×720 虚拟分辨率）
## 注意：这里必须显式缩放。Ren'Py 不会把大于虚拟分辨率的图片自动缩小，
## 未缩放的图会按 1:1 绘制并裁掉超出舞台的部分。
image bg title = Transform("images/title.webp", xsize=1280, ysize=720)
image bg clear1 = Transform("images/clear1.webp", xsize=1280, ysize=720)
image bg clear2 = Transform("images/clear2.webp", xsize=1280, ysize=720)
image bg clear3 = Transform("images/clear3.webp", xsize=1280, ysize=720)
image bg fail = Transform("images/fail.webp", xsize=1280, ysize=720)

## 日常场景背景：源图为 2560×1440（2 倍图），需要缩放到 1280×720 才能看到完整房间。
## 图名用下划线（bg_bedroom / bg_living），因为 ch04/09/10/13/14/15 写的是
## `scene bg_bedroom`；Ren'Py 里 `bg bedroom` 与 `bg_bedroom` 是两个不同的图名，
## 写成空格不会覆盖 images/ 目录自动注册的那一份。
image bg_bedroom = Transform("images/bg_bedroom.webp", xsize=1280, ysize=720)
image bg_living = Transform("images/bg_living.webp", xsize=1280, ysize=720)

## 关卡1 剧情插图 / 手机界面
image l1_find_mom = Transform("images/l1_find_mom.webp", xsize=1280, ysize=720)
image l1_bedroom_play = Transform("images/l1_bedroom_play.webp", xsize=1280, ysize=720)
image l1_bedroom_deceived = Transform("images/l1_bedroom_deceived.webp", xsize=1280, ysize=720)
image l1_block = Transform("images/l1_block.webp", xsize=1280, ysize=720)
image l1_submit_fail = Transform("images/l1_submit_fail.webp", xsize=1280, ysize=720)
image l1_final = Transform("images/l1_final.png", xsize=1280, ysize=720)
image l1_msg = Transform("images/l1_msg.webp", xsize=1280, ysize=720)
image l1_deceived = Transform("images/l1_deceived.webp", xsize=1280, ysize=720)
image l1_police = Transform("images/l1_police.webp", xsize=1280, ysize=720)
image l1_claim = Transform("images/l1_claim.webp", xsize=1280, ysize=720)
image l1_chat = Transform("images/l1_chat.webp", xsize=1280, ysize=720)
image l1_restore = Transform("images/l1_restore.webp", xsize=1280, ysize=720)
image l1_mom_comfort = Transform("images/l1_mom_comfort.webp", xsize=1280, ysize=720)

## 关卡2 剧情插图 / 手机界面
image l2_bedroom = Transform("images/l2_bedroom.webp", xsize=1280, ysize=720)
image l2_video = Transform("images/l2_video.webp", xsize=1280, ysize=720)
image l2_msg = Transform("images/l2_msg.webp", xsize=1280, ysize=720)
image l2_skip = Transform("images/l2_skip.webp", xsize=1280, ysize=720)
image l2_mom_phone = Transform("images/l2_mom_phone.webp", xsize=1280, ysize=720)
image l2_mom_explain = Transform("images/l2_mom_explain.webp", xsize=1280, ysize=720)
image l2_mom_comfort = Transform("images/l1_mom_comfort.webp", xsize=1280, ysize=720)
image l2_transfer = Transform("images/l2_transfer.webp", xsize=1280, ysize=720)
image l2_pay = Transform("images/l2_pay.webp", xsize=1280, ysize=720)
image l2_blocked = Transform("images/l2_blocked.webp", xsize=1280, ysize=720)
image l2_block = Transform("images/l2_block.webp", xsize=1280, ysize=720)
image l2_teacher_call = Transform("images/l2_teacher_call.webp", xsize=1280, ysize=720)
image l2_refuse = Transform("images/l2_refuse.webp", xsize=1280, ysize=720)
image l2_retain = Transform("images/l2_retain.webp", xsize=1280, ysize=720)
image l2_delete = Transform("images/l2_delete.webp", xsize=1280, ysize=720)
image l2_police_station = Transform("images/l2_police_station.webp", xsize=1280, ysize=720)
image l2_voice_teacher = Transform("images/l2_voice_teacher.webp", xsize=1280, ysize=720)
image l2_forward = Transform("images/l2_forward.webp", xsize=1280, ysize=720)
image l2_forward_req = Transform("images/l2_forward_req.webp", xsize=1280, ysize=720)

## 关卡3 剧情插图（冒充同学诈骗）
image l3_chat_msg = Transform("images/l3_chat_msg.webp", xsize=1280, ysize=720)
image l3_rabbit_800 = Transform("images/l3_rabbit_800.webp", xsize=1280, ysize=720)
image l3_payment_confirm = Transform("images/l3_payment_confirm.webp", xsize=1280, ysize=720)
image l3_payment_confirm_100 = Transform("images/l3_payment_confirm_100.webp", xsize=1280, ysize=720)
image l3_phone_verify = Transform("images/l3_phone_verify.webp", xsize=1280, ysize=720)
image l3_video_refused = Transform("images/l3_video_refused.webp", xsize=1280, ysize=720)
image l3_blocked_account = Transform("images/l3_blocked_account.webp", xsize=1280, ysize=720)
image l3_final_summary = Transform("images/l3_final_summary.webp", xsize=1280, ysize=720)
image rabbit_full_normal = Transform("images/rabbit_full_normal.png", xsize=1280, ysize=720)
image rabbit_full_cute = Transform("images/rabbit_full_cute.png", xsize=1280, ysize=720)

## 这两张源图是 1672×941（非 1280×720），同样必须显式缩放，
## 否则会按 1:1 绘制并裁掉约 23% 的画面（左右各切一块）。
image l3_rabbit_borrow = Transform("images/l3_rabbit_borrow.webp", xsize=1280, ysize=720)
image l3_rabbit_qrcode = Transform("images/l3_rabbit_qrcode.webp", xsize=1280, ysize=720)

## 关卡5 剧情分镜
image l5_homework = Transform("images/l5_00_homework.webp", xsize=1280, ysize=720)
image l5_refund_message = Transform("images/l5_01_refund_message.webp", xsize=1280, ysize=720)
image l5_ask_mom = Transform("images/l5_02_ask_mom.webp", xsize=1280, ysize=720)
image l5_fake_group = Transform("images/l5_03_fake_group.webp", xsize=1280, ysize=720)
image l5_app_request = Transform("images/l5_04_app_request.webp", xsize=1280, ysize=720)
image l5_show_evidence = Transform("images/l5_05_show_evidence.webp", xsize=1280, ysize=720)
image l5_refuse_app = Transform("images/l5_06_refuse_app.webp", xsize=1280, ysize=720)
image l5_register = Transform("images/l5_07_register.webp", xsize=1280, ysize=720)
image l5_unfreeze_500 = Transform("images/l5_08_unfreeze_500.webp", xsize=1280, ysize=720)
image l5_mom_help = Transform("images/l5_09_mom_help.webp", xsize=1280, ysize=720)
image l5_small_reward = Transform("images/l5_10_small_reward.webp", xsize=1280, ysize=720)
image l5_task_3000 = Transform("images/l5_11_task_3000.webp", xsize=1280, ysize=720)
image l5_stop_payment = Transform("images/l5_12_stop_payment.webp", xsize=1280, ysize=720)
image l5_payment_trap = Transform("images/l5_13_payment_trap.webp", xsize=1280, ysize=720)
image l5_contact_lost = Transform("images/l5_14_contact_lost.webp", xsize=1280, ysize=720)
image l5_mom_comfort = Transform("images/l5_15_mom_comfort.webp", xsize=1280, ysize=720)

## 关卡6 剧情分镜
image l6_anniversary_night = Transform("images/l6_01_anniversary_night.webp", xsize=1280, ysize=720)
image l6_fake_giveaway = Transform("images/l6_02_fake_giveaway.webp", xsize=1280, ysize=720)
image l6_exit_and_report = Transform("images/l6_03_exit_and_report.webp", xsize=1280, ysize=720)
image l6_question_qr = Transform("images/l6_04_question_qr.webp", xsize=1280, ysize=720)
image l6_fake_proof = Transform("images/l6_05_fake_proof.webp", xsize=1280, ysize=720)
image l6_identity_request = Transform("images/l6_06_identity_request.webp", xsize=1280, ysize=720)
image l6_ask_mom = Transform("images/l6_07_ask_mom.webp", xsize=1280, ysize=720)
image l6_refuse_identity = Transform("images/l6_08_refuse_identity.webp", xsize=1280, ysize=720)
image l6_submit_information = Transform("images/l6_09_submit_information.webp", xsize=1280, ysize=720)
image l6_authentication_fee = Transform("images/l6_10_authentication_fee.webp", xsize=1280, ysize=720)
image l6_enter_lottery_group = Transform("images/l6_11_enter_lottery_group.webp", xsize=1280, ysize=720)
image l6_fake_winner = Transform("images/l6_12_fake_winner.webp", xsize=1280, ysize=720)
image l6_stop_before_payment = Transform("images/l6_13_stop_before_payment.webp", xsize=1280, ysize=720)
image l6_customs_fee_trap = Transform("images/l6_14_customs_fee_trap.webp", xsize=1280, ysize=720)
image l6_blocked_after_payments = Transform("images/l6_15_blocked_after_payments.webp", xsize=1280, ysize=720)
image l6_mom_comfort = Transform("images/l6_16_mom_comfort.webp", xsize=1280, ysize=720)

image l7_bedroom = Transform("images/l7_00_bedroom.webp", xsize=1280, ysize=720)
image l7_buyer_ad = Transform("images/l7_01_ad.webp", xsize=1280, ysize=720)
image l7_report_ad = Transform("images/l7_02_report.webp", xsize=1280, ysize=720)
image l7_phish_link = Transform("images/l7_03_phishlink.webp", xsize=1280, ysize=720)
image l7_ask_dad = Transform("images/l7_04_ask_dad.webp", xsize=1280, ysize=720)
image l7_dupe_hacked = Transform("images/l7_05_dupe_hacked.webp", xsize=1280, ysize=720)
image l7_freeze_50 = Transform("images/l7_06_freeze50.webp", xsize=1280, ysize=720)
image l7_valuation_520 = Transform("images/l7_07_valuation.webp", xsize=1280, ysize=720)
image l7_frozen_500 = Transform("images/l7_08_frozen500.webp", xsize=1280, ysize=720)
image l7_thaw_30 = Transform("images/l7_09_thaw30.webp", xsize=1280, ysize=720)
image l7_fees_800 = Transform("images/l7_10_fees.webp", xsize=1280, ysize=720)
image l7_hacked = Transform("images/l7_11_hacked.webp", xsize=1280, ysize=720)
image l7_dad_comfort = Transform("images/l7_12_dad_comfort.webp", xsize=1280, ysize=720)

image l8_bedroom = Transform("images/l8_00_bedroom.webp", xsize=1280, ysize=720)
image l8_shop = Transform("images/l8_01_shop.webp", xsize=1280, ysize=720)
image l8_report = Transform("images/l8_02_report.webp", xsize=1280, ysize=720)
image l8_goodreviews = Transform("images/l8_03_goodreviews.webp", xsize=1280, ysize=720)
image l8_ask_mom = Transform("images/l8_04_ask_mom.webp", xsize=1280, ysize=720)
image l8_transfer50 = Transform("images/l8_05_transfer50.webp", xsize=1280, ysize=720)
image l8_fullpayment = Transform("images/l8_06_fullpayment.webp", xsize=1280, ysize=720)
image l8_activate = Transform("images/l8_07_activate.webp", xsize=1280, ysize=720)
image l8_partial100 = Transform("images/l8_08_partial100.webp", xsize=1280, ysize=720)
image l8_fees650 = Transform("images/l8_09_fees650.webp", xsize=1280, ysize=720)
image l8_blocked = Transform("images/l8_10_blocked.webp", xsize=1280, ysize=720)

## 关卡15 剧情插图（终局五幕）
## 源图约 1.78:1 与 1.79:1，缩放到 1280×720 后形变在 1% 以内，肉眼不可见。
image l15_01_morning = Transform("images/l15_01_morning.webp", xsize=1280, ysize=720)
image l15_02_double = Transform("images/l15_02_double.webp", xsize=1280, ysize=720)
image l15_03_video = Transform("images/l15_03_video.webp", xsize=1280, ysize=720)

## 96110 番外关专属场景插图
image l_96110_console = Transform("images/l_96110_console.webp", xsize=1280, ysize=720)
image l_96110_alert = Transform("images/l_96110_alert.webp", xsize=1280, ysize=720)
image l_96110_clear = Transform("images/l_96110_clear.webp", xsize=1280, ysize=720)


## 角色立绘 ATL 微动画（坐标为缩放前基准，经 side_portrait zoom=0.255 后屏显幅度仅 ±2~9px，绝不遮挡文字）
transform portrait_normal:
    subpixel True
    alpha 0.75
    yoffset 24
    parallel:
        linear 0.14 alpha 1.0
    parallel:
        easeout 0.18 yoffset 0
    block:
        ease 1.7 yoffset -8
        ease 1.7 yoffset 0
        repeat

transform portrait_laugh:
    subpixel True
    alpha 0.75
    yoffset 16
    parallel:
        linear 0.12 alpha 1.0
    parallel:
        easeout 0.12 yoffset -32
        easein 0.12 yoffset 0
        easeout 0.10 yoffset -16
        easein 0.10 yoffset 0
    block:
        ease 0.75 yoffset -12
        ease 0.75 yoffset 0
        repeat

transform portrait_serious:
    subpixel True
    alpha 0.75
    yoffset 22
    zoom 0.97
    parallel:
        linear 0.12 alpha 1.0
    parallel:
        easeout 0.14 yoffset -6 zoom 1.03
        easein 0.12 yoffset 0 zoom 1.0

transform portrait_worried:
    subpixel True
    alpha 0.75
    yoffset 14
    parallel:
        linear 0.14 alpha 1.0
    parallel:
        easeout 0.14 yoffset 0
    block:
        linear 0.05 xoffset -10
        linear 0.05 xoffset 10
        linear 0.05 xoffset -6
        linear 0.05 xoffset 6
        linear 0.05 xoffset 0
        pause 1.35
        repeat

transform portrait_sad:
    subpixel True
    alpha 0.75
    yoffset -8
    parallel:
        linear 0.18 alpha 1.0
    parallel:
        ease 0.35 yoffset 16
    block:
        ease 1.9 yoffset 22
        ease 1.9 yoffset 16
        repeat

transform portrait_confused:
    subpixel True
    rotate_pad False
    alpha 0.75
    rotate 0.0
    yoffset 16
    parallel:
        linear 0.14 alpha 1.0
    parallel:
        easeout 0.16 yoffset 0
    ease 0.22 rotate -3.5
    block:
        ease 1.6 rotate -1.5
        ease 1.6 rotate -3.5
        repeat

transform portrait_suspicious:
    subpixel True
    alpha 0.75
    xoffset -8
    yoffset 10
    parallel:
        linear 0.14 alpha 1.0
    parallel:
        easeout 0.22 xoffset 10 yoffset -6
        ease 0.18 xoffset 6 yoffset -4


## 角色立绘（共用 side 标签，show 时自动替换上一个角色）
## 主角小狐狸「阿狐」的表情立绘（已抠透明底）
image side mc = At("images/mc_normal.webp", portrait_normal)
image side mc normal = At("images/mc_normal.webp", portrait_normal)
image side mc serious = At("images/mc_serious.webp", portrait_serious)
image side mc laugh = At("images/mc_laugh.webp", portrait_laugh)
image side mc worried = At("images/mc_worried.webp", portrait_worried)
image side mc sad = At("images/mc_sad.webp", portrait_sad)
image side mc confused = At("images/mc_confused.webp", portrait_confused)

## 其他角色的表情立绘（已抠透明底）
## 客服（浣熊诈骗犯）
image side fraud = At("images/fraud_normal.webp", portrait_normal)
image side fraud normal = At("images/fraud_normal.webp", portrait_normal)
image side fraud serious = At("images/fraud_serious.webp", portrait_serious)
image side fraud laugh = At("images/fraud_laugh.webp", portrait_laugh)
image side fraud worried = At("images/fraud_worried.webp", portrait_worried)
image side fraud sad = At("images/fraud_sad.webp", portrait_sad)
image side fraud suspicious = At("images/fraud_suspicious.webp", portrait_suspicious)

## 妈妈（小狐狸母亲）
image side mom = At("images/mom_normal.webp", portrait_normal)
image side mom normal = At("images/mom_normal.webp", portrait_normal)
image side mom serious = At("images/mom_serious.webp", portrait_serious)
image side mom laugh = At("images/mom_laugh.webp", portrait_laugh)
image side mom worried = At("images/mom_worried.webp", portrait_worried)
image side mom sad = At("images/mom_sad.webp", portrait_sad)
image side mom confused = At("images/mom_confused.webp", portrait_confused)

## 爸爸（小狐狸父亲）
image side dad = At("images/dad_normal.webp", portrait_normal)
image side dad normal = At("images/dad_normal.webp", portrait_normal)
image side dad serious = At("images/dad_serious.webp", portrait_serious)
image side dad laugh = At("images/dad_laugh.webp", portrait_laugh)
image side dad worried = At("images/dad_worried.webp", portrait_worried)
image side dad sad = At("images/dad_sad.webp", portrait_sad)
image side dad confused = At("images/dad_confused.webp", portrait_confused)

## 老师（猫头鹰老师）
## 翅膀展开较宽（原图 2175px），zoom 0.84 时屏显约 155px、右缘 x≈255，仍压住名字框（x=240 起）并逼近正文左界 268；
## 再降至 zoom 0.70：屏显约 129px、右缘 x≈229，完全让出名字框与对话正文（正文左界 x=268）。
image side teacher = At(Transform("images/teacher_normal.webp", zoom=0.70), portrait_normal)
image side teacher normal = At(Transform("images/teacher_normal.webp", zoom=0.70), portrait_normal)
image side teacher serious = At(Transform("images/teacher_serious.webp", zoom=0.70), portrait_serious)
image side teacher laugh = At(Transform("images/teacher_laugh.webp", zoom=0.70), portrait_laugh)
image side teacher worried = At(Transform("images/teacher_worried.webp", zoom=0.70), portrait_worried)
image side teacher sad = At(Transform("images/teacher_sad.webp", zoom=0.70), portrait_sad)
image side teacher suspicious = At(Transform("images/teacher_suspicious.webp", zoom=0.70), portrait_suspicious)

## 反诈警察（狗狗警长）
image side police = At("images/police_normal.webp", portrait_normal)
image side police normal = At("images/police_normal.webp", portrait_normal)
image side police serious = At("images/police_serious.webp", portrait_serious)
image side police laugh = At("images/police_laugh.webp", portrait_laugh)
image side police sad = At("images/police_sad.webp", portrait_sad)
image side police suspicious = At("images/police_suspicious.webp", portrait_suspicious)
image side police confused = At("images/police_confused.webp", portrait_confused)

## 小兔（阿狐的同学，ch03 冒充同学案受害人）
## 小兔耳朵展开特别宽（原图 2265px），附加 zoom 0.81 缩小屏显宽度，
## 使其右缘不超过对话文本左界（x=268），避免遮挡文字。
image side rabbit = At(Transform("images/rabbit_normal.webp", zoom=0.81), portrait_normal)
image side rabbit normal = At(Transform("images/rabbit_normal.webp", zoom=0.81), portrait_normal)
image side rabbit serious = At(Transform("images/rabbit_serious.webp", zoom=0.81), portrait_serious)
image side rabbit laugh = At(Transform("images/rabbit_laugh.webp", zoom=0.81), portrait_laugh)
image side rabbit worried = At(Transform("images/rabbit_worried.webp", zoom=0.81), portrait_worried)
image side rabbit sad = At(Transform("images/rabbit_sad.webp", zoom=0.81), portrait_sad)
image side rabbit suspicious = At(Transform("images/rabbit_suspicious.webp", zoom=0.81), portrait_suspicious)
image side rabbit confused = At(Transform("images/rabbit_confused.webp", zoom=0.81), portrait_confused)

## 周叔叔（梅花鹿家长，96110 番外关警情三求助人）
## 鹿耳展开略宽（595px），附加 zoom 0.88 后右缘 x≈233，完整避开名字框（x=240）与正文左界（x=268）。
image side uncle = At(Transform("images/uncle_normal.webp", zoom=0.88), portrait_normal)
image side uncle normal = At(Transform("images/uncle_normal.webp", zoom=0.88), portrait_normal)
image side uncle worried = At(Transform("images/uncle_worried.webp", zoom=0.88), portrait_worried)
image side uncle laugh = At(Transform("images/uncle_laugh.webp", zoom=0.88), portrait_laugh)


## 对话框左侧立绘（缩小、底部对齐）
transform side_portrait:
    xalign 0.0
    yalign 1.0
    xoffset 100
    yoffset -40
    zoom 0.255


## 剧情转场与演出效果（自动受设置页「转场」开关控制）
define scene_dissolve = Dissolve(0.35)
define scene_fade = Fade(0.25, 0.1, 0.35)
define shock_flash = Fade(0.08, 0.04, 0.3, color="#b31b1b")


## 关卡名称（选关界面用）
init python:
    CHAPTER_NAMES = [
        "免费皮肤", "点赞返利", "冒充同学", "快递中奖",
        "网课退费", "粉丝福利", "租号卖号", "虚假网购",
        "冒充公检法", "私密照勒索", "刷单垫资", "校园贷",
        "虚假中奖", "AI换脸冒充", "终极试炼",
    ]


## 进度（持久化）
init python:
    if persistent.unlocked is None:
        persistent.unlocked = 1
    else:
        persistent.unlocked = min(max(int(persistent.unlocked), 1), len(CHAPTER_NAMES))
    if persistent.stars is None:
        persistent.stars = {}
    # 早期版本为 5 星制，旧存档可能存了 5 星；统一把星级修正到 3 星以内
    persistent.stars = {k: min(v, 3) for k, v in dict(persistent.stars).items()}
    if persistent.bonus_96110_stars is None:
        persistent.bonus_96110_stars = 0


## 通关记录函数：通关本关并记录最佳星级
init python:
    import time

    class TeacherDemo:
        enabled = False
        _click_times = []

    def toggle_teacher_demo():
        TeacherDemo.enabled = not TeacherDemo.enabled
        if TeacherDemo.enabled:
            renpy.notify(_("已开启演示模式：全部 15 关已开放（不改写存档）"))
        else:
            renpy.notify(_("已关闭演示模式"))
        renpy.restart_interaction()

    def on_about_version_click():
        now = time.time()
        TeacherDemo._click_times = [t for t in TeacherDemo._click_times if now - t < 3.0]
        TeacherDemo._click_times.append(now)
        if len(TeacherDemo._click_times) >= 5:
            TeacherDemo._click_times = []
            toggle_teacher_demo()

    def reset_progress():
        persistent.unlocked = 1
        persistent.stars = {}
        persistent.endings = {}
        persistent.badges = []
        persistent.streak_3star = 0
        persistent.player_name = ""
        persistent.quiz_best = {
            "score": 0,
            "streak": 0,
            "accuracy": 0,
            "plays": 0,
            "correct": 0,
        }
        persistent.bonus_96110_stars = 0
        TeacherDemo.enabled = False
        renpy.save_persistent()
        renpy.notify(_("进度已重置"))
        renpy.restart_interaction()

    def clear_chapter(ch, stars):
        if TeacherDemo.enabled:
            return
        max_ch = len(CHAPTER_NAMES)
        if persistent.unlocked <= ch and ch < max_ch:
            persistent.unlocked = ch + 1
        d = dict(persistent.stars)
        key = str(ch)
        if stars > d.get(key, 0):
            d[key] = stars
        persistent.stars = d
        if stars >= 3:
            persistent.streak_3star = (persistent.streak_3star or 0) + 1
        else:
            persistent.streak_3star = 0
        check_badges(notify=True)

    def total_stars():
        return sum(min(int(v), 3) for v in persistent.stars.values())

    def get_chapter_tip(ch):
        return globals().get("l%d_tip" % ch, "")

    def unlocked_tip_count():
        if TeacherDemo.enabled:
            return len(CHAPTER_NAMES)
        return sum(1 for i in range(1, len(CHAPTER_NAMES) + 1) if str(i) in persistent.stars)

    def bonus_96110_cleared_count():
        return sum(1 for i in range(1, len(CHAPTER_NAMES) + 1) if str(i) in (persistent.stars or {}))

    def bonus_96110_unlocked():
        if TeacherDemo.enabled:
            return True
        return bonus_96110_cleared_count() >= len(CHAPTER_NAMES)

    def clear_bonus_96110(stars):
        if TeacherDemo.enabled:
            return
        cur = int(persistent.bonus_96110_stars or 0)
        if stars > cur:
            persistent.bonus_96110_stars = min(int(stars), 3)
            renpy.save_persistent()


## 倒计时施压抉择（试点：第 9、14、15 关高压节点）
init python:
    class TimedChoice:
        total = 0.0
        timeout_label = None

    def set_timed_choice(seconds, timeout_label):
        TimedChoice.total = float(seconds)
        TimedChoice.timeout_label = timeout_label

    def clear_timed_choice():
        TimedChoice.total = 0.0
        TimedChoice.timeout_label = None


## 游戏入口：进入选关
label start:
    jump select_level


label select_level:
    $ clear_timed_choice()
    if renpy.music.get_playing() != "audio/bgm_title.mp3":
        play music "audio/bgm_title.mp3" fadein 1.0 fadeout 1.0
    $ quick_menu = False
    window hide
    $ _level = renpy.call_screen("level_select")
    $ quick_menu = True
    if _level is None:
        return
    # 进入新关卡前清空对话历史，避免上一关的对话残留到下一关（重试同理）
    $ _history_list = []
    if _level == "bonus_96110":
        jump ch_96110
    jump expression "ch%d" % _level


## 通关结算页路由：支持「下一关 / 再玩一次 / 返回选关」
label after_level_clear:
    if isinstance(_return, tuple):
        $ _act, _ch = _return
        if _act == "next" and _ch < len(CHAPTER_NAMES):
            $ _history_list = []
            jump expression "ch%d" % (_ch + 1)
        elif _act == "retry":
            $ _history_list = []
            jump expression "ch%d" % _ch
    jump select_level
