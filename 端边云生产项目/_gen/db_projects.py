# -*- coding: utf-8 -*-
"""B1 存储类（数据库方向）6 个项目：边23-边26、云12-云13。

承担课程《数据库技术及应用》（培养方案专业基础课，第3教学学期），
全部资源池选做，不动必做与准入。复用 edge.db 与现有白名单 item，不扩白名单。
"""
from edge_projects import add as add_edge
from cloud_projects import add as add_cloud

DB_COURSE = "《数据库技术及应用》"
DB_PREP = "已完成边12，edge.db 的 sample 表中有若干教学记录。树莓派已装 Python 3。"

add_edge(
id="边23", title="物联网数据库表设计", semester="3", must=False, mcu="树莓派",
lang="python", course=DB_COURSE,
domain="物联网应用开发", support="数据库应用方向；把边12的单表演进成多表设计",
item="temp",
scene="质检工位的 edge.db 从边12 用到现在只有一张 sample 表，工位名称和单位全靠口头约定。本课把库重构成三张表：device 记工位、item_dict 记数据项与单位、sample 记采样，用外键连起来，并给常用查询加索引。",
quality="改表结构前先备份原库。新表的外键关系画在工单上，不凭记忆写。",
knowledge="主键与外键、参照完整性、索引对查询的作用、教学库的最小范式。",
skill="能把单表数据迁移到三表结构，并用 JOIN 查出带工位名称的记录。",
prep=DB_PREP + "先把 edge.db 复制为 edge_norm.db，本课只在新文件上练习。",
parts="树莓派、edge.db（复制件）。",
wiring="无新增接线。",
point="PRAGMA foreign_keys 默认是关的，打开以后外键才生效。迁移先插 device 和 item_dict，最后插 sample。",
evidence=".schema 看到三张表与外键；JOIN 查询返回的 10 行里工位显示为名称而不是编号；故意插一个不存在工位的 sample 被拒绝。",
handoff="三表结构是边24 去重入库、边26 查询 API 的库基础。字段名保持 station、item、val_text、ok 不变，上层程序不用改。",
pitfalls=["没开 PRAGMA foreign_keys，外键约束形同虚设。", "直接改 edge.db 原表，改错没有退路。一律在复制件上练。", "把 val_text 改成 REAL，卡号类数据以后存不进来。"],
explain="""边12 的单表设计够简单，但工位名称、单位这些约定没有地方放。本课把它们拆成 device 和 item_dict 两张字典表，sample 只存外键。这是数据库课程里"实体"和"参照"的最小练习。

SQLite 的外键默认不生效，每个连接都要执行一次 PRAGMA foreign_keys = ON。讲解时演示：不开这句，插入一个不存在的工位也能成功；打开以后同样的插入被拒绝。

迁移顺序有讲究：先插字典表，再插采样表，否则外键检查过不去。索引 idx_sample_item_ts 建在 (item, ts) 上，因为边14、边26 的查询都是按 item 过滤、按时间排序。让学生用 EXPLAIN QUERY PLAN 看加索引前后的差别。""",
code=r'''import sqlite3

conn = sqlite3.connect("edge_norm.db")
conn.execute("PRAGMA foreign_keys = ON")
conn.executescript(
    """
    CREATE TABLE IF NOT EXISTS device (
        station TEXT PRIMARY KEY,
        name TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS item_dict (
        item TEXT PRIMARY KEY,
        unit TEXT NOT NULL
    );
    CREATE TABLE IF NOT EXISTS sample (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts TEXT NOT NULL,
        station TEXT NOT NULL REFERENCES device(station),
        item TEXT NOT NULL REFERENCES item_dict(item),
        val_text TEXT NOT NULL,
        ok INTEGER NOT NULL
    );
    CREATE INDEX IF NOT EXISTS idx_sample_item_ts ON sample(item, ts);
    """
)
conn.executemany(
    "INSERT OR IGNORE INTO device(station, name) VALUES (?, ?)",
    [("G01", "一号工位"), ("G02", "二号工位")],
)
conn.executemany(
    "INSERT OR IGNORE INTO item_dict(item, unit) VALUES (?, ?)",
    [("temp", "C"), ("hum", "%RH")],
)
conn.execute(
    "INSERT INTO sample(ts, station, item, val_text, ok)"
    " VALUES (datetime('now', 'localtime'), 'G01', 'temp', '23.5', 1)"
)
conn.commit()
rows = conn.execute(
    """
    SELECT sample.ts, device.name, sample.item, sample.val_text, sample.ok
    FROM sample JOIN device ON sample.station = device.station
    ORDER BY sample.id DESC LIMIT 10
    """
).fetchall()
for r in rows:
    print(r)
try:
    conn.execute(
        "INSERT INTO sample(ts, station, item, val_text, ok)"
        " VALUES (datetime('now', 'localtime'), 'G99', 'temp', '20.0', 1)"
    )
    print("外键未生效，检查 PRAGMA")
except sqlite3.IntegrityError:
    print("外键拦截：工位 G99 不存在")
conn.close()
''')

