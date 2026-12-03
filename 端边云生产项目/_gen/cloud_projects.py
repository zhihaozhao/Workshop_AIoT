# -*- coding: utf-8 -*-
"""云侧 11 个项目。树莓派访问 OneNET、通义千问与 Coze，密钥只来自环境变量。"""

CLOUD = []

def add(**k):
    k.setdefault("layer", "云侧")
    k.setdefault("mcu", "树莓派")
    k.setdefault("lang", "python")
    k.setdefault("hours", 4)
    k.setdefault("course", "《AIoT云端应用技术》")
    CLOUD.append(k)

TOKEN = r'''
import base64, hashlib, hmac, os, sys, time
from urllib.parse import quote

def need(name):
    if not os.environ.get(name):
        sys.exit("缺少环境变量 " + name)

def make_token(pid, device, access_key, ttl=3600):
    et = str(int(time.time()) + ttl)
    method = "sha1"
    version = "2018-10-31"
    res = f"products/{pid}/devices/{device}"
    sign_src = f"{et}\n{method}\n{res}\n{version}".encode()
    key = base64.b64decode(access_key)
    sign = base64.b64encode(hmac.new(key, sign_src, hashlib.sha1).digest()).decode()
    return (
        f"version={version}&res={quote(res, safe='')}&et={et}"
        f"&method={method}&sign={quote(sign, safe='')}"
    )
'''

NUMERIC = ("temp", "hum", "energy", "dist", "rpm", "pitch", "force", "peak", "lux", "span")

add(
id="云01", title="物模型属性上报", semester="3", must=True,
domain="物联网系统部署与运维", support="公有云服务课程的入口；边侧 JSON 到这里才离开实训室",
item="temp",
scene="树莓派把一条已经脱密的教学温度，按物模型属性上报到 OneNET。产品号、设备名和密钥都放在环境变量里。物模型里要事先建好数值型标识符 temp。",
quality="密钥不出现在代码、日志和工单照片里。上报失败时保存平台返回的 code，不改本地数据库冒充成功。",
knowledge="令牌的组成、属性上报主题、物模型标识符必须与控制台一致。",
skill="能生成令牌，连接 mqtts.heclouds.com，并发布一条 temp 属性。",
prep="pip install \"paho-mqtt<2\"。设置 ONENET_PID、ONENET_DEVICE、ONENET_KEY。密钥在产品页复制，本身是 Base64。控制台的鉴权算法选 sha1。",
parts="树莓派，可访问外网。",
wiring="无新增传感器。可用键盘输入一个教学温度。",
point="用户名是产品 ID，客户端 ID 是设备名，密码是令牌。主题为 $sys/{产品}/{设备}/thing/property/post。",
evidence="控制台看到 temp 更新为刚输入的值。故意改错产品号时，程序打印失败并退出，工单不填写成功。",
handoff="这一条是云侧记录。边侧 edge.db 仍然保留原文，两边数值应相同。",
pitfalls=["标识符在控制台叫 temperature，程序却发送 temp。", "把密钥写进脚本后截图。", "令牌算法选成 sha256，却仍用 sha1 计算。"],
explain="""令牌按 2018-10-31 这一版计算：过期时间、方法、资源路径和版本用换行连起来，用 Base64 解码后的密钥做 HMAC-SHA1，再做 Base64 和 URL 编码。资源路径是 products/产品/devices/设备。

连接地址用 mqtts.heclouds.com 的 1883 端口。属性放在 params.temp.value 里。id 用当前时间的整数，避免每次都是同一个报文号。

输入的温度只接受能转换成数字的文本。程序不接受一句说明当温度。控制台没有 temp 这个标识符时，平台会拒绝，学生应去控制台补标识符，而不是改一个看起来能发出去的任意字段名。""",
code=TOKEN + r'''
import json
import paho.mqtt.client as mqtt

need("ONENET_PID")
need("ONENET_DEVICE")
need("ONENET_KEY")
pid = os.environ["ONENET_PID"]
device = os.environ["ONENET_DEVICE"]
token = make_token(pid, device, os.environ["ONENET_KEY"])
raw = input("教学温度: ").strip()
value = float(raw)
payload = {"id": str(int(time.time())), "version": "1.0", "params": {"temp": {"value": value}}}
topic = f"$sys/{pid}/{device}/thing/property/post"

def on_connect(client, userdata, flags, rc):
    if rc != 0:
        sys.exit("连接失败 " + str(rc))
    client.publish(topic, json.dumps(payload), qos=1)
    print("published", value)

client = mqtt.Client(client_id=device)
client.username_pw_set(pid, token)
client.on_connect = on_connect
client.connect("mqtts.heclouds.com", 1883, 60)
client.loop_start()
time.sleep(3)
client.loop_stop()
''')

