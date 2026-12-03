# -*- coding: utf-8 -*-
"""边侧后 12 个项目。"""
from edge_projects import add

add(
id="边11", title="发布到实训室本地代理", semester="3", must=True, mcu="ESP32",
domain="无线传输技术", support="网络通信方向；仍然不是公有云",
item="temp",
scene="网关把已经整理好的 JSON 发到实训室里的树莓派。树莓派上的 Mosquitto 只监听局域网。主题固定为 lab/edge/网关号。",
quality="连不上代理时要在串口看见失败，不能显示已发布。公有云地址不得写进本课。",
knowledge="客户端、主题、用户名与口令、发布成功的返回值。",
skill="能把一行 JSON 发布到指定主题，并在树莓派上订到同一行。",
prep="先在树莓派安装 Mosquitto，创建用户 lab，口令只放在实训室。ESP32 开发板包和 PubSubClient 库。把程序中的地址改成树莓派的局域网地址。代理不要做端口映射。",
parts="ESP32、树莓派、同一局域网。",
wiring="两端 USB 供电，无线或网线按实训室现有方式入网。",
point="mqtt.publish 的返回值为真才打印 published。主题和网关号一致。",
evidence="树莓派执行订阅命令后，ESP32 每发一行，树莓派出现同一行 JSON。拔掉树莓派网线后，ESP32 打印 publish fail。",
handoff="主题 lab/edge/G01 上的 JSON 就是边侧交给后续入库的数据。云平台主题本课不使用。",
pitfalls=["地址仍是 192.168.1.50 的占位。必须改成实际地址。", "把 OneNET 的长令牌写进这块固件。本课口令只属于实训室代理。", "代理允许匿名且映射到公网。"],
explain="""树莓派先安装并启动 Mosquitto，监听 1883，关闭匿名，用户名为 lab。口令由教师在课堂上设置，ESP32 程序里写的是实训室这一个口令。讲解时说明：本地代理口令写在固件里是本课的边界，公有云密钥不能照这个做法。

程序连上实训无线后，再连代理。串口助手输入一行 JSON，publish 返回真才算发出。学生在树莓派上订阅 lab/edge/#，两边原文应一致。

本课到局域网为止。OneNET 的主题以 $sys 开头，这里不会出现。""",
code=r'''#include <WiFi.h>
#include <PubSubClient.h>
#include <Preferences.h>

WiFiClient net;
PubSubClient mqtt(net);
const char *MQTT_HOST = "192.168.1.50";
const char *MQTT_USER = "lab";
const char *MQTT_PASS = "classroom";

String loadWifi(const char *key) {
  Preferences wifi;
  wifi.begin("wifi", true);
  String v = wifi.getString(key, "");
  wifi.end();
  return v;
}

void setup() {
  Serial.begin(115200);
  WiFi.mode(WIFI_STA);
  WiFi.begin(loadWifi("ssid").c_str(), loadWifi("pass").c_str());
  mqtt.setServer(MQTT_HOST, 1883);
  Serial.println("change MQTT_HOST to the Pi address");
}

void loop() {
  if (WiFi.status() != WL_CONNECTED) {
    delay(300);
    return;
  }
  if (!mqtt.connected()) {
    if (mqtt.connect("G01", MQTT_USER, MQTT_PASS)) Serial.println("mqtt ok");
    else Serial.println("mqtt fail");
  }
  mqtt.loop();
  if (!Serial.available()) return;
  String line = Serial.readStringUntil('\n');
  line.trim();
  if (!line.startsWith("{")) return;
  if (mqtt.connected() && mqtt.publish("lab/edge/G01", line.c_str())) Serial.println("published");
  else Serial.println("publish fail");
}
''')

add(
id="边12", title="订阅并写入本地数据库", semester="3", must=True, mcu="树莓派",
lang="python",
domain="物联网应用开发", support="数据库应用方向；库文件留在实训账号下",
item="temp",
scene="树莓派订阅 lab/edge/#，把 JSON 里的工位、项目、数值原文和 ok 写入 SQLite。数值先按文本保存，避免卡号被截断。",
quality="插入使用参数而不是拼接语句。库里只收教学 JSON，不收整段聊天内容。",
knowledge="订阅回调、SQLite 表、文本型数值与真正数字的差别。",
skill="能在收到一条合法 JSON 后增加一行记录，并查出最近一行。",
prep="树莓派执行 pip install \"paho-mqtt<2\"。设置环境变量 MQTT_PASS。不要把口令写进脚本。",
parts="树莓派，已完成边11的局域网代理。",
wiring="网线或无线接入实训室网络。",
point="JSON 缺字段就跳过。INSERT 的四个值全部用问号占位。",
evidence="发布 3 条合法 JSON 后，表中有 3 行。缺 item 的消息不会增加行数。",
handoff="edge.db 的 sample 表是云侧对账和报表要读的边侧记录。",
pitfalls=["paho 2.x 的回调参数个数不同。本课安装 1.6 这一支。", "把 val 列建成整数，uid 会存失败。", "数据库放到公开的代码仓库。"],
explain="""回调里先 json.loads。缺少 id、item、val、ok 任一字段，就打印 skip 并返回，不插入半行。val 无论是温度还是卡号，都放进 val_text。后面需要平均的项目再单独转换。

连接代理的口令来自环境变量 MQTT_PASS。脚本里不写口令。教师在运行前导出变量，学生工单不贴环境变量的值。

表在当前目录的 edge.db。这是教学库。若以后混入真实业务数据，这个文件就不能再拷贝出实训室。""",
code=r'''import json, os, sqlite3, sys, time
import paho.mqtt.client as mqtt

if "MQTT_PASS" not in os.environ:
    sys.exit("缺少环境变量 MQTT_PASS")

conn = sqlite3.connect("edge.db")
conn.execute(
    """CREATE TABLE IF NOT EXISTS sample (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ts TEXT NOT NULL,
        station TEXT NOT NULL,
        item TEXT NOT NULL,
        val_text TEXT NOT NULL,
        ok INTEGER NOT NULL
    )"""
)
conn.commit()

def on_connect(client, userdata, flags, rc):
    print("connected", rc)
    client.subscribe("lab/edge/#")

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
    except json.JSONDecodeError:
        print("skip bad json")
        return
    if not all(k in data for k in ("id", "item", "val", "ok")):
        print("skip fields")
        return
    conn.execute(
        "INSERT INTO sample(ts, station, item, val_text, ok) VALUES (?,?,?,?,?)",
        (time.strftime("%Y-%m-%d %H:%M:%S"), str(data["id"]), str(data["item"]), str(data["val"]), int(data["ok"])),
    )
    conn.commit()
    print("stored", data["item"], data["val"])

client = mqtt.Client(client_id="pi-store")
client.username_pw_set("lab", os.environ["MQTT_PASS"])
client.on_connect = on_connect
client.on_message = on_message
client.connect(os.environ.get("MQTT_HOST", "127.0.0.1"), 1883, 60)
client.loop_forever()
''')