add_edge(
id="边24", title="批量入库与补发去重", semester="3", must=False, mcu="树莓派",
lang="python", course=DB_COURSE,
domain="物联网应用开发", support="数据库应用方向；接边07断网补发的重复行问题",
item="temp",
scene="边07 断网恢复后会把缓存的行重新发一遍，入库程序如果照单全收，同一批数据就进库两次。本课给采样表加“工位+时间+项目”唯一约束，用事务批量入库，重复行自动跳过并计数。",
quality="批量写入要么整批提交要么整批回退，不留半批。重复被跳过要在结果里看见，不是悄悄丢掉。",
knowledge="唯一约束、INSERT OR IGNORE、事务与 executemany、补发场景下的幂等。",
skill="能写出重复执行结果一致的入库程序，并报告插入与跳过的行数。",
prep="已完成边23。教师准备 pending.jsonl：每行一条带 ts 字段的 JSON，内含若干完全重复的行（模拟边07 补发）。",
parts="树莓派、edge.db、pending.jsonl。",
wiring="无新增接线。",
point="UNIQUE(station, ts, item) 是这道题的锁。INSERT OR IGNORE 撞见重复就跳过，rowcount 只数真正进去的行。",
evidence="同一批 pending.jsonl 连跑两遍：第一遍 inserted 等于文件行数（减重复），第二遍 inserted 为 0、duplicated 等于全部行数。",
handoff="去重后的 sample 表才经得起边14 聚合和云05 对账。本课不改数据行格式，上游边07 不用动。",
pitfalls=["唯一约束少写一列，不同项目的同刻数据互相顶掉。", "用 SELECT 查一遍再 INSERT 来判断重复，并发下照样重复。约束交给数据库。", "捕获所有异常假装成功，跳过原因在工单上没有记录。"],
explain="""断网补发是边缘网关的常态：边07 的缓存行恢复后原样重发。入库程序必须做到"幂等"——同一批行执行一遍和执行十遍，库里结果一样。

实现靠数据库而不是靠程序记性：UNIQUE(station, ts, item) 把"这条数据是谁、什么时候、什么项目"钉死，INSERT OR IGNORE 让重复行安静跳过。executemany 的 rowcount 是真实插入数，文件行数减去它就是被挡住的重复数，这两个数都要打出来。

事务的意义：一批 200 行插到第 137 行断电，没有事务就留下 137 行"半批"，下次补发又得去重。executemany 默认在同一个事务里，commit 之前断电等于整批没发生，这正是我们要的行为。""",
code=r'''import json, sqlite3

conn = sqlite3.connect("edge.db")
conn.execute(
    """CREATE TABLE IF NOT EXISTS sample_dedup (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts TEXT NOT NULL,
        station TEXT NOT NULL,
        item TEXT NOT NULL,
        val_text TEXT NOT NULL,
        ok INTEGER NOT NULL,
        UNIQUE(station, ts, item)
    )"""
)
conn.commit()

def load_batch(path):
    rows = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            data = json.loads(line)
            if not all(k in data for k in ("id", "item", "val", "ok", "ts")):
                print("skip 缺字段:", line)
                continue
            rows.append((data["ts"], data["id"], data["item"], str(data["val"]), int(data["ok"])))
    return rows

batch = load_batch("pending.jsonl")
cur = conn.executemany(
    "INSERT OR IGNORE INTO sample_dedup(ts, station, item, val_text, ok)"
    " VALUES (?, ?, ?, ?, ?)",
    batch,
)
conn.commit()
print("received", len(batch), "inserted", cur.rowcount, "duplicated", len(batch) - cur.rowcount)
conn.close()
''')