add(
id="云02", title="云端指令需教师确认", semester="4", must=True,
domain="物联网系统部署与运维", support="命令可以到达设备，执行必须经过教师",
item="power",
scene="控制台下发一个属性设置。树莓派收到后只打印内容，教师输入 YES 才回复成功，输入其他内容回复拒绝。程序不接继电器，也不因为收到指令去改变 GPIO。",
quality="没有 YES 不得回复 code 200。回复报文里的 id 必须与下发报文相同。",
knowledge="属性设置主题、回复主题、人确认后再应答。",
skill="能订阅 thing/property/set，并按教师决定回复成功或拒绝。",
prep="与云01相同的环境变量。控制台对设备下发一个教学属性，例如 power。",
parts="树莓派。",
wiring="无执行机构。",
point="回复主题是 set_reply。拒绝时 code 用 400，msg 写 rejected。",
evidence="下发一次，终端出现报文。输入 NO 后控制台看到拒绝。再次下发并输入 YES，看到成功。全程没有设备动作。",
handoff="确认记录抄在工单上，包括报文 id 和教师决定。不把决定交给模型。",
pitfalls=["收到 set 就回复 200，教师还没看。", "回复的 id 新造一个，平台对不上。", "在 YES 分支里 digitalWrite。树莓派本课不导入 GPIO 库。"],
explain="""属性设置从 $sys/产品/设备/thing/property/set 下来。程序把它打印出来，然后等待一行人工输入。只有整行是 YES 才回复 code 200，否则回复 400 和 rejected。

回复主题是 set_reply，报文 id 沿用下发的 id。这样平台上的一次下发对应一次明确答复。

本课故意不连接任何执行器。云端指令进入课堂的意义是学会接收和答复，不是学会远程合闸。真正要动设备时，回到端侧的本地联锁，并有人在现场。""",
code=TOKEN + r'''
import json
import paho.mqtt.client as mqtt

need("ONENET_PID")
need("ONENET_DEVICE")
need("ONENET_KEY")
pid = os.environ["ONENET_PID"]
device = os.environ["ONENET_DEVICE"]
token = make_token(pid, device, os.environ["ONENET_KEY"])
set_topic = f"$sys/{pid}/{device}/thing/property/set"
reply_topic = f"$sys/{pid}/{device}/thing/property/set_reply"

def on_connect(client, userdata, flags, rc):
    print("connected", rc)
    client.subscribe(set_topic)

def on_message(client, userdata, msg):
    body = json.loads(msg.payload.decode())
    print(json.dumps(body, ensure_ascii=False))
    answer = input("教师确认后输入 YES，其他输入视为拒绝: ").strip()
    code = 200 if answer == "YES" else 400
    reply = {"id": body.get("id", "0"), "code": code, "msg": "success" if code == 200 else "rejected"}
    client.publish(reply_topic, json.dumps(reply))
    print("replied", code)

client = mqtt.Client(client_id=device)
client.username_pw_set(pid, token)
client.on_connect = on_connect
client.on_message = on_message
client.connect("mqtts.heclouds.com", 1883, 60)
client.loop_forever()
''')

add(
id="云03", title="查询属性历史", semester="4", must=True,
domain="物联网应用开发", support="云侧记录要能按时间查回",
item="temp",
scene="上报之后，按标识符和时间范围把历史属性查回来，与边侧分钟平均对照。查不到就记查不到，不补一条看起来合理的温度。",
quality="查询条件写进工单：标识符、起止时间、条数。返回原文保留 code 字段。",
knowledge="HTTPS 查询、令牌放在 authorization 头、时间用毫秒。",
skill="能查询 temp 的一段历史，并读出返回码。",
prep="pip install requests。时间用最近 1 小时。若平台路径有调整，以物联网开放平台当前文档为准，只改 URL，不改令牌算法。",
parts="树莓派。",
wiring="无。",
point="start_time 与 end_time 用毫秒。authorization 直接放令牌字符串。",
evidence="先做一次云01上报，再查询，返回 code 为 0 且能看到刚才的温度。把标识符改成不存在的名字，应看到非成功 code，工单保留该次返回。",
handoff="查询结果是云侧证据。与 edge.db 的对照在云05完成。",
pitfalls=["时间用秒，范围会错到 1970 年附近。", "把密钥放在 URL 参数里。本课放在请求头。", "code 不是 0 仍抄一个温度交作业。"],
explain="""历史查询使用 HTTPS。产品号、设备名、标识符、起止毫秒和条数放在查询参数里。令牌放在 authorization 头，不出现在打印的 URL 里。程序打印返回 JSON 时，若里面含有密钥字段也不应出现；本接口的正常返回是属性和状态码。

code 为 0 才表示查询成功。成功后把 data 打出来供抄录。不成功就原样打印并退出码为 1，避免脚本被当成已经拿到数据。

学生把查询窗口写进工单。窗口以外的数据不拿来证明刚才那一次上报。""",
code=TOKEN + r'''
import requests

need("ONENET_PID")
need("ONENET_DEVICE")
need("ONENET_KEY")
pid = os.environ["ONENET_PID"]
device = os.environ["ONENET_DEVICE"]
token = make_token(pid, device, os.environ["ONENET_KEY"])
end_ms = int(time.time() * 1000)
start_ms = end_ms - 3600 * 1000
url = "https://iot-api.heclouds.com/thingmodel/query-device-property-history"
resp = requests.get(url, headers={"authorization": token}, params={
    "product_id": pid,
    "device_name": device,
    "identifier": "temp",
    "start_time": start_ms,
    "end_time": end_ms,
    "limit": 10,
}, timeout=20)
print(resp.status_code)
print(resp.text)
body = resp.json()
if body.get("code") != 0:
    sys.exit(1)
''')

