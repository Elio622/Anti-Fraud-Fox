################################################################################
## Initialization
################################################################################

init offset = -1


################################################################################
## Styles
################################################################################

style default:
    properties gui.text_properties()
    language gui.language

style input:
    properties gui.text_properties("input", accent=True)
    adjust_spacing False

style hyperlink_text:
    properties gui.text_properties("hyperlink", accent=True)
    hover_underline True

style gui_text:
    properties gui.text_properties("interface")


style button:
    properties gui.button_properties("button")

style button_text is gui_text:
    properties gui.text_properties("button")
    yalign 0.5


style label_text is gui_text:
    properties gui.text_properties("label", accent=True)

style prompt_text is gui_text:
    properties gui.text_properties("prompt")


style bar:
    ysize gui.bar_size
    left_bar Frame("gui/bar/left.png", gui.bar_borders, tile=gui.bar_tile)
    right_bar Frame("gui/bar/right.png", gui.bar_borders, tile=gui.bar_tile)

style vbar:
    xsize gui.bar_size
    top_bar Frame("gui/bar/top.png", gui.vbar_borders, tile=gui.bar_tile)
    bottom_bar Frame("gui/bar/bottom.png", gui.vbar_borders, tile=gui.bar_tile)

style scrollbar:
    ysize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/horizontal_[prefix_]bar.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/horizontal_[prefix_]thumb.png", gui.scrollbar_borders, tile=gui.scrollbar_tile)

