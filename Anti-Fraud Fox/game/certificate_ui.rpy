# game/certificate_ui.rpy
#
# 「防诈能力五维雷达图 & 反诈小卫士结业证书」
# 100% 纯代码矢量绘制五边形雷达图，支持自定义学生姓名与一键保存纪念截图，全双语适配。

init python:
    import math
    import datetime

    if persistent.player_name is None:
        persistent.player_name = ""

    ## 五大防诈能力维度：(维度名, 对应3个关卡编号, 主题色)
    ## 全 15 关精准均分，每维满分 9 ★
    RADAR_DIMENSIONS = [
        ("游戏社交",   (1, 6, 7),   "#60a5fa"),
        ("兼职消费",   (2, 8, 11),  "#34d399"),
        ("熟人冒充",   (3, 14, 15), "#fbbf24"),
        ("权威恐吓",   (5, 9, 12),  "#f87171"),
        ("中奖与隐私", (4, 10, 13), "#c084fc"),
    ]

    def get_radar_scores():
        """返回 [(维度名, 得分, 满分, 比例0~1, 主题色), ...]"""
        stars_dict = dict(persistent.stars) if persistent.stars else {}
        out = []
        for name, chs, col in RADAR_DIMENSIONS:
            max_s = len(chs) * 3
            if TeacherDemo.enabled:
                got = max_s
            else:
                got = sum(min(int(stars_dict.get(str(c), 0)), 3) for c in chs)
            ratio = float(got) / float(max_s) if max_s else 0.0
            out.append((name, got, max_s, ratio, col))
        return out

    def is_certificate_unlocked():
        if TeacherDemo.enabled:
            return True
        stars_dict = dict(persistent.stars) if persistent.stars else {}
        return all(str(i) in stars_dict for i in range(1, len(CHAPTER_NAMES) + 1))

    def cleared_chapter_count():
        if TeacherDemo.enabled:
            return len(CHAPTER_NAMES)
        stars_dict = dict(persistent.stars) if persistent.stars else {}
        return sum(1 for i in range(1, len(CHAPTER_NAMES) + 1) if str(i) in stars_dict)

    def get_certificate_holder():
        name = (persistent.player_name or "").strip()
        if name:
            return name
        return __("反诈小卫士")

    def get_today_str():
        return datetime.date.today().strftime("%Y-%m-%d")

    class AntiFraudRadarChart(renpy.Displayable):
        """纯代码矢量绘制五维雷达图 Displayable"""

        def __init__(self, ratios, size=250, dark_theme=True, **kwargs):
            super(AntiFraudRadarChart, self).__init__(**kwargs)
            self.ratios = list(ratios)
            self.size = int(size)
            self.dark_theme = dark_theme

        def _poly_points(self, cx, cy, radius, factors):
            pts = []
            n = len(factors)
            for i, f in enumerate(factors):
                angle = -math.pi / 2.0 + (2.0 * math.pi * i / n)
                r = radius * max(0.06, float(f))
                pts.append((cx + r * math.cos(angle), cy + r * math.sin(angle)))
            return pts

        def render(self, width, height, st, at):
            s = self.size
            cx = s / 2.0
            cy = s / 2.0 + 6.0
            max_r = s * 0.40

            r = renpy.Render(s, s)
            canvas = r.canvas()

            if self.dark_theme:
                grid_col = (124, 196, 255, 70)
                axis_col = (124, 196, 255, 95)
                fill_col = (42, 157, 244, 105)
                line_col = (124, 196, 255, 255)
                dot_col = (255, 213, 74, 255)
            else:
                grid_col = (180, 145, 75, 95)
                axis_col = (180, 145, 75, 115)
                fill_col = (42, 157, 244, 85)
                line_col = (20, 115, 200, 255)
                dot_col = (212, 140, 20, 255)

            n = len(self.ratios)
            ones = [1.0] * n

            # 3 层同心五边形网格（33% / 66% / 100%）
            for lvl in (0.33, 0.66, 1.0):
                pts = self._poly_points(cx, cy, max_r * lvl, ones)
                canvas.polygon(grid_col, pts, 1)

            # 5 条中心发散轴线
            outer_pts = self._poly_points(cx, cy, max_r, ones)
            for px, py in outer_pts:
                canvas.line(axis_col, (cx, cy), (px, py), 1)

            # 玩家能力面积多边形（半透明填充 + 描边）
            val_pts = self._poly_points(cx, cy, max_r, self.ratios)
            canvas.polygon(fill_col, val_pts, 0)
            canvas.polygon(line_col, val_pts, 2)

            # 5 个顶点圆点
            for px, py in val_pts:
                canvas.circle(dot_col, (int(px), int(py)), 4)

            return r

        def visit(self):
            return []


