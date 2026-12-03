# -*- coding: utf-8 -*-
"""B2 显示类（网页/小程序方向）6 个项目：边27-边28、云14-云17。

网页类承担课程《HTML网页设计》（培养方案拓展课，第3教学学期），
小程序类承担课程《微信小程序》（培养方案拓展课，第4教学学期）。
全部资源池选做。云14 补停车路线"车位状态云端大盘"缺口（item=park 白名单已预留）。
数据源统一为边26 约定的只读接口口径，页面一律只读，控制走云02 人在回路闸门。
"""
from edge_projects import add as add_edge
from cloud_projects import add as add_cloud

WEB_COURSE = "《HTML网页设计》"
WX_COURSE = "《微信小程序》"
WEB_PREP = "已完成边26，/api/samples 只读接口可用。树莓派已装 Flask。"

add_edge(
id="边27", title="Flask 实时数据页", semester="3", must=False, mcu="树莓派",
lang="python", course=WEB_COURSE,
domain="物联网应用开发", support="数据采集与处理方向；质检页从手动刷新到自动更新",
item="temp",
scene="边16 的质检页要按 F5 才看到新数据。本课给页面加上每 2 秒自动取数：浏览器定时调 /api/samples，表格无刷新更新，工位上新来一行记录，页面两秒内自己出现。",
quality="自动刷新只读数据，页面上没有任何写库入口。刷新周期写在页面标题里，不偷偷加频率拖垮树莓派。",
knowledge="浏览器定时器、fetch 取 JSON、DOM 表格渲染、只读页面的边界。",
skill="能把一个静态结果页改造成定时自更新的数据页，并验证新行自动出现。",
prep=WEB_PREP,
parts="树莓派、edge.db、同一局域网的电脑浏览器。",
wiring="树莓派接实训室局域网，服务监听 5000 端口。",
point="fetch 每 2 秒一次，拿到 JSON 后整表重绘。周期写死在 setInterval 里，标题注明 2 秒。",
evidence="用边26 的方法向库里加一行，不按 F5，页面 2 秒内出现新行；查看页面源代码，找不到任何表单或写接口调用。",
handoff="本页的消费方式（fetch JSON、整表重绘）是边28 仪表盘和云15 大屏的前置。数据口径沿用边26 的 rows 结构。",
pitfalls=["用 meta refresh 整页刷新，输入框和滚动位置全丢。", "刷新周期调到 100 毫秒，树莓派 CPU 被页面拖高。", "在页面里加'删除此行'按钮，只读边界被破坏。"],
explain="""边16 解决了"能在浏览器里看数据"，本课解决"不用手按刷新"。两件套：setInterval 定时器负责每 2 秒一次，fetch 负责把 /api/samples 的 JSON 拿回来。拿到数据后把表格 innerHTML 整体重绘，这是最小可靠的写法。

讲解时对比三种刷新：整页 meta refresh（状态全丢）、定时 fetch 局部重绘（本课）、WebSocket 推送（复杂，拓展课再谈）。让学生理解轮询的代价：周期越短越"实时"，但树莓派要为每个请求查一次库。2 秒是课堂平衡点，写进标题让所有人看见。

页面只读是不让碰的红线：没有表单、没有 POST、没有删除按钮。要改数据，只能走边侧入库链路，网页永远只是窗户。""",
code=r'''import sqlite3
from flask import Flask

app = Flask(__name__)

PAGE = """<!DOCTYPE html>
<html lang="zh">
<head><meta charset="utf-8"><title>工位实时数据（每 2 秒刷新）</title></head>
<body>
<h1>工位实时数据 · 最近 20 行 · 每 2 秒刷新</h1>
<table border="1" cellspacing="0" id="t"></table>
<script>
async function load() {
  const r = await fetch('/api/samples?item=temp&size=20');
  const d = await r.json();
  document.getElementById('t').innerHTML =
    '<tr><th>时间</th><th>工位</th><th>项目</th><th>数值</th><th>ok</th></tr>' +
    d.rows.map(x => '<tr><td>' + x.ts + '</td><td>' + x.station + '</td><td>' +
      x.item + '</td><td>' + x.val_text + '</td><td>' + x.ok + '</td></tr>').join('');
}
load();
setInterval(load, 2000);
</script>
</body>
</html>"""

@app.route("/")
def index():
    return PAGE

@app.route("/api/samples")
def samples():
    conn = sqlite3.connect("edge.db")
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT ts, station, item, val_text, ok FROM sample"
        " WHERE item = 'temp' ORDER BY id DESC LIMIT 20"
    ).fetchall()
    conn.close()
    return {"rows": [dict(r) for r in rows]}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
''')

