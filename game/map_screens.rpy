################################################################################
## 全局变量
################################################################################

default stamina = 50
default max_stamina = 50
default inventory = []
default inventory_shown = False
default player_x = 400
default companion_x = 340

# 移动状态
default moving_left = False
default moving_right = False

init python:
    def update_player_movement():
        moved = False
        if store.moving_left:
            store.player_x = max(60, store.player_x - 8)
            moved = True
        if store.moving_right:
            store.player_x = min(1860, store.player_x + 8)
            moved = True
        if moved:
            store.companion_x = store.player_x - 60 if store.moving_right else store.player_x + 60
            renpy.restart_interaction()

    def reset_day():
        store.stamina = store.max_stamina

################################################################################
## NPC对话层
################################################################################

screen npc_dialog(npc_name, npc_color, dialog_text, stamina_cost, portrait_color="#ffffff"):
    zorder 400
    modal True
    
    add Solid("#00000066")
    
    frame:
        xpos 100 ypos 200
        xsize 300 ysize 500
        background Solid(portrait_color + "DD")
        text npc_name:
            xalign 0.5 yalign 0.5
            size 32 color "#fff"
    
    frame:
        xpos 450 ypos 300
        xsize 1000 ysize 300
        background Solid("#1a1a2eEE")
        vbox:
            xpos 30 ypos 20 spacing 15
            text "[npc_name]" size 28 color npc_color
            text dialog_text size 24 color "#ddd"
            null height 20
            textbutton "继续" xsize 150 ysize 50 text_size 24 text_color "#fff" background Solid("#44aa44") hover_background Solid("#66cc66"):
                action [SetVariable("stamina", stamina - stamina_cost), Hide("npc_dialog")]

################################################################################
## 体力条
################################################################################

screen stamina_bar():
    zorder 300
    frame:
        xpos 600 ypos 20 xsize 220 ysize 60
        background Solid("#00000099")
        hbox:
            spacing 8 xalign 0.5 yalign 0.5
            text "体力:" size 22 color "#fff"
            bar value stamina range max_stamina xsize 120 ysize 18 left_bar Solid("#44dd44") right_bar Solid("#333333") yalign 0.5
            text "[stamina]/[max_stamina]" size 18 color "#aaffaa"

################################################################################
## 道具面板
################################################################################



screen inventory_panel():
    zorder 350
    $ inv_x = 1600 if inventory_shown else 1890
    frame:
        at transform:
            subpixel True
            xpos inv_x
            easein 1.0 xpos (1600 if inventory_shown else 1890)ypos 150 xsize 320 ysize 500
        background Solid("#1a1a2eDD")
        
            
        text "【道具栏】" size 26 color "#ffdd88"
        null height 5
        if len(inventory) == 0:
            text "空空如也..." size 20 xpos 100 ypos 100 color "#888"
        for item in inventory:
            text "• [item]" size 20 color "#ddd"
    textbutton ("<" if inventory_shown else ">"):
        at transform:
            subpixel True
            xpos (inv_x - 35)
            easein 10.0 xpos ((1600 if inventory_shown else 1890) - 35)
        ypos 350 xsize 35 ysize 60 text_size 28 text_color "#fff" background Solid("#333399AA")
        action ToggleVariable("inventory_shown")

################################################################################
## 大地图
################################################################################

