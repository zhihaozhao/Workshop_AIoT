# -*- coding: utf-8 -*-
"""边侧 20 个项目。ESP32 与树莓派，数据留在实训室网络，不接公有云。"""

EDGE = []

def add(**k):
    k.setdefault("layer", "边侧")
    k.setdefault("course", "《边缘计算智能应用开发》")
    k.setdefault("hours", 4)
    k.setdefault("lang", "cpp")
    EDGE.append(k)

PREP_ESP = "安装 Arduino IDE 的 ESP32 开发板支持包。开发板选 ESP32 Dev Module。串口监视器波特率 115200。学生把 G01 改成自己的网关号。边侧程序不写入公有云密钥。"

add(
id="边01", title="工位无线配网", semester="2", must=True, mcu="ESP32",
domain="无线传输技术", support="网络通信方向；边侧课的入口",
item="wifi",
scene="新工位上电时还不知道实训室无线名称。ESP32 先打开名为 iot-setup 的热点和一张配置页，教师或学生填入实训室无线后重启，之后直接连接。配网密码只用于教室热点。",
quality="无线密码不抄到纸质工单的拍照页上，只保存在本机。工单只记录是否连上以及 IP。",
knowledge="站点模式与热点模式、HTTP 表单、断电后仍在的键值存储。",
skill="能完成一次热点配网，重启后自动连接实训室无线并在串口打出 IP。",
prep=PREP_ESP + "无需额外库，使用自带的 WiFi、WebServer、Preferences。",
parts="ESP32 开发板、实训室无线。",
wiring="本课不用外接传感器。USB 供电。",
point="已保存的无线若 12 秒内连不上，回到热点模式，避免板子既不连网也无法配置。",
evidence="手机连接 iot-setup（密码 12345678，仅教室使用），提交后串口出现实训室 IP。断电再上电，不再出现热点，串口仍有 IP。",
handoff="本课不产生测量数据行。下一课开始使用的网络以本课保存的无线为准。",
pitfalls=["热点密码少于 8 位，softAP 会失败。", "把家庭或企业的长期口令写进截图。本课只连接教师提供的实训无线。", "配网页打开了但提交地址不是 /save。"],
explain="""板上电先从 Preferences 的 wifi 分区读取上次保存的名称和密码。名称不是空的，就用站点模式去连接，最多等 12 秒。连上就只在串口打印 IP，不再打开热点，避免工位一直广播配网热点。

没保存过，或者 12 秒内失败，就打开热点 iot-setup。浏览器访问 192.168.4.1，表单用 POST 提交到 /save。处理函数把两个字段写回 Preferences，然后重启。重启后走第一条路径。

12345678 是教室热点的口令，写在任务书里，不是云平台密钥。实训室无线的口令不出现在串口打印里，程序只打印 IP。""",
code=r'''#include <WiFi.h>
#include <WebServer.h>
#include <Preferences.h>

WebServer server(80);
Preferences prefs;

void handleRoot() {
  String page = "<!DOCTYPE html><html><head><meta charset='utf-8'></head><body>";
  page += "<form method='POST' action='/save'>";
  page += "无线名称<br><input name='ssid'><br>无线密码<br><input name='pass' type='password'><br>";
  page += "<button type='submit'>保存并重启</button></form></body></html>";
  server.send(200, "text/html; charset=utf-8", page);
}

void handleSave() {
  prefs.putString("ssid", server.arg("ssid"));
  prefs.putString("pass", server.arg("pass"));
  server.send(200, "text/html; charset=utf-8", "saved");
  delay(400);
  ESP.restart();
}

void startSetupAp() {
  WiFi.mode(WIFI_AP);
  WiFi.softAP("iot-setup", "12345678");
  server.on("/", HTTP_GET, handleRoot);
  server.on("/save", HTTP_POST, handleSave);
  server.begin();
  Serial.print("setup ap ");
  Serial.println(WiFi.softAPIP());
}

void setup() {
  Serial.begin(115200);
  prefs.begin("wifi", false);
  String ssid = prefs.getString("ssid", "");
  String pass = prefs.getString("pass", "");
  bool online = false;
  if (ssid.length() > 0) {
    WiFi.mode(WIFI_STA);
    WiFi.begin(ssid.c_str(), pass.c_str());
    unsigned long t0 = millis();
    while (WiFi.status() != WL_CONNECTED && millis() - t0 < 12000) delay(200);
    online = WiFi.status() == WL_CONNECTED;
  }
  if (online) {
    Serial.print("sta ip ");
    Serial.println(WiFi.localIP());
  } else {
    startSetupAp();
  }
}

void loop() {
  server.handleClient();
}
''')