add(
id="云04", title="多设备巡检", semester="4", must=True,
domain="物联网系统部署与运维", support="系统运维方向；只巡检教学设备清单",
item="temp",
scene="devices.txt 里一行一个教学设备名。脚本逐个查询当前属性，打印成功或失败。清单里没有的设备不查询。",
quality="失败设备保留在输出里，不能只交成功的几台。",
knowledge="设备清单、逐台查询、汇总时不隐藏失败。",
skill="能对清单中的每台设备查询一次属性，并统计成功台数。",
prep="devices.txt 与脚本同目录，只写教学设备名。查询地址使用当前属性接口。",
parts="树莓派。",
wiring="无。",
point="每台设备单独取令牌，因为资源路径里含有设备名。一台失败不中断整个清单。",
evidence="清单中放两台正确设备和一台故意写错的名字。输出 2 成功、1 失败，失败名字可见。",
handoff="巡检文本留在云侧运维记录。它不修改边侧数据库。",
pitfalls=["一个令牌拿去查另一台设备。资源路径不同，令牌不能混用。", "遇到第一台失败就退出，后面的设备没有结果。", "清单里写入真实客户设备。"],
explain="""每台设备的令牌资源路径都包含自己的设备名，所以循环里要按当前名字重新计算令牌。这是本课要看见的点：令牌不是整个产品通用的一张通行证。

某台请求异常或 code 不是 0，记入失败并继续下一台。最后打印成功数和失败数。工单把三行输出都贴上，不能只贴成功的。

当前属性接口是 thingmodel/query-device-property。若平台改名，只替换 URL，循环和令牌仍按本课的方法。""",
code=TOKEN + r'''
import requests

need("ONENET_PID")
need("ONENET_KEY")
pid = os.environ["ONENET_PID"]
ok_n = 0
bad_n = 0
with open("devices.txt", encoding="utf-8") as f:
    names = [line.strip() for line in f if line.strip()]
for device in names:
    token = make_token(pid, device, os.environ["ONENET_KEY"])
    try:
        resp = requests.get(
            "https://iot-api.heclouds.com/thingmodel/query-device-property",
            headers={"authorization": token},
            params={"product_id": pid, "device_name": device},
            timeout=20,
        )
        code = resp.json().get("code")
    except Exception as exc:
        code = str(exc)
    if code == 0:
        ok_n += 1
        print("ok", device)
    else:
        bad_n += 1
        print("fail", device, code)
print("success", ok_n, "fail", bad_n)
''')

add(
id="云05", title="边侧记录与云端读数对账", semester="4", must=True,
domain="物联网应用开发", support="数据库应用方向；对不上就标出，不取平均蒙混",
item="temp",
scene="读取 edge.db 里该工位最后一条 temp，再查询云端当前属性。两者都是数字时计算差。差的绝对值大于 0.5 就打印不一致。",
quality="只比较同一工位的最后一条。对不上时不得改数据库去迁就云端。",
knowledge="本地最后一条、云端当前值、允许差只作为教学核对。",
skill="能完成一次对账，并在不一致时保留两边原文。",
prep="edge.db 与脚本放在同一目录。云端标识符为 temp。0.5 是教室核对用的差值，不是产品公差。",
parts="树莓派。",
wiring="无。",
point="本地值来自 val_text 转成浮点。云端值从返回 JSON 的 data 里找 temp。找不到就打印缺字段。",
evidence="两边一致时打印 match。把云端另报一个相差 2 度的值后，打印 mismatch 和两个数。",
handoff="对账结果交给综合实训记录。它不自动修正任何一侧。",
pitfalls=["比较不同工位。", "云端 JSON 结构变化时仍按旧路径取数，取不到就当 0。取不到必须显式失败。", "为了 match 去 UPDATE 本地表。"],
explain="""本地取该 station 最后一条 item 为 temp 的 val_text。云端查当前属性。平台返回的数据位置若与脚本假设不同，打印整个 data 并退出，不把缺失当成 0 度。

两边都能转换成数字后，绝对差大于 0.5 打印 mismatch。0.5 只说明“这两次记录已经不像同一次采样”，可能是时间没对齐，也可能是上报的不是这一条。学生要在工单写原因，不能改数。

对账脚本里没有 INSERT 和 UPDATE。""",
code=TOKEN + r'''
import sqlite3, requests

need("ONENET_PID")
need("ONENET_DEVICE")
need("ONENET_KEY")
pid = os.environ["ONENET_PID"]
device = os.environ["ONENET_DEVICE"]
station = input("工位号: ").strip()
conn = sqlite3.connect("edge.db")
row = conn.execute(
    "SELECT val_text, ts FROM sample WHERE station=? AND item='temp' ORDER BY id DESC LIMIT 1",
    (station,),
).fetchone()
if not row:
    sys.exit("本地没有这条温度")
local = float(row[0])
token = make_token(pid, device, os.environ["ONENET_KEY"])
resp = requests.get(
    "https://iot-api.heclouds.com/thingmodel/query-device-property",
    headers={"authorization": token},
    params={"product_id": pid, "device_name": device},
    timeout=20,
)
body = resp.json()
if body.get("code") != 0:
    print(body)
    sys.exit(1)
def pick_temp(data):
    if isinstance(data, dict) and "temp" in data:
        node = data["temp"]
        return float(node["value"] if isinstance(node, dict) else node)
    if isinstance(data, list):
        for node in data:
            if isinstance(node, dict) and node.get("identifier") == "temp":
                return float(node.get("value"))
    print(data)
    sys.exit("云端返回里没有 temp")

cloud = pick_temp(body.get("data"))
print("local", local, "at", row[1], "cloud", cloud)
if abs(local - cloud) > 0.5:
    print("mismatch")
else:
    print("match")
''')

