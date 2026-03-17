## 十二月剧情文件

# 12月主线开始
label dec_start:
    scene bg december
    with dissolve
    
    "十二月，寒冬再临，一年即将结束。"
    
    "你的第一届学生即将毕业，你也收到了新的任命。"
    
    s "教会决定任命你为区域主教，负责北方三个教区。"
    s "这是对你的肯定，也是新的挑战。"
    z "感谢教会的信任，我会继续努力。"
    
    $ vx += 25
    $ sc += 30
    $ zx += 35
    $ qm += 20
    $ advance_time(20)
    $ current_day_formatted = get_day_formatted()
    $ show_main_event = False
    
    "毕业典礼和交接工作，时间过去了20天..."
    
    call show_interact_panel
    return

# 12月专属养成事件
label bed_event_dec:
    "十二月的冬夜，窗外飘着雪花。"
    "在温暖的被窝里回顾一年的历程。"
    $ zx += 15
    $ qm += 8
    $ vx += 5
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在雪夜中反思和成长。"
    call check_month_change
    call show_interact_panel
    return

label desk_event_dec:
    "你准备年终报告和新年计划。"
    "十二月的学习是总结和展望。"
    $ vx += 20
    $ zx += 12
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "完成了年度总结和未来规划。"
    call check_month_change
    call show_interact_panel
    return

label table_event_dec:
    "圣诞和年末的庆祝餐会特别丰盛。"
    "传统的节日美食和温暖的聚会。"
    $ qm += 15
    $ sc += 10
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在节日的气氛中享受了温馨的大餐。"
    call check_month_change
    call show_interact_panel
    return

label door_event_dec:
    "雪中漫步，感受年末的宁静。"
    "城市的装饰和人们的笑容，充满了节日气氛。"
    $ sc += 12
    $ qm += 10
    $ zx += 8
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在雪中感受到了和平与喜悦。"
    call check_month_change
    call show_interact_panel
    return