add(
id="边02", title="温湿度滑动平均", semester="2", must=True, mcu="ESP32",
domain="物联网应用开发", support="数据采集与处理方向",
item="temp",
scene="边侧自己接一只 DHT11，不把每一次抖动都往后送。8 次读数都有效之后，才输出一次平均温度和平均湿度。",
quality="其中一次读失败，这一轮 8 次作废，不用旧平均顶上。",
knowledge="滑动窗口、算术平均、数字传感器的失败返回。",
skill="能在 ESP32 上读取 DHT11，凑满 8 次有效样本后输出平均值。",
prep=PREP_ESP + "安装 DHT sensor library。DHT11 的数据脚接 GPIO4，可在 3.3V 下工作。",
parts="ESP32、DHT11、10k 上拉（模块未带时）。",
wiring="VCC 接 3V3，GND 共地，DATA 接 GPIO4。",
point="两个数组各存 8 次。下标走满一圈且 filled 为真才计算。任何一次 isnan 就把 filled 清掉并重新累计。",
evidence="稳定环境下连续 5 行平均值。拔掉数据脚后停止出现新的合格行，串口有 read fail。",
handoff="输出 @G 行，item 分别为 temp 和 hum，id 用 G01。这是边侧加工后的数，不是端侧原文。",
pitfalls=["GPIO 选用输入专用脚却去驱动 DHT。GPIO4 可以做数据脚。", "读失败仍把 0 放进数组，平均值会被拉低。", "DHT11 间隔小于 2 秒。"],
explain="""边侧的职责是先加工再往后送。本课的加工很具体：温度和湿度各自保留最近 8 次成功读数，输出它们的平均。count 不满 8 次时只打印 accumulating，不发 @G 行。

某一次 isnan，说明这一笔不能进窗口。程序把 count 置 0，让窗口重新攒。这样不会出现“7 次新数据和 1 次零”混成的平均数。

@G 和端侧的 @E 前缀不同，后面的项目靠前缀区分原文和加工结果。id 写成 G01 这种网关号，不要冒充某个 Uno 的 U 号。""",
code=r'''#include <DHT.h>
const int PIN = 4;
DHT dht(PIN, DHT11);
const char STATION[] = "G01";
float tBuf[8];
float hBuf[8];
int count = 0;

void emitNum(const char *item, float val, const char *unit, int ok) {
  Serial.print("@G,id=");
  Serial.print(STATION);
  Serial.print(",item=");
  Serial.print(item);
  Serial.print(",val=");
  Serial.print(val, 1);
  Serial.print(",unit=");
  Serial.print(unit);
  Serial.print(",ok=");
  Serial.println(ok);
}

void setup() {
  Serial.begin(115200);
  dht.begin();
}

void loop() {
  float h = dht.readHumidity();
  float t = dht.readTemperature();
  if (isnan(h) || isnan(t)) {
    count = 0;
    Serial.println("read fail");
    delay(2000);
    return;
  }
  tBuf[count % 8] = t;
  hBuf[count % 8] = h;
  count++;
  if (count >= 8) {
    float ts = 0, hs = 0;
    for (int i = 0; i < 8; i++) { ts += tBuf[i]; hs += hBuf[i]; }
    int okT = (ts / 8 >= 15 && ts / 8 <= 35) ? 1 : 0;
    int okH = (hs / 8 >= 30 && hs / 8 <= 70) ? 1 : 0;
    emitNum("temp", ts / 8, "C", okT);
    emitNum("hum", hs / 8, "pct", okH);
  } else {
    Serial.println("accumulating");
  }
  delay(2000);
}
''')

