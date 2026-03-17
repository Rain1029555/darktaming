## 十一月剧情文件

# 11月主线开始
label nov_start:
    scene bg november
    with dissolve
    
    "十一月，初冬来临，你开始担任新职务：训练教官。"
    
    "负责训练新一代的牧师和猎魔人。"
    
    s "把你的经验传授给年轻人，这是延续传统的最好方式。"
    z "我会尽力培养出优秀的后继者。"
    
    $ qm += 12
    $ sc += 18
    $ vx += 20
    $ advance_time(12)
    $ current_day_formatted = get_day_formatted()
    $ show_main_event = False
    
    "开始制定训练计划和课程，时间过去了12天..."
    
    call show_interact_panel
    return

# 11月专属养成事件
label bed_event_nov:
    "十一月的夜晚寒意渐浓，需要厚被褥了。"
    "壁炉重新点燃，温暖重回房间。"
    $ zx += 8
    $ qm += 4
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在温暖的房间里度过了舒适的夜晚。"
    call check_month_change
    call show_interact_panel
    return

label desk_event_nov:
    "你编写训练教材和教案。"
    "十一月的学习重点是教育方法和心理学。"
    $ vx += 18
    $ qm += 6
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "完成了系统的训练教材编写。"
    call check_month_change
    call show_interact_panel
    return

label table_event_nov:
    "冬季食材开始占据餐桌。"
    "根茎类蔬菜和储存的谷物成为主食。"
    $ qm += 8
    $ sc += 4
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "享用了一顿温暖的冬季餐食。"
    call check_month_change
    call show_interact_panel
    return

label door_event_nov:
    "初冬的户外训练开始了。"
    "带领学生们在寒风中锻炼意志和体魄。"
    $ sc += 15
    $ zx += 10
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "一天的训练，看到了学生们的进步。"
    call check_month_change
    call show_interact_panel
    return