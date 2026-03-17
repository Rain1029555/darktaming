## 八月剧情文件

# 8月主线开始
label aug_start:
    scene bg august
    with dissolve
    
    "八月，夏末的暴雨季，战斗进入关键阶段。"
    
    "总攻计划确定，将在月末的满月之夜发动。"
    
    s "这将是一场决定性的战斗。"
    s "你的血脉，你的责任，都在这一刻了。"
    z "我明白，主教大人。我不会让前辈们蒙羞。"
    
    $ sc += 12
    $ zx += 15
    $ advance_time(10)
    $ current_day_formatted = get_day_formatted()
    $ show_main_event = False
    
    "最后的战前准备和动员，时间过去了10天..."
    
    call show_interact_panel
    return

# 8月专属养成事件
label bed_event_aug:
    "八月的夜晚，暴雨倾盆，雷声隆隆。"
    "在雷雨中思考着即将到来的战斗。"
    $ zx += 9
    $ sc += 4
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在雷雨声中坚定了战斗的决心。"
    call check_month_change
    call show_interact_panel
    return

label desk_event_aug:
    "最后一次检查战术和装备。"
    "八月的学习是实战前的最后准备。"
    $ vx += 12
    $ zx += 8
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "完成了最后的战前准备，信心十足。"
    call check_month_change
    call show_interact_panel
    return

label table_event_aug:
    "战前的最后一餐格外丰盛。"
    "厨师准备了能够增强体力的特殊料理。"
    $ qm += 8
    $ zx += 6
    $ sc += 4
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "战前的大餐，充满了战友间的温情。"
    call check_month_change
    call show_interact_panel
    return

label door_event_aug:
    "暴雨中的最后一次侦察。"
    "确认了吸血鬼在雨天的防御弱点。"
    $ sc += 11
    $ zx += 10
    $ vx += 6
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在暴雨中发现了敌人的致命弱点。"
    call check_month_change
    call show_interact_panel
    return