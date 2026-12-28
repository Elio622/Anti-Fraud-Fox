# game/badges_ui.rpy
#
# 「反诈小卫士」段位与勋章墙（成就系统）
# 纯代码实现，自动根据星级与结局进度评定段位并解锁 12 枚行为勋章，支持中英文实时切换。

init python:
    if persistent.badges is None:
        persistent.badges = []
    if persistent.streak_3star is None:
        persistent.streak_3star = 0

    ## 6 阶反诈小卫士段位：(最低星数, 等级标, 段位名, 主题色, 简评)
    ANTI_FRAUD_RANKS = [
        (0,  "Lv.1", "反诈萌新",       "#94a3b8", "刚踏入反诈课堂的小狐狸，保持好奇更要保持警惕！"),
        (6,  "Lv.2", "见习小侦探",     "#60a5fa", "已能识别多种日常小骗局，反诈眼力正在觉醒！"),
        (15, "Lv.3", "反诈先锋",       "#34d399", "看穿常见连环话术，遇到陌生转账会先核实！"),
        (25, "Lv.4", "防骗专家",       "#a78bfa", "面对权威恐吓与熟人伪装也能沉着冷静应对！"),
        (35, "Lv.5", "金牌反诈小卫士", "#fbbf24", "反诈经验拉满，既能守护自己也能提醒身边同学！"),
        (45, "Lv.6", "传说反诈大师",   "#ff9f1c", "15 关全部三星完美通关，骗子见了绕道走！"),
    ]

    ## 12 枚趣味成就勋章：(badge_id, 徽章符号, 主题色, 底色, 勋章名, 解锁条件说明)
    BADGE_DEFS = [
        ("first_clear",   "★",   "#60a5fa", "#102a45", "初露锋芒",     "首次通关任意 1 个反诈关卡"),
        ("keen_eye",      "EYE", "#fbbf24", "#3b2c0a", "火眼金睛",     "连续 3 关通关均获得 3 星满分"),
        ("timely_brake",  "STOP","#34d399", "#0e3326", "及时刹车",     "触发过 2 星及时止损或 1 星正确报警结局"),
        ("lesson_learned","UP",  "#4ade80", "#10331e", "吃一堑长一智", "在任意关卡体验过被骗结局并重玩拿回 3 星"),
        ("call_96110",    "110", "#38bdf8", "#0c2d42", "96110 守护者", "第 9 关「冒充公检法」取得 3 星满分"),
        ("ai_buster",     "AI",  "#c084fc", "#2b1642", "AI 照妖镜",    "第 14 关「AI换脸冒充」取得 3 星满分"),
        ("codeword_pro",  "KEY", "#f59e0b", "#3d2508", "暗号大师",     "第 15 关凭家庭暗号成功破局通关"),
        ("tips_all",      "15",  "#fbbf24", "#3b2c0a", "口诀全图鉴",   "通关全部 15 关，集齐 15 条防骗口诀"),
        ("star_30",       "30★", "#facc15", "#3a300a", "星光熠熠",     "累计总星数达到 30 星及以上"),
        ("all_3stars",    "45★", "#ff9f1c", "#402406", "全星大满贯",   "全部 15 关均获得 3 星满分（45/45 ★）"),
        ("explorer_25",   "25+", "#a78bfa", "#241942", "骗术研究员",   "在结局图谱中累计探索 25 个及以上不同结局"),
        ("branch_master", "ALL", "#fb7185", "#3d121d", "全分支达人",   "将任意 1 个关卡的全部结局探索完毕"),
    ]

    def get_current_rank():
        """返回 (cur_rank_tuple, next_rank_tuple_or_None, stars_now)"""
        stars_now = total_stars()
        cur = ANTI_FRAUD_RANKS[0]
        nxt = None
        for idx, r in enumerate(ANTI_FRAUD_RANKS):
            if stars_now >= r[0]:
                cur = r
                nxt = ANTI_FRAUD_RANKS[idx + 1] if idx + 1 < len(ANTI_FRAUD_RANKS) else None
        return (cur, nxt, stars_now)

    def _compute_earned_badges():
        earned = set()
        stars_dict = dict(persistent.stars) if persistent.stars else {}
        endings_dict = dict(persistent.endings) if persistent.endings else {}
        stars_sum = total_stars()

        # 1. 初露锋芒：通关任意一关
        if len(stars_dict) >= 1:
            earned.add("first_clear")

        # 2. 火眼金睛：连续 3 关 3 星（或兼容已有 3 关以上 3 星的老存档）
        three_star_chs = [k for k, v in stars_dict.items() if min(int(v), 3) >= 3]
        if (persistent.streak_3star or 0) >= 3 or len(three_star_chs) >= 3:
            earned.add("keen_eye")

        # 3. 及时刹车：触发过任意 2 星或 1 星结局
        for ch, items in CHAPTER_ENDINGS.items():
            got = set(endings_dict.get(str(ch), []))
            for eid, estars, _ in items:
                if eid in got and estars in (1, 2):
                    earned.add("timely_brake")
                    break
            if "timely_brake" in earned:
                break
        if any(min(int(v), 3) in (1, 2) for v in stars_dict.values()):
            earned.add("timely_brake")

        # 4. 吃一堑长一智：同关体验过失败结局且拿到该关 3 星
        for ch, items in CHAPTER_ENDINGS.items():
            key = str(ch)
            if min(int(stars_dict.get(key, 0)), 3) >= 3:
                got = set(endings_dict.get(key, []))
                fail_ids = [eid for eid, estars, _ in items if estars == 0]
                if any(fid in got for fid in fail_ids):
                    earned.add("lesson_learned")
                    break

        # 5. 96110 守护者
        if min(int(stars_dict.get("9", 0)), 3) >= 3:
            earned.add("call_96110")

        # 6. AI 照妖镜
        if min(int(stars_dict.get("14", 0)), 3) >= 3:
            earned.add("ai_buster")

        # 7. 暗号大师：第 15 关通关
        if "15" in stars_dict:
            earned.add("codeword_pro")

        # 8. 口诀全图鉴：15 关全部通关
        if all(str(i) in stars_dict for i in range(1, len(CHAPTER_NAMES) + 1)):
            earned.add("tips_all")

        # 9. 星光熠熠：总星数 >= 30
        if stars_sum >= 30:
            earned.add("star_30")

        # 10. 全星大满贯：45/45
        if stars_sum >= len(CHAPTER_NAMES) * 3:
            earned.add("all_3stars")

        # 11. 骗术研究员：累计探索 >= 25 个不同结局
        got_total = 0
        for ch, items in CHAPTER_ENDINGS.items():
            got = set(endings_dict.get(str(ch), []))
            got_total += sum(1 for eid, _, _ in items if eid in got)
        if got_total >= 25:
            earned.add("explorer_25")

        # 12. 全分支达人：任意一关结局全部解锁
        for ch, items in CHAPTER_ENDINGS.items():
            got = set(endings_dict.get(str(ch), []))
            if items and all(eid in got for eid, _, _ in items):
                earned.add("branch_master")
                break

        return earned

    def check_badges(notify=True):
        if TeacherDemo.enabled:
            return
        cur = list(persistent.badges) if persistent.badges else []
        earned = _compute_earned_badges()
        newly = []
        for bid, _, _, _, bname, _ in BADGE_DEFS:
            if bid in earned and bid not in cur:
                cur.append(bid)
                newly.append(bname)
        if newly:
            persistent.badges = cur
            renpy.save_persistent()
            if notify:
                if len(newly) == 1:
                    renpy.notify(__("解锁新勋章：") + __(newly[0]))
                else:
                    renpy.notify(__("解锁 [n] 枚新勋章：").replace("[n]", str(len(newly))) + __(newly[0]))

    def is_badge_unlocked(badge_id):
        if TeacherDemo.enabled:
            return True
        return badge_id in (persistent.badges or [])

    def badge_counts():
        total = len(BADGE_DEFS)
        if TeacherDemo.enabled:
            return (total, total)
        got = set(persistent.badges or [])
        valid = [b[0] for b in BADGE_DEFS if b[0] in got]
        return (len(valid), total)