add(
id="边03", title="本地多条件告警", semester="2", must=True, mcu="ESP32",
domain="物联网应用开发", support="边侧规则先于上云",
item="alarm",
scene="温度超过教室上限，或者限位开关被按下，边侧点亮本地红灯并给出原因编号。条件恢复后要再发一条解除。没有变化时不重复发送。",
quality="原因编号和灯必须一致。限位和超温同时出现时，工单规定先报限位。",
knowledge="规则优先级、状态变化才上报、本地执行不依赖外网。",
skill="能根据两路条件点亮 GPIO 灯，并在状态变化时输出告警编号。",
prep=PREP_ESP + "安装 DHT sensor library。",
parts="ESP32、DHT11、按键或限位开关、LED、220 欧电阻。",
wiring="DHT 接 GPIO4，接法同边02。限位接 GPIO5 与 GND，使用内部上拉，按下为低。LED 正极经 220 欧接 GPIO18，负极接 GND。",
point="reason 为 0 表示没有告警，2 表示限位，1 表示超温。限位优先。只有 reason 与上一次不同才输出。",
evidence="正常、只升温、只按限位、同时发生、恢复，五种情况的编号和灯与工单一致，静止时不刷屏。",
handoff="@G 行 item=alarm。0 无告警，1 超温，2 限位。云侧以后只接收这个编号，不在云上重写优先级。",
pitfalls=["每次 loop 都发送，本地规则变成刷屏。", "超温分支写在限位后面又覆盖编号，优先级被写反。", "LED 不串电阻。"],
explain="""两路条件先合成一个 reason，再决定灯和数据。限位是 2，超温是 1，都没有是 0。程序先判限位，再在 reason 仍为 0 时判温度，所以两者同时出现时留下 2。这个顺序写在工单上，改顺序必须改工单。

lastReason 初始为 -1，保证上电后的第一态会输出一次。之后只有变化才 emit。灯只看 reason 是否非 0，细因看数据行，避免再加一堆灯。

读温度失败时不把 reason 改成超温，只在串口说明 read fail，并保持上一次的告警状态不动。这样通信抖动不会制造告警。""",
code=r'''#include <DHT.h>
DHT dht(4, DHT11);
const int LIMIT_PIN = 5;
const int LED = 18;
const float TEMP_MAX = 35.0;
int lastReason = -1;

void emitAlarm(int reason) {
  Serial.print("@G,id=G01,item=alarm,val=");
  Serial.print(reason);
  Serial.print(",unit=code,ok=");
  Serial.println(reason == 0 ? 1 : 0);
}

void setup() {
  Serial.begin(115200);
  dht.begin();
  pinMode(LIMIT_PIN, INPUT_PULLUP);
  pinMode(LED, OUTPUT);
}

void loop() {
  int reason = 0;
  if (digitalRead(LIMIT_PIN) == LOW) reason = 2;
  float t = dht.readTemperature();
  if (isnan(t)) {
    Serial.println("read fail");
    delay(2000);
    return;
  }
  if (reason == 0 && t > TEMP_MAX) reason = 1;
  digitalWrite(LED, reason == 0 ? LOW : HIGH);
  if (reason != lastReason) {
    emitAlarm(reason);
    lastReason = reason;
  }
  delay(2000);
}
''')

add(
id="边04", title="声音短时能量", semester="2", must=True, mcu="ESP32",
domain="物联网应用开发", support="数据采集与处理方向；只上传能量，不上传波形",
item="energy",
scene="边侧对模拟话筒采一段短样本，计算相对平均的偏离程度，用来表示这一小段有没有明显声音。样本本身留在板内，串口只出一行能量。",
quality="不把能量值写成声压级。波形不从串口完整打出。",
knowledge="采样窗口、平均值、平均绝对偏差。ESP32 的 ADC 在本课只作相对比较。",
skill="能连续采样 200 点，计算平均绝对偏差，并按教学区间给出 ok。",
prep=PREP_ESP + "analogReadResolution(12)。话筒模块输出不得超过 3.3V。",
parts="ESP32、模拟声音模块（输出幅值在 0 到 3.3V）。",
wiring="模块 VCC 接 3V3，GND 共地，AO 接 GPIO34。GPIO34 只能输入。",
point="先求 200 点的平均，再求各点与平均之差的绝对值的平均。这个结果作为能量特征。",
evidence="静音、正常提示音、贴住话筒各 10 行。静音 ok=0，正常 ok=1。贴住若超出上限，ok=0。",
handoff="@G 行 item=energy，单位 mad。端侧的峰值行仍然可以存在，两者 item 不同，边侧不覆盖端侧原文。",
pitfalls=["把 5V 话筒接到 GPIO34，可能损坏 ESP32。", "只采样 1 点就叫能量。", "在采样循环里 Serial.print，窗口被拖长。"],
explain="""GPIO34 读 200 次，先不打印。平均数表示这一小段的中心，平均绝对偏差表示离开中心的程度。静音时偏差小，有声音时偏差大。这不是分贝，单位写成 mad，表示平均绝对偏差的原始刻度。

教室初始区间是 40 到 800。低于 40 视为没采到有效声音，高于 800 视为贴得太近。区间要用本班话筒重新填到工单。

采样循环里不做串口输出，是为了让 200 点尽量密。能量算完才允许打一行 @G。""",
code=r'''const int MIC = 34;
const int N = 200;

void setup() {
  Serial.begin(115200);
  analogReadResolution(12);
}

void loop() {
  int buf[N];
  long sum = 0;
  for (int i = 0; i < N; i++) {
    buf[i] = analogRead(MIC);
    sum += buf[i];
  }
  float mean = sum / (float)N;
  float acc = 0;
  for (int i = 0; i < N; i++) {
    float d = buf[i] - mean;
    if (d < 0) d = -d;
    acc += d;
  }
  float energy = acc / N;
  int ok = (energy >= 40 && energy <= 800) ? 1 : 0;
  Serial.print("@G,id=G01,item=energy,val=");
  Serial.print(energy, 1);
  Serial.print(",unit=mad,ok=");
  Serial.println(ok);
  delay(300);
}
''')

