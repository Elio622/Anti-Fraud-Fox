# game/phone_ui.rpy
#
# 纯代码实现的沉浸式「模拟手机来电 / 微信聊天」界面组件
# 复用现有透明立绘头像，零新增图片依赖，支持中英文实时切换。


## ======================== 动画定义 ========================

transform phone_slide_in:
    alpha 0.0
    yoffset 36
    parallel:
        linear 0.22 alpha 1.0
    parallel:
        easeout 0.28 yoffset 0

transform phone_incoming_bezel:
    alpha 0.0
    yoffset 36
    xoffset 0
    parallel:
        linear 0.22 alpha 1.0
    parallel:
        easeout 0.28 yoffset 0
    block:
        linear 0.05 xoffset -3
        linear 0.05 xoffset 3
        linear 0.05 xoffset -2
        linear 0.05 xoffset 2
        linear 0.05 xoffset 0
        pause 0.75
        repeat

transform phone_pulse_btn:
    block:
        ease 0.55 zoom 1.04
        ease 0.55 zoom 1.0
        repeat

transform phone_blink:
    alpha 1.0
    block:
        ease 0.65 alpha 0.45
        ease 0.65 alpha 1.0
        repeat

transform phone_msg_pop:
    on show:
        alpha 0.0
        yoffset 8
        parallel:
            linear 0.16 alpha 1.0
        parallel:
            easeout 0.18 yoffset 0


## ======================== 辅助函数 ========================

init python:
    def phone_call_theme(call_type):
        """根据来电类型返回 (顶部标签文本, 主题色, 副色)"""
        themes = {
            "warning": (_("陌生来电 · 注意核实"), "#ff4d4f", "#3a1518"),
            "video": (_("视频通话邀请"), "#2a9df4", "#102a45"),
            "qq": (_("QQ 语音通话"), "#12b7f5", "#0d2b3e"),
            "safe": (_("通讯录已存号码 · 安全回拨"), "#07c160", "#0e3322"),
            "voice": (_("语音来电"), "#07c160", "#0e3322"),
        }
        return themes.get(call_type, themes["voice"])

    def phone_sys(text):
        return {"kind": "sys", "text": text}

    def phone_left(text, sender="", avatar=None):
        return {"kind": "left", "text": text, "sender": sender, "avatar": avatar}

    def phone_right(text):
        return {"kind": "right", "text": text}

    def phone_card(title, body, sender="", avatar=None, accent="#e53935", tag="通知卡片"):
        return {
            "kind": "card",
            "title": title,
            "body": body,
            "sender": sender,
            "avatar": avatar,
            "accent": accent,
            "tag": tag,
        }

    def phone_blocked(text, notice="消息已发出，但被对方拒收了。"):
        return {"kind": "blocked", "text": text, "notice": notice}


## ======================== 1. 模拟手机来电/拨出界面 ========================