## ======================== 1. 标签页内容：五维能力雷达图 + 证书入口 ========================

screen radar_panel():

    $ _scores = get_radar_scores()
    $ _ratios = [x[3] for x in _scores]
    $ _cert_ok = is_certificate_unlocked()
    $ _cleared = cleared_chapter_count()
    $ _remain = len(CHAPTER_NAMES) - _cleared

    hbox:
        spacing 20
        xfill True
        ysize 456

        # 左侧：五边形矢量雷达图 + 顶点标签
        frame:
            style "archive_card_frame"
            xsize 430
            ysize 456
            padding (16, 14)
            background Solid("#112b47dd")

            vbox:
                xfill True
                yfill True
                spacing 6

                text _("五维防诈能力雷达图"):
                    xalign 0.5
                    size 20
                    bold True
                    color "#ffd54a"

                fixed:
                    xsize 396
                    ysize 340
                    xalign 0.5

                    add AntiFraudRadarChart(_ratios, size=260, dark_theme=True):
                        align (0.5, 0.52)

                    # 5 个方位标签（与五边形顶点对应）
                    text __(_scores[0][0]):
                        xalign 0.5
                        ypos 10
                        size 15
                        bold True
                        color _scores[0][4]
                    text __(_scores[1][0]):
                        xpos 316
                        ypos 112
                        size 15
                        bold True
                        color _scores[1][4]
                    text __(_scores[2][0]):
                        xpos 266
                        ypos 286
                        size 15
                        bold True
                        color _scores[2][4]
                    text __(_scores[3][0]):
                        xpos 38
                        ypos 286
                        size 15
                        bold True
                        color _scores[3][4]
                    text __(_scores[4][0]):
                        xpos 4
                        ypos 112
                        size 15
                        bold True
                        color _scores[4][4]

                text _("通关越多、星级越高，雷达图面积越饱满"):
                    xalign 0.5
                    size 14
                    color "#8ea8c3"

        # 右侧：五维星数明细 + 结业证书解锁区
        vbox:
            spacing 14
            xsize 614
            ysize 456

            frame:
                style "archive_card_frame"
                xfill True
                padding (18, 14)
                background Solid("#112b47dd")

                vbox:
                    spacing 11
                    xfill True

                    text _("各维度防诈能力评分"):
                        size 18
                        bold True
                        color "#7cc4ff"

                    for _dname, _dgot, _dmax, _dratio, _dcol in _scores:
                        hbox:
                            xfill True
                            spacing 12
                            text __(_dname):
                                xsize 142
                                size 16
                                bold True
                                color "#ffffff"
                                yalign 0.5
                            bar:
                                value StaticValue(_dgot, _dmax)
                                xsize 340
                                ysize 14
                                yalign 0.5
                                left_bar Solid(_dcol)
                                right_bar Solid("#0b1929")
                            text ("[_dgot] / [_dmax] ★"):
                                xalign 1.0
                                size 15
                                bold True
                                color "#ffd54a"
                                yalign 0.5

            # 结业证书解锁卡片
            frame:
                style "archive_card_frame"
                xfill True
                yfill True
                padding (18, 14)
                background Solid("#1b3552e6" if _cert_ok else "#0e1f33dd")

                vbox:
                    xfill True
                    yfill True
                    spacing 10

                    hbox:
                        xfill True
                        text _("反诈小卫士结业证书"):
                            size 20
                            bold True
                            color ("#ffd54a" if _cert_ok else "#94a3b8")
                        text (_("已解锁") if _cert_ok else _("未解锁")):
                            xalign 1.0
                            yalign 0.5
                            size 15
                            bold True
                            color ("#4ade80" if _cert_ok else "#64748b")

                    if _cert_ok:
                        text _("恭喜完成全部 15 关反诈试炼！可自定义姓名生成专属结业证书，并一键保存截图纪念。"):
                            style "cert_hint_text"
                            color "#dce9f7"
                        hbox:
                            spacing 16
                            yalign 1.0
                            textbutton _("打开结业证书"):
                                style "cert_primary_btn"
                                action Show("graduation_certificate")
                            textbutton _("修改证书姓名"):
                                style "archive_tab_btn"
                                xsize 170
                                action Show("rename_certificate")
                    else:
                        text _("已通关 [_cleared] / [len(CHAPTER_NAMES)] 关，再通关 [_remain] 关即可解锁正式结业证书！"):
                            style "cert_hint_text"
                            color "#8ea8c3"
                        text _("提示：证书将自动汇总你的五维雷达图、反诈段位、总星数与勋章成就。"):
                            size 14
                            color "#64748b"