add_edge(
id="边25", title="时序数据分区与保留策略", semester="3", must=False, mcu="树莓派",
lang="python", course=DB_COURSE,
domain="物联网应用开发", support="数据库应用方向；采样数据只进不出会撑爆存储",
item="temp",
scene="一个学期下来 sample 表越积越多，查询越来越慢。本课定一条保留策略：主表只留最近 30 天，更早的行先归档到 sample_archive 再导出 CSV，然后从主表删除。",
quality="删除之前必须先有归档和导出两份证据。保留天数是教室初始值，改天数要写在工单上。",
knowledge="时序数据的生命周期、归档表与冷数据导出、日期函数、保留策略的取舍。",
skill="能实现“先归档、再导出、后删除”的三步保留流程，并核对三步行数一致。",
prep="已完成边23。教师用 SQL 往 sample 里造几条 40 天前的旧行：UPDATE sample SET ts = datetime('now', '-40 day') WHERE id <= 3。",
parts="树莓派、edge.db（含造旧数据）。",
wiring="无新增接线。",
point="顺序不能反：先 INSERT 归档、再导出 CSV、最后 DELETE。任何一步行数对不上就停下来查。",
evidence="运行后主表只剩 30 天内的行；归档表和 archive.csv 里能找到那几条 40 天前的旧行；三处行数在工单上核对一致。",
handoff="主表变快以后，边14 的分钟聚合和边26 的查询 API 都受益。归档 CSV 交给教师存档，不进云、不进大模型。",
pitfalls=["先 DELETE 再归档，数据直接消失。", "datetime('now') 是 UTC，和本地时间差 8 小时，保留边界要统一用一种。", "归档表结构和主表不一致，以后想导回去导不进。"],
explain="""物联网数据是典型的时序数据：只增不改、越老越少被查。保留策略回答"留多久、老的去哪"。本课的策略是教学版：主表热数据 30 天，归档表加 CSV 做冷存储。

三步顺序是这门课的关键：先 INSERT INTO archive SELECT 把旧行复制进归档表，再把归档表导出 CSV 作为离开数据库的证据，最后才 DELETE 主表旧行。任何一步行数对不上都不许走下一步——这和云05 对账是同一个思想。

datetime('now') 返回 UTC，和 datetime('now', 'localtime') 差 8 小时。入库时用什么，清理时就用什么，混用会让保留边界漂移半天。让学生在两台不同写法的程序上各跑一次，看边界差别。""",
code=r'''import csv, sqlite3

conn = sqlite3.connect("edge.db")
conn.execute(
    """CREATE TABLE IF NOT EXISTS sample_archive (
        ts TEXT, station TEXT, item TEXT, val_text, ok INTEGER
    )"""
)
cur = conn.execute(
    """INSERT INTO sample_archive
       SELECT ts, station, item, val_text, ok FROM sample
       WHERE ts < datetime('now', '-30 day')"""
)
archived = cur.rowcount
with open("archive.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["ts", "station", "item", "val_text", "ok"])
    for row in conn.execute("SELECT * FROM sample_archive"):
        w.writerow(row)
cur = conn.execute("DELETE FROM sample WHERE ts < datetime('now', '-30 day')")
deleted = cur.rowcount
conn.commit()
left = conn.execute("SELECT COUNT(*) FROM sample").fetchone()[0]
print("archived", archived, "deleted", deleted, "left", left)
if archived != deleted:
    print("行数不一致，暂停并核对归档表")
conn.close()
''')

add_edge(
id="边26", title="只读查询 API 与分页", semester="3", must=False, mcu="树莓派",
lang="python", course=DB_COURSE,
domain="物联网应用开发", support="数据库应用方向；给网页与小程序供数的只读接口",
item="temp",
scene="边16 的质检页、后面的网页仪表盘和微信小程序都要从 edge.db 读数。本课把查询封装成只读 HTTP API：按 item 过滤、按页取行、返回总数，任何写操作一律 405。",
quality="SQL 一律参数化，URL 里来的每个字符都当不可信输入。接口只读，不在 API 层开任何写入口子。",
knowledge="HTTP GET 参数、LIMIT/OFFSET 分页、参数化查询、JSON 响应结构。",
skill="能发布一个带过滤与分页的只读 API，并用浏览器和命令行各验证一次。",
prep="已完成边23。pip install flask。edge.db 里有至少 30 行 temp 记录（不够就用边23 的方法补）。",
parts="树莓派、edge.db。",
wiring="网线或无线接入实训室局域网，服务监听 5000 端口，只做局域网。",
point="size 要在服务端封顶（最大 50），页码小于 1 要拉回 1。客户端给什么都不能直接拼进 SQL。",
evidence="浏览器访问 /api/samples?item=temp&page=2&size=10 返回第 2 页 10 行和 total；对同一地址用 POST 请求返回 405。",
handoff="本接口是边27 实时页、边28 仪表盘、云16 小程序的统一数据源。返回结构（rows/total）定下来以后，前端各课只管消费。",
pitfalls=["把 URL 参数拼进 SQL 字符串，注入风险进门。", "OFFSET 翻大页越来越慢是正常现象，本课只要求理解原因，不做游标优化。", "把 Flask 调到 debug 模式长期开着，错误页会泄露路径。"],
explain="""API 是数据库和页面之间的一道门。门的设计定三件事：读什么（item 过滤）、读多少（page/size 分页）、什么不能做（只读，写请求 405）。

参数化查询用问号占位，item 的值作为参数传给 execute，绝不进 SQL 字符串。size 在服务端封顶 50，防止有人一次要十万行把树莓派拖垮。total 随每次查询返回，前端用它算总页数。

返回结构 {"item","page","size","total","rows"} 是本池网页类项目的约定，边27、边28、云16 都按它消费。讲解时对比：没有 API 的时候，每个页面程序都要自己连库写 SQL；有了 API，数据库换引擎（云13）页面都不用改。""",
code=r'''import sqlite3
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
''')