add_edge(
id="边28", title="Web 数据仪表盘", semester="3", must=False, mcu="树莓派",
lang="python", course=WEB_COURSE,
domain="物联网应用开发", support="数据采集与处理方向；把数字列表变成趋势图",
item="temp",
scene="班组不满足于看一行行数字，要看温度这一上午怎么变、各班次的 ok 比例。本课用 ECharts 画两张图：最近 50 个合格温度折线、各工位 ok 计数柱状，数据全从只读接口来。",
quality="图上的点必须和库里的行一一对应，不为了好看插值补点。图表库文件提前下载到本地，课堂不依赖外网。",
knowledge="ECharts 最小配置、折线与柱状图、时间轴与数值轴、本地静态文件服务。",
skill="能发布一张双图仪表盘，并核对图上点数与库中行数一致。",
prep=WEB_PREP + "课前把 echarts.min.js 下载到项目 static/ 目录（教师统一分发，课堂不访问外网 CDN）。",
parts="树莓派、edge.db、static/echarts.min.js、局域网浏览器。",
wiring="树莓派接实训室局域网，服务监听 5000 端口。",
point="接口返回的 val 是文本，前端或后端都要先转数字再上图；转不动的行（卡号类）直接不进图。",
evidence="折线点数与 SELECT COUNT 一致；故意插入一行非数字 val，图不崩，该行不出现在折线里；断外网后页面照常出图。",
handoff="仪表盘的两图结构（趋势+计数）是云15 班组数据大屏的直接素材，大屏只是把面板摆到整屏。",
pitfalls=["用外网 CDN 引 echarts，限网课堂整页空白。", "val 不转数字就上图，折线变成离散点。", "为平滑好看对数据插值，图和库对不上账。"],
explain="""仪表盘的核心不是图表库，是"图上的每个点都能指回库里的一行"。本课两个接口：/api/series 给最近 50 个合格温度（时间正序），/api/okstat 给各工位 ok 计数。前端只做一件事：把接口的数组交给 ECharts。

echarts.min.js 放在 static/ 目录，页面用 /static/echarts.min.js 引用，断外网也能出图——这是限网课堂的纪律。val 在库里是文本（边12 定的规矩），上折线前必须 float()，转不动的行跳过不进图，这正好演示为什么卡号类 item 不能画趋势。

ECharts 配置只讲最小集：xAxis 时间文本、yAxis 数值、series 折线与柱。配色、动画、主题都不在本课范围，学生把接口和图的对应关系弄对就算达标。""",
code=r'''import sqlite3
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
''')