style vscrollbar:
    xsize gui.scrollbar_size
    base_bar Frame("gui/scrollbar/vertical_[prefix_]bar.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)
    thumb Frame("gui/scrollbar/vertical_[prefix_]thumb.png", gui.vscrollbar_borders, tile=gui.scrollbar_tile)

style slider:
    ysize gui.slider_size
    base_bar Frame("gui/slider/horizontal_[prefix_]bar.png", gui.slider_borders, tile=gui.slider_tile)
    thumb "gui/slider/horizontal_[prefix_]thumb.png"

style vslider:
    xsize gui.slider_size
    base_bar Frame("gui/slider/vertical_[prefix_]bar.png", gui.vslider_borders, tile=gui.slider_tile)
    thumb "gui/slider/vertical_[prefix_]thumb.png"


style frame:
    padding gui.frame_borders.padding
    background Frame("gui/frame.png", gui.frame_borders, tile=gui.frame_tile)



################################################################################
## In-game screens
################################################################################


## Say screen ##################################################################
##
## The say screen is used to display dialogue to the player. It takes two
## parameters, who and what, which are the name of the speaking character and
## the text to be displayed, respectively. (The who parameter can be None if no
## name is given.)
##
## This screen must create a text displayable with id "what", as Ren'Py uses
## this to manage text display. It can also create displayables with id "who"
## and id "window" to apply style properties.
##
## https://www.renpy.org/doc/html/screen_special.html#say

screen say(who, what):

    window:
        id "window"

        if who is not None:

            window:
                style "namebox"
                text who id "who"

        text what id "what"


    ## If there's a side image, display it above the text. Do not display on the
    ## phone variant - there's no room.
    if not renpy.variant("small"):
        add SideImage() at side_portrait


style window is default
style say_label is default
style say_dialogue is default
style say_thought is say_dialogue

style namebox is default
style namebox_label is say_label


style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    ysize gui.textbox_height

    background Image("gui/textbox.png", xalign=0.5, yalign=1.0)

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height

    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5
    outlines [(1, "#000000", 0, 0)]

style say_dialogue:
    properties gui.text_properties("dialogue")

    xpos gui.dialogue_xpos
    xsize gui.dialogue_width
    ypos gui.dialogue_ypos

    adjust_spacing False
    outlines [(1, "#000000", 0, 0)]


## Input screen ################################################################
##
## This screen is used to display renpy.input. The prompt parameter is used to
## pass a text prompt in.
##
## This screen must create an input displayable with id "input" to accept the
## various input parameters.
##
## http://www.renpy.org/doc/html/screen_special.html#input

screen input(prompt):
    style_prefix "input"

    window:

        vbox:
            xanchor gui.dialogue_text_xalign
            xpos gui.dialogue_xpos
            xsize gui.dialogue_width
            ypos gui.dialogue_ypos

            text prompt style "input_prompt"
            input id "input"

style input_prompt is default

style input_prompt:
    xalign gui.dialogue_text_xalign
    properties gui.text_properties("input_prompt")

style input:
    xalign gui.dialogue_text_xalign
    xmaximum gui.dialogue_width


## Choice screen ###############################################################
##
## This screen is used to display the in-game choices presented by the menu
## statement. The one parameter, items, is a list of objects, each with caption
## and action fields.
##
## http://www.renpy.org/doc/html/screen_special.html#choice

screen choice(items):
    style_prefix "choice"

    default _tc_total = TimedChoice.total
    default _tc_left = TimedChoice.total
    default _tc_target = TimedChoice.timeout_label

    if _tc_total > 0 and _tc_target:
        $ _urgent = (_tc_left <= 3.0)
        $ _mid = (_tc_left <= 5.0 and not _urgent)
        $ _bar_color = "#ff3b30" if _urgent else ("#ff8c1a" if _mid else "#ffca28")
        $ _text_color = "#ff4d4f" if _urgent else ("#ffa940" if _mid else "#ffd54a")
        $ _sec = ("%.1f" % max(0.1, _tc_left)) if _urgent else str(max(1, int(_tc_left + 0.99)))

        timer 0.05 repeat True action If(
            _tc_left <= 0.05,
            true=[Function(clear_timed_choice), Notify(_("时间到！慌乱之下没来得及冷静判断……")), Jump(_tc_target)],
            false=SetScreenVariable("_tc_left", max(0.0, _tc_left - 0.05))
        )

        if _urgent:
            fixed at urgent_edge_pulse:
                style "empty"
                add Solid("#ff1a1a18")
                add Solid("#ff2a2a88", xsize=1280, ysize=8) yalign 0.0
                add Solid("#ff2a2a88", xsize=1280, ysize=8) yalign 1.0
                add Solid("#ff2a2a88", xsize=8, ysize=720) xalign 0.0
                add Solid("#ff2a2a88", xsize=8, ysize=720) xalign 1.0

        frame:
            style_prefix "timed_choice"
            style "timed_choice_frame"
            vbox:
                style "timed_choice_vbox"
                fixed:
                    style "empty"
                    xsize 684
                    ysize 38
                    xalign 0.5
                    if _urgent:
                        text _("对方正在催促！剩余 [_sec] 秒") at urgent_text_pulse:
                            align (0.5, 0.5)
                            size 25
                            bold True
                            color _text_color
                            outlines [(2, "#000000", 0, 0)]
                    else:
                        text _("对方正在催促！剩余 [_sec] 秒"):
                            align (0.5, 0.5)
                            size 24
                            bold True
                            color _text_color
                            outlines [(2, "#000000", 0, 0)]
                frame at (urgent_bar_shake if _urgent else null_transform):
                    style "empty"
                    xalign 0.5
                    padding (2, 2)
                    background Solid("#ff3b30cc" if _urgent else "#00000099")
                    bar:
                        style "timed_choice_bar"
                        value StaticValue(_tc_left, _tc_total)
                        xsize 680
                        ysize 16
                        left_bar Solid(_bar_color)
                        right_bar Solid("#00000066")

    vbox:
        for i in items:
            textbutton i.caption action [Function(clear_timed_choice), i.action]


transform null_transform:
    xoffset 0

transform urgent_edge_pulse:
    alpha 0.35
    block:
        ease 0.25 alpha 1.0
        ease 0.35 alpha 0.35
        repeat

transform urgent_text_pulse:
    block:
        ease 0.14 zoom 1.10
        ease 0.36 zoom 1.0
        repeat

transform urgent_bar_shake:
    block:
        linear 0.05 xoffset -3
        linear 0.05 xoffset 3
        linear 0.05 xoffset -2
        linear 0.05 xoffset 0
        pause 0.30
        repeat


style timed_choice_frame is empty:
    xalign 0.5
    ypos 64
    padding (0, 0)
    background None

style timed_choice_vbox is vbox:
    xalign 0.5
    spacing 8

style timed_choice_bar is bar:
    xalign 0.5
    ysize 16


style choice_vbox is vbox
style choice_button is button
style choice_button_text is button_text

style choice_vbox:
    xalign 0.5
    ypos 270
    yanchor 0.5

    spacing gui.choice_spacing

style choice_button is default:
    properties gui.button_properties("choice_button")

style choice_button_text is default:
    properties gui.text_properties("choice_button")
    outlines [(1, "#000000", 0, 0)]


## Quick Menu screen ###########################################################
##
## The quick menu is displayed in-game to provide easy access to the out-of-game
## menus.

screen quick_menu():

    ## Ensure this appears on top of other screens.
    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("回退") action Rollback()
            textbutton _("历史") action ShowMenu('history')
            textbutton _("快进") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("自动") action Preference("auto-forward", "toggle")
            textbutton _("保存") action ShowMenu('save')
            textbutton _("快速存档") action QuickSave()
            textbutton _("快速读取") action QuickLoad()
            textbutton _("设置") action ShowMenu('preferences')


## This code ensures that the quick_menu screen is displayed in-game, whenever
## the player has not explicitly hidden the interface.
init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

style quick_button is default
style quick_button_text is button_text

style quick_button:
    properties gui.button_properties("quick_button")

style quick_button_text:
    properties gui.text_properties("quick_button")


################################################################################
## Main and Game Menu Screens
################################################################################

## Navigation screen ###########################################################
##
## This screen is included in the main and game menus, and provides navigation
## to other menus, and to start the game.

screen navigation():

    vbox:
        style_prefix "navigation"

        xpos gui.navigation_xpos
        yalign 0.5

        spacing gui.navigation_spacing

        if main_menu:

            textbutton _("开始游戏") action Start()

        else:

            textbutton _("历史记录") action ShowMenu("history")

            textbutton _("保存") action ShowMenu("save")

        textbutton _("读取") action ShowMenu("load")

        textbutton _("设置") action ShowMenu("preferences")

        if _in_replay:

            textbutton _("结束回放") action EndReplay(confirm=True)

        elif not main_menu:

            textbutton _("主菜单") action MainMenu()

        textbutton _("关于") action ShowMenu("about")

        if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):

            ## Help isn't necessary or relevant to mobile devices.
            textbutton _("帮助") action ShowMenu("help")

        if renpy.variant("pc"):

            ## The quit button is banned on iOS and unnecessary on Android and Web.
            textbutton _("退出") action Quit(confirm=not main_menu)


style navigation_button is gui_button
style navigation_button_text is gui_button_text

style navigation_button:
    size_group "navigation"
    properties gui.button_properties("navigation_button")

style navigation_button_text:
    properties gui.text_properties("navigation_button")


## Main Menu screen ############################################################
##
## Used to display the main menu when Ren'Py starts.
##
## http://www.renpy.org/doc/html/screen_special.html#main-menu

