# -*- coding: utf-8 -*-
"""把项目字典写成独立 Markdown。每个项目一份，可单独上课。"""
from pathlib import Path

OUT = Path(r"C:\Users\R9000K\Downloads\教改开题\端边云生产项目")
LAYER_DIR = {"端侧": "端侧", "边侧": "边侧", "云侧": "云侧", "综合": "综合"}


def lesson_rows(p):
    if p.get("sessions"):
        return p["sessions"]
    return [[
        ("情境与安全", "15分钟", p["scene"], "交代脱密要求和用电边界，板书本课技能点", "记下工位号和禁止事项"),
        ("接线点检", "25分钟", p["wiring"], "演示电源、地线和信号方向，上电前看学生的线", "两人互查后再上电"),
        ("关键代码", "25分钟", p["point"], "只演示本课新出现的那一段，其余让学生自己补", "指出这段对应哪个技能点"),
        ("独立完成", "50分钟", "按完整代码把工程做出来并下载", "巡视，只在卡住时给提示", "保存工程，文件名用项目编号"),
        ("工单取证", "40分钟", p["evidence"], "抽查串口或页面上的原始记录", "连续记录规定次数，不涂改"),
        ("接口", "15分钟", p["handoff"], "板书下一层要读的字段", "在工单上抄一条合格数据"),
        ("整理", "10分钟", "断电、拆线、器件归位", "检查桌面和电源", "填写完成情况"),
    ]]


def render(p):
    folder = OUT / LAYER_DIR[p["layer"]]
    folder.mkdir(parents=True, exist_ok=True)
    must = "必做" if p["must"] else "资源池选做"
    rows = []
    sessions = lesson_rows(p)
    for si, session in enumerate(sessions, 1):
        title = "## 5. 教案" if len(sessions) == 1 else f"## 5.{si} 教案（第{si}次，4学时）"
        lines = [title, "", "| 环节 | 时间 | 教学内容 | 教师活动 | 学生活动 |", "| --- | --- | --- | --- | --- |"]
        for a, b, c, d, e in session:
            lines.append(f"| {a} | {b} | {c} | {d} | {e} |")
        rows.append("\n".join(lines))
    lesson = "\n\n".join(rows)
    pitfalls = "\n".join(f"- {x}" for x in p["pitfalls"])
    fence = p["lang"]
    text = f"""# {p["id"]} {p["title"]}

| 项 | 内容 |
| --- | --- |
| 层级 | {p["layer"]} |
| 主控 | {p["mcu"]} |
| 学时 | {p["hours"]}学时 |
| 建议学期 | 第{p["semester"]}教学学期 |
| 排课 | {must} |
| 承担课程 | {p["course"]} |
| 国家教学标准内容领域 | {p["domain"]} |
| 开题报告中的方向 | {p["support"]} |

本项目是教学化生产任务，情境取自消费电子产品的采集、装配点检、边缘处理和云端运维。企业名称、内部限值和原始工艺不进入课堂。代码里的阈值是教室初始值，上课时以教师用标准件当场填写的工单为准。

## 1. 生产情境

{p["scene"]}

## 2. 本课要形成的能力

- 素质：{p["quality"]}
- 知识：{p["knowledge"]}
- 技能：{p["skill"]}

## 3. 课前准备

{p["prep"]}

## 4. 器材与接线

器材：{p["parts"]}

接线：

{p["wiring"]}

{lesson}

## 6. 完整代码

```{fence}
{p["code"].rstrip()}
```

## 7. 讲解

{p["explain"].strip()}

## 8. 工单与合格证据

{p["evidence"]}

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

{p["handoff"]}

教学数据行格式（端侧和需要上行的边侧都用这一行，字段顺序固定）：

`@E,id=工位号,item=名称,val=数值,unit=单位,ok=0或1`

本项目的 item 为 `{p["item"]}`。工位号由学生改成自己的编号。边侧只接收这一行，不接收口头说明。上云时由边侧改成编号，不把自由文本送进云平台或大模型。

## 10. 常见问题

{pitfalls}

## 11. 安全

- 主控按本章接线供电。Arduino Uno 是 5V 信号，ESP32 和树莓派 GPIO 是 3.3V。Uno 的发送脚不能直接接到 ESP32 或树莓派的接收脚。
- 本池所有项目禁止接入市电。继电器、电机、风扇只用 5V 直流小负载，电源与主控分开，共地由教师确认后再接。
- 密钥、令牌、企业原始编号不写入代码、工单和截图。
"""
    path = folder / f"{p['id']}-{p['title']}.md"
    path.write_text(text, encoding="utf-8")
    return path