add(
id="云06", title="由记录生成班组说明", semester="4", must=True,
domain="物联网应用开发", support="通义千问只根据给出的数字写说明",
item="temp",
scene="从数据库取出最近 10 条数值型记录，整理成表格文字，交给通义千问写一段班组说明。提示词要求不得编造表里没有的限值和工艺。输出保存为说明草稿，教师审阅后再采用。",
quality="送出的内容只有时间、工位、项目、数值和 ok。不把聊天记录或企业文件拼进去。",
knowledge="接口密钥放在环境变量、系统提示约束、草稿与正式材料的区别。",
skill="能调用通义千问兼容接口，得到一段只依据给定记录的说明，并保存为文件。",
prep="设置 DASHSCOPE_API_KEY。模型名用 qwen-plus。接口为兼容模式的 chat/completions。",
parts="树莓派，可访问外网。",
wiring="无。",
point="系统提示写明只能使用用户给出的行，不能补充工艺参数。temperature 设为 0.2。",
evidence="草稿中的每个数字都能在送出的 10 行里找到。若出现表中没有的限值，这份草稿不采用，并在工单注明。",
handoff="说明草稿留在云侧。它不写回 OneNET，也不控制设备。",
pitfalls=["把密钥写进提示词。", "让模型“补充企业标准”。", "未审阅就把草稿贴进结题材料当事实。"],
explain="""程序先读数据库，只取数值型 item，拼成纯文本表格。这一段文本是模型能看到的全部事实。系统提示要求：只根据这些行写说明；没有的限值就写“记录未给出”；不要建议去操作设备。

密钥从 DASHSCOPE_API_KEY 读取，放在 Authorization 头。返回的正文写入 shift-note.md。文件第一行由程序写上“草稿，未经教师审阅”。

学生对照表中数字和草稿。多出来的标准、型号、合格率都不能留下来。""",
code=r'''import os, sqlite3, sys, requests

if not os.environ.get("DASHSCOPE_API_KEY"):
    sys.exit("缺少环境变量 DASHSCOPE_API_KEY")
numeric = ("temp", "hum", "energy", "dist", "rpm", "pitch", "force", "peak", "lux", "span")
conn = sqlite3.connect("edge.db")
marks = ",".join("?" * len(numeric))
rows = conn.execute(
    f"SELECT ts, station, item, val_text, ok FROM sample WHERE item IN ({marks}) ORDER BY id DESC LIMIT 10",
    numeric,
).fetchall()
if not rows:
    sys.exit("没有数值记录")
table = "\n".join(f"{r[0]} {r[1]} {r[2]} {r[3]} ok={r[4]}" for r in rows)
prompt = "下面是教学记录，每行是时间、工位、项目、数值和 ok。请用一段话说明这 10 行里看到了什么。不要编造表中没有的限值、工艺和企业名称。不要给出操作设备的指令。\n" + table
resp = requests.post(
    "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions",
    headers={"Authorization": "Bearer " + os.environ["DASHSCOPE_API_KEY"]},
    json={
        "model": "qwen-plus",
        "temperature": 0.2,
        "messages": [
            {"role": "system", "content": "你是实训记录整理助手。只使用用户给出的行。"},
            {"role": "user", "content": prompt},
        ],
    },
    timeout=60,
)
resp.raise_for_status()
text = resp.json()["choices"][0]["message"]["content"]
with open("shift-note.md", "w", encoding="utf-8") as f:
    f.write("草稿，未经教师审阅\n\n")
    f.write(text)
print("wrote shift-note.md")
''')

