# 边28 Web 数据仪表盘

| 项 | 内容 |
| --- | --- |
| 层级 | 边侧 |
| 主控 | 树莓派 |
| 学时 | 4学时 |
| 建议学期 | 第3教学学期 |
| 排课 | 资源池选做 |
| 承担课程 | 《HTML网页设计》 |
| 国家教学标准内容领域 | 物联网应用开发 |
| 开题报告中的方向 | 数据采集与处理方向；把数字列表变成趋势图 |

本项目是教学化生产任务，情境取自消费电子产品的采集、装配点检、边缘处理和云端运维。企业名称、内部限值和原始工艺不进入课堂。代码里的阈值是教室初始值，上课时以教师用标准件当场填写的工单为准。

## 1. 生产情境

班组不满足于看一行行数字，要看温度这一上午怎么变、各班次的 ok 比例。本课用 ECharts 画两张图：最近 50 个合格温度折线、各工位 ok 计数柱状，数据全从只读接口来。

## 2. 本课要形成的能力

- 素质：图上的点必须和库里的行一一对应，不为了好看插值补点。图表库文件提前下载到本地，课堂不依赖外网。
- 知识：ECharts 最小配置、折线与柱状图、时间轴与数值轴、本地静态文件服务。
- 技能：能发布一张双图仪表盘，并核对图上点数与库中行数一致。

## 3. 课前准备

已完成边26，/api/samples 只读接口可用。树莓派已装 Flask。课前把 echarts.min.js 下载到项目 static/ 目录（教师统一分发，课堂不访问外网 CDN）。

## 4. 器材与接线

器材：树莓派、edge.db、static/echarts.min.js、局域网浏览器。

接线：

树莓派接实训室局域网，服务监听 5000 端口。

## 5. 教案

| 环节 | 时间 | 教学内容 | 教师活动 | 学生活动 |
| --- | --- | --- | --- | --- |
| 情境与安全 | 15分钟 | 班组不满足于看一行行数字，要看温度这一上午怎么变、各班次的 ok 比例。本课用 ECharts 画两张图：最近 50 个合格温度折线、各工位 ok 计数柱状，数据全从只读接口来。 | 交代脱密要求和用电边界，板书本课技能点 | 记下工位号和禁止事项 |
| 接线点检 | 25分钟 | 树莓派接实训室局域网，服务监听 5000 端口。 | 演示电源、地线和信号方向，上电前看学生的线 | 两人互查后再上电 |
| 关键代码 | 25分钟 | 接口返回的 val 是文本，前端或后端都要先转数字再上图；转不动的行（卡号类）直接不进图。 | 只演示本课新出现的那一段，其余让学生自己补 | 指出这段对应哪个技能点 |
| 独立完成 | 50分钟 | 按完整代码把工程做出来并下载 | 巡视，只在卡住时给提示 | 保存工程，文件名用项目编号 |
| 工单取证 | 40分钟 | 折线点数与 SELECT COUNT 一致；故意插入一行非数字 val，图不崩，该行不出现在折线里；断外网后页面照常出图。 | 抽查串口或页面上的原始记录 | 连续记录规定次数，不涂改 |
| 接口 | 15分钟 | 仪表盘的两图结构（趋势+计数）是云15 班组数据大屏的直接素材，大屏只是把面板摆到整屏。 | 板书下一层要读的字段 | 在工单上抄一条合格数据 |
| 整理 | 10分钟 | 断电、拆线、器件归位 | 检查桌面和电源 | 填写完成情况 |

## 6. 完整代码