screen map_panel():
    add 'images/MAP.jpg'
    tag menu
    zorder 100
    modal True
    
    frame:
        xalign 0.5 yalign 0.5 xsize 1000 ysize 700
        vbox:
            xalign 0.5 ypos 30 spacing 25
            text "— 大地图 —" xalign 0.5 size 48 color "#ffdd88"
            null height 20
            grid 2 3:
                spacing 30 xalign 0.5
                textbutton "返回府邸" xsize 380 ysize 80 text_size 32 text_color "#fff" background Solid("#664422") hover_background Solid("#886633") hover_sound "audio/hover.ogg" activate_sound "audio/click.ogg" action [Hide("map_panel"), Show("interact_panel", transition=dissolve)]
                textbutton "餐  厅" xsize 380 ysize 80 text_size 32 text_color "#fff" background Solid("#553322") hover_background Solid("#774433") hover_sound "audio/hover.ogg" activate_sound "audio/click.ogg" action [Hide("map_panel"), Show("restaurant_panel", transition=dissolve)]
                textbutton "书  馆" xsize 380 ysize 80 text_size 32 text_color "#fff" background Solid("#334455") hover_background Solid("#446677") hover_sound "audio/hover.ogg" activate_sound "audio/click.ogg" action [Hide("map_panel"), Show("library_panel", transition=dissolve)]
                textbutton "礼  堂" xsize 380 ysize 80 text_size 32 text_color "#fff" background Solid("#445533") hover_background Solid("#667744") hover_sound "audio/hover.ogg" activate_sound "audio/click.ogg" action [Hide("map_panel"), Show("hall_panel", transition=dissolve)]
                textbutton "教  堂" xsize 380 ysize 80 text_size 32 text_color "#fff" background Solid("#443355") hover_background Solid("#665577") hover_sound "audio/hover.ogg" activate_sound "audio/click.ogg" action [Hide("map_panel"), Show("church_panel", transition=dissolve)]
                textbutton "市  场" xsize 380 ysize 80 text_size 32 text_color "#fff" background Solid("#554433") hover_background Solid("#776655") hover_sound "audio/hover.ogg" activate_sound "audio/click.ogg" action [Hide("map_panel"), Show("market_panel", transition=dissolve)]
    use stamina_bar
    use time_panel

################################################################################
## 餐厅
################################################################################