screen main_menu():

    ## This ensures that any other menu screen is replaced.
    tag menu

    add "bg title"

    ## 底部按钮区（横向排列，开始游戏居中）
    hbox:
        xalign 0.5
        yalign 0.90
        spacing 18

        textbutton _("读取进度") action ShowMenu("load") style "menu_button_small"
        textbutton _("设置") action ShowMenu("preferences") style "menu_button_small"
        textbutton _("开始游戏") action Start() style "menu_button_small"
        textbutton _("关于") action ShowMenu("about") style "menu_button_small"
        textbutton _("退出游戏") action Quit(confirm=False) style "menu_button_small"


style menu_button is button:
    xsize 300
    ysize 52
    xalign 0.5

style menu_button_small is menu_button:
    xsize 180

style menu_button_small_text is button_text:
    size 38
    xalign 0.5
    color "#000000"
    hover_color "#555555"
    outlines [(1, "#ffffff", 0, 0)]

style menu_button_text is button_text:
    size 30
    xalign 0.5
    color "#ffffff"
    hover_color "#ffe28a"
    outlines [(1, "#000000", 0, 0)]


style main_menu_frame is empty
style main_menu_vbox is vbox
style main_menu_text is gui_text
style main_menu_title is main_menu_text
style main_menu_version is main_menu_text

style main_menu_vbox:
    xalign 1.0
    xoffset -20
    xsize 960
    yalign 1.0
    yoffset -20

style main_menu_text:
    properties gui.text_properties("main_menu", accent=True)

style main_menu_title:
    properties gui.text_properties("title")

style main_menu_version:
    properties gui.text_properties("version")


## Game Menu screen ############################################################
##
## This lays out the basic common structure of a game menu screen. It's called
## with the screen title, and displays the background, title, and navigation.
##
## The scroll parameter can be None, or one of "viewport" or "vpgrid". When
## this screen is intended to be used with one or more children, which are
## transcluded (placed) inside it.

screen game_menu(title, scroll=None):

    style_prefix "game_menu"

    if main_menu:
        add gui.main_menu_background
    else:
        add gui.game_menu_background

    frame:
        style "game_menu_outer_frame"

        hbox:

            ## Reserve space for the navigation section.
            frame:
                style "game_menu_navigation_frame"

            frame:
                style "game_menu_content_frame"

                if scroll == "viewport":

                    viewport:
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        vbox:
                            transclude

                elif scroll == "vpgrid":

                    vpgrid:
                        cols 1
                        yinitial 1.0

                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        pagekeys True

                        side_yfill True

                        transclude

                else:

                    transclude

    use navigation

    textbutton _("返回"):
        style "return_button"

        action Return()

    label title

    if main_menu:
        key "game_menu" action ShowMenu("main_menu")


style game_menu_outer_frame is empty
style game_menu_navigation_frame is empty
style game_menu_content_frame is empty
style game_menu_viewport is gui_viewport
style game_menu_side is gui_side
style game_menu_scrollbar is gui_vscrollbar

style game_menu_label is gui_label
style game_menu_label_text is gui_label_text

style return_button is navigation_button
style return_button_text is navigation_button_text

style game_menu_outer_frame:
    bottom_padding 30
    top_padding 120

    background "gui/overlay/game_menu.png"

style game_menu_navigation_frame:
    xsize 280
    yfill True

style game_menu_content_frame:
    left_margin 40
    right_margin 20
    top_margin 10

style game_menu_viewport:
    xsize 920

style game_menu_vscrollbar:
    unscrollable gui.unscrollable

style game_menu_side:
    spacing 10

style game_menu_label:
    xpos 50
    ysize 120

style game_menu_label_text:
    size gui.title_text_size
    color gui.accent_color
    yalign 0.5

style return_button:
    xpos gui.navigation_xpos
    yalign 1.0
    yoffset -30


## About screen ################################################################
##
## This screen gives credit and copyright information about the game and Ren'Py.
##
## There's nothing special about this screen, and hence it also serves as an
## example of how to make a custom screen.

screen about():

    tag menu

    ## This use statement includes the game_menu screen inside this one. The
    ## vbox child is then included inside the viewport inside the game_menu
    ## screen.
    use game_menu(_("关于"), scroll="viewport"):

        style_prefix "about"

        vbox:

            label "[config.name!t]"
            button:
                background None
                padding (0, 0)
                action Function(on_about_version_click)
                text _("[config.version!t]\n") style "about_text"

            text gui.about

            text _("\n使用 {a=https://www.renpy.org/}Ren'Py{/a} [renpy.version_only] 引擎制作")
            null height 15
            text _("[renpy.license!t]") size 20


style about_label is gui_label
style about_label_text is gui_label_text
style about_text is gui_text

style about_label_text:
    size gui.label_text_size

style about_small:
    size 20
    minwidth 260
    textalign 1.0
    yalign 0.9


## Load and Save screens #######################################################
##
## These screens are responsible for letting the player save the game and load
## it again. Since they share nearly everything in common, both are implemented
## in terms of a third screen, file_slots.
##
## https://www.renpy.org/doc/html/screen_special.html#save https://
## www.renpy.org/doc/html/screen_special.html#load

screen save():

    tag menu

    use file_slots(_("保存"))


screen load():

    tag menu

    use file_slots(_("读取"))


