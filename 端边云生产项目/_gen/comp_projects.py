# -*- coding: utf-8 -*-
"""综合 4 个项目。四层路线组装文档，第 4 教学学期综合实训选题，全部选做。"""

COMP = []

def add(**k):
    k.setdefault("layer", "综合")
    k.setdefault("course", "综合实训")
    k.setdefault("lang", "python")
    k.setdefault("hours", 4)
    k.setdefault("semester", "4")
    k.setdefault("must", False)
    COMP.append(k)

add(
id="综01", title="门禁刷卡复核与授权", semester="4", must=False,
mcu="Arduino Uno + ESP32 + 树莓派", hours=8,
domain="物联网工程设计与管理", support="综合实训选题；门禁组合路线的组装文档",
item="uid",
scene="把三个已经上过的项目装成一套门禁：端18 的 Uno 读卡，边19 的树莓派按 whitelist.txt 放行，名单外的卡转云02 由教师远程确认，可选端11 的舵机模拟开门。本课不新增传感器原理，练的是三层之间的数据流、接口约定和组装顺序。",
quality="三处看到的卡号一致：Uno 监视器、树莓派放行记录、云侧确认记录。名单只在边侧文件里维护，云侧不保存完整名单。",
knowledge="门禁链路的三跳接口（@E 行、白名单文件、属性设置与回复）、各层职责边界、可选执行机构的接法。",
skill="能按组装步骤把端18、边19、云02 连成一套可演示的门禁，并提交三处一致的证据。",
prep="端18、边19、云02 的工程与器材都已完成。whitelist.txt 由教师维护，一行一个大写十六进制教学卡号。云02 的环境变量已配置。可选：端11 舵机接在 ESP32 上。",
parts="Arduino Uno 与 RFID 模块、ESP32、树莓派、10k 与 20k 电阻；可选舵机。",
wiring="Uno TX 经 10k/20k 分压接 ESP32 GPIO16，共地（同边05）。ESP32 经局域网把合法 JSON 发到树莓派（同边11）。可选舵机接 ESP32 GPIO13，电源与主控分开，共地由教师确认（同端11）。",
point="组装顺序：先通端18到边19的卡号原文，再接云02确认，最后才挂舵机。任何一步 val 对不上就停在该步。",
evidence="名单内卡：Uno、树莓派两处卡号一致且 ok=1。名单外卡：树莓派 ok=0，云02 收到属性设置，教师输入 YES 后控制台看到成功。全程舵机只由 ESP32 本地放行逻辑动作，不由云端回复直接驱动。",
handoff="放行结果是 item=uid 的四键 JSON。云侧只收到这一次放行事件与确认结果，不拿名单文件。综合实训档案装订：三处原文、名单版本、教师确认记录。",
pitfalls=["把名单同步到云侧“方便管理”，破坏了边19定下的边界。", "舵机接在云端回复的分支里，绕过了人在回路。", "三处卡号不一致仍往下走。先查分压和波特率。"],
explain="""本课把三个项目装成一条门禁链路，先画数据流，再按步骤装。

数据流：端18 的 Uno 读卡，输出 @E 行（item=uid，val 为卡号十六进制文本）。ESP32 经分压接收、过白名单、整理成四键 JSON，发布到 lab/edge/G01（沿用边05、边06、边11 的链路）。树莓派按 whitelist.txt 比对，命中 ok=1 放行（边19）。名单外的卡号转云02：控制台下发属性设置，树莓派打印，教师输入 YES 才回复成功。

接口约定：卡号全程是文本，不进数字列；名单只住在边侧文件，云侧不保存完整名单；云端回复不直接开门；可选舵机只接 ESP32 的本地放行逻辑，保持“云不直驱执行机构”。

组装步骤：第一步单跑端18，确认 Uno 监视器出卡号。第二步接分压与边06 白名单，确认 ESP32 串口的 JSON。第三步发布到本地主题，树莓派订阅到同一行。第四步跑本课脚本比对名单。第五步做一次云02 确认演练。第六步可选挂舵机。第七步把 Uno 监视器、树莓派记录、云端确认三处原文装订。任何一步 val 对不上就停在该步查分压和波特率，不带着错往后走。""",
sessions=[
    [
        ("链路回顾", "30分钟", "端18、边19、云02 三份文档速读，画出数据流", "板书三跳接口", "在工单画出本组数据流"),
        ("端18到边19", "60分钟", "分压接线、白名单、本地主题", "先看分压再允许上电", "完成卡号原文到达树莓派"),
        ("名单比对", "40分钟", "whitelist.txt 增删与复测", "演示改名单不改程序", "记录 pass 与 reject 各 3 次"),
        ("整理", "30分钟", "保存三处原文", "抽查 val 一致", "归档"),
    ],
    [
        ("云02演练", "50分钟", "名单外卡号触发远程确认", "强调 YES 前不回复", "记录一次 YES 一次拒绝"),
        ("可选舵机", "40分钟", "端11 舵机接 ESP32 本地放行逻辑", "核对电源分开与共地", "演示命中后舵机动作"),
        ("边界复述", "30分钟", "云不直驱、名单不出边侧", "板书两条红线", "写进工单"),
        ("取证装订", "40分钟", "三处原文加名单版本加确认记录", "抽查一致性", "装订成册"),
    ],
],
code=r'''import sys

def load_list(path):
    cards = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip().upper()
            if line:
                cards.add(line)
    return cards

cards = load_list("whitelist.txt")
print("综01 门禁联动：键盘输入卡号练习；用 USB 串口接端18 时按边15 的方法读行")
uid = input("uid: ").strip().upper()
if not uid:
    sys.exit("没有卡号")
if uid in cards:
    ok = 1
    print("pass 白名单命中，本地放行；可选舵机由 ESP32 本地逻辑驱动")
else:
    ok = 0
    print("reject 名单外卡号，转入云02：控制台下发、教师 YES 才回复成功，本脚本不直接开门")
print(f"@G,id=G01,item=uid,val={uid},unit=hex,ok={ok}")
print('{"id":"G01","item":"uid","val":"' + uid + '","ok":' + str(ok) + "}")
''')

