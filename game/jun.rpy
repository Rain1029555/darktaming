## 六月剧情文件

# 6月主线开始
label jun_start:
    scene bg june
    with dissolve
    
    "六月，夏季正式来临，气温升高。"
    
    "第一次与吸血鬼的交锋，虽然胜利但损失惨重。"
    
    s "这次战斗证明了你的勇气，但也暴露了我们的不足。"
    s "我们需要更强大的圣器和更多的训练。"
    z "我会继续努力的。"
    
    $ sc += 8
    $ zx += 6
    $ vx += 4
    $ advance_time(7)
    $ current_day_formatted = get_day_formatted()
    $ show_main_event = False
    
    "你参与了战后总结和新的训练计划制定。时间过去了7天..."
    
    call show_interact_panel
    return

# 6月专属养成事件
label bed_event_jun:
    "六月的夜晚有些炎热，需要薄被和开窗。"
    "夏夜的虫鸣构成了自然的交响乐。"
    $ zx += 6
    $ qm += 2
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在虫鸣声中休息，恢复了战斗的疲惫。"
    call check_month_change
    call show_interact_panel
    return

label desk_event_jun:
    "你研究战斗记录，分析敌人的战术和弱点。"
    "六月的学习重点是战术分析和总结。"
    $ vx += 9
    $ sc += 4
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "深入分析了战斗经验，为下一次交锋做准备。"
    call check_month_change
    call show_interact_panel
    return

label table_event_jun:
    "夏季的清凉饮食特别受欢迎。"
    "冷汤、沙拉和冰镇水果，消暑又美味。"
    $ qm += 5
    $ vx += 2
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "享用了一顿清凉的夏季大餐。"
    call check_month_change
    call show_interact_panel
    return

label door_event_jun:
    "夏季的白天很长，适合外出训练和侦察。"
    "在阳光下练习圣术，感受光明的力量。"
    $ sc += 8
    $ zx += 6
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在烈日下训练，意志更加坚定。"
    call check_month_change
    call show_interact_panel
    return