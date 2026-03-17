## 四月剧情文件

# 4月主线开始
label apr_start:
    scene bg april
    with dissolve
    
    "四月，春雨绵绵，万物生长。"
    
    "经过调查，你发现城西确实有不寻常的痕迹。"
    
    s "你的调查报告我看过了。情况比预想的复杂。"
    s "教廷决定派遣一支小队支援你，继续深入调查。"
    z "感谢主教大人的信任。"
    
    $ sc += 6
    $ zx += 4
    $ advance_time(5)
    $ current_day_formatted = get_day_formatted()
    $ show_main_event = False
    
    "你与支援小队汇合，制定了详细的调查计划。时间过去了5天..."
    
    call show_interact_panel
    return

# 4月专属养成事件
label bed_event_apr:
    "四月的夜晚，春雨敲打着窗户。"
    "雨声如催眠曲，让人睡得格外香甜。"
    $ zx += 7
    $ qm += 1
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在雨声中安眠一夜。"
    call check_month_change
    call show_interact_panel
    return

label desk_event_apr:
    "你研究雨天的布道技巧，以及如何在恶劣天气进行调查。"
    "四月的学习充满了实用性和策略性。"
    $ vx += 8
    $ sc += 3
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "学习了战术和调查技巧，收获颇丰。"
    call check_month_change
    call show_interact_panel
    return

label table_event_apr:
    "四月是吃新鲜野菜的好时节。"
    "厨房用刚采摘的野菜做了美味的沙拉和汤。"
    $ qm += 4
    $ vx += 2
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "品尝到了春天的精华。"
    call check_month_change
    call show_interact_panel
    return

label door_event_apr:
    "春雨中的街道别有风情。"
    "撑着伞走在雨中，观察着雨中的城市和人们。"
    $ sc += 5
    $ zx += 2
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在春雨中收集到了有用的情报。"
    call check_month_change
    call show_interact_panel
    return