add_cloud(
id="云12", title="数据备份恢复与行数校验", semester="3", must=False,
course=DB_COURSE,
domain="物联网系统部署与运维", support="数据库应用方向与系统运维方向；edge.db 是 L2 对账证据源",
item="temp",
scene="edge.db 装着 L2 链路对账要用的全部边侧记录。本课做一套备份恢复演练：在线备份到 edge_backup.db，模拟误删后恢复，用行数和最大编号做校验，恢复结果要能对云05 的对账交代。",
quality="恢复是高危操作，输入 restore 才执行，其他输入一律只备份。恢复前后行数、最大编号都打印，不凭感觉。",
knowledge="SQLite 在线备份 API 与文件复制两种备份的差别、恢复校验的最小口径、备份文件的存放边界。",
skill="能完成备份—误删—恢复—校验全流程，并给出三处行数一致的证据。",
prep="已完成边12、云05。edge.db 中有教学记录。教师演示误删：DELETE FROM sample WHERE id > 某编号（课堂上演，不提前做）。",
parts="树莓派、edge.db。",
wiring="无新增接线。",
point="sqlite3 的 backup() 是在线备份，运行中的库也能备。恢复用文件替换，替换前先把当前库再备一份。",
evidence="误删后行数减少；从备份恢复后，行数和最大编号与备份文件一致；工单记录备份、删除、恢复三个时刻的行数。",
handoff="恢复后的 edge.db 继续供云05 对账使用。备份文件留在实训账号下，不上传公有云，不拷出实训室。",
pitfalls=["直接 cp 正在写入的 edge.db，拷到一半是损坏页。在线备份用 backup()。", "恢复前不备当前库，发现恢复错了没有回头路。", "把备份发到公有云'保险'，违背数据不出实训室的边界。"],
explain="""备份回答两个问题：怎么备、怎么证明备得对。SQLite 给两种办法：文件复制简单但要求库没被写入；backup() API 在线备份，运行中的库也能备出一致副本。本课两种都讲，代码用 backup()。

校验口径和云05 对账同构：行数 COUNT(*) 加最大编号 MAX(id)，两个数一致才算恢复成功。讲解时点破：这两个数不能证明每一行都对，但教学场景下是最小够用的校验；想知道更多，可以逐行比对哈希，那是拓展题。

恢复演练的纪律：输入 restore 才执行，其他输入只备份不恢复。这条纪律和云02 的教师确认闸门是同一个设计——凡是改变状态的动作，都要过一次人。""",
code=r'''import shutil, sqlite3, sys

SRC = "edge.db"
BAK = "edge_backup.db"

def count_rows(path):
    conn = sqlite3.connect(path)
    n = conn.execute("SELECT COUNT(*) FROM sample").fetchone()[0]
    last = conn.execute("SELECT MAX(id) FROM sample").fetchone()[0]
    conn.close()
    return n, last

src = sqlite3.connect(SRC)
dst = sqlite3.connect(BAK)
src.backup(dst)
dst.close()
src.close()
print("backup done, 备份文件行数与最大编号:", count_rows(BAK))

action = input("输入 restore 才执行恢复演练: ").strip()
if action != "restore":
    sys.exit("只做了备份，未执行恢复")
print("恢复前:", count_rows(SRC))
shutil.copy(SRC, "edge_before_restore.db")
shutil.copy(BAK, SRC)
after = count_rows(SRC)
print("恢复后:", after)
if after != count_rows(BAK):
    sys.exit("恢复校验失败：与备份行数不一致")
print("恢复校验通过")
''')