add(
id="边05", title="汇聚端侧串口数据", semester="3", must=True, mcu="ESP32",
domain="物联网应用开发", support="端侧课程交给边侧的是可读取的数据行",
item="temp",
scene="一台已经完成端侧课的 Uno 继续输出 @E 行。ESP32 只负责把这一行读进来、检查字段是否齐全，原样登记到边侧串口。字段不全的行丢弃，并计数。",
quality="不得改写 val。丢弃的行数要能在串口看到，避免静默丢失。",
knowledge="串口电平不同、共地、按行解析、字段缺失即拒绝。",
skill="能通过分压把 Uno 的发送脚接到 ESP32，并解析一行 @E。",
prep=PREP_ESP + "准备 10k 和 20k 电阻做分压。Uno 与 ESP32 必须共地。",
parts="ESP32、已经烧录端侧程序的 Arduino Uno、10k 电阻、20k 电阻。",
wiring="Uno TX（D1，硬件串口发送）——10k——ESP32 GPIO16，该点再经 20k 到 GND。Uno GND 接 ESP32 GND。不要把 Uno TX 直接接到 GPIO16。Uno 的 USB 仍插在计算机上，便于对照原文。",
point="Serial2 使用 GPIO16 为接收。一行以换行结束。不以 @E, 开头或缺少 id、item、val 的行，bad 加一。",
evidence="端侧连续输出 10 行，边侧串口以 OK 开头复述出同样的 val。拔掉信号线后 bad 增加，且不再出现新的 OK。",
handoff="边侧本课先在自己的串口复述，不改数值。后续白名单课才决定哪些 item 可以继续往后。",
pitfalls=["未分压，ESP32 接收脚承受 5V。", "只共信号不共地，解析时对时错。", "把 Uno 的 RX、TX 接反。本课只接 Uno 的发送到 ESP32 的接收。"],
explain="""Uno 的串口高电平约 5V，ESP32 的 GPIO 只允许到 3.3V。10k 加 20k 把 5V 分成约 3.3V 再进 GPIO16。两端 GND 接在一起，电平才有共同参考。

Serial2.begin 的引脚顺序是接收、发送、速率。本课发送引脚填 -1 以外的 GPIO17 但可以不接，因为只收不发；代码里 TX 用 17，不接线即可。读到换行就去掉空白并解析。

解析只按逗号和等号拆字段，不计算新的 val。OK 行用于教师对照两端监视器。bad 计数让掉线可见。""",
code=r'''#include <HardwareSerial.h>
HardwareSerial EndSerial(2);
unsigned long bad = 0;

bool parseLine(String line, String &id, String &item, String &val, String &unit, int &ok) {
  line.trim();
  if (!line.startsWith("@E,")) return false;
  id = ""; item = ""; val = ""; unit = ""; ok = 0;
  int start = 3;
  while (start < (int)line.length()) {
    int comma = line.indexOf(',', start);
    if (comma < 0) comma = line.length();
    String part = line.substring(start, comma);
    int eq = part.indexOf('=');
    if (eq > 0) {
      String k = part.substring(0, eq);
      String v = part.substring(eq + 1);
      if (k == "id") id = v;
      else if (k == "item") item = v;
      else if (k == "val") val = v;
      else if (k == "unit") unit = v;
      else if (k == "ok") ok = v.toInt();
    }
    start = comma + 1;
  }
  return id.length() && item.length() && val.length();
}

void setup() {
  Serial.begin(115200);
  EndSerial.begin(9600, SERIAL_8N1, 16, 17);
}

void loop() {
  if (!EndSerial.available()) return;
  String line = EndSerial.readStringUntil('\n');
  String id, item, val, unit;
  int ok = 0;
  if (!parseLine(line, id, item, val, unit, ok)) {
    bad++;
    Serial.print("bad=");
    Serial.println(bad);
    return;
  }
  Serial.print("OK ");
  Serial.print(id); Serial.print(" ");
  Serial.print(item); Serial.print(" ");
  Serial.print(val); Serial.print(" ok=");
  Serial.println(ok);
}
''')