screen file_slots(title):

    default page_name_value = FilePageNameInputValue(pattern=_("第 {} 页"), auto=_("自动存档"), quick=_("快速存档"))

    use game_menu(title):

        fixed:

            ## This ensures the input will get the enter event before any of the
            ## buttons do.
            order_reverse True

            ## The page name, which can be edited by clicking on a button.
            button:
                style "page_label"

                key_events True
                xalign 0.5
                action page_name_value.Toggle()

                input:
                    style "page_label_text"
                    value page_name_value

            ## The grid of file slots.
            grid gui.file_slot_cols gui.file_slot_rows:
                style_prefix "slot"

                xalign 0.5
                yalign 0.5

                spacing gui.slot_spacing

                for i in range(gui.file_slot_cols * gui.file_slot_rows):

                    $ slot = i + 1

                    button:
                        action FileAction(slot)

                        has vbox

                        add FileScreenshot(slot) xalign 0.5

                        text FileTime(slot, format=_("{#file_time}%Y年%m月%d日 %H:%M"), empty=_("无存档")):
                            style "slot_time_text"

                        text FileSaveName(slot):
                            style "slot_name_text"

                        key "save_delete" action FileDelete(slot)

            ## Buttons to access other pages.
            hbox:
                style_prefix "page"

                xalign 0.5
                yalign 1.0

                spacing gui.page_spacing

                textbutton _("<") action FilePagePrevious()
                key "save_page_prev" action FilePagePrevious()

                if config.has_autosave:
                    textbutton _("{#auto_page}A") action FilePage("auto")

                if config.has_quicksave:
                    textbutton _("{#quick_page}Q") action FilePage("quick")

                ## range(1, 10) gives the numbers from 1 to 9.
                for page in range(1, 10):
                    textbutton "[page]" action FilePage(page)

                textbutton _(">") action FilePageNext()
                key "save_page_next" action FilePageNext()


style page_label is gui_label
style page_label_text is gui_label_text
style page_button is gui_button
style page_button_text is gui_button_text

style slot_button is gui_button
style slot_button_text is gui_button_text
style slot_time_text is slot_button_text
style slot_name_text is slot_button_text

style page_label:
    xpadding 50
    ypadding 3

style page_label_text:
    textalign 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_button:
    properties gui.button_properties("page_button")

style page_button_text:
    properties gui.text_properties("page_button")

style slot_button:
    properties gui.button_properties("slot_button")

style slot_button_text:
    properties gui.text_properties("slot_button")


## Preferences screen ##########################################################
##
## The preferences screen allows the player to configure the game to better suit
## themselves.
##
## https://www.renpy.org/doc/html/screen_special.html#preferences

screen preferences():

    tag menu

    if renpy.mobile:
        $ cols = 2
    else:
        $ cols = 4

    use game_menu(_("设置"), scroll="viewport"):

        vbox:

            hbox:
                box_wrap True

                if renpy.variant("pc") or renpy.variant("web"):

                    vbox:
                        style_prefix "radio"
                        label _("显示")
                        textbutton _("窗口") action Preference("display", "window")
                        textbutton _("全屏") action Preference("display", "fullscreen")

                vbox:
                    style_prefix "check"
                    label _("快进")
                    textbutton _("未读文本") action Preference("skip", "toggle")
                    textbutton _("选择后") action Preference("after choices", "toggle")
                    textbutton _("转场") action InvertSelected(Preference("transitions", "toggle"))

                ## Additional vboxes of type "radio_pref" or "check_pref" can be
                ## added here, to add additional creator-defined preferences.

                vbox:
                    style_prefix "radio"
                    label _("语言")

                    textbutton "简体中文" action Language("schinese")
                    textbutton "English" text_font "DejaVuSans.ttf" action Language("english")

                vbox:
                    style_prefix "pref"
                    label _("进度")

                    textbutton _("重置进度"):
                        action Confirm(
                            _("确定要重置所有关卡解锁与星级记录吗？\n此操作无法撤销。"),
                            Function(reset_progress)
                        )


            null height (4 * gui.pref_spacing)

            hbox:
                style_prefix "slider"
                box_wrap True

                vbox:

                    label _("文字速度")

                    bar value Preference("text speed")

                    label _("自动前进时间")

                    bar value Preference("auto-forward time")

                vbox:

                    if config.has_music:
                        label _("音乐音量")

                        hbox:
                            bar value Preference("music volume")

                    if config.has_sound:

                        label _("音效音量")

                        hbox:
                            bar value Preference("sound volume")

                            if config.sample_sound:
                                textbutton _("测试") action Play("sound", config.sample_sound)


                    if config.has_voice:
                        label _("语音音量")

                        hbox:
                            bar value Preference("voice volume")

                            if config.sample_voice:
                                textbutton _("测试") action Play("voice", config.sample_voice)

                    if config.has_music or config.has_sound or config.has_voice:
                        null height gui.pref_spacing

                        textbutton _("全部静音"):
                            action Preference("all mute", "toggle")
                            style "mute_all_button"


style pref_label is gui_label
style pref_label_text is gui_label_text
style pref_vbox is vbox

style radio_label is pref_label
style radio_label_text is pref_label_text
style radio_button is gui_button
style radio_button_text is gui_button_text
style radio_vbox is pref_vbox

style check_label is pref_label
style check_label_text is pref_label_text
style check_button is gui_button
style check_button_text is gui_button_text
style check_vbox is pref_vbox

style slider_label is pref_label
style slider_label_text is pref_label_text
style slider_slider is gui_slider
style slider_button is gui_button
style slider_button_text is gui_button_text
style slider_pref_vbox is pref_vbox

style mute_all_button is check_button
style mute_all_button_text is check_button_text

style pref_label:
    top_margin gui.pref_spacing
    bottom_margin 2

style pref_label_text:
    yalign 1.0

style pref_vbox:
    xsize 225

style radio_vbox:
    spacing gui.pref_button_spacing

style radio_button:
    properties gui.button_properties("radio_button")
    foreground "gui/button/radio_[prefix_]foreground.png"

style radio_button_text:
    properties gui.text_properties("radio_button")

style check_vbox:
    spacing gui.pref_button_spacing