add(
id="边13", title="连续三次不合格才告警", semester="3", must=False, mcu="树莓派",
lang="python",
domain="物联网应用开发", support="边侧规则，避免单点噪声",
item="temp",
scene="单个 ok=0 先只留在数据库里。同一工位、同一 item 最近三条都是 0，才在本地打印告警。告警不驱动继电器。",
quality="告警要能指出是哪三行记录触发的。不能看到一条不合格就停机。",
knowledge="按工位和项目分组、最近三条、全为不合格。",
skill="能查询最近三条 ok，并只在三条都为 0 时输出告警。",
prep="与边12使用同一个 edge.db。本脚本订阅同样的主题，可在入库脚本之外单独运行一次演示。",
parts="树莓派。",
wiring="局域网。",
point="查询按 id 倒序取 3 条。条数不足 3 时不告警。",
evidence="连续插入三条 ok=0 出现 alarm。中间夹一条 ok=1 后，再来一条 ok=0 不告警。",
handoff="告警文本留在边侧终端。若要上云，只上传 item=alarm 的编号，不上传这三行的原始句子。",
pitfalls=["不分组，把不同传感器的不合格拼成三条。", "查询没有按 id 排序，取到旧数据。", "告警分支里去关断电源。"],
explain="""每收到一条并完成入库后，按 station 和 item 取出最近三条。列表长度不是 3，说明刚开始采集，不告警。三条的 ok 全部是 0 才打印 alarm 以及这三条的时间。

这样一次通信失败或一次手挡住传感器，不会变成告警。三条是教室初始规则，写在工单上，改成五条就必须同时改脚本和工单。

打印告警不等于执行动作。本课没有 GPIO 输出。""",
code=r'''import json, os, sqlite3, sys, time
import paho.mqtt.client as mqtt

if "MQTT_PASS" not in os.environ:
    sys.exit("缺少环境变量 MQTT_PASS")
conn = sqlite3.connect("edge.db")

def judge(station, item):
    rows = conn.execute(
        "SELECT ts, ok FROM sample WHERE station=? AND item=? ORDER BY id DESC LIMIT 3",
        (station, item),
    ).fetchall()
    if len(rows) < 3:
        print("not enough")
        return
    if all(r[1] == 0 for r in rows):
        print("alarm", station, item, [r[0] for r in rows])
    else:
        print("hold", station, item)

def on_connect(client, userdata, flags, rc):
    client.subscribe("lab/edge/#")

def on_message(client, userdata, msg):
    data = json.loads(msg.payload.decode())
    station, item = str(data["id"]), str(data["item"])
    conn.execute(
        "INSERT INTO sample(ts, station, item, val_text, ok) VALUES (?,?,?,?,?)",
        (time.strftime("%Y-%m-%d %H:%M:%S"), station, item, str(data["val"]), int(data["ok"])),
    )
    conn.commit()
    judge(station, item)

client = mqtt.Client(client_id="pi-judge")
client.username_pw_set("lab", os.environ["MQTT_PASS"])
client.on_connect = on_connect
client.on_message = on_message
client.connect(os.environ.get("MQTT_HOST", "127.0.0.1"), 1883, 60)
client.loop_forever()
''')