add(
id="边06", title="字段白名单与 JSON", semester="3", must=True, mcu="ESP32",
domain="物联网应用开发", support="边侧只把约定字段整理成 JSON",
item="temp",
scene="汇聚到的行里，item 必须属于本项目池约定的名称。名称合法才整理成一条 JSON；不合法的名称整行丢掉。JSON 里的 val 一律加引号，避免卡号被当成数字。",
quality="不在 JSON 里拼接传感器传来的自由句子。白名单写在程序和工单两处，两边要一致。",
knowledge="白名单、JSON 字符串、为什么标识符不能来自未经限制的输入。",
skill="能拒绝名单外的 item，并把合法行打成一条单行 JSON。",
prep=PREP_ESP + "可与边05使用同一套分压接线。本课白名单与总说明中的 item 一致。",
parts="ESP32、Uno、分压电阻。",
wiring="与边05相同。",
point="allowed 函数列出可接受的 item。通过后用引号包住每一个来自外部的字符串。",
evidence="发送 temp 出现一行 JSON。把 item 改成 hello 后，该行进入 rejected，不出现 JSON。",
handoff="JSON 是交给树莓派本地服务的边侧记录。公有云仍不在本课连接。",
pitfalls=["把 val 直接拼进 JSON 且不加引号，卡号里的字母会破坏格式。", "白名单漏了 uid，物料课的数据会全部被拒。", "用外部字符串充当 JSON 的键名。本课键名全部写死。"],
explain="""端侧行进到边侧后，先过 item 白名单。名单就是项目池里已经定义的那些名称，例如 temp、hum、uid、pitch。hello 或一句中文说明不在名单里，整行拒绝。

合法行整理成 JSON 时，id、item、val、unit 都放在引号里，ok 保持数字。键名由程序写死，不使用外来字符串当键，避免一行异常数据改变 JSON 的结构。

教师用 Uno 分别发一条 temp 和一条故意写错的 item，学生在工单贴上接受和拒绝的串口原文。""",
code=r'''#include <HardwareSerial.h>
HardwareSerial EndSerial(2);

bool allowed(const String &item) {
  const char *names[] = {
    "temp","hum","lux","peak","span","dist","arrive","person","lamp","clamp",
    "power","color","force","vib","rpm","uid","ir","pitch","station","leak",
    "menu","count","alarm","energy","beacon","photo","vision","sound","fall",
    "heart","plate","park"
  };
  const int n = sizeof(names) / sizeof(names[0]);
  for (int i = 0; i < n; i++) if (item == names[i]) return true;
  return false;
}

bool parseLine(String line, String &id, String &item, String &val, String &unit, int &ok) {
  line.trim();
  if (!line.startsWith("@E,") && !line.startsWith("@G,")) return false;
  id = ""; item = ""; val = ""; unit = ""; ok = 0;
  int start = 3;
  while (start < (int)line.length()) {
    int comma = line.indexOf(',', start);
    if (comma < 0) comma = line.length();
    String part = line.substring(start, comma);
    int eq = part.indexOf('=');
    if (eq > 0) {
      String k = part.substring(0, eq);
      String v = part.substring(eq + 1);
      if (k == "id") id = v;
      else if (k == "item") item = v;
      else if (k == "val") val = v;
      else if (k == "unit") unit = v;
      else if (k == "ok") ok = v.toInt();
    }
    start = comma + 1;
  }
  return id.length() && item.length() && val.length();
}

void setup() {
  Serial.begin(115200);
  EndSerial.begin(9600, SERIAL_8N1, 16, 17);
}

void loop() {
  if (!EndSerial.available()) return;
  String line = EndSerial.readStringUntil('\n');
  String id, item, val, unit;
  int ok = 0;
  if (!parseLine(line, id, item, val, unit, ok) || !allowed(item)) {
    Serial.print("rejected ");
    Serial.println(line);
    return;
  }
  Serial.print("{\"id\":\"");
  Serial.print(id);
  Serial.print("\",\"item\":\"");
  Serial.print(item);
  Serial.print("\",\"val\":\"");
  Serial.print(val);
  Serial.print("\",\"unit\":\"");
  Serial.print(unit);
  Serial.print("\",\"ok\":");
  Serial.print(ok);
  Serial.println("}");
}
''')