style check_button:
    properties gui.button_properties("check_button")
    foreground "gui/button/check_[prefix_]foreground.png"

style check_button_text:
    properties gui.text_properties("check_button")

style slider_slider:
    xsize 350

style slider_button:
    properties gui.button_properties("slider_button")
    yalign 0.5
    left_margin 10

style slider_button_text:
    properties gui.text_properties("slider_button")

style slider_vbox:
    xsize 450


## History screen ##############################################################
##
## This is a screen that displays the dialogue history to the player. While
## there isn't anything special about this screen, it does have to access the
## dialogue history stored in _history_list.
##
## https://www.renpy.org/doc/html/history.html

screen history():

    tag menu

    ## Avoid predicting this screen, as it can be very large.
    predict False

    use game_menu(_("历史记录"), scroll=("vpgrid" if gui.history_height else "viewport")):

        style_prefix "history"

        for h in _history_list:

            window:

                ## This lays things out properly if history_height is None.
                has fixed:
                    yfit True

                if h.who:

                    label h.who:
                        style "history_name"
                        substitute False

                        ## Take the color of the who text from the Character, if
                        ## set.
                        if "color" in h.who_args:
                            text_color h.who_args["color"]

                $ what = renpy.filter_text_tags(h.what, allow=gui.history_allow_tags)
                text what:
                    substitute False

        if not _history_list:
            label _("对话历史为空。")

define gui.history_allow_tags = { "alt", "noalt", "rt", "rb", "art" }

style history_window is empty

style history_name is gui_label
style history_name_text is gui_label_text
style history_text is gui_text

style history_text is gui_text

style history_label is gui_label
style history_label_text is gui_label_text

style history_window:
    xfill True
    ysize gui.history_height

style history_name:
    xpos gui.history_name_xpos
    xanchor gui.history_name_xalign
    ypos gui.history_name_ypos
    xsize gui.history_name_width

style history_name_text:
    min_width gui.history_name_width
    textalign gui.history_name_xalign

style history_text:
    xpos gui.history_text_xpos
    ypos gui.history_text_ypos
    xanchor gui.history_text_xalign
    xsize gui.history_text_width
    min_width gui.history_text_width
    textalign gui.history_text_xalign
    layout ("subtitle" if gui.history_text_xalign else "tex")

style history_label:
    xfill True

style history_label_text:
    xalign 0.5


## Help screen #################################################################
##
## A screen that gives information about key and mouse bindings. It uses other
## screens (keyboard_help, mouse_help, and gamepad_help) to display the actual
## help.

screen help():

    tag menu

    default device = "keyboard"

    use game_menu(_("帮助"), scroll="viewport"):

        style_prefix "help"

        vbox:
            spacing 15

            hbox:

                textbutton _("键盘") action SetScreenVariable("device", "keyboard")
                textbutton _("鼠标") action SetScreenVariable("device", "mouse")

                if GamepadExists():
                    textbutton _("游戏手柄") action SetScreenVariable("device", "gamepad")

            if device == "keyboard":
                use keyboard_help
            elif device == "mouse":
                use mouse_help
            elif device == "gamepad":
                use gamepad_help


screen keyboard_help():

    hbox:
        label _("回车")
        text _("推进对话并激活界面。")

    hbox:
        label _("空格")
        text _("在没有选项的情况下推进对话。")

    hbox:
        label _("方向键")
        text _("导航界面。")

    hbox:
        label _("Esc")
        text _("进入游戏菜单。")

    hbox:
        label _("Ctrl")
        text _("按住时跳过对话。")

    hbox:
        label _("Tab")
        text _("切换对话跳过。")

    hbox:
        label _("Page Up")
        text _("回到前面的对话。")

    hbox:
        label _("Page Down")
        text _("转到后面的对话。")

    hbox:
        label "H"
        text _("隐藏用户界面。")

    hbox:
        label "S"
        text _("截图。")

    hbox:
        label "V"
        text _("切换无障碍{a=https://www.renpy.org/l/voicing}自动语音{/a}。")

    hbox:
        label "Shift+A"
        text _("打开无障碍菜单。")


screen mouse_help():

    hbox:
        label _("左键")
        text _("推进对话并激活界面。")

    hbox:
        label _("中键")
        text _("隐藏用户界面。")

    hbox:
        label _("右键")
        text _("进入游戏菜单。")

    hbox:
        label _("鼠标滚轮向上")
        text _("回到前面的对话。")

    hbox:
        label _("鼠标滚轮向下")
        text _("转到后面的对话。")


screen gamepad_help():

    hbox:
        label _("右触发器\nA/下 键")
        text _("推进对话并激活界面。")

    hbox:
        label _("左触发器\n左肩")
        text _("回到前面的对话。")

    hbox:
        label _("右肩")
        text _("转到后面的对话。")

    hbox:
        label _("十字键、摇杆")
        text _("导航界面。")

    hbox:
        label _("Start、Guide 键")
        text _("进入游戏菜单。")

    hbox:
        label _("Y/上 键")
        text _("隐藏用户界面。")

    textbutton _("校准") action GamepadCalibrate()


style help_button is gui_button
style help_button_text is gui_button_text
style help_label is gui_label
style help_label_text is gui_label_text
style help_text is gui_text

style help_button:
    properties gui.button_properties("help_button")
    xmargin 8

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize 250
    right_padding 20

style help_label_text:
    size gui.text_size
    xalign 1.0
    textalign 1.0



################################################################################
## Additional screens
################################################################################


## Confirm screen ##############################################################
##
## The confirm screen is called when Ren'Py wants to ask the player a yes or no
## question.
##
## http://www.renpy.org/doc/html/screen_special.html#confirm

