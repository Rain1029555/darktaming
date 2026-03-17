## 五月剧情文件

# 5月主线开始
label may_start:
    scene bg may
    with dissolve
    
    "五月，春末夏初，阳光明媚。"
    
    "调查有了重大发现：一个古老的吸血鬼家族正在暗中活动。"
    
    s "情况紧急，必须在他们壮大前采取行动。"
    s "你是英雄的后裔，这次任务的关键人物。"
    z "我会竭尽全力，主教大人。"
    
    $ zx += 8
    $ sc += 5
    $ advance_time(6)
    $ current_day_formatted = get_day_formatted()
    $ show_main_event = False
    
    "你开始进行战斗训练和战术准备。时间过去了6天..."
    
    call show_interact_panel
    return

# 5月专属养成事件
label bed_event_may:
    "五月的夜晚温暖宜人，可以开窗睡觉了。"
    "晚风带着花香吹进房间，星空格外明亮。"
    $ zx += 8
    $ qm += 3
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在花香和星空下度过了美好的一夜。"
    call check_month_change
    call show_interact_panel
    return

label desk_event_may:
    "你研究吸血鬼的历史和弱点，为即将到来的战斗做准备。"
    "古籍中记载了许多对付吸血鬼的方法和圣器。"
    $ vx += 10
    $ zx += 4
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "深入学习了吸血鬼相关知识，信心大增。"
    call check_month_change
    call show_interact_panel
    return

label table_event_may:
    "五月是各种水果成熟的季节。"
    "餐桌上有新鲜的草莓、樱桃和杏子。"
    $ qm += 6
    $ zx += 2
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "享受了一顿甜美的水果盛宴。"
    call check_month_change
    call show_interact_panel
    return

label door_event_may:
    "阳光明媚，你走出教堂进行训练。"
    "剑术和圣术的练习，为战斗做准备。"
    $ sc += 7
    $ zx += 5
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "训练了一天，战斗技巧有所提升。"
    call check_month_change
    call show_interact_panel
    return