add(
id="云07", title="不合格记录的检查建议", semester="4", must=False,
domain="物联网应用开发", support="建议只作为教师复核的清单",
item="temp",
scene="教师指定数据库中的一条 ok=0 记录。模型按这条记录列出可以在现场核对的检查项。建议不得包含未给出的内部标准，也不得要求自动停机。",
quality="检查项要能对应到这条记录的项目名称。教师删改后才进入工单。",
knowledge="单条记录作为输入、人在回路、建议与指令的区别。",
skill="能针对一条不合格记录生成检查清单，并保存为待审文件。",
prep="与云06相同的密钥设置。运行时输入 sample 表的 id。",
parts="树莓派。",
wiring="无。",
point="按主键读取一行。提示词要求输出编号清单，并且每条都标明“需教师确认”。",
evidence="指定一条 ok=0 的温度记录，清单中出现传感器接线、读数是否为失败值这类现场检查，不出现具体企业公差。",
handoff="清单文件留在云侧草稿。端侧是否重测由教师决定。",
pitfalls=["一次把整库发给模型。", "把建议原文当成已经执行的维修记录。", "提示词里写上真实工艺限值。"],
explain="""输入一个记录 id，程序只取出这一行。行不存在或 ok 不是 0，就退出。这样模型看不到其他工位的数据。

提示词要求最多 5 条检查项，每条以“需教师确认”结尾，并且声明不能控制设备。输出写入 check-list.md。

教师删掉空泛的条目，留下能在桌上做的检查，例如重新插接 DHT、核对分压、再读一次。留下的条目抄进工单，文件本身仍是草稿。""",
code=r'''import os, sqlite3, sys, requests

if not os.environ.get("DASHSCOPE_API_KEY"):
    sys.exit("缺少环境变量 DASHSCOPE_API_KEY")
rid = input("记录 id: ").strip()
conn = sqlite3.connect("edge.db")
row = conn.execute("SELECT id, ts, station, item, val_text, ok FROM sample WHERE id=?", (rid,)).fetchone()
if not row:
    sys.exit("没有这条记录")
if row[5] != 0:
    sys.exit("这条不是不合格记录")
fact = f"id={row[0]} time={row[1]} station={row[2]} item={row[3]} val={row[4]} ok=0"
prompt = "根据这一条教学记录列出最多 5 条现场检查项。不要编造工艺限值。每条以“需教师确认”结尾。不要要求程序去控制设备。\n" + fact
resp = requests.post(
    "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions",
    headers={"Authorization": "Bearer " + os.environ["DASHSCOPE_API_KEY"]},
    json={"model": "qwen-plus", "temperature": 0.2, "messages": [
        {"role": "system", "content": "只根据给定的一条记录回答。"},
        {"role": "user", "content": prompt},
    ]},
    timeout=60,
)
resp.raise_for_status()
text = resp.json()["choices"][0]["message"]["content"]
with open("check-list.md", "w", encoding="utf-8") as f:
    f.write("草稿，未经教师审阅\n\n")
    f.write(fact + "\n\n")
    f.write(text)
print("wrote check-list.md")
''')

add(
id="云08", title="维修工单草稿", semester="4", must=False,
domain="物联网工程设计与管理", support="综合实训之前先练习工单字段",
item="alarm",
scene="把一条告警的现象、已有数值和建议检查写成维修工单草稿。草稿有固定栏目。教师输入 YES 才把文件移动到已审目录，否则留在草稿目录。",
quality="已审目录里的文件必须经过一次 YES。模型不能自己创建已审文件。",
knowledge="草稿与已审的目录分离、固定栏目、人工确认。",
skill="能生成包含规定栏目的草稿，并按输入决定是否标记为已审。",
prep="与云06相同的密钥。事先建好 draft 目录。程序在 YES 时才创建 approved 目录中的副本。",
parts="树莓派。",
wiring="无。",
point="栏目固定为现象、已有数据、建议检查、禁止事项。禁止事项由程序写死，不交给模型改。",
evidence="不输入 YES 时，approved 目录没有新文件。输入 YES 后，已审文件仍包含程序写上的禁止事项。",
handoff="已审工单可以进入综合实训档案。它仍然不触发设备。",
pitfalls=["模型输出覆盖了禁止事项。", "YES 以外的输入也被当成同意。", "工单里粘贴密钥或完整卡号名单。"],
explain="""程序让模型只写“现象”和“建议检查”两栏，材料来自最近一条 alarm 或教师输入的一行教学现象。已有数据一栏由程序从数据库填入，避免模型改数字。禁止事项由程序固定写成：不得据此自动停机或合闸，不得补充表中没有的限值。

文件先写到 draft。只有输入整行 YES，才把同一内容写到 approved。其他输入就停在草稿。

已审只表示教师看过文字，不表示现场已经修好。""",
code=r'''import os, sqlite3, sys, requests

if not os.environ.get("DASHSCOPE_API_KEY"):
    sys.exit("缺少环境变量 DASHSCOPE_API_KEY")
os.makedirs("draft", exist_ok=True)
conn = sqlite3.connect("edge.db")
row = conn.execute(
    "SELECT ts, station, item, val_text, ok FROM sample ORDER BY id DESC LIMIT 1"
).fetchone()
fact = "没有本地记录" if not row else f"{row[0]} {row[1]} {row[2]} {row[3]} ok={row[4]}"
prompt = "根据这一行教学记录，用两句话写现象，再用三句话写建议检查。不要编造限值，不要写操作设备的命令。\n" + fact
resp = requests.post(
    "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions",
    headers={"Authorization": "Bearer " + os.environ["DASHSCOPE_API_KEY"]},
    json={"model": "qwen-plus", "temperature": 0.2, "messages": [
        {"role": "system", "content": "只根据给定记录起草文字。"},
        {"role": "user", "content": prompt},
    ]},
    timeout=60,
)
resp.raise_for_status()
text = resp.json()["choices"][0]["message"]["content"]
body = "\n".join([
    "# 维修工单草稿",
    "## 现象与建议",
    text,
    "## 已有数据",
    fact,
    "## 禁止事项",
    "不得据此自动停机或合闸。不得补充记录中没有的限值。",
])
path = os.path.join("draft", "workorder.md")
with open(path, "w", encoding="utf-8") as f:
    f.write(body)
print("wrote", path)
if input("审阅后输入 YES 才复制到 approved: ").strip() == "YES":
    os.makedirs("approved", exist_ok=True)
    with open(os.path.join("approved", "workorder.md"), "w", encoding="utf-8") as f:
        f.write(body)
    print("approved")
else:
    print("still draft")
''')