## ======================== 2. 全屏「反诈小卫士结业证书」界面 ========================

screen graduation_certificate():

    modal True
    zorder 170

    key "game_menu" action Hide("graduation_certificate")

    $ _scores = get_radar_scores()
    $ _ratios = [x[3] for x in _scores]
    $ _rank, _next_rank, _stars_now = get_current_rank()
    $ _r_lv, _r_name, _r_col = _rank[1], _rank[2], _rank[3]
    $ _eg, _et = total_ending_counts()
    $ _bg, _bt = badge_counts()
    $ _holder = get_certificate_holder()
    $ _today = get_today_str()

    add Solid("#071320ee")

    vbox at result_appear:
        align (0.5, 0.5)
        spacing 16

        # 烫金双框羊皮纸证书主体（1060×586）
        frame:
            style "empty"
            xysize (1060, 586)
            padding (8, 8)
            background Solid("#c9972c")

            frame:
                style "empty"
                xfill True
                yfill True
                padding (5, 5)
                background Solid("#fffdf5")

                frame:
                    style "empty"
                    xfill True
                    yfill True
                    padding (4, 4)
                    background Solid("#e6c36a")

                    frame:
                        style "empty"
                        xfill True
                        yfill True
                        padding (36, 26)
                        background Solid("#fffdf5")

                        vbox:
                            xfill True
                            yfill True
                            spacing 16

                            # 证书抬头
                            hbox:
                                xalign 0.5
                                spacing 16

                                frame:
                                    style "empty"
                                    xysize (68, 68)
                                    padding (2, 2)
                                    yalign 0.5
                                    background Solid("#d4a017")
                                    frame:
                                        style "empty"
                                        xfill True
                                        yfill True
                                        background Solid("#fef9e7")
                                        add Transform("images/mc_laugh.webp", fit="contain", xsize=60, ysize=60):
                                            align (0.5, 0.5)

                                vbox:
                                    yalign 0.5
                                    spacing 2
                                    text _("《反诈狐》反诈小卫士结业证书"):
                                        size 34
                                        bold True
                                        color "#8c5a08"
                                    text _("ANTI-FRAUD FOX · CERTIFICATE OF COMPLETION"):
                                        size 13
                                        bold True
                                        color "#b8892a"

                            add Solid("#e6c36a", xsize=954, ysize=2)

                            # 证书正文双栏：左文字荣誉 + 右五维雷达图
                            hbox:
                                xfill True
                                yfill True
                                spacing 24

                                # 左侧：获奖人、称号、数据与红印章
                                vbox:
                                    xsize 540
                                    yfill True
                                    spacing 12

                                    text _("兹证明"):
                                        size 18
                                        color "#6b5530"

                                    hbox:
                                        spacing 10
                                        frame:
                                            style "archive_card_frame"
                                            padding (16, 4)
                                            background Solid("#fef3c7")
                                            text _holder:
                                                size 28
                                                bold True
                                                color "#78350f"
                                        text _("同学"):
                                            size 20
                                            color "#6b5530"
                                            yalign 0.75

                                    text _("已顺利完成全部 15 关中小学生反诈互动试炼，掌握常见网络诈骗识破与应对方法，特授予荣誉称号："):
                                        style "cert_body_text"

                                    frame:
                                        style "archive_card_frame"
                                        padding (18, 8)
                                        background Solid("#143558")
                                        hbox:
                                            spacing 10
                                            text _r_lv:
                                                size 18
                                                bold True
                                                color "#ffd54a"
                                                yalign 0.5
                                            text __(_r_name):
                                                size 24
                                                bold True
                                                color "#ffffff"
                                                yalign 0.5

                                    # 成绩统计条
                                    hbox:
                                        spacing 20
                                        text _("总星数：[_stars_now] / 45 ★"):
                                            size 16
                                            bold True
                                            color "#9a6700"
                                        text _("结局：[_eg] / [_et]"):
                                            size 16
                                            color "#4b5563"
                                        text _("勋章：[_bg] / [_bt]"):
                                            size 16
                                            color "#4b5563"

                                    # 底部落款与红色认证印章
                                    hbox:
                                        xfill True
                                        yalign 1.0

                                        vbox:
                                            yalign 1.0
                                            spacing 3
                                            text _("颁发单位：《反诈狐》反诈小课堂"):
                                                size 14
                                                color "#6b5530"
                                            text _("颁发日期：[_today]"):
                                                size 14
                                                color "#6b5530"

                                        frame:
                                            style "empty"
                                            xalign 1.0
                                            yalign 1.0
                                            padding (3, 3)
                                            background Solid("#c62828")
                                            frame:
                                                style "archive_card_frame"
                                                padding (12, 6)
                                                background Solid("#fff5f5")
                                                vbox:
                                                    xalign 0.5
                                                    spacing 1
                                                    text _("反诈认证"):
                                                        xalign 0.5
                                                        size 15
                                                        bold True
                                                        color "#c62828"
                                                    text "★ 96110 ★":
                                                        xalign 0.5
                                                        size 12
                                                        bold True
                                                        color "#c62828"

                                # 右侧：白底五维防诈能力雷达图
                                frame:
                                    style "archive_card_frame"
                                    xsize 390
                                    ysize 410
                                    padding (12, 10)
                                    background Solid("#faf4e1")

                                    vbox:
                                        xfill True
                                        yfill True
                                        spacing 4

                                        text _("防诈能力五维评估"):
                                            xalign 0.5
                                            size 17
                                            bold True
                                            color "#8c5a08"

                                        fixed:
                                            xsize 364
                                            ysize 300
                                            xalign 0.5

                                            add AntiFraudRadarChart(_ratios, size=230, dark_theme=False):
                                                align (0.5, 0.52)

                                            text __(_scores[0][0]):
                                                xalign 0.5
                                                ypos 6
                                                size 13
                                                bold True
                                                color "#1d4ed8"
                                            text __(_scores[1][0]):
                                                xpos 288
                                                ypos 100
                                                size 13
                                                bold True
                                                color "#047857"
                                            text __(_scores[2][0]):
                                                xpos 244
                                                ypos 252
                                                size 13
                                                bold True
                                                color "#b45309"
                                            text __(_scores[3][0]):
                                                xpos 36
                                                ypos 252
                                                size 13
                                                bold True
                                                color "#b91c1c"
                                            text __(_scores[4][0]):
                                                xpos 2
                                                ypos 100
                                                size 13
                                                bold True
                                                color "#7e22ce"

                                        text _("牢记：不点链接、不轻信转账、不报验证码！"):
                                            xalign 0.5
                                            size 13
                                            bold True
                                            color "#8c5a08"

        # 证书下方操作按钮
        hbox:
            xalign 0.5
            spacing 24

            textbutton _("修改姓名"):
                style "result_button"
                xsize 180
                ysize 44
                action Show("rename_certificate")

            textbutton _("保存纪念截图"):
                style "cert_primary_btn"
                xsize 220
                ysize 44
                action Screenshot()

            textbutton _("返回"):
                style "result_button"
                xsize 160
                ysize 44
                action Hide("graduation_certificate")