add(
id="边14", title="按分钟做平均", semester="3", must=False, mcu="树莓派",
lang="python",
domain="物联网应用开发", support="数据采集与处理方向",
item="temp",
scene="原始表里一条温度可能几秒就有一行。留给后续查看的按分钟平均另存一张表。卡号、菜单、告警编号不参与平均。",
quality="平均表能回溯到分钟，不覆盖原始表。",
knowledge="分组、只对数值型项目做平均、原始记录保留。",
skill="能按分钟和 item 计算平均值，并写入 minute_avg。",
prep="edge.db 中已有 sample 表。时间文本格式为年-月-日 时:分:秒。",
parts="树莓派。",
wiring="无需新增接线。",
point="substr(ts,1,16) 得到到分钟的桶。WHERE 只保留 temp、hum、energy、dist、rpm、pitch、force、peak、lux、span。",
evidence="同一分钟写入两条 temp 后，minute_avg 中该分钟只有一行，数值为两者平均。uid 不出现在 minute_avg。",
handoff="上云可以选用分钟平均，原始表留在边侧备查。",
pitfalls=["对 uid 做 AVG，结果没有意义。", "删除 sample 只留平均，无法复核。", "时间字符串格式不一致，前 16 位对不齐。"],
explain="""sample 保持每条原始记录。minute_avg 是另一次计算的结果。桶用时间字符串的前 16 个字符，也就是到分钟。脚本每次运行先清空 minute_avg 再按当前原始表重算，避免旧平均和新原始数据混在一起。

名单里才允许 CAST 成实数。uid、menu、alarm 不在名单里。若 val_text 意外不是数字，SQLite 的 CAST 会得到 0，所以工单要求抽查一行原始值和平均值是否相称。

这个平均是教学用的降采样，不是计量意义上的过程统计。""",
code=r'''import sqlite3

NUMERIC = ("temp", "hum", "energy", "dist", "rpm", "pitch", "force", "peak", "lux", "span")
conn = sqlite3.connect("edge.db")
conn.execute(
    """CREATE TABLE IF NOT EXISTS minute_avg (
        bucket TEXT NOT NULL,
        item TEXT NOT NULL,
        avg_val REAL NOT NULL,
        PRIMARY KEY (bucket, item)
    )"""
)
conn.execute("DELETE FROM minute_avg")
marks = ",".join("?" for _ in NUMERIC)
conn.execute(
    f"""INSERT INTO minute_avg(bucket, item, avg_val)
        SELECT substr(ts, 1, 16), item, AVG(CAST(val_text AS REAL))
        FROM sample WHERE item IN ({marks})
        GROUP BY substr(ts, 1, 16), item""",
    NUMERIC,
)
conn.commit()
for row in conn.execute("SELECT bucket, item, avg_val FROM minute_avg ORDER BY bucket"):
    print(row[0], row[1], round(row[2], 2))
''')

add(
id="边15", title="汇聚三路端侧串口", semester="3", must=False, mcu="树莓派",
lang="python",
domain="物联网应用开发", support="多台 Uno 同时交给一台网关",
item="temp",
scene="三台 Uno 各自输出 @E 行。树莓派通过三个 USB 串口同时读取，在每一行前面加上端口名，再判断格式。本课不计算新的传感器值。",
quality="端口名写进记录，否则三台设备的温度无法区分。格式不对的行单独计数。",
knowledge="多个串口、阻塞读会耽误其他端口，因此用短超时轮询。",
skill="能同时打开三个串口，读出数据行并标上来源端口。",
prep="pip install pyserial。三台 Uno 的程序使用 9600。用 dmesg 确认 ttyUSB 编号并写进工单。",
parts="树莓派、三台 Arduino Uno、三条 USB 线。",
wiring="只使用 USB，不再另接 TX。三台 Uno 不要共用一个不可识别的集线器而不查端口名。",
point="timeout 设为 0.2 秒。某个端口这一轮没有数据就换下一个，不在 readline 上长时间等待。",
evidence="三台分别按键或输出温度，终端里能看到三个不同的端口名，且 val 与对应 Uno 的监视器一致。",
handoff="带端口名的行留在边侧。进入数据库前，把端口对应的工位号写进 JSON 的 id，不使用端口名代替工位号。",
pitfalls=["timeout 为 None，某一台不输出时整个程序停住。", "USB 重插后 ttyUSB 编号变化，工单要重写对照。", "三台都叫 U01，数据无法区分。"],
explain="""树莓派作为边侧网关时，可以用 USB 代替电平转换，因为 USB 串口芯片已经做了电平处理。代价是端口号会变，所以工单要有“端口—工位号”对照，程序打印的是端口，入库时的 id 仍用学生的工位号。

readline 的超时短，循环才能照顾到三路。某一路暂时没有换行，就继续看下一路径。以 @E, 开头才算有效，其他启动提示计入 bad。

本课不改 val。教师把三台监视器和树莓派终端放在一起核对。""",
code=r'''import glob, sys
import serial

ports = sorted(glob.glob("/dev/ttyUSB*")) + sorted(glob.glob("/dev/ttyACM*"))
if len(ports) < 1:
    sys.exit("没有发现串口")
opened = []
for name in ports[:3]:
    opened.append(serial.Serial(name, 9600, timeout=0.2))
    print("open", name)
bad = 0
print("reading, Ctrl+C to stop")
while True:
    for ser in opened:
        raw = ser.readline()
        if not raw:
            continue
        line = raw.decode(errors="replace").strip()
        if line.startswith("@E,"):
            print(ser.port, line)
        elif line:
            bad += 1
            print("bad", bad, ser.port)
''')

add(
id="边16", title="本地质检页面", semester="4", must=False, mcu="树莓派",
lang="python",
domain="物联网应用开发", support="边侧展示；页面只读数据库，不写回设备",
item="temp",
scene="同一实训室的电脑用浏览器查看最近 20 条记录。页面只读，没有按钮去控制舵机或继电器。来自数据库的文本要转义后再放进 HTML。",
quality="页面上的数必须能在 sample 表里找到同一行。",
knowledge="只读查询、HTML 转义、局域网访问与公网暴露的差别。",
skill="能用浏览器打开树莓派的 5000 端口并核对最近记录。",
prep="pip install flask。运行后只在实训室访问。不要把 5000 端口映射到公网。",
parts="树莓派、同一局域网的电脑。",
wiring="无新增传感器。",
point="查询按 id 倒序限制 20 行。每个字段经过 html.escape。",
evidence="数据库新增一行后刷新浏览器能看见。页面上没有控制按钮。",
handoff="这个页面到边侧为止。公有云上的查看在云侧课程另做。",
pitfalls=["把 val_text 直接拼进 HTML。", "host 设为 0.0.0.0 后又做了路由器映射。", "在页面上加一个关断按钮。"],
explain="""Flask 只提供一个首页。它从 edge.db 读最近 20 行，做成表格。html.escape 保证记录里即便出现尖括号，也只是显示成文字，不会变成页面代码。

运行地址是树莓派的局域网 IP 加 5000 端口。工单记录实际 IP。脚本监听 0.0.0.0 是为了让同室电脑访问，同时规定不把这个端口暴露到实训室以外。

页面不写数据库，也不发 MQTT。质检员若要处理异常，回到工单和现场，不在这个页面上下令。""",
code=r'''import html, sqlite3
from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    conn = sqlite3.connect("edge.db")
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT ts, station, item, val_text, ok FROM sample ORDER BY id DESC LIMIT 20"
    ).fetchall()
    body = ["<meta charset='utf-8'><h3>最近记录</h3><table border='1'>"]
    for r in rows:
        body.append("<tr><td>{}</td><td>{}</td><td>{}</td><td>{}</td><td>{}</td></tr>".format(
            html.escape(str(r["ts"])),
            html.escape(str(r["station"])),
            html.escape(str(r["item"])),
            html.escape(str(r["val_text"])),
            html.escape(str(r["ok"])),
        ))
    body.append("</table>")
    return "\n".join(body)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
''')