screen restaurant_panel():
    tag menu
    zorder 100
    add Solid("#3a2211")
    add Solid("#666655", xsize=1920, ysize=120) ypos 830
    text "餐厅" xalign 0.5 ypos 20 size 40 color "#ffdd88"

    add Solid("#44bb44", xsize=30, ysize=50) xpos 500 ypos 780
    text "老板" xpos 490 ypos 760 size 16 color "#8f8"
    imagebutton xpos 485 ypos 760 xsize 60 ysize 80 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 5, 
            Show("npc_dialog", npc_name="餐厅老板", npc_color="#44bb44", dialog_text="欢迎光临！今天有新鲜的面包和炖菜，要来点吗？", stamina_cost=5, portrait_color="#44bb44"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足，请回府邸休息。", stamina_cost=0, portrait_color="#333333"))

    add Solid("#ddbb22", xsize=30, ysize=50) xpos 1200 ypos 780
    text "顾客" xpos 1190 ypos 760 size 16 color "#dd8"
    imagebutton xpos 1185 ypos 760 xsize 60 ysize 80 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 3,
            Show("npc_dialog", npc_name="食客", npc_color="#ddbb22", dialog_text="这里的菜味道不错，你也来尝尝吧。", stamina_cost=3, portrait_color="#ddbb22"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足。", stamina_cost=0, portrait_color="#333333"))

    add Solid("#4488ff", xsize=30, ysize=50) xpos player_x ypos 780
    text "主角" xpos (player_x - 5) ypos 760 size 14 color "#88f"
    add Solid("#ff88aa", xsize=26, ysize=44) xpos companion_x ypos 786
    text "同伴" xpos (companion_x - 5) ypos 768 size 12 color "#f8a"

    key "K_LEFT" action [SetVariable("moving_left", True), SetVariable("moving_right", False)]
    key "K_RIGHT" action [SetVariable("moving_right", True), SetVariable("moving_left", False)]
    key "K_a" action [SetVariable("moving_left", True), SetVariable("moving_right", False)]
    key "K_d" action [SetVariable("moving_right", True), SetVariable("moving_left", False)]
    key "keyup_K_LEFT" action SetVariable("moving_left", False)
    key "keyup_K_RIGHT" action SetVariable("moving_right", False)
    key "keyup_K_a" action SetVariable("moving_left", False)
    key "keyup_K_d" action SetVariable("moving_right", False)
    timer 0.05 repeat True action Function(update_player_movement)

    textbutton "返回大地图" xpos 30 ypos 900 text_size 24 text_color "#ffcc44" hover_sound "audio/hover.ogg" activate_sound "audio/click.ogg" action [Hide("restaurant_panel"), Show("map_panel", transition=dissolve)]
    use stamina_bar
    use inventory_panel
    use time_panel

################################################################################
## 书馆
################################################################################

screen library_panel():
    tag menu
    zorder 100
    add Solid("#223344")
    add Solid("#666655", xsize=1920, ysize=120) ypos 830
    text "书馆" xalign 0.5 ypos 20 size 40 color "#aaccff"

    add Solid("#8B4513", xsize=60, ysize=80) xpos 400 ypos 750
    text "书架" xpos 395 ypos 730 size 14 color "#a86"
    imagebutton xpos 385 ypos 730 xsize 90 ysize 110 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 8,
            Show("npc_dialog", npc_name="系统", npc_color="#aaccff", dialog_text="你翻阅了一本古老的典籍，学到了一些新知识。（文明+1）", stamina_cost=8, portrait_color="#8B4513"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足。", stamina_cost=0, portrait_color="#333333"))

    add Solid("#9944cc", xsize=30, ysize=50) xpos 550 ypos 780
    text "管理员" xpos 535 ypos 760 size 16 color "#c8f"
    imagebutton xpos 535 ypos 760 xsize 60 ysize 80 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 5,
            Show("npc_dialog", npc_name="图书管理员", npc_color="#9944cc", dialog_text="安静点。这里有很多珍贵的典籍，感兴趣可以翻阅。", stamina_cost=5, portrait_color="#9944cc"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足。", stamina_cost=0, portrait_color="#333333"))

    add Solid("#ddbb22", xsize=30, ysize=50) xpos 1100 ypos 780
    text "学者" xpos 1090 ypos 760 size 16 color "#dd8"
    imagebutton xpos 1085 ypos 760 xsize 60 ysize 80 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 3,
            Show("npc_dialog", npc_name="学者", npc_color="#ddbb22", dialog_text="知识就是力量，多读书对你有益处。", stamina_cost=3, portrait_color="#ddbb22"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足。", stamina_cost=0, portrait_color="#333333"))

    add Solid("#4488ff", xsize=30, ysize=50) xpos player_x ypos 780
    text "主角" xpos (player_x - 5) ypos 760 size 14 color "#88f"
    add Solid("#ff88aa", xsize=26, ysize=44) xpos companion_x ypos 786
    text "同伴" xpos (companion_x - 5) ypos 768 size 12 color "#f8a"

    key "K_LEFT" action [SetVariable("moving_left", True), SetVariable("moving_right", False)]
    key "K_RIGHT" action [SetVariable("moving_right", True), SetVariable("moving_left", False)]
    key "K_a" action [SetVariable("moving_left", True), SetVariable("moving_right", False)]
    key "K_d" action [SetVariable("moving_right", True), SetVariable("moving_left", False)]
    key "keyup_K_LEFT" action SetVariable("moving_left", False)
    key "keyup_K_RIGHT" action SetVariable("moving_right", False)
    key "keyup_K_a" action SetVariable("moving_left", False)
    key "keyup_K_d" action SetVariable("moving_right", False)
    timer 0.05 repeat True action Function(update_player_movement)

    textbutton "返回大地图" xpos 30 ypos 900 text_size 24 text_color "#ffcc44" hover_sound "audio/hover.ogg" activate_sound "audio/click.ogg" action [Hide("library_panel"), Show("map_panel", transition=dissolve)]
    use stamina_bar
    use inventory_panel
    use time_panel

################################################################################
## 礼堂
################################################################################

screen hall_panel():
    tag menu
    zorder 100
    add Solid("#334422")
    add Solid("#666655", xsize=1920, ysize=120) ypos 830
    text "礼堂" xalign 0.5 ypos 20 size 40 color "#ccddaa"

    add Solid("#44bb44", xsize=30, ysize=50) xpos 600 ypos 780
    text "司仪" xpos 590 ypos 760 size 16 color "#8f8"
    imagebutton xpos 585 ypos 760 xsize 60 ysize 80 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 5,
            Show("npc_dialog", npc_name="司仪", npc_color="#44bb44", dialog_text="今天有一场重要的典礼要举行，请保持肃穆。", stamina_cost=5, portrait_color="#44bb44"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足。", stamina_cost=0, portrait_color="#333333"))

    add Solid("#cc4444", xsize=30, ysize=50) xpos 1300 ypos 780
    text "贵族" xpos 1290 ypos 760 size 16 color "#f88"
    imagebutton xpos 1285 ypos 760 xsize 60 ysize 80 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 3,
            Show("npc_dialog", npc_name="贵族", npc_color="#cc4444", dialog_text="礼仪是文明的基石，你说对吗？", stamina_cost=3, portrait_color="#cc4444"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足。", stamina_cost=0, portrait_color="#333333"))

    add Solid("#4488ff", xsize=30, ysize=50) xpos player_x ypos 780
    text "主角" xpos (player_x - 5) ypos 760 size 14 color "#88f"
    add Solid("#ff88aa", xsize=26, ysize=44) xpos companion_x ypos 786
    text "同伴" xpos (companion_x - 5) ypos 768 size 12 color "#f8a"

    key "K_LEFT" action [SetVariable("moving_left", True), SetVariable("moving_right", False)]
    key "K_RIGHT" action [SetVariable("moving_right", True), SetVariable("moving_left", False)]
    key "K_a" action [SetVariable("moving_left", True), SetVariable("moving_right", False)]
    key "K_d" action [SetVariable("moving_right", True), SetVariable("moving_left", False)]
    key "keyup_K_LEFT" action SetVariable("moving_left", False)
    key "keyup_K_RIGHT" action SetVariable("moving_right", False)
    key "keyup_K_a" action SetVariable("moving_left", False)
    key "keyup_K_d" action SetVariable("moving_right", False)
    timer 0.05 repeat True action Function(update_player_movement)

    textbutton "返回大地图" xpos 30 ypos 900 text_size 24 text_color "#ffcc44" hover_sound "audio/hover.ogg" activate_sound "audio/click.ogg" action [Hide("hall_panel"), Show("map_panel", transition=dissolve)]
    use stamina_bar
    use inventory_panel
    use time_panel

################################################################################
## 教堂
################################################################################

screen church_panel():
    tag menu
    zorder 100
    add Solid("#332244")
    add Solid("#666655", xsize=1920, ysize=120) ypos 830
    text "教堂" xalign 0.5 ypos 20 size 40 color "#ccaaff"

    add Solid("#9944cc", xsize=30, ysize=50) xpos 500 ypos 780
    text "神父" xpos 490 ypos 760 size 16 color "#c8f"
    imagebutton xpos 485 ypos 760 xsize 60 ysize 80 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 5,
            Show("npc_dialog", npc_name="神父", npc_color="#9944cc", dialog_text="愿神灵保佑你，孩子。有什么需要忏悔的吗？", stamina_cost=5, portrait_color="#9944cc"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足。", stamina_cost=0, portrait_color="#333333"))

    add Solid("#ddbb22", xsize=30, ysize=50) xpos 1200 ypos 780
    text "信徒" xpos 1190 ypos 760 size 16 color "#dd8"
    imagebutton xpos 1185 ypos 760 xsize 60 ysize 80 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 3,
            Show("npc_dialog", npc_name="信徒", npc_color="#ddbb22", dialog_text="我每天都来这里祈祷，心灵会感到平静。", stamina_cost=3, portrait_color="#ddbb22"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足。", stamina_cost=0, portrait_color="#333333"))

    add Solid("#4488ff", xsize=30, ysize=50) xpos player_x ypos 780
    text "主角" xpos (player_x - 5) ypos 760 size 14 color "#88f"
    add Solid("#ff88aa", xsize=26, ysize=44) xpos companion_x ypos 786
    text "同伴" xpos (companion_x - 5) ypos 768 size 12 color "#f8a"

    key "K_LEFT" action [SetVariable("moving_left", True), SetVariable("moving_right", False)]
    key "K_RIGHT" action [SetVariable("moving_right", True), SetVariable("moving_left", False)]
    key "K_a" action [SetVariable("moving_left", True), SetVariable("moving_right", False)]
    key "K_d" action [SetVariable("moving_right", True), SetVariable("moving_left", False)]
    key "keyup_K_LEFT" action SetVariable("moving_left", False)
    key "keyup_K_RIGHT" action SetVariable("moving_right", False)
    key "keyup_K_a" action SetVariable("moving_left", False)
    key "keyup_K_d" action SetVariable("moving_right", False)
    timer 0.05 repeat True action Function(update_player_movement)

    textbutton "返回大地图" xpos 30 ypos 900 text_size 24 text_color "#ffcc44" hover_sound "audio/hover.ogg" activate_sound "audio/click.ogg" action [Hide("church_panel"), Show("map_panel", transition=dissolve)]
    use stamina_bar
    use inventory_panel
    use time_panel

################################################################################
## 市场
################################################################################

screen market_panel():
    tag menu
    zorder 100
    add Solid("#443322")
    add Solid("#666655", xsize=1920, ysize=120) ypos 830
    text "市场" xalign 0.5 ypos 20 size 40 color "#ffccaa"

    add Solid("#44bb44", xsize=30, ysize=50) xpos 400 ypos 780
    text "商贩" xpos 390 ypos 760 size 16 color "#8f8"
    imagebutton xpos 385 ypos 760 xsize 60 ysize 80 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 5,
            Show("npc_dialog", npc_name="商贩", npc_color="#44bb44", dialog_text="看看我的好货！有药草、干粮，还有稀有的矿石！", stamina_cost=5, portrait_color="#44bb44"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足。", stamina_cost=0, portrait_color="#333333"))

    add Solid("#cc4444", xsize=30, ysize=50) xpos 1050 ypos 780
    text "铁匠" xpos 1040 ypos 760 size 16 color "#f88"
    imagebutton xpos 1035 ypos 760 xsize 60 ysize 80 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 5,
            Show("npc_dialog", npc_name="铁匠", npc_color="#cc4444", dialog_text="需要打造武器或修理装备吗？价钱公道！", stamina_cost=5, portrait_color="#cc4444"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足。", stamina_cost=0, portrait_color="#333333"))

    add Solid("#ddbb22", xsize=30, ysize=50) xpos 1500 ypos 780
    text "旅人" xpos 1490 ypos 760 size 16 color "#dd8"
    imagebutton xpos 1485 ypos 760 xsize 60 ysize 80 idle Solid("#ffffff00") hover Solid("#ffffff22"):
        action If(stamina >= 3,
            Show("npc_dialog", npc_name="旅人", npc_color="#ddbb22", dialog_text="我从远方来，这个城镇真热闹啊。", stamina_cost=3, portrait_color="#ddbb22"),
            Show("npc_dialog", npc_name="系统", npc_color="#ff4444", dialog_text="体力不足。", stamina_cost=0, portrait_color="#333333"))

    add 'images/q.png' xpos player_x ypos 780
    text "主角和ssr" xpos (player_x - 5) ypos 760 size 14 color "#88f"


    key "K_LEFT" action [SetVariable("moving_left", True), SetVariable("moving_right", False)]
    key "K_RIGHT" action [SetVariable("moving_right", True), SetVariable("moving_left", False)]
    key "K_a" action [SetVariable("moving_left", True), SetVariable("moving_right", False)]
    key "K_d" action [SetVariable("moving_right", True), SetVariable("moving_left", False)]
    key "keyup_K_LEFT" action SetVariable("moving_left", False)
    key "keyup_K_RIGHT" action SetVariable("moving_right", False)
    key "keyup_K_a" action SetVariable("moving_left", False)
    key "keyup_K_d" action SetVariable("moving_right", False)
    timer 0.05 repeat True action Function(update_player_movement)

    textbutton "返回大地图" xpos 30 ypos 900 text_size 24 text_color "#ffcc44" hover_sound "audio/hover.ogg" activate_sound "audio/click.ogg" action [Hide("market_panel"), Show("map_panel", transition=dissolve)]
    use stamina_bar
    use inventory_panel
    use time_panel