add_cloud(
id="云14", title="车位状态看板", semester="4", must=False,
course=WEB_COURSE,
domain="物联网应用开发", support="停车路线缺口落地：车位状态云端大盘，只读不写",
item="park",
scene="综04 停车沙盘有 6 个教学车位，占用状态经端07 检测、边侧入库（item=park，station 记车位号 P1-P6，val 1 占用 0 空闲）。本课做一块只读看板：六宫格按状态变色，每 5 秒刷新，挂在实训室显示器上。",
quality="看板只读，不在页面上开车位、改状态。没有记录的车位显示“无记录”，不猜状态。",
knowledge="状态看板的布局与配色语义、按 station 取最新一行的查询、定时刷新的口径。",
skill="能把 6 个车位的最新 park 记录渲染成变色看板，并用入库记录验证变色正确。",
prep="已完成边26。edge.db 中有 item=park 的教学记录（没有就用 INSERT 造 P1-P6 各一条，val 取 0 或 1）。树莓派已装 Flask。",
parts="树莓派、edge.db、实训室显示器。",
wiring="树莓派接实训室局域网，显示器用浏览器全屏打开看板页。",
point="每个车位只取 ORDER BY id DESC LIMIT 1 的最新一行。val 为 1 才算占用，其他文本一律按空闲显示但保留原文在工单。",
evidence="UPDATE 一条 P3 的 val 为 1，5 秒内 P3 格变红；删掉某车位全部记录，该格显示“无记录”而不是占用或空闲。",
handoff="本看板是综04 停车路线的云端大盘环节，落地后停车路线素材齐全。状态只经 edge.db 流动，看板不回写任何数据。",
pitfalls=["看板上加'开闸'按钮，只读边界被破坏；开闸永远走端11 本地逻辑。", "一次查询取全部再分组，数据量大了变慢；按车位各取最新一行即可。", "把无记录的车位默认显示空闲，巡检时看不出传感器掉了。"],
explain="""停车路线的缺口清单里，"车位状态云端大盘"是最后一块。本课把它落成一块六宫格看板：绿空闲、红占用、灰无记录。数据源是 edge.db 里 item=park 的记录，station 就是车位号——这套约定和综04 的链路完全一致，看板不发明新数据。

查询模式值得讲：每个车位各取最新一行（ORDER BY id DESC LIMIT 1），6 次小查询比一次大查询再分组更直白，6 个车位的规模下性能完全够。配色语义是工业看板的通例：绿正常、红占用、灰代表"没数据"，灰色不是省略，是告警的一种——车位传感器掉线时一眼能看出。

看板只读。开闸动作在端11 舵机、放行判断在边19 机制，都在边侧以下。本课页面连一个表单都没有，这是停车路线"云不直驱执行机构"的延伸。""",
code=r'''import sqlite3
from flask import Flask

app = Flask(__name__)
SLOTS = ["P1", "P2", "P3", "P4", "P5", "P6"]

PAGE = """<!DOCTYPE html>
<html lang="zh"><head><meta charset="utf-8"><title>车位状态看板</title>
<style>
body{font-family:sans-serif;background:#10243e;color:#fff;text-align:center}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;max-width:720px;margin:24px auto}
.slot{border-radius:12px;padding:36px 0;font-size:28px}
.free{background:#1a7f37}.used{background:#b02a37}.none{background:#5a6572}
small{display:block;font-size:14px;margin-top:8px;color:#cde}
</style></head>
<body><h1>教学停车沙盘 · 车位状态（每 5 秒刷新）</h1>
<div class="grid" id="g"></div>
<script>
async function load(){
  const d = await (await fetch('/api/park')).json();
  document.getElementById('g').innerHTML = d.slots.map(s => {
    const cls = s.state === 'none' ? 'none' : (s.occ ? 'used' : 'free');
    const txt = s.state === 'none' ? '无记录' : (s.occ ? '占用' : '空闲');
    return '<div class="slot ' + cls + '">' + s.slot + ' ' + txt +
           '<small>' + (s.ts || '') + '</small></div>';
  }).join('');
}
load(); setInterval(load, 5000);
</script></body></html>"""

def latest_states():
    conn = sqlite3.connect("edge.db")
    out = []
    for slot in SLOTS:
        row = conn.execute(
            "SELECT val_text, ts FROM sample WHERE item = 'park' AND station = ?"
            " ORDER BY id DESC LIMIT 1",
            (slot,),
        ).fetchone()
        if row is None:
            out.append({"slot": slot, "state": "none", "occ": False, "ts": ""})
        else:
            out.append({
                "slot": slot, "state": "known",
                "occ": str(row[0]).strip() == "1", "ts": row[1],
            })
    conn.close()
    return out

@app.route("/")
def index():
    return PAGE

@app.route("/api/park")
def api():
    return {"slots": latest_states()}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
''')