add(
id="边17", title="不良品留样照片", semester="3", must=False, mcu="ESP32-CAM",
domain="物联网应用开发", support="边侧留样，照片存在本地卡，不上传公有云",
item="photo",
scene="判定需要留样时，在串口输入 snap，ESP32-CAM 把一张 JPEG 写到存储卡的 /bad.jpg，并输出一行教学记录。照片不自动发到公网。",
quality="没有拍成功不得输出 ok=1。存储卡拔出后应看到 sd fail。",
knowledge="摄像头与存储卡在该板上的引脚、单线 SD 模式、帧缓冲用完要归还。",
skill="能在输入 snap 后得到一张可打开的 JPEG，并释放帧缓冲。",
prep="开发板选 AI Thinker ESP32-CAM。本代码按 ESP32 Arduino 2.0 这一支的引脚字段编写。若学校安装的是 3.x 且编译报 pin_sscb 错误，用开发板包自带的 CameraWebServer 示例替换初始化，只保留 snap 保存这一段。",
parts="ESP32-CAM、存储卡、5V 供电。",
wiring="使用 CAM 底板或 5V 独立供电。不要只靠电脑 USB 转串口的弱电流长时间供电。GPIO4 是闪光灯，本课不打开它。",
point="esp_camera_fb_get 得到缓冲，写入文件后必须 esp_camera_fb_return。SD 用 1 位模式开始。",
evidence="输入 snap 后，把卡插到电脑能打开 bad.jpg。不输入 snap 时没有新的 photo 行。",
handoff="上行只有 item=photo、val=1，表示本地已有文件。图像文件留在卡上，不进 JSON。",
pitfalls=["用 4 位 SD 模式时 GPIO4 与数据线冲突。本课用 1 位模式。", "忘记归还帧缓冲，几次之后分配失败。", "把照片自动发到未脱密的群组。"],
explain="""ESP32-CAM 的摄像头引脚是固定的，程序按 AI-Thinker 接线填写。初始化失败就停住，避免后面把空缓冲写成合格。存储卡用 1 位模式，避开闪光灯引脚和数据线的冲突，因此本课不点亮闪光灯。

只有串口收到含 snap 的一行才拍照。文件固定写到 /bad.jpg，下一次会覆盖。若要保留多张，学生把文件名改成带序号，并在工单记录序号规则。写完关闭文件，归还帧缓冲，再输出 @G 行。

照片可能含有工位环境。教学时只拍外壳和夹具，不拍证件和屏幕上的账号。文件留在本地卡，本课没有上传代码。""",
code=r'''#include "esp_camera.h"
#include "SD_MMC.h"
#include "FS.h"

void setup() {
  Serial.begin(115200);
  camera_config_t config;
  config.ledc_channel = LEDC_CHANNEL_0;
  config.ledc_timer = LEDC_TIMER_0;
  config.pin_d0 = 5;
  config.pin_d1 = 18;
  config.pin_d2 = 19;
  config.pin_d3 = 21;
  config.pin_d4 = 36;
  config.pin_d5 = 39;
  config.pin_d6 = 34;
  config.pin_d7 = 35;
  config.pin_xclk = 0;
  config.pin_pclk = 22;
  config.pin_vsync = 25;
  config.pin_href = 23;
  config.pin_sscb_sda = 26;
  config.pin_sscb_scl = 27;
  config.pin_pwdn = 32;
  config.pin_reset = -1;
  config.xclk_freq_hz = 20000000;
  config.pixel_format = PIXFORMAT_JPEG;
  config.frame_size = FRAMESIZE_VGA;
  config.jpeg_quality = 12;
  config.fb_count = 1;
  if (esp_camera_init(&config) != ESP_OK) {
    Serial.println("camera fail");
    while (true) delay(1000);
  }
  if (!SD_MMC.begin("/sdcard", true)) Serial.println("sd fail");
  else Serial.println("ready, send snap");
}

void loop() {
  if (!Serial.available()) return;
  String cmd = Serial.readStringUntil('\n');
  if (cmd.indexOf("snap") < 0) return;
  camera_fb_t *fb = esp_camera_fb_get();
  if (!fb) {
    Serial.println("@G,id=G01,item=photo,val=0,unit=file,ok=0");
    return;
  }
  File file = SD_MMC.open("/bad.jpg", FILE_WRITE);
  if (!file) {
    esp_camera_fb_return(fb);
    Serial.println("@G,id=G01,item=photo,val=0,unit=file,ok=0");
    return;
  }
  file.write(fb->buf, fb->len);
  file.close();
  esp_camera_fb_return(fb);
  Serial.println("@G,id=G01,item=photo,val=1,unit=file,ok=1");
}
''')

