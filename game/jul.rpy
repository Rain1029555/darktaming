## 七月剧情文件

# 7月主线开始
label jul_start:
    scene bg july
    with dissolve
    
    "七月，盛夏酷暑，战斗进入白热化阶段。"
    
    "你带领小队成功突袭了吸血鬼的一个据点，获得了重要情报。"
    
    s "干得漂亮！这是重大的突破。"
    s "根据情报，他们的老巢可能在城北的古堡。"
    z "我们什么时候发动总攻？"
    s "还需要更多准备...耐心，孩子。"
    
    $ zx += 10
    $ sc += 7
    $ vx += 5
    $ advance_time(8)
    $ current_day_formatted = get_day_formatted()
    $ show_main_event = False
    
    "你参与制定总攻计划，并进行最后的准备。时间过去了8天..."
    
    call show_interact_panel
    return

# 7月专属养成事件
label bed_event_jul:
    "七月的夜晚闷热难耐，需要扇子和凉席。"
    "偶尔有雷阵雨带来一丝清凉。"
    $ zx += 5
    $ sc += 2
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在闷热中勉强休息了一夜。"
    call check_month_change
    call show_interact_panel
    return

label desk_event_jul:
    "你研究古堡的地图和防御系统。"
    "七月的学习重点是军事策略和攻城战术。"
    $ vx += 11
    $ sc += 5
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "深入研究了攻城战术，为总攻做准备。"
    call check_month_change
    call show_interact_panel
    return

label table_event_jul:
    "厨房准备了大量的降暑饮食。"
    "绿豆汤、西瓜和凉面，对抗酷暑。"
    $ qm += 4
    $ zx += 3
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "用清凉的食物驱散了暑气。"
    call check_month_change
    call show_interact_panel
    return

label door_event_jul:
    "酷暑难当，但你依然坚持外出侦察。"
    "掌握了吸血鬼在炎热天气的活动规律。"
    $ sc += 9
    $ zx += 7
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "在酷暑中完成侦察任务，获得了重要信息。"
    call check_month_change
    call show_interact_panel
    return