add(
id="云09", title="密钥不进日志", semester="4", must=False,
domain="物联网系统部署与运维", support="系统运维方向的最低记录要求",
item="temp",
scene="运维脚本需要证明密钥已经配置，但日志里只能出现变量名和是否已设置，不能出现值。脚本发现命令行参数里带了密钥，就拒绝运行。",
quality="日志文件可以随工单提交。打开后看不到密钥内容。",
knowledge="环境变量与命令行参数的差别、日志脱敏、最小暴露。",
skill="能生成一份只含“已设置/未设置”的检查日志。",
prep="配置云01所用的环境变量。用错误方式在命令行跟上密钥试一次，确认程序拒绝。",
parts="树莓派。",
wiring="无。",
point="检查 sys.argv。任一参数长度超过 20 且含有 base64 风格时拒绝。日志只写变量名和 yes/no。",
evidence="正常运行后的 log 中没有密钥子串。把密钥当作命令行参数时，程序退出且不写该参数。",
handoff="日志可以作为运维附件。密钥仍只留在运行环境。",
pitfalls=["用 print(os.environ) 排查。", "把 .env 文件提交到仓库。", "日志写了令牌的前半段。"],
explain="""need 的替代品是本课的 status。它只把“变量有没有非空值”写成 yes 或 no。整个环境字典不能打印。

命令行是另一种容易泄漏的地方。若参数个数大于 1，程序直接退出，提示不要在命令后面跟密钥。这样学生排错时不会形成“python 脚本.py 密钥”的习惯。

日志文件 check.log 可以进工单。教师抽查时用密钥的一小段去搜索文件，应当搜不到。""",
code=r'''import os, sys

names = ["ONENET_PID", "ONENET_DEVICE", "ONENET_KEY", "DASHSCOPE_API_KEY", "MQTT_PASS", "COZE_API_KEY", "COZE_WORKFLOW_ID"]
if len(sys.argv) > 1:
    sys.exit("不要在命令行附带密钥或其他参数")
lines = []
for name in names:
    flag = "yes" if os.environ.get(name) else "no"
    lines.append(name + "=" + flag)
text = "\n".join(lines) + "\n"
with open("check.log", "w", encoding="utf-8") as f:
    f.write(text)
sys.stdout.write(text)
''')