add(
id="边18", title="音频片段能量", semester="3", must=False, mcu="树莓派",
lang="python",
domain="物联网应用开发", support="数据采集与处理方向；片段不上传",
item="energy",
scene="树莓派用 USB 话筒录 1 秒，计算样本的均方根，作为这一秒的能量。音频文件留在本机，向外只出一行数值。",
quality="录制失败不得编造能量。不把原始 wav 拷贝到公有云。",
knowledge="16 位单声道、均方根、命令行录音与计算分开。",
skill="能录制 1 秒并计算均方根，按教学区间给出 ok。",
prep="树莓派安装 alsa-utils。用 arecord -l 确认声卡编号，设置环境变量 ARECORD_DEV，例如 plughw:1,0。",
parts="树莓派、USB 话筒。",
wiring="USB 话筒接树莓派。",
point="arecord 录 1 秒、16000 Hz、16 位、单声道。用 struct 解出样本后计算平方和。",
evidence="静音与固定提示音各 5 次，能量有明显差别，wav 文件能在本机播放。",
handoff="只把 item=energy 的一行交给后续。clip.wav 不进入数据库。",
pitfalls=["声卡编号写错。", "把均方根说成分贝。", "Python 3.13 已移除 audioop，所以本课自己计算。"],
explain="""arecord 负责录音，程序负责计算，两边分开，失败时能看出是设备问题还是公式问题。样本按小端 16 位有符号整数解开，均方根是平方平均数再开方。

教室初始区间 500 到 8000，只适合本话筒的相对刻度，写入工单前要各录一次静音和提示音。ok 按这个区间判断。

clip.wav 留在当前目录，便于教师回放核对。入库和上云都不要附带这个文件。""",
code=r'''import math, os, struct, subprocess, sys, wave

dev = os.environ.get("ARECORD_DEV", "plughw:1,0")
try:
    subprocess.check_call(["arecord", "-D", dev, "-f", "S16_LE", "-r", "16000", "-c", "1", "-d", "1", "clip.wav"])
except subprocess.CalledProcessError:
    sys.exit("录音失败")
w = wave.open("clip.wav", "rb")
raw = w.readframes(w.getnframes())
w.close()
if len(raw) < 2:
    sys.exit("没有样本")
samples = struct.unpack("<" + "h" * (len(raw) // 2), raw)
mean_sq = sum(s * s for s in samples) / len(samples)
rms = math.sqrt(mean_sq)
ok = 1 if 500 <= rms <= 8000 else 0
print(f"@G,id=G01,item=energy,val={rms:.1f},unit=rms,ok={ok}")
''')

