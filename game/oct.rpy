## 十月剧情文件

# 10月主线开始
label oct_start:
    scene bg october
    with dissolve
    
    "十月，深秋时节，你被正式授予荣誉勋章。"
    
    "成为教会最年轻的荣誉牧师，受到了前所未有的尊重。"
    
    s "今天是你应得的荣誉时刻。"
    s "但记住，荣誉也意味着更大的责任。"
    z "我铭记在心，主教大人。"
    
    $ vx += 10
    $ sc += 15
    $ zx += 25
    $ advance_time(7)
    $ current_day_formatted = get_day_formatted()
    $ show_main_event = False
    
    "授勋仪式和各种庆祝活动，时间过去了7天..."
    
    call show_interact_panel
    return

# 10月专属养成事件
label bed_event_oct:
    "十月的夜晚凉爽舒适，适合深度睡眠。"
    "窗外的桂花香飘进房间，梦境甜美。"
    $ zx += 10
    $ qm += 5
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在桂花香中享受了高质量的睡眠。"
    call check_month_change
    call show_interact_panel
    return

label desk_event_oct:
    "你开始整理战斗经验和教训，编写成册。"
    "十月的学习转向了知识传承和教导。"
    $ vx += 15
    $ sc += 8
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "整理了宝贵的战斗经验，准备传授给后人。"
    call check_month_change
    call show_interact_panel
    return

label table_event_oct:
    "十月是收获的季节，餐桌格外丰盛。"
    "新收的谷物、果实和蔬菜，庆祝丰收。"
    $ qm += 10
    $ vx += 4
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "享用了一顿丰收的盛宴。"
    call check_month_change
    call show_interact_panel
    return

label door_event_oct:
    "秋高气爽，适合外出散步和思考。"
    "在落叶中漫步，思考着未来的道路。"
    $ sc += 9
    $ zx += 12
    $ vx += 6
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在秋色中找到了内心的平静和方向。"
    call check_month_change
    call show_interact_panel
    return