add_cloud(
id="云13", title="SQLite 与 MySQL 对照迁移", semester="3", must=False,
course=DB_COURSE,
domain="物联网应用开发", support="数据库应用方向；同一汇聚库两种引擎对照",
item="temp",
scene="边侧的 edge.db 用 SQLite，企业里更常见的是 MySQL。本课在树莓派的 MariaDB（MySQL 兼容）上建同一张 sample 表，把 SQLite 的记录迁移过去，用同一个查询在两库各跑一遍，比出行数和语法差异。",
quality="MySQL 口令只从环境变量来，不写进脚本和工单。迁移后两库行数必须一致，不一致就停。",
knowledge="两种引擎在自增、类型、占位符、分页写法上的差异；导入导出的最小流程。",
skill="能把一张 SQLite 表迁到 MySQL 并用对照查询验证一致性，列出至少三处语法差异。",
prep="树莓派安装 MariaDB（sudo apt install mariadb-server），建库 lab、用户 class，口令由教师课堂设置并写入环境变量 MYSQL_PASS。pip install pymysql。已完成边12。",
parts="树莓派、edge.db、MariaDB。",
wiring="无新增接线。数据库服务只监听本机 127.0.0.1。",
point="SQLite 占位符是问号，pymysql 是 %s；自增一个写 AUTOINCREMENT 一个写 AUTO_INCREMENT。这些差异要学生在工单上自己列出来。",
evidence="两库各查 COUNT(*) 一致；两库各查最近 5 行内容一致；工单列出至少 3 处语法差异（占位符、自增、LIMIT 写法或类型名）。",
handoff="MySQL 里的 lab.sample 只作对照练习，不替代 edge.db 的对账地位。上层 API（边26）换引擎时只改连接层，接口结构不变。",
pitfalls=["把口令写进脚本再截图，和云09 的密钥卫生冲突。", "MariaDB 绑到 0.0.0.0 暴露到局域网，教学库只绑本机。", "迁移后只看行数不抽查内容，类型转换错了也发现不了。"],
explain="""换引擎是数据库课绕不开的一课。本课不教 MySQL 全套管理，只做一个对照实验：同一张 sample 表、同一批行、同一个查询，在 SQLite 和 MySQL 上各跑一遍。

差异让学生在迁移中自己撞出来：占位符 ? 对 %s；AUTOINCREMENT 对 AUTO_INCREMENT；SQLite 的类型宽松、MySQL 要声明 VARCHAR 长度；LIMIT 分页两边写法一样但 OFFSET 大页都慢。每撞见一处就记进工单，这比背差异表有效。

迁移程序的校验口径沿用本批的统一做法：COUNT(*) 加最近 5 行抽查。口令走 MYSQL_PASS 环境变量，和 MQTT_PASS、ONENET_KEY 同一规约——密钥不进代码，这是云09 定下的卫生。""",
code=r'''import os, sqlite3, sys
import pymysql

if "MYSQL_PASS" not in os.environ:
    sys.exit("缺少环境变量 MYSQL_PASS")

lite = sqlite3.connect("edge.db")
rows = lite.execute(
    "SELECT ts, station, item, val_text, ok FROM sample ORDER BY id"
).fetchall()

my = pymysql.connect(
    host="127.0.0.1", user="class",
    password=os.environ["MYSQL_PASS"], database="lab", charset="utf8mb4",
)
cur = my.cursor()
cur.execute(
    """CREATE TABLE IF NOT EXISTS sample (
        id INT AUTO_INCREMENT PRIMARY KEY,
        ts VARCHAR(32) NOT NULL,
        station VARCHAR(16) NOT NULL,
        item VARCHAR(16) NOT NULL,
        val_text VARCHAR(64) NOT NULL,
        ok INT NOT NULL
    )"""
)
cur.execute("DELETE FROM sample")
cur.executemany(
    "INSERT INTO sample(ts, station, item, val_text, ok) VALUES (%s, %s, %s, %s, %s)",
    rows,
)
my.commit()
cur.execute("SELECT COUNT(*) FROM sample")
mysql_n = cur.fetchone()[0]
print("sqlite rows", len(rows), "mysql rows", mysql_n)
if mysql_n != len(rows):
    sys.exit("行数不一致，停止并检查迁移")
cur.execute("SELECT ts, station, item, val_text, ok FROM sample ORDER BY id DESC LIMIT 5")
print("mysql 最近 5 行:")
for r in cur.fetchall():
    print(r)
print("sqlite 最近 5 行:")
for r in rows[-5:]:
    print(r)
my.close()
lite.close()
''')