add_cloud(
id="云15", title="班组数据大屏", semester="4", must=False,
course=WEB_COURSE,
domain="物联网应用开发", support="云端可视化；把质检班组的一天拼成一整屏",
item="temp",
scene="实训室挂一块 1920×1080 的大屏：记录总数、各工位计数柱、最近 6 行记录三块面板，每 5 秒刷新。素材就是边27、边28 用过的只读口径，本课练的是整屏布局与面板组织。",
quality="大屏三块面板的数据都要能指回 SQL 直查结果。数字大屏不做写操作，遥控器不在本课范围。",
knowledge="整屏栅格布局、面板设计、只读汇总接口（总数/分组/最近）的 SQL 写法。",
skill="能组织一块三面板数据大屏，并核对每块面板与 SQL 直查一致。",
prep="已完成边27、边28。edge.db 中有至少两个工位的教学记录。显示器分辨率 1920×1080。",
parts="树莓派、edge.db、大屏显示器。",
wiring="树莓派接实训室局域网，大屏用浏览器全屏（F11）打开。",
point="三面板一个接口：/api/summary 一次返回总数、分组、最近记录，前端不做二次计算。",
evidence="大屏总数与 SELECT COUNT(*) 一致；柱高与 GROUP BY 结果一致；最近 6 行与直查一致。",
handoff="本屏是云14 看板的姊妹件：一个看状态、一个看统计。综合实训汇报时两块屏同时挂出，数据同源同口径。",
pitfalls=["前端拿全部行再在 JS 里算总数，数据多了页面卡死；汇总在 SQL 里做。", "面板塞到五块以上，关键数字反而看不见。", "给大屏加交互按钮，只读边界被破坏。"],
explain="""数据大屏是显示类项目的收束：不再练单图，练"一屏讲清一个班组的一天"。三块面板各有分工——总数讲规模、分组柱讲分布、最近记录讲实时。布局用 grid 三等分，字体和色块放大，三米外能看清。

技术上没有新东西：/api/summary 一个接口返回三块面板的全部数据，COUNT(*)、GROUP BY、ORDER BY LIMIT 都是边23-28 练过的。本课的新意在产品感：面板数量克制在三块、刷新周期写在标题里、断网时显示旧数据并标注时间。

和云14 对照着讲：看板看"状态"（现在怎么样），大屏看"统计"（今天干得怎么样）。两类屏覆盖生产现场的两种基本观看需求，综合实训时同时挂出。""",
code=r'''import sqlite3
from flask import Flask

app = Flask(__name__)

PAGE = """<!DOCTYPE html>
<html lang="zh"><head><meta charset="utf-8"><title>班组数据大屏</title>
<style>
body{margin:0;background:#0b1c33;color:#e8f1ff;font-family:sans-serif}
h1{text-align:center;font-size:28px;letter-spacing:4px;margin:16px}
.wrap{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px;padding:0 24px}
.panel{background:#12294a;border-radius:10px;padding:18px;height:300px;overflow:hidden}
.big{font-size:56px;color:#4fd1ff;margin-top:50px;text-align:center}
.bar{display:flex;align-items:flex-end;height:200px;gap:18px;justify-content:center}
.col{width:48px;background:#2f81f7;text-align:center;font-size:12px;padding-top:4px}
table{margin:10px auto;border-collapse:collapse}
td,th{border:1px solid #33507f;padding:4px 10px;font-size:14px}
</style></head>
<body>
<h1>质检班组数据大屏（每 5 秒刷新）</h1>
<div class="wrap">
  <div class="panel"><h2>记录总数</h2><div class="big" id="total">-</div></div>
  <div class="panel"><h2>各工位记录数</h2><div class="bar" id="bars"></div></div>
  <div class="panel"><h2>最近记录</h2><table id="rows"></table></div>
</div>
<script>
async function load(){
  const d = await (await fetch('/api/summary')).json();
  document.getElementById('total').textContent = d.total;
  document.getElementById('bars').innerHTML = d.per_station.map(s =>
    '<div class="col" style="height:' + Math.max(14, s.n * 10) + 'px">' +
    s.station + '<br>' + s.n + '</div>').join('');
  document.getElementById('rows').innerHTML =
    '<tr><th>时间</th><th>工位</th><th>值</th></tr>' +
    d.recent.map(r => '<tr><td>' + r.ts + '</td><td>' + r.station + '</td><td>' +
    r.val_text + '</td></tr>').join('');
}
load(); setInterval(load, 5000);
</script>
</body></html>"""

@app.route("/")
def index():
    return PAGE

@app.route("/api/summary")
def summary():
    conn = sqlite3.connect("edge.db")
    conn.row_factory = sqlite3.Row
    total = conn.execute("SELECT COUNT(*) FROM sample").fetchone()[0]
    per = conn.execute(
        "SELECT station, COUNT(*) AS n FROM sample GROUP BY station ORDER BY station"
    ).fetchall()
    recent = conn.execute(
        "SELECT ts, station, val_text FROM sample ORDER BY id DESC LIMIT 6"
    ).fetchall()
    conn.close()
    return {
        "total": total,
        "per_station": [dict(r) for r in per],
        "recent": [dict(r) for r in recent],
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
''')

