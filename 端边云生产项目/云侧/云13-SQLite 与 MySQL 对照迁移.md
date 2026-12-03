# 云13 SQLite 与 MySQL 对照迁移

| 项 | 内容 |
| --- | --- |
| 层级 | 云侧 |
| 主控 | 树莓派 |
| 学时 | 4学时 |
| 建议学期 | 第3教学学期 |
| 排课 | 资源池选做 |
| 承担课程 | 《数据库技术及应用》 |
| 国家教学标准内容领域 | 物联网应用开发 |
| 开题报告中的方向 | 数据库应用方向；同一汇聚库两种引擎对照 |

本项目是教学化生产任务，情境取自消费电子产品的采集、装配点检、边缘处理和云端运维。企业名称、内部限值和原始工艺不进入课堂。代码里的阈值是教室初始值，上课时以教师用标准件当场填写的工单为准。

## 1. 生产情境

边侧的 edge.db 用 SQLite，企业里更常见的是 MySQL。本课在树莓派的 MariaDB（MySQL 兼容）上建同一张 sample 表，把 SQLite 的记录迁移过去，用同一个查询在两库各跑一遍，比出行数和语法差异。

## 2. 本课要形成的能力

- 素质：MySQL 口令只从环境变量来，不写进脚本和工单。迁移后两库行数必须一致，不一致就停。
- 知识：两种引擎在自增、类型、占位符、分页写法上的差异；导入导出的最小流程。
- 技能：能把一张 SQLite 表迁到 MySQL 并用对照查询验证一致性，列出至少三处语法差异。

## 3. 课前准备

树莓派安装 MariaDB（sudo apt install mariadb-server），建库 lab、用户 class，口令由教师课堂设置并写入环境变量 MYSQL_PASS。pip install pymysql。已完成边12。

## 4. 器材与接线

器材：树莓派、edge.db、MariaDB。

接线：

无新增接线。数据库服务只监听本机 127.0.0.1。

## 5. 教案

| 环节 | 时间 | 教学内容 | 教师活动 | 学生活动 |
| --- | --- | --- | --- | --- |
| 情境与安全 | 15分钟 | 边侧的 edge.db 用 SQLite，企业里更常见的是 MySQL。本课在树莓派的 MariaDB（MySQL 兼容）上建同一张 sample 表，把 SQLite 的记录迁移过去，用同一个查询在两库各跑一遍，比出行数和语法差异。 | 交代脱密要求和用电边界，板书本课技能点 | 记下工位号和禁止事项 |
| 接线点检 | 25分钟 | 无新增接线。数据库服务只监听本机 127.0.0.1。 | 演示电源、地线和信号方向，上电前看学生的线 | 两人互查后再上电 |
| 关键代码 | 25分钟 | SQLite 占位符是问号，pymysql 是 %s；自增一个写 AUTOINCREMENT 一个写 AUTO_INCREMENT。这些差异要学生在工单上自己列出来。 | 只演示本课新出现的那一段，其余让学生自己补 | 指出这段对应哪个技能点 |
| 独立完成 | 50分钟 | 按完整代码把工程做出来并下载 | 巡视，只在卡住时给提示 | 保存工程，文件名用项目编号 |
| 工单取证 | 40分钟 | 两库各查 COUNT(*) 一致；两库各查最近 5 行内容一致；工单列出至少 3 处语法差异（占位符、自增、LIMIT 写法或类型名）。 | 抽查串口或页面上的原始记录 | 连续记录规定次数，不涂改 |
| 接口 | 15分钟 | MySQL 里的 lab.sample 只作对照练习，不替代 edge.db 的对账地位。上层 API（边26）换引擎时只改连接层，接口结构不变。 | 板书下一层要读的字段 | 在工单上抄一条合格数据 |
| 整理 | 10分钟 | 断电、拆线、器件归位 | 检查桌面和电源 | 填写完成情况 |

## 6. 完整代码

```python
import os, sqlite3, sys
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
```

## 7. 讲解

换引擎是数据库课绕不开的一课。本课不教 MySQL 全套管理，只做一个对照实验：同一张 sample 表、同一批行、同一个查询，在 SQLite 和 MySQL 上各跑一遍。

差异让学生在迁移中自己撞出来：占位符 ? 对 %s；AUTOINCREMENT 对 AUTO_INCREMENT；SQLite 的类型宽松、MySQL 要声明 VARCHAR 长度；LIMIT 分页两边写法一样但 OFFSET 大页都慢。每撞见一处就记进工单，这比背差异表有效。

迁移程序的校验口径沿用本批的统一做法：COUNT(*) 加最近 5 行抽查。口令走 MYSQL_PASS 环境变量，和 MQTT_PASS、ONENET_KEY 同一规约——密钥不进代码，这是云09 定下的卫生。

## 8. 工单与合格证据

两库各查 COUNT(*) 一致；两库各查最近 5 行内容一致；工单列出至少 3 处语法差异（占位符、自增、LIMIT 写法或类型名）。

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

MySQL 里的 lab.sample 只作对照练习，不替代 edge.db 的对账地位。上层 API（边26）换引擎时只改连接层，接口结构不变。

教学数据行格式（端侧和需要上行的边侧都用这一行，字段顺序固定）：

`@E,id=工位号,item=名称,val=数值,unit=单位,ok=0或1`

本项目的 item 为 `temp`。工位号由学生改成自己的编号。边侧只接收这一行，不接收口头说明。上云时由边侧改成编号，不把自由文本送进云平台或大模型。

## 10. 常见问题

- 把口令写进脚本再截图，和云09 的密钥卫生冲突。
- MariaDB 绑到 0.0.0.0 暴露到局域网，教学库只绑本机。
- 迁移后只看行数不抽查内容，类型转换错了也发现不了。

## 11. 安全

- 主控按本章接线供电。Arduino Uno 是 5V 信号，ESP32 和树莓派 GPIO 是 3.3V。Uno 的发送脚不能直接接到 ESP32 或树莓派的接收脚。
- 本池所有项目禁止接入市电。继电器、电机、风扇只用 5V 直流小负载，电源与主控分开，共地由教师确认后再接。
- 密钥、令牌、企业原始编号不写入代码、工单和截图。
