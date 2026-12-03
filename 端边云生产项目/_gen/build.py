# -*- coding: utf-8 -*-
"""生成全部项目文档、落课说明，并做基本校验。"""
import ast
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import end_more  # noqa: F401  追加端13-端24
import edge_more  # noqa: F401  追加边11-边22
import cloud_projects
import db_projects  # noqa: F401  B1 数据库方向：边23-26、云12-13
import web_projects  # noqa: F401  B2 显示方向：边27-28、云14-17
import comp_projects
from end_projects import END
from edge_projects import EDGE
from render import OUT, render

ALL = END + EDGE + cloud_projects.CLOUD + comp_projects.COMP


def brace_balance(code):
    s = []
    i = 0
    n = len(code)
    state = "code"
    while i < n:
        ch = code[i]
        nxt = code[i + 1] if i + 1 < n else ""
        if state == "code":
            if ch == "/" and nxt == "/":
                state = "line"
                i += 2
                continue
            if ch == "/" and nxt == "*":
                state = "block"
                i += 2
                continue
            if ch == '"':
                state = "str"
                i += 1
                continue
            if ch == "'":
                state = "chr"
                i += 1
                continue
            if ch == "{":
                s.append("{")
            elif ch == "}":
                if not s:
                    return False
                s.pop()
        elif state == "line":
            if ch == "\n":
                state = "code"
        elif state == "block":
            if ch == "*" and nxt == "/":
                state = "code"
                i += 2
                continue
        elif state == "str":
            if ch == "\\":
                i += 2
                continue
            if ch == '"':
                state = "code"
        elif state == "chr":
            if ch == "\\":
                i += 2
                continue
            if ch == "'":
                state = "code"
        i += 1
    return not s and state == "code"


