## 九月剧情文件

# 9月主线开始
label sep_start:
    scene bg september
    with dissolve
    
    "九月，秋风送爽，战斗取得了决定性的胜利。"
    
    "吸血鬼家族被彻底击溃，但你也在战斗中身受重伤。"
    
    s "你完成了不可能的任务，孩子。"
    s "好好养伤，教会和这座城市都欠你一个大人情。"
    z "这是我的职责..."
    
    $ qm += 15
    $ zx += 20
    $ advance_time(15)
    $ current_day_formatted = get_day_formatted()
    $ show_main_event = False
    
    "在医护人员的照顾下养伤，时间过去了15天..."
    
    call show_interact_panel
    return

# 9月专属养成事件
label bed_event_sep:
    "九月养伤期间的休息特别重要。"
    "在舒适的床上，伤口慢慢愈合。"
    $ zx += 12
    $ qm += 6
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在休息中恢复，身体逐渐好转。"
    call check_month_change
    call show_interact_panel
    return

label desk_event_sep:
    "养伤期间阅读轻松的书籍和信件。"
    "市民们送来了感谢信，让你感到温暖。"
    $ vx += 5
    $ qm += 10
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "在阅读中感受到了被认可的喜悦。"
    call check_month_change
    call show_interact_panel
    return

label table_event_sep:
    "养伤期间的营养餐特别丰富。"
    "各种滋补的汤品和药材，加速恢复。"
    $ qm += 12
    $ zx += 8
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "营养餐帮助身体快速恢复。"
    call check_month_change
    call show_interact_panel
    return

label door_event_sep:
    "伤愈后第一次走出房间。"
    "秋日的阳光格外温暖，花园里菊花盛开。"
    $ sc += 8
    $ qm += 9
    $ zx += 7
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "沐浴在秋日阳光下，庆祝新生。"
    call check_month_change
    call show_interact_panel
    return