add(
id="边07", title="断网时留下最后一条", semester="3", must=True, mcu="ESP32",
domain="物联网应用开发", support="边侧在链路中断时不丢掉当前结论",
item="temp",
scene="实训时会拔掉无线。边侧把最后一条合法 JSON 写进本机存储。无线恢复后，先把这条补打到串口，表示“断网期间至少留下了最后状态”。本课不连接公有云。",
quality="补发的是断网前最后一条，不要编造断网期间没有采集到的点。",
knowledge="键值存储、链路状态、补发与实时数据的区别。",
skill="能在无线断开时保存一条 JSON，恢复后再读出并清除。",
prep=PREP_ESP + "先完成边01，使板上保存过实训无线。存储分区名用 edge。",
parts="ESP32。可用串口助手手工输入一行 JSON 来模拟上游，不一定同时接线 Uno。",
wiring="USB 供电。若同时接 Uno，分压方式同边05，本课示例从 USB 串口的上位机发送不方便，因此程序从 Serial 读取教师用串口助手发来的 JSON 练习保存；无线用已保存的配置。",
point="WiFi 未连接时把最近一行写入 Preferences。连接后若存在 pending，则打印 pending 并删除。",
evidence="断开无线，发送一行 JSON，复位板子，pending 仍在。恢复无线后串口出现 saved 行，并且再次复位不再重复，除非又有新的断网数据。",
handoff="补发文本仍是边侧 JSON。接收方要能看出它是补发。程序在行首加 pending。",
pitfalls=["断网期间每秒覆盖同一键，这是本课设计：只留最后一条，工单要写明不是完整曲线。", "把密钥写进同一存储分区。本分区只存教学 JSON。", "恢复后忘记删除，导致每次上电都补发旧数据。"],
explain="""Preferences 的 edge 分区只放一个键 pending。无线不通时，串口收到的最新一行覆盖这个键。因此断电再上电，留下的是最后一条，不是整段历史。这个能力边界要写在工单上，避免以后被说成已经做了完整续传。

无线从断开变为连接，程序读出 pending，前面加上 pending 字样打印，然后 remove。若不删除，学生会看到旧告警反复出现。

本课用串口助手输入 JSON，是为了把“保存”和“传感器”分开练习。接线汇聚已经在边05、边06完成。""",
code=r'''#include <WiFi.h>
#include <Preferences.h>

Preferences edge;
bool wasOnline = false;

String loadWifi(const char *key) {
  Preferences wifi;
  wifi.begin("wifi", true);
  String v = wifi.getString(key, "");
  wifi.end();
  return v;
}

void setup() {
  Serial.begin(115200);
  String ssid = loadWifi("ssid");
  String pass = loadWifi("pass");
  edge.begin("edge", false);
  if (ssid.length()) {
    WiFi.mode(WIFI_STA);
    WiFi.begin(ssid.c_str(), pass.c_str());
  }
}

void loop() {
  bool online = WiFi.status() == WL_CONNECTED;
  if (online && !wasOnline) {
    String pending = edge.getString("pending", "");
    if (pending.length()) {
      Serial.print("pending ");
      Serial.println(pending);
      edge.remove("pending");
    }
    Serial.print("ip ");
    Serial.println(WiFi.localIP());
  }
  wasOnline = online;
  if (Serial.available()) {
    String line = Serial.readStringUntil('\n');
    line.trim();
    if (!online && line.startsWith("{")) {
      edge.putString("pending", line);
      Serial.println("stored");
    }
  }
  delay(200);
}
''')