add(
id="边19", title="卡号白名单放行", semester="3", must=False, mcu="树莓派",
lang="python",
domain="自动识别应用技术", support="端侧只读卡，边侧保存可复核的名单",
item="uid",
scene="端侧送来的卡号在树莓派的白名单文件里查找。文件由教师维护，一行一个大写十六进制卡号。命中才 ok=1。名单可以复制到另一张卡上备份，掉电不丢失。",
quality="名单的增删要留在文件里，不能只存在某次运行的内存中。",
knowledge="文本名单、大小写统一、端侧登记与边侧放行的分工。",
skill="能维护 whitelist.txt，并对收到的 uid 给出放行或不放行。",
prep="whitelist.txt 与脚本放在同一目录。卡号用大写，不写企业原始编号。",
parts="树莓派。可用键盘输入模拟一条 uid，不一定同时刷卡。",
wiring="无。",
point="读取文件时去掉空行并转成大写。输入卡号也转成大写再比较。",
evidence="名单内卡号打印 pass，名单外打印 reject。修改文件后不用改程序，再次运行结果跟着变。",
handoff="放行结果用 item=uid 的 ok 表示。云侧不保存完整名单文件。",
pitfalls=["名单写成小写而端侧是大写，比对失败。", "把真实员工卡号抄进公开材料。本课只用教学卡。", "在程序里写死一长串卡号，教师无法单独改名单。"],
explain="""端18在 Uno 上的登记掉电就没了，所以能留下的名单放在边侧文件。一行一张卡，方便增删和复制。程序不把名单写进代码。

比较前两边都变成大写，避免十六进制字母大小写造成误拒。命中打印 pass 和 ok=1 的数据行，未命中打印 reject 和 ok=0。

教师增删教学卡时只改文件，学生重新运行即可看到变化。这就是边侧负责放行、端侧负责读取的分工。""",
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
uid = input("uid: ").strip().upper()
if not uid:
    sys.exit("没有卡号")
ok = 1 if uid in cards else 0
print("pass" if ok else "reject")
print(f"@G,id=G01,item=uid,val={uid},unit=hex,ok={ok}")
''')

add(
id="边20", title="端到边联调", semester="3", must=True, mcu="Arduino Uno + ESP32 + 树莓派",
hours=8, lang="cpp",
domain="物联网应用开发", support="端侧数据、边侧加工和本地订阅串成一条，仍不进入公有云",
item="temp",
scene="一台 Uno 按端侧格式输出温度行，ESP32 检查白名单后转发到树莓派的本地主题，树莓派订阅到原文。整条链路在实训室里完成。",
quality="三处看到的 val 相同。任何一处改写了数值都要在工单上标出并重做。",
knowledge="电平、白名单、局域网主题，以及这条链路与公有云的边界。",
skill="能独立完成从 Uno 到树莓派订阅的联调，并提交三处原文。",
prep="端03或同等的 @E 温度程序、边06的白名单、边11的本地代理、边12的订阅命令。分压电阻备好。",
parts="Arduino Uno、DHT11、ESP32、树莓派、10k 与 20k 电阻。",
wiring="Uno TX 经 10k/20k 分压接 ESP32 GPIO16，共地。DHT 接 Uno 的 D2。树莓派与 ESP32 在同一局域网。",
point="联调时禁止临时改 val。先打通原文，再讨论要不要平均。",
evidence="连续 10 行温度在 Uno 监视器、ESP32 发出的 JSON、树莓派订阅窗口三处一致。",
handoff="树莓派订到的 JSON 可以进入 edge.db。公有云上报留给云侧课程。",
pitfalls=["为了快而把 Uno TX 直接接 GPIO16。", "三处波特率不一致，Uno 是 9600，ESP32 的 USB 监视器是 115200，Serial2 必须是 9600。", "联调当天把 OneNET 密钥写进 ESP32。"],
explain="""第一次课只解决电平和原文。Uno 仍运行已经学过的温度程序，ESP32 的 Serial2 用 9600 接收，USB 监视器用 115200 查看。分压和共地没有完成之前，不看程序对错。

第二次课才把合法 JSON 发到 lab/edge/G01。树莓派先订阅，再让 Uno 出数。三处 val 不一致时，从分压、波特率、是否多做了一次平均这三件事查起。本联调要求转发原文，不在 ESP32 上再平均，平均已经在边02单独练习。

下面的程序是联调用的 ESP32 转发。Uno 继续使用端侧温度项目的程序，树莓派使用订阅命令，不在这一课改成公有云。

```bash
mosquitto_sub -h 127.0.0.1 -u lab -P "$MQTT_PASS" -t 'lab/edge/#'
```
""",
sessions=[
    [
        ("接线与电平", "40分钟", "分压、共地、波特率对照", "先看线路再允许上电", "画出三根地线连在哪里"),
        ("原文到达", "50分钟", "Uno 的 @E 行出现在 ESP32 监视器", "对照两端 val", "记录 10 行"),
        ("排除错误", "50分钟", "故意接反一次并恢复", "只允许在断电后改线", "写下现象和原因"),
        ("整理", "40分钟", "工单贴出一对原文", "抽查分压电阻阻值", "器件归位"),
    ],
    [
        ("本地代理", "30分钟", "树莓派订阅 lab/edge/#", "确认没有端口映射", "终端留在订阅状态"),
        ("转发", "60分钟", "ESP32 发布 JSON", "要求三处 val 一致", "再记录 10 行"),
        ("边界", "50分钟", "说明为什么这里还不是公有云", "板书 $sys 主题本课不出现", "在工单写下一课才上报"),
        ("整理", "40分钟", "保存工程和订阅截屏中的数值，不拍口令", "检查截屏", "归档"),
    ],
],
code=r'''#include <WiFi.h>
#include <PubSubClient.h>
#include <HardwareSerial.h>
#include <Preferences.h>

HardwareSerial EndSerial(2);
WiFiClient net;
PubSubClient mqtt(net);
const char *MQTT_HOST = "192.168.1.50";

String loadWifi(const char *key) {
  Preferences wifi;
  wifi.begin("wifi", true);
  String v = wifi.getString(key, "");
  wifi.end();
  return v;
}

bool allowed(const String &item) {
  return item == "temp" || item == "hum" || item == "dist" || item == "uid";
}

void setup() {
  Serial.begin(115200);
  EndSerial.begin(9600, SERIAL_8N1, 16, 17);
  WiFi.begin(loadWifi("ssid").c_str(), loadWifi("pass").c_str());
  mqtt.setServer(MQTT_HOST, 1883);
}

void loop() {
  if (WiFi.status() == WL_CONNECTED && !mqtt.connected()) {
    mqtt.connect("G01", "lab", "classroom");
  }
  mqtt.loop();
  if (!EndSerial.available()) return;
  String line = EndSerial.readStringUntil('\n');
  line.trim();
  if (!line.startsWith("@E,")) return;
  int p = line.indexOf("item=");
  int q = line.indexOf("val=");
  int s = line.indexOf("id=");
  int o = line.indexOf("ok=");
  if (p < 0 || q < 0 || s < 0 || o < 0) return;
  String item = line.substring(p + 5, line.indexOf(',', p));
  String val = line.substring(q + 4, line.indexOf(',', q));
  String station = line.substring(s + 3, line.indexOf(',', s));
  String okText = line.charAt(o + 3) == '1' ? "1" : "0";
  if (!allowed(item)) {
    Serial.println("rejected");
    return;
  }
  String json = "{\"id\":\"" + station + "\",\"item\":\"" + item + "\",\"val\":\"" + val + "\",\"ok\":" + okText + "}";
  Serial.println(json);
  if (mqtt.connected()) mqtt.publish("lab/edge/G01", json.c_str());
}
''')

add(
id="边21", title="教学件视觉分拣", semester="3", must=False, mcu="ESP32-CAM",
hours=8,
domain="物联网应用开发", support="边侧推理的入口；模型在板端运行，原图不出边侧",
item="vision",
scene="装配线上混放三种教学件：红色旋钮、黑色按键、白色外壳，与端14用的是同一批。ESP32-CAM 看一眼就说出是哪一类，不再把照片传到别处去认。教师课前在 Edge Impulse 上用教学件照片训练好模型并导出 Arduino 库，课堂上学生只做部署与核对。串口输入 sort 触发一次识别。",
quality="识别结果只有类别文本和置信度，原图留在板内，不进串口、不上云。置信度低于教室阈值时 ok=0，不硬猜一个类别。",
knowledge="板端推理与云端识别的分工、96 乘 96 的模型输入、置信度阈值、类别文本也是数据。",
skill="能把教师导出的模型库装进工程，触发一次推理，并输出符合白名单的 vision 数据行。",
prep="完成边17的相机初始化与供电。教师课前在 Edge Impulse 采集三种教学件与背景的照片各约三十张，训练后导出 Arduino 库 teach_sort_inferencing.zip。课堂限网时由教师离线完成导出，学生只在 Arduino IDE 添加 .ZIP 库。",
parts="ESP32-CAM、三种教学件、纯色背景板、5V 供电。",
wiring="与边17相同。CAM 底板或 5V 独立供电。光线用教室台灯，不打开板载闪光灯。",
point="像素格式用 RGB565，帧尺寸 96 乘 96，与模型输入一致。getData 把 RGB565 还原成 0xRRGGBB 浮点。置信度最高的类别低于 0.7 时按 background 处理。",
evidence="三种教学件各识别 5 次，val 类别与实物一致，置信度在串口可见。放一件没训练过的物体，ok=0 且类别为 background。全程没有图像字节出现在串口。",
handoff="@G 行 item=vision，val 为类别文本，ok=1 表示落在教学类。边06白名单已含 vision。原图不进入 JSON。停车路线识别打印教学车牌时复用本课链路，只换模型与类别。",
pitfalls=["模型库没装进工程就编译，头文件找不到。先在库管理器添加 .ZIP 库。", "像素格式选成 JPEG 又直接推理，缓冲里不是像素。", "把阈值调到 0.3 让什么都能通过。0.7 是教室初始值，改动要教师同意。"],
explain="""边17 已经会把照片存进卡，本课让板子自己说出照片里是什么。训练在课前完成：教师用 Edge Impulse 采集三种教学件和背景的照片，训练出一个 96 乘 96 输入的分类模型，导出 Arduino 库。课堂上学生只装库、编译、触发，这就是“教师离线导出模型、板端推理”的两步走，课堂限网也能上。

推理在板端完成，称为边缘推理。它换来三样东西：照片不用传出去，答案立刻就有，断网也能认。代价是模型只能认训练过的几类，所以程序把最高置信度低于 0.7 的一律按 background 处理，ok=0。0.7 是教室初始值，写进工单，改动要教师同意。

输出的只有类别文本。getData 把 RGB565 还原成模型要的像素，run_classifier 返回每个类别的分数，程序挑出最高分类别填进 val。confidence 那一行是给人看的调试信息，不进 JSON。本课与边17 的边界一致：原图不出边侧。停车路线识别打印教学车牌时，复用本课的相机、推理和白名单链路，只换模型与 item。""",
sessions=[
    [
        ("模型从哪里来", "30分钟", "教师展示 Edge Impulse 工程：照片、标签、训练、导出", "只演示，不让学生现场注册外网账号", "记下三类教学件的标签名"),
        ("装库编译", "40分钟", "添加 .ZIP 库，编译本课工程", "巡视库版本与开发板选择", "保存工程，文件名用项目编号"),
        ("首次识别", "60分钟", "接线同边17，输入 sort 识别红色旋钮", "先看供电再看串口", "记录类别与置信度"),
        ("整理", "30分钟", "复述两步走：教师导出、板端推理", "板书“原图不出边侧”", "写进工单"),
    ],
    [
        ("阈值与背景", "40分钟", "没训练过的物体应得 background", "演示调低阈值的后果再调回", "记录 0.7 是教室初始值"),
        ("三类取证", "60分钟", "三种教学件各识别 5 次", "抽查 val 与实物一致", "填满记录表"),
        ("接入白名单", "40分钟", "把 @G 行发给边06工程验证不拒绝", "对照边06名单中的 vision", "保留接受与拒绝各一例"),
        ("整理", "40分钟", "说明停车路线如何复用本课", "提醒只换模型与类别", "归档"),
    ],
],
code=r'''#include <teach_sort_inferencing.h>
#include "esp_camera.h"

static uint8_t *snapshot = NULL;

static int getData(size_t offset, size_t length, float *out_ptr) {
  size_t byteIx = offset * 2;
  for (size_t i = 0; i < length; i++) {
    uint16_t px = (snapshot[byteIx] << 8) | snapshot[byteIx + 1];
    byteIx += 2;
    uint8_t r = ((px >> 11) & 0x1F) << 3;
    uint8_t g = ((px >> 5) & 0x3F) << 2;
    uint8_t b = (px & 0x1F) << 3;
    out_ptr[i] = (float)((r << 16) | (g << 8) | b);
  }
  return 0;
}

void setup() {
  Serial.begin(115200);
  camera_config_t config;
  config.ledc_channel = LEDC_CHANNEL_0;
  config.ledc_timer = LEDC_TIMER_0;
  config.pin_d0 = 5;
  config.pin_d1 = 18;
  config.pin_d2 = 19;
  config.pin_d3 = 21;
  config.pin_d4 = 36;
  config.pin_d5 = 39;
  config.pin_d6 = 34;
  config.pin_d7 = 35;
  config.pin_xclk = 0;
  config.pin_pclk = 22;
  config.pin_vsync = 25;
  config.pin_href = 23;
  config.pin_sscb_sda = 26;
  config.pin_sscb_scl = 27;
  config.pin_pwdn = 32;
  config.pin_reset = -1;
  config.xclk_freq_hz = 20000000;
  config.pixel_format = PIXFORMAT_RGB565;
  config.frame_size = FRAMESIZE_96X96;
  config.fb_count = 1;
  if (esp_camera_init(&config) != ESP_OK) {
    Serial.println("camera fail");
    while (true) delay(1000);
  }
  Serial.println("ready, send sort");
}

void loop() {
  if (!Serial.available()) return;
  String cmd = Serial.readStringUntil('\n');
  if (cmd.indexOf("sort") < 0) return;
  camera_fb_t *fb = esp_camera_fb_get();
  if (!fb) {
    Serial.println("@G,id=G01,item=vision,val=none,unit=cls,ok=0");
    return;
  }
  snapshot = fb->buf;
  ei::signal_t signal;
  signal.total_length = EI_CLASSIFIER_INPUT_WIDTH * EI_CLASSIFIER_INPUT_HEIGHT;
  signal.get_data = &getData;
  ei_impulse_result_t result;
  if (run_classifier(&signal, &result, false) != EI_IMPULSE_OK) {
    esp_camera_fb_return(fb);
    Serial.println("infer fail");
    return;
  }
  String best = "background";
  float score = 0;
  for (size_t i = 0; i < EI_CLASSIFIER_LABEL_COUNT; i++) {
    if (result.classification[i].value > score) {
      score = result.classification[i].value;
      best = result.classification[i].label;
    }
  }
  esp_camera_fb_return(fb);
  int ok = (best != "background" && score >= 0.7) ? 1 : 0;
  Serial.print("confidence ");
  Serial.println(score, 2);
  Serial.print("@G,id=G01,item=vision,val=");
  Serial.print(best);
  Serial.print(",unit=cls,ok=");
  Serial.println(ok);
}
''')

add(
id="边22", title="声音异常识别", semester="3", must=False, mcu="树莓派",
lang="python",
domain="物联网应用开发", support="边侧轻量分类；音频片段留在本机",
item="sound",
scene="在边18的能量基础上再进一步：这一秒声音不只是有多响，还要说出像不像异常。教师课前用教学音频（安静、正常提示音、敲击）训练一个轻量分类器，把判别边界折算成三个阈值写进 sound-model.json。树莓派录 1 秒，算均方根和过零率，按阈值给出类别文本。",
quality="分类依据是可复核的阈值文件，不是一句“模型说的”。音频片段留在本机并随下一次录制覆盖，不入库、不上云。",
knowledge="均方根与过零率两个特征、阈值分类与离线训练的分工、类别文本作为 val。",
skill="能运行录制加分类脚本，按 sound-model.json 输出 quiet、normal 或 abnormal 的类别行。",
prep="与边18相同的话筒与环境变量 ARECORD_DEV。教师课前用 scikit-learn 在教学音频上训练，导出 sound-model.json，内含 rms_quiet、rms_loud、zcr_max 三个数。",
parts="树莓派、USB 话筒、sound-model.json。",
wiring="USB 话筒接树莓派。",
point="特征计算与边18一致，再加过零率。三个阈值全部来自 JSON 文件，程序里没有写死的分类界线。",
evidence="安静、正常提示音、敲击各录 5 次，类别与现场一致。把 sound-model.json 中 rms_quiet 调大后，同一段安静录音的类别随之改变，说明分类由文件驱动。录音失败时脚本直接退出，没有类别行。",
handoff="@G 行 item=sound，val 为 quiet、normal 或 abnormal，ok=1 表示落在正常类。养老路线把它与端08的有人记录合成异常状态，原始音频不出边侧。",
pitfalls=["把阈值当成普适标准。换话筒或换教室要重训重导。", "把 wav 发给云平台“再确认”，越过了边18定下的边界。", "录音失败仍输出一个类别。失败必须直接退出。"],
explain="""边18 把 1 秒声音变成一个能量数，本课回答另一个问题：这 1 秒像不像异常。特征只有两个：均方根表示有多响，过零率表示声音有多尖。教学场景里，安静、正常提示音、敲击这三类，用这两个特征就能分开。

分类界线不在程序里写死。教师课前用 scikit-learn 在教学音频上训练一个轻量模型，把判别边界折算成三个阈值导出 sound-model.json。程序读文件做判断：低于 rms_quiet 是 quiet，能量与过零率都在界内是 normal，其余是 abnormal。换话筒或换教室，重训并重导文件，程序不用改。这也是课堂限网时的安排：训练在课前，课上只做推理。

这与云侧大模型是分工关系：边侧小模型离线、快、规则可复核；大模型负责把记录写成文字。音频片段 clip.wav 每次录制覆盖，留在本机。养老路线把 abnormal 与端08 的长时间无人合成 fall 状态，原始音频不出边侧。""",
code=r'''import json, math, os, struct, subprocess, sys, wave

dev = os.environ.get("ARECORD_DEV", "plughw:1,0")
try:
    subprocess.check_call(["arecord", "-D", dev, "-f", "S16_LE", "-r", "16000", "-c", "1", "-d", "1", "clip.wav"])
except subprocess.CalledProcessError:
    sys.exit("录音失败")
w = wave.open("clip.wav", "rb")
raw = w.readframes(w.getnframes())
w.close()
if len(raw) < 4:
    sys.exit("没有样本")
samples = struct.unpack("<" + "h" * (len(raw) // 2), raw)
rms = math.sqrt(sum(s * s for s in samples) / len(samples))
crossings = 0
for i in range(1, len(samples)):
    if (samples[i - 1] < 0) != (samples[i] < 0):
        crossings += 1
zcr = crossings / len(samples)
with open("sound-model.json", encoding="utf-8") as f:
    model = json.load(f)
if rms < model["rms_quiet"]:
    label, ok = "quiet", 1
elif rms <= model["rms_loud"] and zcr <= model["zcr_max"]:
    label, ok = "normal", 1
else:
    label, ok = "abnormal", 0
print(f"rms={rms:.1f} zcr={zcr:.3f}")
print(f"@G,id=G01,item=sound,val={label},unit=cls,ok={ok}")
''')