```python
import sqlite3
from flask import Flask, send_from_directory

app = Flask(__name__)

PAGE = """<!DOCTYPE html>
<html lang="zh"><head><meta charset="utf-8"><title>工位数据仪表盘</title></head>
<body>
<h1>工位数据仪表盘</h1>
<div id="line" style="width:900px;height:360px"></div>
<div id="bar" style="width:900px;height:320px"></div>
<script src="/static/echarts.min.js"></script>
<script>
async function draw() {
  const line = echarts.init(document.getElementById('line'));
  const s = await (await fetch('/api/series')).json();
  line.setOption({
    title: {text: '最近温度趋势（ok=1）'},
    xAxis: {type: 'category', data: s.ts},
    yAxis: {type: 'value'},
    series: [{type: 'line', data: s.val}]
  });
  const bar = echarts.init(document.getElementById('bar'));
  const k = await (await fetch('/api/okstat')).json();
  bar.setOption({
    title: {text: '各工位 ok=1 计数'},
    xAxis: {type: 'category', data: k.stations},
    yAxis: {type: 'value'},
    series: [{type: 'bar', data: k.counts}]
  });
}
draw();
</script>
</body></html>"""

@app.route("/")
def index():
    return PAGE

@app.route("/static/<path:name>")
def static_files(name):
    return send_from_directory("static", name)

@app.route("/api/series")
def series():
    conn = sqlite3.connect("edge.db")
    rows = conn.execute(
        "SELECT ts, val_text FROM sample WHERE item = 'temp' AND ok = 1"
        " ORDER BY id DESC LIMIT 50"
    ).fetchall()
    conn.close()
    rows.reverse()
    ts, val = [], []
    for t, v in rows:
        try:
            val.append(float(v))
            ts.append(t)
        except ValueError:
            continue
    return {"ts": ts, "val": val}

@app.route("/api/okstat")
def okstat():
    conn = sqlite3.connect("edge.db")
    rows = conn.execute(
        "SELECT station, COUNT(*) FROM sample WHERE ok = 1 GROUP BY station ORDER BY station"
    ).fetchall()
    conn.close()
    return {"stations": [r[0] for r in rows], "counts": [r[1] for r in rows]}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

## 7. 讲解

仪表盘的核心不是图表库，是"图上的每个点都能指回库里的一行"。本课两个接口：/api/series 给最近 50 个合格温度（时间正序），/api/okstat 给各工位 ok 计数。前端只做一件事：把接口的数组交给 ECharts。

echarts.min.js 放在 static/ 目录，页面用 /static/echarts.min.js 引用，断外网也能出图——这是限网课堂的纪律。val 在库里是文本（边12 定的规矩），上折线前必须 float()，转不动的行跳过不进图，这正好演示为什么卡号类 item 不能画趋势。

ECharts 配置只讲最小集：xAxis 时间文本、yAxis 数值、series 折线与柱。配色、动画、主题都不在本课范围，学生把接口和图的对应关系弄对就算达标。

## 8. 工单与合格证据

折线点数与 SELECT COUNT 一致；故意插入一行非数字 val，图不崩，该行不出现在折线里；断外网后页面照常出图。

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

仪表盘的两图结构（趋势+计数）是云15 班组数据大屏的直接素材，大屏只是把面板摆到整屏。

教学数据行格式（端侧和需要上行的边侧都用这一行，字段顺序固定）：

`@E,id=工位号,item=名称,val=数值,unit=单位,ok=0或1`

本项目的 item 为 `temp`。工位号由学生改成自己的编号。边侧只接收这一行，不接收口头说明。上云时由边侧改成编号，不把自由文本送进云平台或大模型。

## 10. 常见问题

- 用外网 CDN 引 echarts，限网课堂整页空白。
- val 不转数字就上图，折线变成离散点。
- 为平滑好看对数据插值，图和库对不上账。

## 11. 安全

- 主控按本章接线供电。Arduino Uno 是 5V 信号，ESP32 和树莓派 GPIO 是 3.3V。Uno 的发送脚不能直接接到 ESP32 或树莓派的接收脚。
- 本池所有项目禁止接入市电。继电器、电机、风扇只用 5V 直流小负载，电源与主控分开，共地由教师确认后再接。
- 密钥、令牌、企业原始编号不写入代码、工单和截图。