screen phone_call(
    caller,
    number="",
    call_type="voice",
    avatar=None,
    outgoing=False,
    time_str="18:30",
    allow_reject=False
):
    modal True
    zorder 120

    $ _badge_text, _accent, _badge_bg = phone_call_theme(call_type)

    add Solid("#000000a8")

    if not allow_reject or outgoing:
        key "dismiss" action Return("accept")

    frame at (phone_slide_in if outgoing else phone_incoming_bezel):
        style "phone_bezel"
        xysize (396, 650)

        frame:
            style "empty"
            xfill True
            yfill True
            background Solid("#0f1722")
            padding (18, 12)

            vbox:
                xfill True
                yfill True
                spacing 0

                # 顶部状态栏
                hbox:
                    xfill True
                    ysize 28
                    text time_str:
                        size 14
                        bold True
                        color "#cbd5e1"
                        yalign 0.5
                    text "5G  92%":
                        size 14
                        color "#94a3b8"
                        xalign 1.0
                        yalign 0.5

                null height 18

                # 来电类型标签条
                frame:
                    style "phone_box"
                    xalign 0.5
                    padding (16, 6)
                    background Solid(_badge_bg)
                    text __(_badge_text):
                        size 15
                        bold True
                        color _accent
                        xalign 0.5

                null height 34

                # 头像框
                frame:
                    style "empty"
                    xalign 0.5
                    xysize (146, 146)
                    padding (4, 4)
                    background Solid(_accent)

                    frame:
                        style "empty"
                        xfill True
                        yfill True
                        background Solid("#1e293b")
                        if avatar:
                            add Transform(avatar, fit="contain", xsize=126, ysize=126):
                                align (0.5, 0.5)
                        else:
                            text "?":
                                align (0.5, 0.5)
                                size 64
                                bold True
                                color "#94a3b8"

                null height 24

                # 联系人名称
                text __(caller):
                    xalign 0.5
                    text_align 0.5
                    size 30
                    bold True
                    color "#ffffff"

                null height 8

                # 号码/备注说明
                if number:
                    text __(number):
                        xalign 0.5
                        text_align 0.5
                        size 16
                        color "#94a3b8"

                null height 24

                # 呼叫状态提示
                if outgoing:
                    text _("正在接通对方……") at phone_blink:
                        xalign 0.5
                        size 18
                        color "#4ade80"
                elif call_type == "video":
                    text _("邀请你进行视频通话……") at phone_blink:
                        xalign 0.5
                        size 18
                        color "#7cc4ff"
                else:
                    text _("来电响铃中……") at phone_blink:
                        xalign 0.5
                        size 18
                        color "#e2e8f0"

                null height 10

                # 底部按钮区
                fixed:
                    xfill True
                    yfill True

                    vbox:
                        xalign 0.5
                        yalign 0.88
                        spacing 14

                        if allow_reject and not outgoing:
                            hbox:
                                xalign 0.5
                                spacing 24

                                textbutton _("挂断"):
                                    style "phone_call_reject_btn"
                                    action Return("reject")

                                textbutton _("接听") at phone_pulse_btn:
                                    style "phone_call_accept_btn"
                                    action Return("accept")
                        elif outgoing:
                            textbutton _("已接通 · 开始核实") at phone_pulse_btn:
                                style "phone_call_accept_btn"
                                xsize 248
                                action Return("accept")
                        else:
                            textbutton (_("接听视频") if call_type == "video" else _("接听来电")) at phone_pulse_btn:
                                style "phone_call_accept_btn"
                                xsize 228
                                action Return("accept")

                            text _("点击接听进入对话"):
                                xalign 0.5
                                size 14
                                color "#64748b"


## ======================== 2. 模拟微信/私信聊天界面 ========================

