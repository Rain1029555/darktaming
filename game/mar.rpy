## 三月剧情文件

# 3月主线开始
label mar_start:
    scene bg march
    with dissolve
    
    "三月，春天正式来临，万物复苏。"
    
    "春季布道会如期举行，你的表现得到了主教的赞赏。"
    
    s "春季布道会很成功，信众们的反响很好。"
    s "现在，有一项更重要的任务：调查城西发生的异常事件。"
    z "异常事件？"
    s "是的，有人说看到了...不该出现的东西。去调查清楚。"
    
    $ zx += 5
    $ vx += 3
    $ advance_time(4)
    $ current_day_formatted = get_day_formatted()
    $ show_main_event = False
    
    "你带着疑惑和任务前往城西。时间过去了4天..."
    
    call show_interact_panel
    return

# 3月专属养成事件
label bed_event_mar:
    "三月的夜晚温暖了许多，不再需要厚重的被褥。"
    "春风从窗户缝隙吹进来，带着泥土和青草的气息。"
    $ zx += 6
    $ qm += 2
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "春夜好眠，醒来精神饱满。"
    call check_month_change
    call show_interact_panel
    return

label desk_event_mar:
    "你查阅关于超自然现象的古籍，为调查做准备。"
    "三月的学习主题转向了神秘学和历史记录。"
    $ vx += 9
    $ zx += 2
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "深入研究了神秘学，对任务有了更多理解。"
    call check_month_change
    call show_interact_panel
    return

label table_event_mar:
    "春季的食材完全丰富起来，餐桌上的色彩鲜艳了许多。"
    "新鲜的蔬菜和刚捕捞的鱼，春天的馈赠。"
    $ qm += 5
    $ vx += 1
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "享用了一顿丰盛的春季大餐。"
    call check_month_change
    call show_interact_panel
    return

label door_event_mar:
    "春风和煦，你走出教堂，看到花园里百花初放。"
    "市民们脱去了厚重的冬装，脸上洋溢着春日的喜悦。"
    $ sc += 4
    $ qm += 3
    $ vx += 2
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在春日的街道上漫步，感受到了生命的活力。"
    call check_month_change
    call show_interact_panel
    return