def write_overview(projects):
    lines = []
    lines.append("# 端边云生产项目如何落到学期与课程")
    lines.append("")
    lines.append(f"本目录是开题报告中的项目池，不是要求学生做完全部 {len(projects)} 个项目。项目教学安排在四个教学学期：公共基础课和专业基础课为这四学期提供支撑，三门专业核心课培养端侧、边侧和云侧的项目能力，第4教学学期的综合实训完成一次产品交付。三门课是《嵌入式应用技术》《边缘计算智能应用开发》《AIoT云端应用技术》。数据采集与处理、网络通信、数据库应用、系统运维是报告里的方向，不另造课程名称。扩容纳入的专业基础课与拓展课方向项目，承担课程按培养方案课名标注（《数据库技术及应用》《HTML网页设计》《微信小程序》《机器学习技术应用》《信息化岗位人工智能项目化实训》），机器视觉类暂用通用名《机器视觉技术应用》、待培养方案修订时对齐；这些项目全部为资源池选做，不改变必做项目、认证准入名单与学时安排。")
    lines.append("")
    lines.append("端侧交给边侧的是可读取的数据行和调试记录。边侧交给云侧的是整理后的数据和网关配置记录。云侧把对账结果和说明草稿交回综合实训。课程标准、课程微认证、项目认证和智联工程师认证，以及目标1的能力图谱、课程知识图谱，与这四个学期使用同一套项目编号。高职学制仍按专业教学标准执行。岗位实习按学校校历安排，不在四个教学学期之外再增加一批必做新项目。")
    lines.append("")
    lines.append("国家专业教学标准中的内容领域写在每个项目的表头。专业拓展课仍按标准单独开设。课程标准见 `课程标准/`，认证标准见 `认证标准/`，图谱见 `图谱/`。")
    lines.append("")
    lines.append("## 1. 教学数据怎么交接")
    lines.append("")
    lines.append("端侧输出一行：`@E,id=工位号,item=名称,val=数值,unit=单位,ok=0或1`。边侧自己加工后的结果用 `@G` 开头，字段相同。进入树莓派之前整理成 JSON，键只有 id、item、val、ok。val 保持文本，避免卡号被当成数字。")
    lines.append("")
    lines.append("允许继续往后传的 item 只有：temp、hum、lux、peak、span、dist、arrive、person、lamp、clamp、power、color、force、vib、rpm、uid、ir、pitch、station、leak、menu、count、alarm、energy、beacon、photo、vision、sound、fall、heart、plate、park。名称以外的句子不进 JSON，也不进大模型。")
    lines.append("")
    lines.append("上云使用 OneNET 物模型。教学设备先建数值型标识符 temp。令牌按 2018-10-31、HMAC-SHA1 计算，产品号、设备名和密钥放在环境变量。通义千问使用兼容接口和模型 qwen-plus，密钥使用 DASHSCOPE_API_KEY。模型只根据给定数字写草稿，不控制设备。扣子（Coze）工作流走 HTTPS 调用，令牌使用 COZE_API_KEY，工作流编号使用 COZE_WORKFLOW_ID，同样只出草稿，教师确认前不进已审。")
    lines.append("")
    lines.append("阈值、白名单和告警次数是教室初始值。教师用标准件试过之后写进工单，再改程序。这些数不是合作企业的内部限值。企业名称、原始编号和工艺文件不进入代码、照片和工单。")
    lines.append("")
    lines.append("## 2. 建议必做与学时")
    lines.append("")
    lines.append("必做项目控制在一门课一个学期能够完成的学时里。其余文档留在资源池，用于分层教学和毕业设计选题。")
    lines.append("")
    lines.append("| 学期 | 学生在做什么 | 必做项目 | 学时 |")
    lines.append("| --- | --- | --- | --- |")
    by_sem = {}
    for p in projects:
        by_sem.setdefault(p["semester"], []).append(p)
    plan = {
        "1": "《嵌入式应用技术》前半：端侧采集与基本执行。",
        "2": "感知课收口，并开始《边缘计算智能应用开发》。第2教学学期末进行端侧课程微认证。",
        "3": "边缘课完成汇聚、白名单、本地库和端到边联调，云侧开始属性上报。第3教学学期末进行边缘课程微认证。",
        "4": "《AIoT云端应用技术》与综合实训。先做云侧课程微认证，再完成闭环链路认证 L2 和智联工程师认证。",
    }
    for sem in ["1", "2", "3", "4"]:
        chosen = [p for p in by_sem.get(sem, []) if p["must"]]
        names = "、".join(p["id"] for p in chosen) if chosen else "无新的必做项目"
        hours = sum(p["hours"] for p in chosen)
        lines.append(f"| {sem} | {plan[sem]} | {names} | {hours} |")
    lines.append("")
    lines.append("资源池项目仍按各自文档中的学期建议使用，教师可以调整到相邻学期，但不要把云侧密钥和公有云主题提前塞进端侧课。")
    lines.append("")
    lines.append("## 3. 全部项目")
    lines.append("")
    lines.append("| 编号 | 名称 | 学期 | 排课 | 学时 | 主控 | 课程 | 文档 |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- |")
    folder = {"端侧": "端侧", "边侧": "边侧", "云侧": "云侧", "综合": "综合"}
    for p in projects:
        kind = "必做" if p["must"] else "选做"
        rel = f"{folder[p['layer']]}/{p['id']}-{p['title']}.md"
        lines.append(f"| {p['id']} | {p['title']} | {p['semester']} | {kind} | {p['hours']} | {p['mcu']} | {p['course']} | [{p['id']}]({rel}) |")
    lines.append("")
    lines.append("## 4. 课堂边界")
    lines.append("")
    lines.append("- 能力按素质、知识、技能来写。培养定位是高技能人才。")
    lines.append("- 企业材料进入课堂前先脱密。代码和工单不保留客户名、商业参数和内部限值。")
    lines.append("- 全部项目禁止接入市电。风扇、灯和继电器只使用 5V 直流小负载。")
    lines.append("- Uno 的发送脚必须分压或改走 USB 串口，才能接到 ESP32 或树莓派的引脚。")
    lines.append("- 实训室本地 MQTT 不映射到公网。公有云密钥不写进固件和日志。")
    lines.append("- 通义千问的输出是草稿。教师确认之前，不进入已审记录，也不能据此驱动设备。")
    lines.append("")
    path = OUT / "00-项目如何落到学期与课程.md"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def write_capability(projects):
    lines = []
    lines.append("# 目标1 能力图谱")
    lines.append("")
    lines.append("开题报告的目标1是形成岗位能力、课程能力、课程知识三层贯通的图谱。本表每一行同时对应一项岗位任务、一门课程里的技能，以及课程知识图谱中的一个知识节点。知识节点之间的前置关系写在 `02-课程知识图谱.md`。")
    lines.append("")
    lines.append("岗位按消费电子产品的采集、边缘处理和云端运维划分，任务已经脱密。能力按素质、知识、技能填写。证据以各项目文档中的工单为准，不另设没有记录来源的分数。")
    lines.append("")
    lines.append("```mermaid")
    lines.append("flowchart LR")
    lines.append("  E[端侧岗位] --> CE[嵌入式应用技术]")
    lines.append("  G[边侧岗位] --> CG[边缘计算智能应用开发]")
    lines.append("  C[云侧岗位] --> CC[AIoT云端应用技术]")
    lines.append("  CE --> KE[知识节点 K-端]")
    lines.append("  CG --> KG[知识节点 K-边]")
    lines.append("  CC --> KC[知识节点 K-云]")
    lines.append("```")
    lines.append("")
    lines.append("| 能力编号 | 学期 | 层级 | 课程 | 项目 | 岗位任务 | 素质 | 知识 | 技能 | 数据项 | 知识节点 |")
    lines.append("| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |")
    for p in projects:
        lines.append(
            "| A-{id} | {sem} | {layer} | {course} | {id} {title} | {title} | {quality} | {knowledge} | {skill} | {item} | K-{id} |".format(
                id=p["id"],
                sem=p["semester"],
                layer=p["layer"],
                course=p["course"],
                title=p["title"],
                quality=p["quality"].replace("|", "、"),
                knowledge=p["knowledge"].replace("|", "、"),
                skill=p["skill"].replace("|", "、"),
                item=p["item"],
            )
        )
    lines.append("")
    lines.append("阅读时先看本页上图确认三层关系，再按学期在表中找到项目。某一行的知识前提不在本表展开，转到课程知识图谱中同编号的节点。")
    lines.append("")
    path = OUT / "图谱" / "01-目标1能力图谱.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def main():
    ids = [p["id"] for p in ALL]
    if len(ids) != len(set(ids)):
        raise SystemExit("编号重复")
    if [p["id"] for p in END] != [f"端{i:02d}" for i in range(1, 25)]:
        raise SystemExit("端侧编号不连续")
    if [p["id"] for p in EDGE] != [f"边{i:02d}" for i in range(1, 29)]:
        raise SystemExit("边侧编号不连续")
    if [p["id"] for p in cloud_projects.CLOUD] != [f"云{i:02d}" for i in range(1, 18)]:
        raise SystemExit("云侧编号不连续")
    if [p["id"] for p in comp_projects.COMP] != [f"综{i:02d}" for i in range(1, 5)]:
        raise SystemExit("综合编号不连续")
    for p in ALL:
        if p["lang"] == "python":
            ast.parse(p["code"])
        elif not brace_balance(p["code"]):
            raise SystemExit("括号不平衡 " + p["id"])
        path = render(p)
        text = path.read_text(encoding="utf-8")
        for mark in ("## 5", "## 6. 完整代码", "## 7. 讲解", f"第{p['semester']}教学学期"):
            if mark not in text:
                raise SystemExit(path.name + " 缺少 " + mark)
    overview = write_overview(ALL)
    cap = write_capability(ALL)
    print("projects", len(ALL))
    print("overview", overview)
    print("capability", cap)


if __name__ == "__main__":
    main()