add(
id="边08", title="网关对时", semester="3", must=False, mcu="ESP32",
domain="物联网系统部署与运维", support="系统运维方向在边侧先做时间戳；课程仍是边缘计算智能应用开发",
item="temp",
scene="多台设备的数据要能按时间对齐。ESP32 连上实训无线后，向网络时间服务对时，成功后才在数据行里附上本地时间。对时失败不得用 1970 年的时间假装已经对准。",
quality="工单记录对时成功时的年月日。年份不到 2026 的行不算对时成功。",
knowledge="时区偏移、时间结构、对时未完成时的判断。",
skill="能配置 8 小时时区，读出本地时间，并在时间有效后输出。",
prep=PREP_ESP + "依赖边01保存的无线。时间服务器使用 ntp.aliyun.com 和 pool.ntp.org。",
parts="ESP32、可访问外网的实训无线。",
wiring="USB 供电。",
point="configTime 的时区是 8*3600 秒。tm_year+1900 小于 2026 就继续等待。",
evidence="上电后先看到 waiting。一分钟内出现年份正确的时间行。断开无线后不再刷新新的有效时间。",
handoff="本课输出的是带时间的文本行，供后续入库使用。未对时的数据不写时间字段。",
pitfalls=["时区写成 8 而不是 8 小时的秒数，时间会差 8 小时量级。", "实训网不能访问外网，会一直 waiting。先用边01确认 IP。", "把未对时的 0 点写进数据库。"],
explain="""configTime 的第一个参数是相对格林尼治的秒数，中国大陆使用的教学时区按东八区写成 8 乘 3600。第二个参数日光节约时间为 0。后面两个字符串是时间服务器。

getLocalTime 可能在刚联网时失败。年份用 tm_year 加 1900。小于 2026 视为还没对上，只打印 waiting，不输出业务行。成功后每 5 秒打一行 time= 加固定格式的时间。

这一行还不是传感器数据。它证明网关的时钟可用，后面的树莓派入库课以树莓派自己的时间为准，两边都要在工单上对一下钟。""",
code=r'''#include <WiFi.h>
#include <Preferences.h>
#include <time.h>
Preferences prefs;

void setup() {
  Serial.begin(115200);
  prefs.begin("wifi", true);
  WiFi.mode(WIFI_STA);
  WiFi.begin(prefs.getString("ssid", "").c_str(), prefs.getString("pass", "").c_str());
  configTime(8 * 3600, 0, "ntp.aliyun.com", "pool.ntp.org");
}

void loop() {
  if (WiFi.status() != WL_CONNECTED) {
    Serial.println("no wifi");
    delay(1000);
    return;
  }
  struct tm now;
  if (!getLocalTime(&now) || now.tm_year + 1900 < 2026) {
    Serial.println("waiting");
    delay(1000);
    return;
  }
  Serial.printf("time=%04d-%02d-%02d %02d:%02d:%02d\n",
                now.tm_year + 1900, now.tm_mon + 1, now.tm_mday,
                now.tm_hour, now.tm_min, now.tm_sec);
  delay(5000);
}
''')

add(
id="边09", title="边缘本地看板", semester="3", must=False, mcu="ESP32",
domain="物联网应用开发", support="边侧本地显示加工后的最后一行",
item="temp",
scene="操作员不看串口监视器，只看网关旁边的小屏。屏幕显示最后一条合法数据的 item、val 和 ok。非法行不刷新屏幕。",
quality="屏幕与串口最后一条合法 JSON 一致。",
knowledge="I2C 地址、显示缓冲区、只刷新合法数据。",
skill="能驱动 12864 的 OLED，显示白名单数据的三项内容。",
prep=PREP_ESP + "安装 Adafruit SSD1306 和 Adafruit GFX Library。地址常用 0x3C。",
parts="ESP32、0.96 寸 I2C OLED。可接 Uno 作为数据源。",
wiring="OLED VCC 接 3V3，GND 共地，SDA 接 GPIO21，SCL 接 GPIO22。若同时接 Uno，分压方式同边05。",
point="解析成功且 item 在白名单内才 display.display。失败则保持上一屏。",
evidence="发送两条合法数据和一条非法 item。屏幕只停留在最后一条合法数据，工单拍照或抄录屏幕内容。",
handoff="屏幕不是上行接口。上行仍然是串口 JSON。",
pitfalls=["地址不是 0x3C。", "SDA、SCL 接反。", "每次非法行都 clearDisplay，最后一屏被清掉。"],
explain="""OLED 只是边侧给人看的窗口。程序复用白名单和行解析：合法才清屏重画，非法保持原样，这样最后一条有效数据不会被一句错误输入擦掉。

三行分别是 item、val、ok。屏幕宽度不够放整段 JSON，所以人看这三项，机器仍以串口 JSON 为准。两者不一致时，以串口为准排查，不改屏幕来迁就。

I2C 使用 GPIO21 和 GPIO22，与边05的串口 GPIO16 不冲突，可以同时接。""",
code=r'''#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <HardwareSerial.h>
Adafruit_SSD1306 display(128, 64, &Wire, -1);
HardwareSerial EndSerial(2);

bool allowed(const String &item) {
  return item == "temp" || item == "hum" || item == "uid" || item == "alarm" || item == "energy" || item == "dist";
}

void showRow(const String &item, const String &val, int ok) {
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(0, 0);
  display.println(item);
  display.println(val);
  display.println(ok ? "OK" : "NG");
  display.display();
}

void setup() {
  Serial.begin(115200);
  EndSerial.begin(9600, SERIAL_8N1, 16, 17);
  Wire.begin(21, 22);
  display.begin(SSD1306_SWITCHCAPVCC, 0x3C);
  display.clearDisplay();
  display.display();
}

void loop() {
  if (!EndSerial.available()) return;
  String line = EndSerial.readStringUntil('\n');
  line.trim();
  int iItem = line.indexOf("item=");
  int iVal = line.indexOf("val=");
  int iOk = line.indexOf("ok=");
  if (iItem < 0 || iVal < 0 || iOk < 0) return;
  String item = line.substring(iItem + 5, line.indexOf(',', iItem));
  String val = line.substring(iVal + 4, line.indexOf(',', iVal));
  int ok = line.substring(iOk + 3).toInt();
  if (!allowed(item)) return;
  showRow(item, val, ok);
  Serial.println(line);
}
''')

