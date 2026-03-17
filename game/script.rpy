init python:
    def advance_time(days=1):
        """推进指定天数"""
        store.current_day += days
        store.day_counter += days
        
        # 获取当前月份的索引
        month_index = MONTHS.index(store.current_month)
        original_month = store.current_month
        
        # 检查是否需要切换到下个月
        while store.current_day > MONTH_DAYS[month_index]:
            store.current_day -= MONTH_DAYS[month_index]
            month_index = (month_index + 1) % 12
            store.current_month = MONTHS[month_index]
            
            # 跨月时重置标记，下月需要显示主线
            if store.current_month != original_month:
                store.show_main_event = True

    def get_day_formatted():
        """获取格式化后的日期（序数词格式）"""
        if store.current_day in [1, 21, 31]:
            suffix = "st"
        elif store.current_day in [2, 22]:
            suffix = "nd"
        elif store.current_day in [3, 23]:
            suffix = "rd"
        else:
            suffix = "th"
        
        return str(store.current_day) + suffix

    persistent.cg1 = False

    def unlock_cg1():
        """解锁CG1"""
        store.cg1 = True
        persistent.cg1 = True
        renpy.save_persistent()
        renpy.notify("已解锁CG1")
    


# 创建store变量，并初始化为persistent的值
default cg1 = persistent.cg1
default cg2 = persistent.cg2
default cg3 = persistent.cg3


## 全局变量定义
default player_name = "你"
default current_month = "JAN"  # 当前月份（英文大写缩写）
default current_day = 1       # 当前日期（1-31）
default day_counter = 0       # 天数计数器
default current_day_formatted = "1st"  # 格式化日期
default show_main_event = True  # 控制是否显示当月主线
default panel_expanded = False 

# script.rpy - 在全局变量部分添加



# CG解锁函数
python early:
    def unlock_cg(cg_name):
        """解锁指定CG"""
        if hasattr(store, cg_name):
            setattr(store, cg_name, True)
            renpy.notify("已解锁CG：" + cg_name.replace("cg_unlocked_", ""))

# 核心属性变量（必须使用这些变量名）
default vx = 50  # 文明
default sc = 50  # 顺从
default qm = 50  # 亲密
default zx = 50  # 自信

# 月份名称列表（英文大写缩写）
define MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

# 每月天数（非闰年）
define MONTH_DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

## 角色定义
define s = Character("十索尔", color="#ffffff")
define z = Character("[player_name]", color="#ffffff")
define nvla = Character(_(""), color="#c8ffc8", kind=nvl)

## 游戏开始
label start:
    play music 'emeng.mp3'
    
    # 显示时间面板（全局常驻）
    show screen time_panel()
    
    # 玩家命名
    scene bg 2
    with dissolve
    
    # 初始化日期显示变量
    $ current_day_formatted = get_day_formatted()
    
    # 开场剧情
    window hide
    nvl clear
    nvl show dissolve

    python:
        unlock_cg1()
    
    nvla "十六世纪的雾裹住教堂尖顶，铅云凝滞不动..."

    nvla "我是一名牧师，再寻常不过的牧师。"

    nvla "圣袍金线衬着十字架的冷光，是旁人眼中教廷的体面，亦是我的日常。"

    nvla "在圣光的普照下，吸血鬼不再是暗夜的主宰，而是笼子里的牲口。"

    nvla "十八世纪时，他们曾与人类分庭抗礼，让整片大陆溺于猩红的恐惧中。"

    nvla "是我的前辈们，以圣水涤荡污秽，以银钉刺穿心脏，将那些庞大的血族组织连根斩碎。"

    nvla "他们是教廷的荣光，是史册里的传奇，是后人跪拜的英雄。"

    nvla "而我，英雄的后裔，没有惊世的天赋，却守着前辈的信条，握着一柄不轻不重的圣剑。"

    nvla "信徒们望向我时，眼底盛着敬意，言谈间满是对英雄血脉的信服。"

    nvla "但转身的刹那，窃窃私语便如蛆虫般孳生，议论我的资质平平。"

    nvla "他们说，英雄的血脉，终是在我这一代，褪尽锋芒，归于死寂..."

    nvla "至少在旁人眼中是这样..."
    
    nvl clear
    nvl hide dissolve

    $ player_name = renpy.input("大人，请您赐下高贵的名讳：", length=10)
    $ player_name = player_name.strip() or "你"
    
    # 跳转到1月剧情（游戏开始）
    jump jan_start

## 通用的养成交互面板显示函数
label show_interact_panel:
    show screen interact_panel()
    "你可以在本月剩余日期内自由行动..."
    return

## 跨月检查函数
label check_month_change:
    python:
        month_index = MONTHS.index(current_month)
        days_in_month = MONTH_DAYS[month_index]
        
        # 如果超过当月天数，自动跨到下个月
        if current_day > days_in_month:
            current_day = current_day - days_in_month
            month_index = (month_index + 1) % 12
            current_month = MONTHS[month_index]
            current_day_formatted = get_day_formatted()
            show_main_event = True
    
    # 如果跨月了且需要显示主线，跳转到对应月份的主线
    if show_main_event:
        python:
            month_label = current_month.lower() + "_start"
            # 重置标记
            show_main_event = False
        
        # 调用对应月份的主线
        call expression month_label
    
    return

## 通用的养成事件标签（作为默认备用）
label bed_event:
    "你选择了休息..."
    $ zx += 3
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "休息了一天，精神焕发。"
    call check_month_change  # 检查是否跨月
    call show_interact_panel
    return

label desk_event:
    "你坐在书桌前..."
    $ vx += 5
    $ advance_time(2)
    $ current_day_formatted = get_day_formatted()
    "学习了2天，知识有所增长。"
    call check_month_change  # 检查是否跨月
    call show_interact_panel
    return

label table_event:
    "你在餐桌旁用餐..."
    $ qm += 2
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "用餐完毕。"
    call check_month_change  # 检查是否跨月
    call show_interact_panel
    return

label door_event:
    "你走出门外..."
    $ sc += 4
    $ advance_time(1)
    $ current_day_formatted = get_day_formatted()
    "外出了一天。"
    call check_month_change  # 检查是否跨月
    call show_interact_panel

    return