add(
id="云10", title="端边云闭环联调", semester="4", must=True,
hours=8,
domain="物联网工程设计与管理", support="综合实训；一次交付包含数据、云端记录和经教师确认的说明",
item="temp",
scene="沿用一条温度链路：边侧库中的最后一条温度上报到 OneNET，再查回对账，最后生成一段说明草稿。教师确认草稿之前，链路停在文件，不控制任何设备。",
quality="四份证据要能对上同一个数值：边侧最后一行、上报时打印的值、查回的值、草稿里的数字。对不上就停止，不生成“已完成”。",
knowledge="一条业务从本地记录到云端再回到文字说明的顺序，以及每一步失败时停在哪里。",
skill="能按顺序完成上报、查回、对账和草稿，并提交四份一致的证据。",
prep="云01、云03、云05、云06的环境变量和 edge.db。综合实训用 8 学时，分两次课。",
parts="已完成边20的那套硬件可以继续产出温度；本脚本本身运行在树莓派。",
wiring="不再新增。硬件链路保持边20的分压和共地。",
point="任一步 code 失败或差值超过 0.5，就退出，不调用大模型。",
evidence="工单上有本地值、云端值、match、以及草稿文件。草稿中的温度与本地值一致。",
handoff="这是综合实训的一次交付。岗位实习和毕业设计可以换一个 item，但顺序仍是本地记录、上报、查回、文字说明、教师确认。",
pitfalls=["对账失败仍继续写说明，说明里就会编造原因。", "闭环被理解成模型可以关断设备。", "只交草稿，不交前三份数值。"],
explain="""第一次课完成数值闭环。脚本读取指定工位最后一条温度，上报，等待几秒后查询当前属性。差大于 0.5 就打印 mismatch 并退出。此时还没有说明文件，避免用文字掩盖对不上的数。

第二次课只在 match 之后调用通义千问。提示词只包含这一次的本地值和云端值。草稿写明未经审阅。教师确认后，学生把四份证据订在一起：数据库行、上报打印、查询打印、草稿。

程序没有 GPIO，没有继电器，也没有“自动维修”。毕业设计若更换项目，仍保持这个停步方式。

本脚本把上报、查询和说明接在一起。物模型标识符使用 temp。查询字段若与控制台返回结构不一致，按云05的方法停下来核对，不把缺失值当 0。
""",
sessions=[
    [
        ("核对本地行", "30分钟", "从 edge.db 读出最后一条温度", "要求学生念出工位号和数值", "把该行抄入工单"),
        ("上报", "50分钟", "运行到 published", "看打印值是否仍是同一数值", "记录报文时间"),
        ("查回与对账", "70分钟", "得到 match 或 mismatch", "mismatch 时停止，不进入说明", "写下差值"),
        ("整理", "30分钟", "保存终端输出", "检查输出里没有密钥", "归档"),
    ],
    [
        ("说明草稿", "50分钟", "match 之后才请求模型", "核对草稿中的数字", "标出任何表外数字"),
        ("教师确认", "40分钟", "删改草稿", "只确认文字，不增加设备动作", "签在工单上"),
        ("交付", "50分钟", "四份证据订在一起", "抽查一致性", "装订"),
        ("边界说明", "40分钟", "写出这条链路不做什么", "板书：不自动停机、不补造数据", "完成实训记录"),
    ],
],
code=TOKEN + r'''
import json, sqlite3, requests
import paho.mqtt.client as mqtt

need("ONENET_PID")
need("ONENET_DEVICE")
need("ONENET_KEY")
pid = os.environ["ONENET_PID"]
device = os.environ["ONENET_DEVICE"]
station = input("工位号: ").strip()
row = sqlite3.connect("edge.db").execute(
    "SELECT val_text, ts FROM sample WHERE station=? AND item='temp' ORDER BY id DESC LIMIT 1",
    (station,),
).fetchone()
if not row:
    sys.exit("本地没有温度")
local = float(row[0])
print("local", local, row[1])
token = make_token(pid, device, os.environ["ONENET_KEY"])
payload = {"id": str(int(time.time())), "version": "1.0", "params": {"temp": {"value": local}}}
topic = f"$sys/{pid}/{device}/thing/property/post"

def on_connect(client, userdata, flags, rc):
    if rc != 0:
        sys.exit("连接失败")
    client.publish(topic, json.dumps(payload), qos=1)
    print("published", local)

client = mqtt.Client(client_id=device)
client.username_pw_set(pid, token)
client.on_connect = on_connect
client.connect("mqtts.heclouds.com", 1883, 60)
client.loop_start()
time.sleep(3)
client.loop_stop()
time.sleep(2)
resp = requests.get(
    "https://iot-api.heclouds.com/thingmodel/query-device-property",
    headers={"authorization": token},
    params={"product_id": pid, "device_name": device},
    timeout=20,
)
body = resp.json()
print(body.get("code"))
def pick_temp(data):
    if isinstance(data, dict) and "temp" in data:
        node = data["temp"]
        return float(node["value"] if isinstance(node, dict) else node)
    if isinstance(data, list):
        for node in data:
            if isinstance(node, dict) and node.get("identifier") == "temp":
                return float(node.get("value"))
    return None

if body.get("code") != 0:
    sys.exit("查回失败")
cloud = pick_temp(body.get("data"))
if cloud is None:
    print(body.get("data"))
    sys.exit("查回失败")
print("cloud", cloud)
if abs(local - cloud) > 0.5:
    sys.exit("mismatch")
print("match")
if not os.environ.get("DASHSCOPE_API_KEY"):
    sys.exit("数值已对齐。设置 DASHSCOPE_API_KEY 后再生成草稿")
fact = f"local={local} cloud={cloud} time={row[1]} station={station}"
resp = requests.post(
    "https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions",
    headers={"Authorization": "Bearer " + os.environ["DASHSCOPE_API_KEY"]},
    json={"model": "qwen-plus", "temperature": 0.2, "messages": [
        {"role": "system", "content": "只复述给定数字，不要编造限值，不要给出设备操作命令。"},
        {"role": "user", "content": "用三句话说明这一次温度闭环。\n" + fact},
    ]},
    timeout=60,
)
resp.raise_for_status()
with open("loop-note.md", "w", encoding="utf-8") as f:
    f.write("草稿，未经教师审阅\n\n" + fact + "\n\n" + resp.json()["choices"][0]["message"]["content"])
print("wrote loop-note.md")
''')