screen confirm(message, yes_action, no_action):

    ## Ensure other screens do not get input while this screen is displayed.
    modal True

    zorder 200

    style_prefix "confirm"

    add "gui/overlay/confirm.png"

    frame:

        vbox:
            xalign .5
            yalign .5
            spacing 30

            label _(message):
                style "confirm_prompt"
                xalign 0.5

            hbox:
                xalign 0.5
                spacing 100

                textbutton _("是") action yes_action
                textbutton _("否") action no_action

    ## Right-click and escape answer "no".
    key "game_menu" action no_action


style confirm_frame is gui_frame
style confirm_prompt is gui_prompt
style confirm_prompt_text is gui_prompt_text
style confirm_button is gui_medium_button
style confirm_button_text is gui_medium_button_text

style confirm_frame:
    background Frame([ "gui/confirm_frame.png", "gui/frame.png"], gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style confirm_prompt_text:
    textalign 0.5
    layout "subtitle"

style confirm_button:
    properties gui.button_properties("confirm_button")

style confirm_button_text:
    properties gui.text_properties("confirm_button")


## Skip indicator screen #######################################################
##
## The skip_indicator screen is displayed to indicate that skipping is in
## progress.
##
## https://www.renpy.org/doc/html/screen_special.html#skip-indicator

screen skip_indicator():

    zorder 100
    style_prefix "skip"

    frame:

        hbox:
            spacing 6

            text _("正在快进")

            text "▸" at delayed_blink(0.0, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.2, 1.0) style "skip_triangle"
            text "▸" at delayed_blink(0.4, 1.0) style "skip_triangle"


## This transform is used to blink the arrows one after another.
transform delayed_blink(delay, cycle):
    alpha .5

    pause delay

    block:
        linear .2 alpha 1.0
        pause .2
        linear .2 alpha 0.5
        pause (cycle - .4)
        repeat


style skip_frame is empty
style skip_text is gui_text
style skip_triangle is skip_text

style skip_frame:
    ypos gui.skip_ypos
    background Frame("gui/skip.png", gui.skip_frame_borders, tile=gui.frame_tile)
    padding gui.skip_frame_borders.padding

style skip_text:
    size gui.notify_text_size

style skip_triangle:
    ## We have to use a font that has the BLACK RIGHT-POINTING SMALL TRIANGLE
    ## glyph in it.
    font "DejaVuSans.ttf"


## Notify screen ###############################################################
##
## The notify screen is used to show the player a message. (For example, when
## the game is quicksaved or a screenshot has been taken.)
##
## https://www.renpy.org/doc/html/screen_special.html#notify-screen

screen notify(message):

    zorder 100
    style_prefix "notify"

    frame at notify_appear:
        text "[message!tq]"

    timer 3.25 action Hide('notify')


transform notify_appear:
    on show:
        alpha 0
        linear .25 alpha 1.0
    on hide:
        linear .5 alpha 0.0


style notify_frame is empty
style notify_text is gui_text

style notify_frame:
    ypos gui.notify_ypos

    background Frame("gui/notify.png", gui.notify_frame_borders, tile=gui.frame_tile)
    padding gui.notify_frame_borders.padding

style notify_text:
    properties gui.text_properties("notify")


## NVL screen ##################################################################
##
## This screen is used for NVL-mode dialogue and menus.
##
## http://www.renpy.org/doc/html/screen_special.html#nvl


screen nvl(dialogue, items=None):

    window:
        style "nvl_window"

        has vbox:
            spacing gui.nvl_spacing

        ## Displays dialogue in either a vpgrid or the vbox.
        if gui.nvl_height:

            vpgrid:
                cols 1
                yinitial 1.0

                use nvl_dialogue(dialogue)

        else:

            use nvl_dialogue(dialogue)

        ## Displays the menu, if given. The menu may be displayed incorrectly if
        ## config.narrator_menu is set to True.
        for i in items:

            textbutton i.caption:
                action i.action
                style "nvl_button"

    add SideImage() xalign 0.0 yalign 1.0


screen nvl_dialogue(dialogue):

    for d in dialogue:

        window:
            id d.window_id

            fixed:
                yfit gui.nvl_height is None

                if d.who is not None:

                    text d.who:
                        id d.who_id

                text d.what:
                    id d.what_id


## This controls the maximum number of NVL-mode entries that can be displayed at
## once.
define config.nvl_list_length = 6

style nvl_window is default
style nvl_entry is default

style nvl_label is say_label
style nvl_dialogue is say_dialogue

style nvl_button is button
style nvl_button_text is button_text

style nvl_window:
    xfill True
    yfill True

    background "gui/nvl.png"
    padding gui.nvl_borders.padding

style nvl_entry:
    xfill True
    ysize gui.nvl_height

style nvl_label:
    xpos gui.nvl_name_xpos
    xanchor gui.nvl_name_xalign
    ypos gui.nvl_name_ypos
    yanchor 0.0
    xsize gui.nvl_name_width
    min_width gui.nvl_name_width
    textalign gui.nvl_name_xalign

style nvl_dialogue:
    xpos gui.nvl_text_xpos
    xanchor gui.nvl_text_xalign
    ypos gui.nvl_text_ypos
    xsize gui.nvl_text_width
    min_width gui.nvl_text_width
    textalign gui.nvl_text_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_thought:
    xpos gui.nvl_thought_xpos
    xanchor gui.nvl_thought_xalign
    ypos gui.nvl_thought_ypos
    xsize gui.nvl_thought_width
    min_width gui.nvl_thought_width
    textalign gui.nvl_thought_xalign
    layout ("subtitle" if gui.nvl_text_xalign else "tex")

style nvl_button:
    properties gui.button_properties("nvl_button")
    xpos gui.nvl_button_xpos
    xanchor gui.nvl_button_xalign

style nvl_button_text:
    properties gui.text_properties("nvl_button")



################################################################################
## Mobile Variants
################################################################################

style pref_vbox:
    variant "medium"
    xsize 450

## Since a mouse may not be present, we replace the quick menu with a version
## that uses fewer and bigger buttons that are easier to touch.
screen quick_menu():
    variant "touch"

    zorder 100

    if quick_menu:

        hbox:
            style_prefix "quick"

            xalign 0.5
            yalign 1.0

            textbutton _("回退") action Rollback()
            textbutton _("快进") action Skip() alternate Skip(fast=True, confirm=True)
            textbutton _("自动") action Preference("auto-forward", "toggle")
            textbutton _("菜单") action ShowMenu()


style window:
    variant "small"
    background "gui/phone/textbox.png"

style nvl_window:
    variant "small"
    background "gui/phone/nvl.png"

style main_menu_frame:
    variant "small"
    background "gui/phone/overlay/main_menu.png"

style game_menu_outer_frame:
    variant "small"
    background "gui/phone/overlay/game_menu.png"

style game_menu_navigation_frame:
    variant "small"
    xsize 340

style game_menu_content_frame:
    variant "small"
    top_margin 0

style game_menu_viewport:
    variant "small"
    xsize 870

style pref_vbox:
    variant "small"
    xsize 400

style slider_pref_vbox:
    variant "small"
    xsize None

style slider_pref_slider:
    variant "small"
    xsize 600

# Shrink the title.
style main_menu_vbox:
    variant "small"
    xsize 900


################################################################################
## 自定义界面：选关 / 通关 / 失败
################################################################################

## 选关界面
screen level_select():

    tag menu
    modal True

    key "ctrl_shift_K_u" action Function(toggle_teacher_demo)

    add "bg title"

    vbox:
        xalign 0.5
        ypos 26
        spacing 6

        text _("选择关卡"):
            xalign 0.5
            size 54
            bold True
            color "#ffffff"
            outlines [(3, "#0a3d62", 0, 0), (1, "#000000", 0, 0)]

        $ _end_got, _end_total = total_ending_counts()
        $ _rank_name = __(get_current_rank()[0][2])
        if TeacherDemo.enabled:
            text _("演示模式已开启 · 全部 15 关已开放（不改写存档）· 总星数 [total_stars()] / [len(CHAPTER_NAMES) * 3] ★"):
                xalign 0.5
                size 21
                color "#ffe28a"
                outlines [(1, "#000000", 0, 0)]
        else:
            text _("[_rank_name] · 已解锁第 [persistent.unlocked] 关 · 总星数 [total_stars()]/[len(CHAPTER_NAMES) * 3] ★ · 结局 [_end_got]/[_end_total]"):
                xalign 0.5
                size 21
                color "#eaf4ff"
                outlines [(1, "#000000", 0, 0)]

    grid 5 3:
        xalign 0.5
        yalign 0.48
        spacing 16

        for i in range(1, 16):

            if i <= persistent.unlocked or TeacherDemo.enabled:

                $ _stars = min(persistent.stars.get(str(i), 0), 3)
                $ _eg, _et = chapter_ending_counts(i)

                button:
                    xysize (170, 96)
                    action Return(i)
                    background Solid("#000000b0")
                    hover_background Solid("#2a9df4cc")

                    vbox:
                        xalign 0.5
                        yalign 0.5
                        text _("第 [i] 关"):
                            xalign 0.5
                            size 23
                            color "#ffffff"
                            outlines [(1, "#000000", 0, 0)]
                        text __(CHAPTER_NAMES[i-1]):
                            xalign 0.5
                            size 16
                            color "#d9e9ff"
                            outlines [(1, "#000000", 0, 0)]
                        text ("{color=#ffd54a}" + "★" * _stars + "{/color}" + "{color=#999999}" + "☆" * (3 - _stars) + "{/color}  {color=#9fb3c8}" + str(_eg) + "/" + str(_et) + "{/color}"):
                            xalign 0.5
                            size 14
                            outlines [(1, "#000000", 0, 0)]

            else:

                button:
                    xysize (170, 96)
                    action None
                    background Solid("#00000060")

                    vbox:
                        xalign 0.5
                        yalign 0.5
                        text _("第 [i] 关"):
                            xalign 0.5
                            size 23
                            color "#8a8a8a"
                        text _("未解锁"):
                            xalign 0.5
                            size 16
                            color "#6f6f6f"

    # 特别番外关：扮演 96110 反诈小小接线员（全通 15 关或演示模式解锁）
    $ _b96_ok = bonus_96110_unlocked()
    $ _b96_stars = min(int(persistent.bonus_96110_stars or 0), 3)
    $ _b96_clr = bonus_96110_cleared_count()

    if _b96_ok:
        button:
            style "bonus_96110_button"
            xalign 0.5
            yalign 0.82
            action Return("bonus_96110")

            hbox:
                xfill True
                yalign 0.5
                spacing 12
                text _("★ 特别番外关：扮演 96110 反诈小小接线员"):
                    style "bonus_96110_title"
                    yalign 0.5
                if _b96_stars > 0:
                    text ("{color=#ffd54a}" + "★" * _b96_stars + "{/color}{color=#8ea8c3}" + "☆" * (3 - _b96_stars) + "{/color}"):
                        xalign 1.0
                        yalign 0.5
                        size 20
                else:
                    text _("立即上岗 →"):
                        xalign 1.0
                        yalign 0.5
                        size 18
                        bold True
                        color "#ffe28a"
    else:
        button:
            style "bonus_96110_locked_button"
            xalign 0.5
            yalign 0.82
            action Notify(_("通关全部 15 个主线关卡后，即可解锁「96110 接线员」特别番外关！"))

            hbox:
                xfill True
                yalign 0.5
                text _("特别番外关：扮演 96110 反诈小小接线员"):
                    style "bonus_96110_locked_title"
                    yalign 0.5
                text _("全通 15 关解锁（当前 [_b96_clr]/15）"):
                    xalign 1.0
                    yalign 0.5
                    size 16
                    color "#8ea8c3"

    hbox:
        xalign 0.5
        yalign 0.93
        spacing 18

        textbutton _("口诀与骗术档案"):
            style "level_select_bottom_button"
            action Show("tips_handbook", initial_tab="tips")

        textbutton _("段位与勋章墙"):
            style "level_select_bottom_button"
            action Show("tips_handbook", initial_tab="badges")

        if quiz_is_unlocked():
            textbutton _("60秒快问快答"):
                style "level_select_quiz_button"
                action Function(open_quiz_challenge)
        else:
            textbutton _("60秒快问快答（3关解锁）"):
                style "level_select_quiz_locked_button"
                action Function(open_quiz_challenge)

        textbutton _("返回主菜单"):
            style "level_select_bottom_button"
            action MainMenu(confirm=False)


transform result_appear:
    on show:
        alpha 0.0
        linear 0.3 alpha 1.0


style result_button is button:
    xsize 260
    ysize 50
    background Solid("#0a2540cc")
    hover_background Solid("#2a9df4dd")

style result_button_text is button_text:
    size 26
    xalign 0.5
    color "#ffffff"
    hover_color "#ffe28a"
    outlines [(1, "#000000", 0, 0)]

style level_select_bottom_button is button:
    xsize 240
    ysize 48
    background Solid("#0a2540cc")
    hover_background Solid("#2a9df4dd")

style level_select_bottom_button_text is button_text:
    size 22
    xalign 0.5
    yalign 0.5
    color "#ffffff"
    hover_color "#ffe28a"
    outlines [(1, "#000000", 0, 0)]

style level_select_quiz_button is button:
    xsize 248
    ysize 48
    background Solid("#b45309dd")
    hover_background Solid("#f59e0bee")

style level_select_quiz_button_text is button_text:
    size 22
    bold True
    xalign 0.5
    yalign 0.5
    color "#fffbeb"
    hover_color "#ffffff"
    outlines [(1, "#000000", 0, 0)]

style level_select_quiz_locked_button is button:
    xsize 248
    ysize 48
    background Solid("#0a1c2eaa")
    hover_background Solid("#1a3550cc")

style level_select_quiz_locked_button_text is button_text:
    size 18
    xalign 0.5
    yalign 0.5
    color "#9fb3c8"
    hover_color "#dbeafe"
    outlines [(1, "#000000", 0, 0)]

style bonus_96110_button is button:
    xsize 914
    ysize 46
    padding (24, 0)
    background Solid("#0c3564e0")
    hover_background Solid("#1d5fa8ee")

style bonus_96110_title is gui_text:
    size 20
    bold True
    color "#ffffff"
    outlines [(1, "#000000", 0, 0)]

style bonus_96110_locked_button is button:
    xsize 914
    ysize 46
    padding (24, 0)
    background Solid("#09192acc")
    hover_background Solid("#122a44dd")

style bonus_96110_locked_title is gui_text:
    size 18
    color "#94a3b8"

style result_tip_frame is frame:
    xalign 0.5
    yalign 0.81
    xminimum 760
    xmaximum 1020
    padding (28, 14)
    background Solid("#09223dd8")

style result_tip_title is gui_text:
    xalign 0.5
    size 18
    bold True
    color "#ffd54a"
    outlines [(1, "#000000", 0, 0)]

style result_tip_text is gui_text:
    xalign 0.5
    text_align 0.5
    size 22
    color "#ffffff"
    outlines [(1, "#000000", 0, 0)]


## 通关结算界面（方案A：底部居中半透明口诀横幅 + 下一关/再玩一次/返回选关）
screen level_clear(chapter, stars, tip):

    tag menu
    modal True

    fixed at result_appear:

        if stars >= 3:
            add "bg clear3"
        elif stars == 2:
            add "bg clear2"
        else:
            add "bg clear1"

        if tip:
            frame:
                style "result_tip_frame"
                vbox:
                    xalign 0.5
                    spacing 4
                    text _("本关防骗口诀") style "result_tip_title"
                    text __(tip) style "result_tip_text"

        hbox:
            xalign 0.5
            yalign 0.935
            spacing 28

            if chapter < len(CHAPTER_NAMES):
                textbutton _("下一关") style "result_button" action Return(("next", chapter))

            if stars < 3:
                textbutton _("再玩一次") style "result_button" action Return(("retry", chapter))

            textbutton _("返回选关") style "result_button" action Return(("back", chapter))


## 被骗结算界面
screen level_fail(chapter, tip):

    tag menu
    modal True

    fixed at result_appear:

        add "bg fail"

        if tip:
            frame:
                style "result_tip_frame"
                vbox:
                    xalign 0.5
                    spacing 4
                    text _("本关防骗口诀") style "result_tip_title"
                    text __(tip) style "result_tip_text"

        hbox:
            xalign 0.5
            yalign 0.935
            spacing 36

            textbutton _("重新挑战") style "result_button" action Return("retry")
            textbutton _("返回选关") style "result_button" action Return("back")


## 防诈口诀手册与骗术档案弹窗已迁移至 game/archive_ui.rpy
style handbook_tip_text is gui_text:
    size 20
    color "#ffffff"
