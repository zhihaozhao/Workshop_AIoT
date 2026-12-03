# 边26 只读查询 API 与分页

| 项 | 内容 |
| --- | --- |
| 层级 | 边侧 |
| 主控 | 树莓派 |
| 学时 | 4学时 |
| 建议学期 | 第3教学学期 |
| 排课 | 资源池选做 |
| 承担课程 | 《数据库技术及应用》 |
| 国家教学标准内容领域 | 物联网应用开发 |
| 开题报告中的方向 | 数据库应用方向；给网页与小程序供数的只读接口 |

本项目是教学化生产任务，情境取自消费电子产品的采集、装配点检、边缘处理和云端运维。企业名称、内部限值和原始工艺不进入课堂。代码里的阈值是教室初始值，上课时以教师用标准件当场填写的工单为准。

## 1. 生产情境

边16 的质检页、后面的网页仪表盘和微信小程序都要从 edge.db 读数。本课把查询封装成只读 HTTP API：按 item 过滤、按页取行、返回总数，任何写操作一律 405。

## 2. 本课要形成的能力

- 素质：SQL 一律参数化，URL 里来的每个字符都当不可信输入。接口只读，不在 API 层开任何写入口子。
- 知识：HTTP GET 参数、LIMIT/OFFSET 分页、参数化查询、JSON 响应结构。
- 技能：能发布一个带过滤与分页的只读 API，并用浏览器和命令行各验证一次。

## 3. 课前准备

已完成边23。pip install flask。edge.db 里有至少 30 行 temp 记录（不够就用边23 的方法补）。

## 4. 器材与接线

器材：树莓派、edge.db。

接线：

网线或无线接入实训室局域网，服务监听 5000 端口，只做局域网。

## 5. 教案

| 环节 | 时间 | 教学内容 | 教师活动 | 学生活动 |
| --- | --- | --- | --- | --- |
| 情境与安全 | 15分钟 | 边16 的质检页、后面的网页仪表盘和微信小程序都要从 edge.db 读数。本课把查询封装成只读 HTTP API：按 item 过滤、按页取行、返回总数，任何写操作一律 405。 | 交代脱密要求和用电边界，板书本课技能点 | 记下工位号和禁止事项 |
| 接线点检 | 25分钟 | 网线或无线接入实训室局域网，服务监听 5000 端口，只做局域网。 | 演示电源、地线和信号方向，上电前看学生的线 | 两人互查后再上电 |
| 关键代码 | 25分钟 | size 要在服务端封顶（最大 50），页码小于 1 要拉回 1。客户端给什么都不能直接拼进 SQL。 | 只演示本课新出现的那一段，其余让学生自己补 | 指出这段对应哪个技能点 |
| 独立完成 | 50分钟 | 按完整代码把工程做出来并下载 | 巡视，只在卡住时给提示 | 保存工程，文件名用项目编号 |
| 工单取证 | 40分钟 | 浏览器访问 /api/samples?item=temp&page=2&size=10 返回第 2 页 10 行和 total；对同一地址用 POST 请求返回 405。 | 抽查串口或页面上的原始记录 | 连续记录规定次数，不涂改 |
| 接口 | 15分钟 | 本接口是边27 实时页、边28 仪表盘、云16 小程序的统一数据源。返回结构（rows/total）定下来以后，前端各课只管消费。 | 板书下一层要读的字段 | 在工单上抄一条合格数据 |
| 整理 | 10分钟 | 断电、拆线、器件归位 | 检查桌面和电源 | 填写完成情况 |

## 6. 完整代码

```python
import sqlite3
from flask import Flask, jsonify, request

app = Flask(__name__)

def query(item, page, size):
    conn = sqlite3.connect("edge.db")
    conn.row_factory = sqlite3.Row
    total = conn.execute(
        "SELECT COUNT(*) FROM sample WHERE item = ?", (item,)
    ).fetchone()[0]
    rows = conn.execute(
        "SELECT ts, station, item, val_text, ok FROM sample"
        " WHERE item = ? ORDER BY id DESC LIMIT ? OFFSET ?",
        (item, size, (page - 1) * size),
    ).fetchall()
    conn.close()
    return total, [dict(r) for r in rows]

@app.route("/api/samples")
def samples():
    item = request.args.get("item", "temp")
    try:
        page = max(1, int(request.args.get("page", "1")))
        size = min(50, max(1, int(request.args.get("size", "20"))))
    except ValueError:
        return jsonify({"error": "page/size 必须是整数"}), 400
    total, rows = query(item, page, size)
    return jsonify({"item": item, "page": page, "size": size, "total": total, "rows": rows})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
```

## 7. 讲解

API 是数据库和页面之间的一道门。门的设计定三件事：读什么（item 过滤）、读多少（page/size 分页）、什么不能做（只读，写请求 405）。

参数化查询用问号占位，item 的值作为参数传给 execute，绝不进 SQL 字符串。size 在服务端封顶 50，防止有人一次要十万行把树莓派拖垮。total 随每次查询返回，前端用它算总页数。

返回结构 {"item","page","size","total","rows"} 是本池网页类项目的约定，边27、边28、云16 都按它消费。讲解时对比：没有 API 的时候，每个页面程序都要自己连库写 SQL；有了 API，数据库换引擎（云13）页面都不用改。

## 8. 工单与合格证据

浏览器访问 /api/samples?item=temp&page=2&size=10 返回第 2 页 10 行和 total；对同一地址用 POST 请求返回 405。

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

本接口是边27 实时页、边28 仪表盘、云16 小程序的统一数据源。返回结构（rows/total）定下来以后，前端各课只管消费。

教学数据行格式（端侧和需要上行的边侧都用这一行，字段顺序固定）：

`@E,id=工位号,item=名称,val=数值,unit=单位,ok=0或1`

本项目的 item 为 `temp`。工位号由学生改成自己的编号。边侧只接收这一行，不接收口头说明。上云时由边侧改成编号，不把自由文本送进云平台或大模型。

## 10. 常见问题

- 把 URL 参数拼进 SQL 字符串，注入风险进门。
- OFFSET 翻大页越来越慢是正常现象，本课只要求理解原因，不做游标优化。
- 把 Flask 调到 debug 模式长期开着，错误页会泄露路径。

## 11. 安全

- 主控按本章接线供电。Arduino Uno 是 5V 信号，ESP32 和树莓派 GPIO 是 3.3V。Uno 的发送脚不能直接接到 ESP32 或树莓派的接收脚。
- 本池所有项目禁止接入市电。继电器、电机、风扇只用 5V 直流小负载，电源与主控分开，共地由教师确认后再接。
- 密钥、令牌、企业原始编号不写入代码、工单和截图。