add(
id="综02", title="智能家居灯光告警与语音入口", semester="4", must=False,
mcu="Arduino Uno + ESP32 + 树莓派",
domain="物联网工程设计与管理", support="综合实训选题；智能家居规划路线，缺的三环在文中标注",
item="lamp",
scene="用池内项目装一套智能家居教学场景：端09 的三色灯上报灯光状态，端12 上报用电，边03 做本地告警，云02 守住云端指令的确认闸门，云11 的 Coze Bot 演练语音入口。缺的三环（端侧无线控制、云端场景联动、语音入口正式落地）在本课标注为规划路线。",
quality="场景快照只是读出来的最近记录，不控制灯和舵机。语音入口的意图必须落到草稿，经云02 确认才算数。",
knowledge="家居场景的三类数据（状态、告警、确认）、只读快照与自动联动的区别、规划路线的标注口径。",
skill="能把端09、端12、边03 的记录读成一张场景快照，并说明三个规划环节各自挂在链路哪一段。",
prep="edge.db 中已有端09、端12、边03 产生的 lamp、power、alarm 记录。云11 的 Bot 已建好，课堂只演练意图写草稿，不执行。",
parts="树莓派、edge.db；演示硬件为端09 与端12 的现有装置。",
wiring="无新增接线。端09、端12 按各自文档接入边侧。",
point="对每个 item 只取最近一条。任何一条不存在就写明缺，不编造状态。",
evidence="运行端09 改变一次灯光，快照中 lamp 行跟随变化。工单上用三句话写出端25、云12、语音入口各自缺什么、落地以后接在哪。",
handoff="快照留在边侧终端。路线补齐后，新 item 经白名单入库，快照只增加读取行，不改硬件与告警规则。",
pitfalls=["给快照脚本加上控制灯的分支，只读边界被破坏。", "语音意图绕过云02 直接变成动作。", "把规划环节说成已完成。汇报时按规划路线口径写。"],
explain="""智能家居路线用池内项目打底：端09 上报灯光状态（item=lamp），端12 上报用电状态（item=power），边03 在本地做超温与按键告警（item=alarm），云02 提供云端指令的教师确认闸门。本课脚本只读 edge.db，把这几个 item 的最近一条拼成一张场景快照，不控制任何设备。

三个环节按规划路线标注，不在本课实现。一是端侧无线控制（规划端25，ESP32 灯光与插座），落地前灯光状态由端09 的有线演示代替。二是云端场景联动规则（规划云12），落地前“回家开灯”这类联动只在讲解中推演，不做自动执行。三是语音入口，由云11 的 Coze Bot 承担：意图一律先写成草稿，执行必须过云02 闸门。

规划环节落地时，本课的数据流不变：新 item 进白名单后入库，快照脚本只增加读取行，不修改硬件与告警规则。""",
code=r'''import sqlite3, sys

conn = sqlite3.connect("edge.db")

def latest(item):
    return conn.execute(
        "SELECT val_text, ok, ts FROM sample WHERE item=? ORDER BY id DESC LIMIT 1",
        (item,),
    ).fetchone()

lamp = latest("lamp")
alarm = latest("alarm")
power = latest("power")
if not any((lamp, alarm, power)):
    sys.exit("edge.db 里还没有家居相关记录，先运行端09、端12、边03")
print("== 智能家居场景快照（只读） ==")
if lamp:
    print("灯光 lamp:", lamp[0], "ok=", lamp[1], lamp[2])
else:
    print("灯光 lamp: 缺，先运行端09")
if alarm:
    state = "无告警" if alarm[1] == 1 else "告警中，编号 " + alarm[0]
    print("告警 alarm:", state, alarm[2])
else:
    print("告警 alarm: 缺，先运行边03")
if power:
    print("用电 power:", power[0], "ok=", power[1], power[2])
else:
    print("用电 power: 缺，先运行端12")
print("规划路线：端25 落地后 lamp 由 ESP32 无线上报；云12 落地前不做自动联动；语音入口用云11 的 Bot，意图执行必须过云02 教师确认。")
''')