add_cloud(
id="云16", title="微信小程序远程监控", semester="4", must=False,
course=WX_COURSE,
domain="物联网应用开发", support="数据采集与处理方向；手机上看实训数据",
item="temp",
scene="学生不在实训室也想看班组数据。本课做一个微信小程序页面：打开就显示最近 10 条温度记录。小程序经云侧只读接口 /wx/latest 取数，课堂用开发者工具勾选“不校验合法域名”演练，不上线、不发布。",
quality="小程序只读数据。接口地址、返回结构写在工单上；课堂不申请域名、不做发布审核，演练在开发者工具内完成。",
knowledge="小程序页面结构（WXML/WXSS/JS 三层）、wx.request 取数、setData 渲染、开发工具的域名校验开关。",
skill="能让小程序页面显示云侧接口的最近 10 行记录，并说明上线还缺哪几步。",
prep="已完成边26。树莓派起本课 /wx/latest 服务。电脑装微信开发者工具，新建小程序项目（测试号即可）。教师把本课的 WXML/JS 片段发给学生。",
parts="树莓派、edge.db、装微信开发者工具的电脑。",
wiring="电脑与树莓派同一局域网；开发者工具“详情→本地设置”勾选不校验合法域名。",
point="wx.request 的 url 指向树莓派局域网地址；success 回调里 setData 把 rows 推进页面。接口只读，小程序端没有任何写按钮。",
evidence="开发者工具模拟器里看到 10 行记录，与 SQL 直查一致；关掉树莓派服务，页面显示加载失败而不是假数据。",
handoff="本课是云17 指令练习的前置：同一个项目里加第二个页面和按钮。上线所需的域名备案、HTTPS、发布审核在讲解中说明，课堂不做。",
pitfalls=["忘了勾“不校验合法域名”，request 直接失败。", "在 success 之外用 this.setData，作用域不对数据不渲染。", "把接口地址写成 localhost，小程序里的 localhost 是手机自己，不是树莓派。"],
explain="""微信小程序给数据显示开了第二条路：网页要开浏览器，小程序在微信里点开就看。本课页面极简：一个列表，显示 /wx/latest 返回的 10 行。云侧接口就是把边26 的查询再包一层，返回结构不变，这体现了"接口定下来，端随便换"。

小程序端三件事：WXML 用 wx:for 渲染列表，JS 在 onLoad 里 wx.request 取数，success 回调里 setData。课堂最大的坎是域名校验：正式上线要求 HTTPS 加备案域名，课堂用开发者工具的"不校验合法域名"开关绕开，这一步必须讲清楚——绕开只是为了演练，不代表上线要求不存在。

教师发下的页面片段：JS 里 onLoad 调 wx.request({url: 'http://树莓派地址:5000/wx/latest', success: r => this.setData({rows: r.data.rows})})，WXML 里 <view wx:for="{{rows}}">{{item.ts}} {{item.station}} {{item.val_text}}</view>。学生把地址改成自己树莓派的即可。""",
code=r'''import sqlite3
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/wx/latest")
def latest():
    conn = sqlite3.connect("edge.db")
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT ts, station, item, val_text, ok FROM sample"
        " WHERE item = 'temp' ORDER BY id DESC LIMIT 10"
    ).fetchall()
    conn.close()
    return jsonify({"rows": [dict(r) for r in rows]})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
''')