# 在全部 init 0 脚本（script.rpy / archive_ui.rpy）加载完毕后再静默同步旧存档勋章
init 10 python:
    check_badges(notify=False)


## ======================== 勋章墙内容面板（嵌入三标签弹窗） ========================

screen badges_panel():

    $ _rank, _next_rank, _stars_now = get_current_rank()
    $ _r_min, _r_lv, _r_name, _r_col, _r_desc = _rank
    $ _b_got, _b_total = badge_counts()

    vbox:
        spacing 12
        xfill True
        ysize 456

        # 顶部段位卡
        frame:
            style "archive_card_frame"
            xfill True
            padding (20, 14)
            background Solid("#143558e6")

            hbox:
                xfill True
                spacing 18

                # 小狐狸头像徽章
                frame:
                    style "empty"
                    xysize (78, 78)
                    padding (3, 3)
                    yalign 0.5
                    background Solid(_r_col)
                    frame:
                        style "empty"
                        xfill True
                        yfill True
                        background Solid("#0f1f33")
                        add Transform("images/mc_laugh.webp" if _stars_now >= 15 else "images/mc_normal.webp", fit="contain", xsize=68, ysize=68):
                            align (0.5, 0.5)

                # 段位信息与升级进度条
                vbox:
                    spacing 6
                    yalign 0.5
                    xsize 680

                    hbox:
                        spacing 10
                        frame:
                            style "archive_card_frame"
                            padding (10, 3)
                            yalign 0.5
                            background Solid(_r_col)
                            text _r_lv:
                                size 14
                                bold True
                                color "#0b1929"
                        text __(_r_name):
                            size 24
                            bold True
                            color _r_col
                            yalign 0.5
                        text ("  " + str(_stars_now) + " / " + str(len(CHAPTER_NAMES) * 3) + " ★"):
                            size 18
                            color "#ffd54a"
                            yalign 0.5

                    text __(_r_desc):
                        style "badge_rank_desc"

                    hbox:
                        spacing 12
                        if _next_rank is not None:
                            $ _need = _next_rank[0] - _stars_now
                            $ _span = max(1, _next_rank[0] - _r_min)
                            $ _prog = max(0, _stars_now - _r_min)
                            bar:
                                value StaticValue(_prog, _span)
                                xsize 360
                                ysize 10
                                yalign 0.5
                                left_bar Solid(_r_col)
                                right_bar Solid("#0b1929")
                            text (_("距离下一段位还差 [_need] ★")):
                                size 14
                                color "#9fb3c8"
                                yalign 0.5
                        else:
                            bar:
                                value StaticValue(1, 1)
                                xsize 360
                                ysize 10
                                yalign 0.5
                                left_bar Solid(_r_col)
                                right_bar Solid("#0b1929")
                            text _("已达最高反诈段位！"):
                                size 14
                                bold True
                                color "#ffd54a"
                                yalign 0.5

                # 右侧勋章计数
                vbox:
                    xalign 1.0
                    yalign 0.5
                    spacing 4
                    text _("已获勋章"):
                        xalign 0.5
                        size 15
                        color "#9fb3c8"
                    text ("[_b_got] / [_b_total]"):
                        xalign 0.5
                        size 28
                        bold True
                        color "#ffd54a"

        # 12 枚勋章 3 列滚动网格
        viewport:
            scrollbars "vertical"
            mousewheel True
            draggable True
            pagekeys True
            xsize 1064
            ysize 336
            vscrollbar_unscrollable "hide"
            vscrollbar_xsize 6
            vscrollbar_base_bar Solid("#162c46")
            vscrollbar_thumb Solid("#4a7ab5")

            vbox:
                xsize 1044
                spacing 12

                grid 3 4:
                    spacing 12
                    xfill True

                    for _bid, _bicon, _bcol, _bbg, _bname, _bdesc in BADGE_DEFS:
                        $ _got = is_badge_unlocked(_bid)

                        frame:
                            style "archive_card_frame"
                            xsize 340
                            padding (14, 12)
                            background Solid("#143558df" if _got else "#0d1b2acc")

                            hbox:
                                spacing 12
                                yalign 0.5

                                # 左侧勋章徽记
                                frame:
                                    style "empty"
                                    xysize (58, 58)
                                    padding (2, 2)
                                    yalign 0.5
                                    background Solid(_bcol if _got else "#334155")
                                    frame:
                                        style "empty"
                                        xfill True
                                        yfill True
                                        background Solid(_bbg if _got else "#141f2e")
                                        text (_bicon if _got else "?"):
                                            align (0.5, 0.5)
                                            size (18 if len(_bicon) >= 3 and _got else 24)
                                            bold True
                                            color (_bcol if _got else "#475569")

                                # 右侧勋章名与条件
                                vbox:
                                    spacing 4
                                    yalign 0.5
                                    xsize 240
                                    text __(_bname):
                                        size 18
                                        bold True
                                        color ("#ffffff" if _got else "#64748b")
                                    text __(_bdesc):
                                        style "badge_card_desc"
                                        color ("#cbd5e1" if _got else "#475569")


style badge_rank_desc is gui_text:
    size 15
    color "#dce9f7"

style badge_card_desc is gui_text:
    size 13
    line_spacing 2
