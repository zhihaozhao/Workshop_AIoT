# 云11 Coze工作流生成班组播报

| 项 | 内容 |
| --- | --- |
| 层级 | 云侧 |
| 主控 | 树莓派 |
| 学时 | 4学时 |
| 建议学期 | 第4教学学期 |
| 排课 | 资源池选做 |
| 承担课程 | 《AIoT云端应用技术》 |
| 国家教学标准内容领域 | 物联网应用开发 |
| 开题报告中的方向 | 第二个大模型平台；与通义千问项目同规约，兼作智能家居语音入口 |

本项目是教学化生产任务，情境取自消费电子产品的采集、装配点检、边缘处理和云端运维。企业名称、内部限值和原始工艺不进入课堂。代码里的阈值是教室初始值，上课时以教师用标准件当场填写的工单为准。

## 1. 生产情境

同一份最近 10 条数值记录，这次交给扣子（Coze）工作流写班组播报。平台不同，规矩不变：令牌放环境变量，只送给定记录，输出是草稿，教师确认前不进已审，不驱动设备。这个工作流同时是智能家居路线的语音入口候选。

## 2. 本课要形成的能力

- 素质：COZE_API_KEY 不出现在代码、日志和工单截图。工作流返回失败就保留返回码，不拿通义千问的草稿来顶替。
- 知识：Coze 工作流的 HTTPS 调用方式、令牌与工作流编号都放环境变量、草稿与已审目录分离。
- 技能：能配置两个环境变量，调用一次工作流，并把返回文字保存为草稿文件。

## 3. 课前准备

pip install requests。在扣子平台创建只含一个工作流的教学 Bot，工作流入参为 records 文本，工作流内只放大模型节点。设置 COZE_API_KEY 和 COZE_WORKFLOW_ID。edge.db 与脚本同目录。若平台接口路径有调整，以扣子当前文档为准，只改 URL，不改密钥规约。

## 4. 器材与接线

器材：树莓派，可访问外网。

接线：

无。

## 5. 教案

| 环节 | 时间 | 教学内容 | 教师活动 | 学生活动 |
| --- | --- | --- | --- | --- |
| 情境与安全 | 15分钟 | 同一份最近 10 条数值记录，这次交给扣子（Coze）工作流写班组播报。平台不同，规矩不变：令牌放环境变量，只送给定记录，输出是草稿，教师确认前不进已审，不驱动设备。这个工作流同时是智能家居路线的语音入口候选。 | 交代脱密要求和用电边界，板书本课技能点 | 记下工位号和禁止事项 |
| 接线点检 | 25分钟 | 无。 | 演示电源、地线和信号方向，上电前看学生的线 | 两人互查后再上电 |
| 关键代码 | 25分钟 | POST https://api.coze.cn/v1/workflow/run，Authorization 头带令牌。返回的 data 是字符串形式的 JSON，要再解析一次取 output 才是播报正文。 | 只演示本课新出现的那一段，其余让学生自己补 | 指出这段对应哪个技能点 |
| 独立完成 | 50分钟 | 按完整代码把工程做出来并下载 | 巡视，只在卡住时给提示 | 保存工程，文件名用项目编号 |
| 工单取证 | 40分钟 | 草稿中的每个数字都能在送出的 10 行里找到。改错 COZE_WORKFLOW_ID 后程序打印平台返回码并退出，工单不填成功。不输入 YES 时 approved 目录没有新文件。 | 抽查串口或页面上的原始记录 | 连续记录规定次数，不涂改 |
| 接口 | 15分钟 | 播报草稿留在云侧 draft，教师 YES 才进 approved。智能家居路线中，同一 Bot 可承担语音入口：对话意图先写成草稿，执行必须经过云02的教师确认闸门。 | 板书下一层要读的字段 | 在工单上抄一条合格数据 |
| 整理 | 10分钟 | 断电、拆线、器件归位 | 检查桌面和电源 | 填写完成情况 |

## 6. 完整代码

```python
import json, os, sqlite3, sys, requests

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
```

## 7. 讲解

云06 用通义千问，本课用扣子（Coze）工作流，送给模型的材料完全一样：edge.db 里最近 10 条数值记录拼成的纯文本表格。规矩也完全一样：令牌放环境变量，系统提示约束只用给定记录，输出是草稿，教师确认前不进已审，不驱动设备。

工作流在扣子平台上搭建，只有一个入参 records，工作流内的大模型节点使用与云06 相同的系统提示。程序把表格填进 parameters，POST 到 /v1/workflow/run。返回的 data 是字符串形式的 JSON，要再 json.loads 一次取出 output，否则文件里会留下整段转义字符。平台返回 code 非 0 时打印返回码并退出，不拿别的模型的草稿顶替。

这个 Bot 同时是智能家居路线的语音入口候选：用户对它说把客厅灯关了，它只能把意图写成草稿或规则请求，真正的执行必须经过云02 的教师确认闸门。语音入口的完整组装写进综02，本课只验证工作流调用与草稿规约。

## 8. 工单与合格证据

草稿中的每个数字都能在送出的 10 行里找到。改错 COZE_WORKFLOW_ID 后程序打印平台返回码并退出，工单不填成功。不输入 YES 时 approved 目录没有新文件。

记录表（活页，可更换）：

| 次数 | 原始读数或数据行 | 是否达到本课教学要求 | 学生签名 |
| --- | --- | --- | --- |
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
| 5 |  |  |  |
| 6 |  |  |  |
| 7 |  |  |  |
| 8 |  |  |  |
| 9 |  |  |  |
| 10 |  |  |  |

## 9. 交给下一层什么

播报草稿留在云侧 draft，教师 YES 才进 approved。智能家居路线中，同一 Bot 可承担语音入口：对话意图先写成草稿，执行必须经过云02的教师确认闸门。

教学数据行格式（端侧和需要上行的边侧都用这一行，字段顺序固定）：

`@E,id=工位号,item=名称,val=数值,unit=单位,ok=0或1`

本项目的 item 为 `temp`。工位号由学生改成自己的编号。边侧只接收这一行，不接收口头说明。上云时由边侧改成编号，不把自由文本送进云平台或大模型。

## 10. 常见问题

- 把令牌写进工作流提示词或代码。
- 工作流里挂了能操作设备的插件节点。本课工作流只有大模型节点。
- data 字符串没有二次解析就当正文，文件里留下一整段转义字符。

## 11. 安全

- 主控按本章接线供电。Arduino Uno 是 5V 信号，ESP32 和树莓派 GPIO 是 3.3V。Uno 的发送脚不能直接接到 ESP32 或树莓派的接收脚。
- 本池所有项目禁止接入市电。继电器、电机、风扇只用 5V 直流小负载，电源与主控分开，共地由教师确认后再接。
- 密钥、令牌、企业原始编号不写入代码、工单和截图。