add(
id="综03", title="智慧养老久未活动与异常声响", semester="4", must=False,
mcu="Arduino Uno + 树莓派",
domain="物联网工程设计与管理", support="综合实训选题；智慧养老规划路线，缺的两环在文中标注",
item="fall",
scene="把端08 的有人感应、边18 的音频能量、边22 的声音类别装在树莓派上，合成一条“疑似异常”状态行，用作智慧养老路线的核心规则。健康传感与家属通知两个环节标注为规划路线。",
quality="fall 只是教学状态，不作医疗结论。两路依据都成立才报疑似，单路只记录。",
knowledge="多源规则合成、时间窗查询、状态量的 val 与 ok 语义。",
skill="能查询时间窗内的 person 记录，合成 fall 状态行，并说出每条依据来自哪张表哪一行。",
prep="edge.db 中已有 person、energy 或 sound 记录。先运行端08、边18 或边22。",
parts="树莓派、edge.db；演示硬件为端08 与 USB 话筒。",
wiring="无新增接线。",
point="30 分钟时间窗用 SQL 的 datetime 函数。两路风险同时成立 val 才为 1。",
evidence="制造一次“30 分钟无人加一次敲击”，出现 val=1、ok=0。单独制造一路时不报。工单写明两条依据各来自哪一行记录。",
handoff="item=fall 的一行可经边11 入库。家属通知落地前，通知文字手工走云06 草稿流程，课堂不发短信、不打电话。",
pitfalls=["单路依据就报疑似异常。规则要求两路同时成立。", "把 fall 说成医疗结论或真实跌倒检测。", "把原始音频或现场照片随状态行上云。"],
explain="""智慧养老路线用池内项目打底：端08 的 PIR 上报是否有人（item=person），边18 上报音频能量（item=energy），边22 上报声音类别（item=sound）。本课把多源记录合成一个 fall 状态：30 分钟内没有任何 ok=1 的 person 记录，记为长时间无活动；最近一条 sound 为 abnormal，或 energy 越出正常区间，记为异常声响。两条同时成立才输出 val=1，表示疑似异常。

这是教学规则，不是医疗结论。视觉跌倒检测不进课堂：隐私与算力都超出边界。跌倒的判断用“PIR 加声音加超时无活动”的多源规则替代，误报由教师在工单上复盘。

两个环节按规划路线标注：健康类传感（规划端26 心率教学测量）与家属通知（规划云13 通知草稿）。落地前，疑似异常只输出 item=fall 的一行；通知文字可手工走云06 的草稿流程。原始音频与图像不出边侧。""",
code=r'''import sqlite3, sys

conn = sqlite3.connect("edge.db")

person_seen = conn.execute(
    "SELECT COUNT(*) FROM sample WHERE item='person' AND ok=1 "
    "AND ts >= datetime('now', 'localtime', '-30 minutes')"
).fetchone()[0]
sound = conn.execute(
    "SELECT val_text, ok, ts FROM sample WHERE item='sound' ORDER BY id DESC LIMIT 1"
).fetchone()
energy = conn.execute(
    "SELECT val_text, ok, ts FROM sample WHERE item='energy' ORDER BY id DESC LIMIT 1"
).fetchone()
if not person_seen and not sound and not energy:
    sys.exit("edge.db 里还没有 person、sound、energy 记录，先运行端08、边18 或边22")
risk_absent = 1 if person_seen == 0 else 0
risk_sound = 0
if sound and sound[0] == "abnormal":
    risk_sound = 1
elif energy and energy[1] == 0:
    risk_sound = 1
fall = 1 if (risk_absent and risk_sound) else 0
ok = 0 if fall else 1
print("长时间无活动:", risk_absent, " 异常声响:", risk_sound)
print(f"@G,id=G01,item=fall,val={fall},unit=state,ok={ok}")
''')