add(
id="云11", title="Coze工作流生成班组播报", semester="4", must=False,
domain="物联网应用开发", support="第二个大模型平台；与通义千问项目同规约，兼作智能家居语音入口",
item="temp",
scene="同一份最近 10 条数值记录，这次交给扣子（Coze）工作流写班组播报。平台不同，规矩不变：令牌放环境变量，只送给定记录，输出是草稿，教师确认前不进已审，不驱动设备。这个工作流同时是智能家居路线的语音入口候选。",
quality="COZE_API_KEY 不出现在代码、日志和工单截图。工作流返回失败就保留返回码，不拿通义千问的草稿来顶替。",
knowledge="Coze 工作流的 HTTPS 调用方式、令牌与工作流编号都放环境变量、草稿与已审目录分离。",
skill="能配置两个环境变量，调用一次工作流，并把返回文字保存为草稿文件。",
prep="pip install requests。在扣子平台创建只含一个工作流的教学 Bot，工作流入参为 records 文本，工作流内只放大模型节点。设置 COZE_API_KEY 和 COZE_WORKFLOW_ID。edge.db 与脚本同目录。若平台接口路径有调整，以扣子当前文档为准，只改 URL，不改密钥规约。",
parts="树莓派，可访问外网。",
wiring="无。",
point="POST https://api.coze.cn/v1/workflow/run，Authorization 头带令牌。返回的 data 是字符串形式的 JSON，要再解析一次取 output 才是播报正文。",
evidence="草稿中的每个数字都能在送出的 10 行里找到。改错 COZE_WORKFLOW_ID 后程序打印平台返回码并退出，工单不填成功。不输入 YES 时 approved 目录没有新文件。",
handoff="播报草稿留在云侧 draft，教师 YES 才进 approved。智能家居路线中，同一 Bot 可承担语音入口：对话意图先写成草稿，执行必须经过云02的教师确认闸门。",
pitfalls=["把令牌写进工作流提示词或代码。", "工作流里挂了能操作设备的插件节点。本课工作流只有大模型节点。", "data 字符串没有二次解析就当正文，文件里留下一整段转义字符。"],
explain="""云06 用通义千问，本课用扣子（Coze）工作流，送给模型的材料完全一样：edge.db 里最近 10 条数值记录拼成的纯文本表格。规矩也完全一样：令牌放环境变量，系统提示约束只用给定记录，输出是草稿，教师确认前不进已审，不驱动设备。

工作流在扣子平台上搭建，只有一个入参 records，工作流内的大模型节点使用与云06 相同的系统提示。程序把表格填进 parameters，POST 到 /v1/workflow/run。返回的 data 是字符串形式的 JSON，要再 json.loads 一次取出 output，否则文件里会留下整段转义字符。平台返回 code 非 0 时打印返回码并退出，不拿别的模型的草稿顶替。

这个 Bot 同时是智能家居路线的语音入口候选：用户对它说把客厅灯关了，它只能把意图写成草稿或规则请求，真正的执行必须经过云02 的教师确认闸门。语音入口的完整组装写进综02，本课只验证工作流调用与草稿规约。""",
code=r'''import json, os, sqlite3, sys, requests

for name in ("COZE_API_KEY", "COZE_WORKFLOW_ID"):
    if not os.environ.get(name):
        sys.exit("缺少环境变量 " + name)
numeric = ("temp", "hum", "energy", "dist", "rpm", "pitch", "force", "peak", "lux", "span")
conn = sqlite3.connect("edge.db")
marks = ",".join("?" * len(numeric))
rows = conn.execute(
    f"SELECT ts, station, item, val_text, ok FROM sample WHERE item IN ({marks}) ORDER BY id DESC LIMIT 10",
    numeric,
).fetchall()
if not rows:
    sys.exit("没有数值记录")
table = "\n".join(f"{r[0]} {r[1]} {r[2]} {r[3]} ok={r[4]}" for r in rows)
resp = requests.post(
    "https://api.coze.cn/v1/workflow/run",
    headers={"Authorization": "Bearer " + os.environ["COZE_API_KEY"]},
    json={
        "workflow_id": os.environ["COZE_WORKFLOW_ID"],
        "parameters": {"records": table},
    },
    timeout=60,
)
resp.raise_for_status()
body = resp.json()
if body.get("code") != 0:
    print(body.get("code"), body.get("msg"))
    sys.exit(1)
data = body.get("data") or ""
try:
    text = json.loads(data).get("output", data)
except json.JSONDecodeError:
    text = data
content = "草稿，未经教师审阅\n\n" + text
os.makedirs("draft", exist_ok=True)
path = os.path.join("draft", "shift-broadcast.md")
with open(path, "w", encoding="utf-8") as f:
    f.write(content)
print("wrote", path)
if input("审阅后输入 YES 才复制到 approved: ").strip() == "YES":
    os.makedirs("approved", exist_ok=True)
    with open(os.path.join("approved", "shift-broadcast.md"), "w", encoding="utf-8") as f:
        f.write(content)
    print("approved")
else:
    print("still draft")
''')