screen phone_chat(title, messages, subtitle="", time_str="10:00"):
    modal True
    zorder 120

    default _shown = 1
    $ _total = len(messages)
    $ _all_done = (_shown >= _total)

    if not _all_done:
        timer 0.65 repeat True action SetScreenVariable("_shown", min(_total, _shown + 1))

    key "dismiss" action (Return() if _all_done else SetScreenVariable("_shown", _total))

    add Solid("#000000a8")

    frame at phone_slide_in:
        style "phone_bezel"
        xysize (480, 668)

        frame:
            style "empty"
            xfill True
            yfill True
            background Solid("#ededed")
            padding (0, 0)

            vbox:
                xfill True
                yfill True
                spacing 0

                # 顶部状态栏 + 微信标题栏
                frame:
                    style "phone_box"
                    xfill True
                    background Solid("#e5e5e5")
                    padding (16, 8)

                    vbox:
                        xfill True
                        spacing 6

                        hbox:
                            xfill True
                            text time_str:
                                size 13
                                bold True
                                color "#222222"
                            text "5G  92%":
                                size 13
                                color "#444444"
                                xalign 1.0

                        hbox:
                            xfill True
                            text "<":
                                size 20
                                bold True
                                color "#222222"
                                yalign 0.5
                            vbox:
                                xalign 0.5
                                spacing 1
                                text __(title):
                                    xalign 0.5
                                    size 19
                                    bold True
                                    color "#111111"
                                if subtitle:
                                    text __(subtitle):
                                        xalign 0.5
                                        size 12
                                        color "#666666"
                            text "···":
                                size 18
                                bold True
                                color "#222222"
                                xalign 1.0
                                yalign 0.5

                add Solid("#d4d4d4", xsize=464, ysize=1)

                # 可滚动聊天气泡区（直接放 vbox，避免无 yfit 的 frame 被 viewport 撑成 4096px）
                viewport:
                    scrollbars "vertical"
                    mousewheel True
                    draggable True
                    yinitial 1.0
                    xsize 464
                    ysize 492
                    vscrollbar_unscrollable "hide"
                    vscrollbar_xsize 6
                    vscrollbar_base_bar Solid("#e2e2e2")
                    vscrollbar_thumb Solid("#bdbdbd")

                    vbox:
                        xsize 436
                        xpos 14
                        spacing 12

                        null height 4

                        for idx in range(min(_shown, _total)):
                            $ _m = messages[idx]
                            $ _k = _m["kind"]

                            if _k == "sys":
                                frame at phone_msg_pop:
                                    style "phone_box"
                                    xalign 0.5
                                    padding (12, 4)
                                    background Solid("#d9d9d9")
                                    text __(_m["text"]):
                                        size 13
                                        color "#555555"
                                        text_align 0.5

                            elif _k == "left":
                                hbox at phone_msg_pop:
                                    spacing 10
                                    xalign 0.0

                                    frame:
                                        style "empty"
                                        xysize (42, 42)
                                        background Solid("#cbd5e1")
                                        if _m["avatar"]:
                                            add Transform(_m["avatar"], fit="contain", xsize=38, ysize=38):
                                                align (0.5, 0.5)
                                        else:
                                            text "?":
                                                align (0.5, 0.5)
                                                size 22
                                                bold True
                                                color "#475569"

                                    vbox:
                                        spacing 3
                                        if _m["sender"]:
                                            text __(_m["sender"]):
                                                size 13
                                                color "#666666"
                                        frame:
                                            style "phone_box"
                                            xmaximum 315
                                            padding (12, 9)
                                            background Solid("#ffffff")
                                            text __(_m["text"]):
                                                style "phone_chat_text"
                                                color "#191919"

                            elif _k == "card":
                                hbox at phone_msg_pop:
                                    spacing 10
                                    xalign 0.0

                                    frame:
                                        style "empty"
                                        xysize (42, 42)
                                        background Solid("#cbd5e1")
                                        if _m["avatar"]:
                                            add Transform(_m["avatar"], fit="contain", xsize=38, ysize=38):
                                                align (0.5, 0.5)
                                        else:
                                            text "!":
                                                align (0.5, 0.5)
                                                size 22
                                                bold True
                                                color _m["accent"]

                                    vbox:
                                        spacing 3
                                        if _m["sender"]:
                                            text __(_m["sender"]):
                                                size 13
                                                color "#666666"
                                        frame:
                                            style "phone_box"
                                            xsize 312
                                            padding (0, 0)
                                            background Solid("#ffffff")
                                            vbox:
                                                xfill True
                                                spacing 0
                                                frame:
                                                    style "phone_box"
                                                    xfill True
                                                    padding (12, 6)
                                                    background Solid(_m["accent"])
                                                    text __(_m["tag"]):
                                                        size 13
                                                        bold True
                                                        color "#ffffff"
                                                frame:
                                                    style "phone_box"
                                                    xfill True
                                                    padding (12, 9)
                                                    vbox:
                                                        xfill True
                                                        spacing 5
                                                        text __(_m["title"]):
                                                            size 16
                                                            bold True
                                                            color "#111111"
                                                        text __(_m["body"]):
                                                            style "phone_chat_card_body"
                                                            color "#4b5563"

                            elif _k == "right":
                                hbox at phone_msg_pop:
                                    spacing 10
                                    xalign 1.0

                                    frame:
                                        style "phone_box"
                                        xmaximum 315
                                        padding (12, 9)
                                        background Solid("#95ec69")
                                        text __(_m["text"]):
                                            style "phone_chat_text"
                                            color "#111111"

                                    frame:
                                        style "empty"
                                        xysize (42, 42)
                                        background Solid("#fef3c7")
                                        add Transform("images/mc_normal.webp", fit="contain", xsize=38, ysize=38):
                                            align (0.5, 0.5)

                            elif _k == "blocked":
                                vbox at phone_msg_pop:
                                    xfill True
                                    spacing 8

                                    hbox:
                                        spacing 8
                                        xalign 1.0

                                        frame:
                                            style "empty"
                                            xysize (24, 24)
                                            yalign 0.5
                                            background Solid("#fa5151")
                                            text "!":
                                                align (0.5, 0.5)
                                                size 16
                                                bold True
                                                color "#ffffff"

                                        frame:
                                            style "phone_box"
                                            xmaximum 285
                                            padding (12, 9)
                                            background Solid("#95ec69")
                                            text __(_m["text"]):
                                                style "phone_chat_text"
                                                color "#111111"

                                        frame:
                                            style "empty"
                                            xysize (42, 42)
                                            background Solid("#fef3c7")
                                            add Transform("images/mc_normal.webp", fit="contain", xsize=38, ysize=38):
                                                align (0.5, 0.5)

                                    if _m["notice"]:
                                        frame:
                                            style "phone_box"
                                            xalign 0.5
                                            padding (12, 4)
                                            background Solid("#d9d9d9")
                                            text __(_m["notice"]):
                                                size 13
                                                color "#b91c1c"
                                                text_align 0.5

                        null height 8

                add Solid("#d4d4d4", xsize=464, ysize=1)

                # 底部操作栏
                frame:
                    style "empty"
                    xfill True
                    yfill True
                    background Solid("#f7f7f7")
                    padding (14, 10)

                    hbox:
                        xfill True
                        yalign 0.5
                        spacing 12

                        frame:
                            style "empty"
                            xsize 286
                            ysize 38
                            padding (12, 6)
                            background Solid("#ffffff")
                            text (_("查看完消息后点击右侧继续") if _all_done else _("正在接收消息……")):
                                size 14
                                color "#9ca3af"
                                yalign 0.5

                        if _all_done:
                            textbutton _("继续剧情"):
                                style "phone_chat_next_btn"
                                action Return()
                        else:
                            textbutton _("全部显示"):
                                style "phone_chat_skip_btn"
                                action SetScreenVariable("_shown", _total)