add(
id="综04", title="停车教学车牌放行与车位状态", semester="4", must=False,
mcu="Arduino Uno + ESP32-CAM + 树莓派",
domain="物联网工程设计与管理", support="综合实训选题；停车管理规划路线，缺的一环在文中标注",
item="plate",
scene="把端07 的到位检测当车位占用，边21 识别打印教学车牌，白名单放行复用边19 的文件机制，端11 的舵机模拟道闸。车位云端大盘标注为规划路线。",
quality="只用打印的教学车牌卡，不拍真实车辆。名单外车牌不抬闸，转云02 教师确认。",
knowledge="占用与放行是两个独立 item、牌号全程是文本、文件名单机制的复用。",
skill="能把占用状态与牌号比对结果分别输出成 park 与 plate 两行数据。",
prep="edge.db 中已有端07 的 arrive 记录。park-whitelist.txt 由教师维护，一行一个教学牌号，大写。边21 已能识别教学车牌。",
parts="树莓派、教学车牌卡、edge.db；可选端11 舵机与 ESP32。",
wiring="无新增接线。可选舵机接 ESP32 GPIO13，电源与主控分开，共地由教师确认。",
point="arrive 的最近一条 ok=1 视为占用。牌号转大写再比对，与边19 同一套文件机制。",
evidence="名单内牌号 pass，名单外 reject 并说明转云02。车位被占后 park 行变为 1。工单注明照片留样在边17 的卡上，不在本课。",
handoff="plate 与 park 两行可经边11 入库。云14 看板落地前，占用状态不上云。",
pitfalls=["用真实车辆或真实车牌做素材。课堂只用打印教学卡。", "把牌号当成数字，前导零丢失。val 恒文本。", "占用状态未经白名单 item 直接上云。"],
explain="""停车管理路线用池内项目打底：端07 的到位检测充当车位占用（item=arrive），边21 识别打印教学车牌（item=vision，本课把类别文本当作牌号抄入，或直接读它的串口行），白名单放行复用边19 的文件机制（名单换成 park-whitelist.txt），端11 的舵机模拟道闸。

本课脚本读 edge.db 里最近一条 arrive 判断车位占用，输入教学车牌号比对白名单：命中打印 pass，可选舵机抬闸；未命中转云02 教师确认，不抬闸。输出两行 @G：item=plate 记录牌号与放行结果，item=park 记录占用状态。教学车牌是打印卡片，不拍真实车辆，照片留样仍按边17 留在本地卡。

一个环节按规划路线标注：车位状态云端大盘（规划云14，OneNET 物模型扩标识符 park 加只读看板）。落地前占用状态只在边侧可读，上云只走已有的 temp 教学链路，不为停车单独开标识符。""",
code=r'''import sqlite3, sys

def load_list(path):
    plates = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip().upper()
            if line:
                plates.add(line)
    return plates

conn = sqlite3.connect("edge.db")
spot = conn.execute(
    "SELECT val_text, ok, ts FROM sample WHERE item='arrive' ORDER BY id DESC LIMIT 1"
).fetchone()
if not spot:
    sys.exit("edge.db 里还没有 arrive 记录，先运行端07")
occupied = 1 if spot[1] == 1 else 0
plate = input("教学车牌号（边21 的识别类别可抄入）: ").strip().upper()
if not plate:
    sys.exit("没有牌号")
cards = load_list("park-whitelist.txt")
ok = 1 if plate in cards else 0
if ok:
    print("pass 白名单命中，可选端11 舵机模拟道闸抬起")
else:
    print("reject 名单外牌号，转云02 教师确认，不抬闸")
print(f"@G,id=G01,item=plate,val={plate},unit=text,ok={ok}")
print(f"@G,id=G01,item=park,val={occupied},unit=state,ok=1")
print("规划路线：云14 车位看板落地前，占用状态只在边侧可读；照片留样见边17。")
''')