add(
id="边10", title="近距工装信标", semester="3", must=False, mcu="ESP32",
domain="无线传输技术", support="网络通信方向的选做",
item="beacon",
scene="教学工装上放一只低功耗蓝牙信标。网关每隔一段时间扫描，只记录名称匹配且信号强于教室阈值的信标，用来判断工装是否还在工位附近。",
quality="不记录与本课无关的手机名称。阈值在不同教室要重测。",
knowledge="广播扫描、RSSI 是相对信号强度、名称过滤。",
skill="能扫描附近广播，按名称和 RSSI 输出一行结果。",
prep=PREP_ESP + "使用自带 BLEDevice。准备名称固定为 lab-fixture 的信标，或用另一块 ESP32 广播这个名称。",
parts="ESP32 两块，或 ESP32 加一只可改名的教学信标。",
wiring="USB 供电。两块板距离在工单上记录。",
point="扫描 3 秒。名称等于 lab-fixture 且 RSSI 大于 -70 时 ok=1。",
evidence="信标放在 0.5 米内出现 ok=1。拿到教室外或关机后下一次扫描 ok=0。其他手机名称不出现在数据行里。",
handoff="@G 行 item=beacon，val 为 RSSI。名称不匹配的设备不输出。",
pitfalls=["扫描窗口太短，偶尔漏报。本课用 3 秒，并允许再扫一次。", "把 RSSI 说成距离的米数。", "教室里同名信标不止一只。工单记录用的是哪一只。"],
explain="""BLEScan 在 3 秒内收集广播。程序不保存全部设备，只找名称完全等于 lab-fixture 的那一只。找到以后看 RSSI。教室初始值是大于 -70 认为在工位附近。这个数要在本教室用尺子量一次再写入工单，因为隔墙会变。

没找到则输出 val=0、ok=0，表示这次扫描没有近距工装。不要输出其他设备的名称，避免把无关设备写进教学记录。

RSSI 不是米。讲解时在板书上写：本课只做近与远的教学划分。""",
code=r'''#include <BLEDevice.h>
#include <BLEUtils.h>
#include <BLEScan.h>

void setup() {
  Serial.begin(115200);
  BLEDevice::init("");
}

void loop() {
  BLEScan *scan = BLEDevice::getScan();
  scan->setActiveScan(true);
  BLEScanResults results = scan->start(3, false);
  int best = -200;
  bool found = false;
  for (int i = 0; i < results.getCount(); i++) {
    BLEAdvertisedDevice d = results.getDevice(i);
    if (d.haveName() && String(d.getName().c_str()) == "lab-fixture") {
      found = true;
      if (d.getRSSI() > best) best = d.getRSSI();
    }
  }
  scan->clearResults();
  int ok = (found && best > -70) ? 1 : 0;
  Serial.print("@G,id=G01,item=beacon,val=");
  Serial.print(found ? best : 0);
  Serial.print(",unit=rssi,ok=");
  Serial.println(ok);
  delay(2000);
}
''')