add_cloud(
id="云17", title="微信小程序指令申请练习", semester="4", must=False,
course=WX_COURSE,
domain="物联网应用开发", support="人在回路：小程序按钮只是申请，确认在云02",
item="power",
scene="云16 是只读，本课进一步：小程序上放一个“申请上电”按钮。点下去不控制任何设备，只在云侧生成一条待确认草稿（pending_requests.jsonl），由教师按云02 的口径确认后才算数。练的是“移动端入口 + 人在回路”的完整链路。",
quality="按钮产生的是草稿不是命令。教师确认前，设备状态不变；确认动作在教师终端完成，不在小程序里。",
knowledge="小程序按钮事件、POST 请求、草稿与已审的分离、移动端入口的安全边界。",
skill="能实现“按钮→POST→草稿文件→等待确认”的申请链路，并演示确认前后设备状态不变。",
prep="已完成云16、云02。云16 的小程序项目里加一个页面和按钮。树莓派起本课 /wx/request 服务。",
parts="树莓派、微信开发者工具、端12 的老化架装置（作演示对象，不接小程序）。",
wiring="电脑与树莓派同一局域网。端12 装置按原文档接线，本课不改它的任何线。",
point="接口只收 power_on/power_off 两个动作词，其他一律 400。收到后追加一行 JSON 到 pending_requests.jsonl，state 恒为 draft。",
evidence="点击按钮后 pending_requests.jsonl 多一条 draft 记录；教师未确认期间端12 装置状态不变；GET 访问该接口返回 405。",
handoff="草稿由教师按云02 的 YES 闸门处理：确认后的动作经云02 既有链路执行，本课链路不直连任何执行机构。家居路线的 App 入口可复用本课模式。",
pitfalls=["把按钮直接接到控制接口，绕过云02 闸门。", "草稿文件被小程序端删掉或改状态，state 只能由教师侧改。", "动作词放开成任意文本，草稿里混入自由文本。"],
explain="""移动端的"控制"按钮是最容易被做过头的东西。本课把它拆成两半：按钮只产生申请（draft），确认与执行在云02 的既有闸门里。学生点下"申请上电"，云侧只是往 pending_requests.jsonl 追加一行 {ts, action, state: draft}，端12 的装置一动不动——这是设计，不是功能缺失。

讲解时把链路画全：小程序按钮 → /wx/request → 草稿文件 → 教师终端（云02 口径）→ 确认后才进执行链路。每一步都有边界：小程序不能改草稿状态、接口只收两个动作词、GET 一律 405。

本课和云02 的关系要重点讲：云02 管"云端指令教师确认"，本课管"移动端入口长什么样"。家居路线的 App 入口将来就是这个模式——入口可以多，闸门只有一个。""",
code=r'''import json, time
from flask import Flask, jsonify, request

app = Flask(__name__)
PENDING = "pending_requests.jsonl"

@app.route("/wx/request", methods=["POST"])
def wx_request():
    data = request.get_json(silent=True) or {}
    action = data.get("action", "")
    if action not in ("power_on", "power_off"):
        return jsonify({"ok": 0, "msg": "unknown action"}), 400
    rec = {
        "ts": time.strftime("%Y-%m-%d %H:%M:%S"),
        "action": action,
        "state": "draft",
    }
    with open(PENDING, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    print("草稿已存，等待教师按云02口径确认:", rec)
    return jsonify({"ok": 1, "state": "draft"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
''')
