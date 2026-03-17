## 二月剧情文件

# 2月主线开始
label feb_start:
    scene bg february
    with dissolve
    
    "二月，冰雪开始消融，空气中带着一丝春意。"
    
    "你在孤儿院的工作已经进行了一个月。孩子们从最初的拘谨，到现在已经会围着你问问题了。"
    
    s "看来你在孤儿院做得不错，孩子们很喜欢你。"
    z "我只是做了该做的事，主教大人。"
    s "很好。现在有新的任务：协助准备下个月的春季布道会。"
    
    $ vx += 4
    $ qm += 3
    $ advance_time(3)
    $ current_day_formatted = get_day_formatted()
    $ show_main_event = False
    
    "你开始准备布道会的材料。时间过去了3天..."
    
    call show_interact_panel
    return

# 2月专属养成事件
label bed_event_feb:
    "二月夜晚依然寒冷，但被褥可以稍微薄一些了。"
    "窗外偶尔能听到冰雪融化的滴答声。"
    $ zx += 4
    $ qm += 1
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "二月的一夜，梦中似乎有春的气息。"
    call check_month_change
    call show_interact_panel
    return

label desk_event_feb:
    "你研究着关于春季的经文，准备布道会的内容。"
    "春天的主题是'重生与希望'，与一月的主题呼应。"
    $ vx += 7
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "为春季布道会准备了两天，思路逐渐清晰。"
    call check_month_change
    call show_interact_panel
    return

label table_event_feb:
    "厨房开始准备一些春季食材，蔬菜比上月丰富了一些。"
    "加了香草的热汤驱散了最后一丝寒意。"
    $ qm += 3
    $ sc += 1
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "品尝到了初春的味道。"
    call check_month_change
    call show_interact_panel
    return

label door_event_feb:
    "走出门外，发现街道上的积雪已经开始融化。"
    "树枝上冒出小小的嫩芽，春天的气息扑面而来。"
    $ sc += 5
    $ vx += 4
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "观察到了春天的迹象，心情愉悦。"
    call check_month_change
    call show_interact_panel
    return