## ======================== 3. 修改证书姓名小弹窗 ========================

screen rename_certificate():

    modal True
    zorder 190

    default _name_input = ScreenVariableInputValue("_tmp_name", default=True, returnable=True)
    default _tmp_name = persistent.player_name or ""

    key "game_menu" action Hide("rename_certificate")

    add Solid("#000000b8")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 520
        padding (28, 24)
        background Solid("#0b1f36f8")

        vbox:
            spacing 16
            xfill True

            text _("输入证书上的姓名或昵称"):
                size 22
                bold True
                color "#ffd54a"
                xalign 0.5

            frame:
                style "empty"
                xfill True
                ysize 48
                padding (14, 8)
                background Solid("#163252")
                input:
                    value _name_input
                    length 16
                    size 22
                    color "#ffffff"
                    yalign 0.5

            hbox:
                xalign 0.5
                spacing 24

                textbutton _("确定"):
                    style "cert_primary_btn"
                    xsize 150
                    ysize 42
                    action [
                        SetField(persistent, "player_name", _tmp_name.strip()),
                        Function(renpy.save_persistent),
                        Hide("rename_certificate"),
                    ]

                textbutton _("取消"):
                    style "archive_tab_btn"
                    xsize 150
                    ysize 42
                    action Hide("rename_certificate")


## ======================== 样式定义 ========================

style cert_primary_btn is button:
    xsize 190
    ysize 42
    background Solid("#d49617")
    hover_background Solid("#eab308")

style cert_primary_btn_text is button_text:
    size 18
    bold True
    xalign 0.5
    color "#ffffff"
    outlines [(1, "#000000", 0, 0)]

style cert_hint_text is gui_text:
    size 15
    line_spacing 3

style cert_body_text is gui_text:
    size 17
    color "#3b2f1c"
    line_spacing 4