## ======================== 样式定义 ========================

style phone_bezel is empty:
    align (0.5, 0.5)
    padding (8, 8)
    background Solid("#1e293b")

style phone_box is empty:
    xfit True
    yfit True

style phone_call_accept_btn is button:
    xsize 144
    ysize 52
    xalign 0.5
    background Solid("#07c160")
    hover_background Solid("#09d96c")

style phone_call_accept_btn_text is button_text:
    size 22
    bold True
    xalign 0.5
    color "#ffffff"

style phone_call_reject_btn is button:
    xsize 144
    ysize 52
    xalign 0.5
    background Solid("#fa5151")
    hover_background Solid("#ff6b6b")

style phone_call_reject_btn_text is button_text:
    size 22
    bold True
    xalign 0.5
    color "#ffffff"

style phone_chat_text is gui_text:
    size 16
    line_spacing 3

style phone_chat_card_body is gui_text:
    size 14
    line_spacing 2

style phone_chat_next_btn is button:
    xsize 138
    ysize 38
    background Solid("#07c160")
    hover_background Solid("#09d96c")

style phone_chat_next_btn_text is button_text:
    size 16
    bold True
    xalign 0.5
    color "#ffffff"

style phone_chat_skip_btn is button:
    xsize 138
    ysize 38
    background Solid("#64748b")
    hover_background Solid("#475569")

style phone_chat_skip_btn_text is button_text:
    size 16
    bold True
    xalign 0.5
    color "#ffffff"
