# -*- coding: utf-8 -*-
"""端侧 24 个项目。主控 Arduino Uno。完整代码由本文件拼出。"""

def emit_block():
    return r'''const char STATION[] = "U01";

void emitNum(const char *item, float val, const char *unit, int ok) {
  Serial.print(F("@E,id="));
  Serial.print(STATION);
  Serial.print(F(",item="));
  Serial.print(item);
  Serial.print(F(",val="));
  Serial.print(val, 1);
  Serial.print(F(",unit="));
  Serial.print(unit);
  Serial.print(F(",ok="));
  Serial.println(ok);
}

void emitText(const char *item, const char *val, const char *unit, int ok) {
  Serial.print(F("@E,id="));
  Serial.print(STATION);
  Serial.print(F(",item="));
  Serial.print(item);
  Serial.print(F(",val="));
  Serial.print(val);
  Serial.print(F(",unit="));
  Serial.print(unit);
  Serial.print(F(",ok="));
  Serial.println(ok);
}
'''


def sketch(includes, globals_code, setup_extra, loop_body):
    inc = (includes.strip() + "\n\n") if includes.strip() else ""
    return inc + emit_block() + "\n" + globals_code.strip() + "\n\nvoid setup() {\n  Serial.begin(9600);\n" + setup_extra.rstrip() + "\n}\n\nvoid loop() {\n" + loop_body.strip("\n") + "\n}\n"


PREP_UNO = "安装 Arduino IDE，开发板选择 Arduino Uno，端口选到本机。学生把代码中的 U01 改成自己的工位号。本课不接入市电。"

END = []

def add(**k):
    k.setdefault("layer", "端侧")
    k.setdefault("mcu", "Arduino Uno")
    k.setdefault("hours", 4)
    k.setdefault("lang", "cpp")
    k.setdefault("course", "《嵌入式应用技术》")
    END.append(k)

add(
id="端01", title="工位按键计数与去抖", semester="1", must=True,
domain="物联网嵌入式技术", support="专业核心课的端侧项目主线；专业基础里的数字输入为本课做准备",
item="count",
scene="装配测试员每完成一台产品就按一次确认键。机械按键会抖动，一台会被记成两台。本课只在稳定后的下降沿加一，并把计数值打成教学数据行。",
quality="工单上的次数必须来自串口原文，不按感觉补数。",
knowledge="上拉输入、下降沿、软件去抖。内部上拉时，按下为低电平。",
skill="能完成按键去抖计数，并连续输出 10 条格式正确的数据行。",
prep=PREP_UNO + "无需额外库。",
parts="Arduino Uno、按键一只、杜邦线。LED 用板载 D13。",
wiring="按键接 D2 与 GND。使用 INPUT_PULLUP，不另接上拉电阻。",
point="只在上一次为高、这一次为低，并且距离上次有效按键超过 30 毫秒时，计数加一。",
evidence="连续按 10 次，串口出现 10 条 item=count 的数据行，val 从 1.0 递增到 10.0，中间不跳号。",
handoff="边侧以后只读取 @E 行中的 val，不重新数按键。本课先在端侧把行打正确。",
pitfalls=["按键另一端误接到 5V，同时开了内部上拉，读数会乱。本课按键只接 GND。", "delay(300) 写在判断外面会把整机拖慢。去抖时间只用于忽略抖动，不用于拖延整个 loop。", "串口监视器波特率必须是 9600。"],
explain="""确认键接在 D2，程序打开内部上拉，所以没按下时读到高电平，按下时被拉到低电平。loop 里同时记住上一次的电平和这次的电平。只有从高变到低，才可能是一次新的按下。

机械触点在这一下里还会通断几次。lastMs 记下上次已经认可的时间，30 毫秒以内的再次下降沿直接丢掉。这个时间是教室初始值，工单上可以改成 20 或 50，再各记 10 次，看还会不会跳号。

认可之后 count 加一，D13 随奇偶翻转，方便不看串口也能核对。emitNum 把工位号、item=count、数值、单位和 ok 打成一行。ok 在本课里只要计数成功就是 1。边侧以后不看教师的口头说明，只认这一行。""",
code=sketch("", """
const int BTN = 2;
const int LED = 13;
unsigned long count = 0;
int lastLevel = HIGH;
unsigned long lastMs = 0;
""", """
  pinMode(BTN, INPUT_PULLUP);
  pinMode(LED, OUTPUT);
  Serial.println(F("ready count"));
""", """
  int now = digitalRead(BTN);
  unsigned long ms = millis();
  if (lastLevel == HIGH && now == LOW && ms - lastMs > 30) {
    count++;
    lastMs = ms;
    digitalWrite(LED, count % 2);
    emitNum("count", count, "times", 1);
  }
  lastLevel = now;
"""))

add(
id="端02", title="工位照度分档", semester="1", must=True,
domain="传感器应用技术", support="数据采集与处理方向的端侧入口",
item="lux",
scene="装配工位要判断台面是过暗、可用还是过亮。本课不把光敏电阻的原始值当成勒克斯，只做分档，并把原始值和档位一起留下。",
quality="档位和原始值一起记录。原始值与现场明暗相反时，先改接线，不改数据。",
knowledge="分压、模拟量 0 到 1023、阈值比较。光敏电阻阻值随光照变小。",
skill="能按工单上的两道阈值把照度分成三档，并说明接线方向对读数的影响。",
prep=PREP_UNO + "无需额外库。阈值 DARK_MAX 和 BRIGHT_MIN 先用教室初始值，再用标准件改工单。",
parts="Arduino Uno、光敏电阻、10k 电阻、杜邦线。",
wiring="5V 接光敏电阻，光敏电阻另一端接 A0，A0 再经 10k 电阻接 GND。越亮，A0 读数越大。若现象相反，说明元件位置接反，对调光敏电阻和 10k 后再测。",
point="先读原始值，再用两道阈值分档。档位用 0 暗、1 可用、2 过亮写入 val，原始值另打一行便于核对。",
evidence="遮住、正常台面、手电近距离各记若干次，三档都能出现，且同一档的原始值不跨过工单阈值。",
handoff="交给边侧的是 item=lux 的档位值。原始值留在端侧工单，不作为勒克斯上传。",
pitfalls=["把原始值直接写成勒克斯。本传感器没有标定到勒克斯。", "阈值写死在程序里却不抄到工单，下一班无法复核。", "A0 悬空会乱跳。分压电阻必须接上。"],
explain="""光敏电阻和 10k 组成分压。本接线规定越亮 A0 越大，程序只承认这个方向。若学生接反，读数会随光照下降，应改线，而不是把判断符号改反后再将错就错。

DARK_MAX 取 300、BRIGHT_MIN 取 700，只是教室初始值。教师用本班的台面和遮光罩各读 10 次，把两道界线填进工单，学生再改程序里的常数。这样阈值有来源，不是随手写的。

val 只放档位 0、1、2，单位写成 band。原始值用普通串口行打出，供端侧复核。边侧不接收没有 @E 前缀的行。ok 在档位为 1 时记 1，过暗或过亮记 0，表示这台工位照明不适合继续点检。""",
code=sketch("", """
const int LDR = A0;
const int DARK_MAX = 300;
const int BRIGHT_MIN = 700;
""", "", """
  int raw = analogRead(LDR);
  int band = 1;
  if (raw <= DARK_MAX) band = 0;
  else if (raw >= BRIGHT_MIN) band = 2;
  Serial.print(F("raw="));
  Serial.println(raw);
  emitNum("lux", band, "band", band == 1 ? 1 : 0);
  delay(400);
"""))

add(
id="端03", title="装配区温湿度采集", semester="1", must=True,
domain="传感器应用技术", support="数据采集与处理方向",
item="temp",
scene="消费电子装配区要留下温度和湿度。温度过高或湿度过高时，本工位先在本地给出不合格标记。本课一次读出两个量，分两行输出。",
quality="读失败就记失败，不用上一次的旧值冒充这一次。",
knowledge="单总线数字传感器、校验失败时的空读、摄氏度与相对湿度。",
skill="能安装 DHT 库，判断读数是否有效，并按教学范围给出 ok。",
prep=PREP_UNO + "库管理器安装 DHT sensor library（Adafruit）和 Adafruit Unified Sensor。",
parts="Arduino Uno、DHT11、10k 上拉电阻、杜邦线。",
wiring="DHT11 的 VCC 接 5V，GND 接 GND，DATA 接 D2。DATA 与 VCC 之间接 10k 上拉。模块如果板载上拉，就不要再接一只。",
point="readTemperature 和 readHumidity 返回非数字时，本轮判失败并输出 ok=0，不沿用旧值。",
evidence="正常环境连续 10 行温度有效。拔掉 DATA 后应出现 ok=0，而不是停在旧温度上。",
handoff="温度行 item=temp，湿度另起一行 item=hum。边侧按 item 分开缓存。",
pitfalls=["两次读取间隔小于 2 秒，DHT11 会频繁失败。", "把 DHT22 的程序类型写成 DHT11，读数会错。本课模块是 DHT11。", "失败时继续打印上一次的 t，工单就会假合格。"],
explain="""DHT11 的数据脚接 D2，类型必须写 DHT11。库负责单总线时序和校验，课堂上不自己重写时序，但要知道校验失败时库会给出非数字。

isnan 为真就是这一次没有可信数据。程序进入失败分支，emitNum 仍输出一行，val 记 0、ok 记 0，教师能从记录里看出是没采到，而不是温度为 0 度。合格分支才把温度和湿度分两行打出。

温度教室初始范围是 15 到 35 摄氏度，湿度是 30% 到 70%。这不是产线规格，只用来练习 ok 怎么由范围得来。范围写进工单。delay(2000) 是这只传感器的读取节拍，不能删掉。""",
code=sketch("#include <DHT.h>", """
#define DHTPIN 2
#define DHTTYPE DHT11
DHT dht(DHTPIN, DHTTYPE);
""", """
  dht.begin();
""", """
  float h = dht.readHumidity();
  float t = dht.readTemperature();
  if (isnan(h) || isnan(t)) {
    emitNum("temp", 0, "C", 0);
    delay(2000);
    return;
  }
  int okT = (t >= 15.0 && t <= 35.0) ? 1 : 0;
  int okH = (h >= 30.0 && h <= 70.0) ? 1 : 0;
  emitNum("temp", t, "C", okT);
  emitNum("hum", h, "pct", okH);
  delay(2000);
"""))

add(
id="端04", title="喇叭单体声压峰值", semester="1", must=True,
domain="传感器应用技术", support="数据采集与处理方向；消费电子声学点检的端侧部分",
item="peak",
scene="喇叭单体在固定距离上播放一段教学音频。本课只取 50 毫秒窗口里的峰值，用来区分有声和无声，不计算声压级，也不替代声学实验室。",
quality="无声时不得把底噪写成“已检测到声音”。饱和时要记不合格，说明话筒距离不合适。",
knowledge="模拟采样、窗口峰值、底噪与饱和。峰值不是分贝。",
skill="能在固定时间窗内取最大值，并按无声、可用、饱和三档给出 ok。",
prep=PREP_UNO + "无需额外库。教学音源用手机播放固定提示音，距离在工单上写明。",
parts="Arduino Uno、模拟声音传感器（AO 输出）、杜邦线。",
wiring="模块 VCC 接 5V，GND 接 GND，AO 接 A0。DO 本课不用。",
point="在 50 毫秒内反复 analogRead，只保留最大的一次，作为这一窗的峰值。",
evidence="静音、正常提示音、话筒贴住喇叭各 10 窗。静音 ok=0，正常 ok=1，贴住导致峰值顶到上限时 ok=0。",
handoff="交给边侧的是每窗一个峰值 item=peak，不是波形。波形数据量大，不属于端侧上行内容。",
pitfalls=["只读一次 analogRead 就当峰值，会漏掉窗口里的高点。", "把 0 到 1023 的原始值写成 dB。", "循环里写 delay，窗口长度就不再是 50 毫秒。"],
explain="""声音传感器的 AO 是随声压变化的模拟电压。程序用 millis 圈住 50 毫秒，这段时间里不做 delay，只不断采样，留下最大值。窗口结束才输出一行。

教室初始判断：峰值低于 80 视为无声，高于 1000 视为贴得太近、读数饱和，两者 ok 都是 0。80 到 1000 之间 ok 为 1。这三个数要经过本班话筒试一次后写入工单，再改程序。

边侧若要做短时能量，应自己采样，不把本课这一行误当成波形。本行的用途是工位先判断“这一下有没有有效声音”。""",
code=sketch("", """
const int MIC = A0;
const int NOISE_MAX = 80;
const int SAT_MIN = 1000;

int windowPeak() {
  int peak = 0;
  unsigned long start = millis();
  while (millis() - start < 50) {
    int v = analogRead(MIC);
    if (v > peak) peak = v;
  }
  return peak;
}
""", "", """
  int peak = windowPeak();
  int ok = (peak > NOISE_MAX && peak < SAT_MIN) ? 1 : 0;
  emitNum("peak", peak, "raw", ok);
  delay(150);
"""))

add(
id="端05", title="旋钮行程两点标定", semester="1", must=True,
domain="物联网设备装调与维护", support="专业核心课端侧；装调时的零点和满量程",
item="span",
scene="音量旋钮类零件要确认机械行程。学生先把旋钮拧到起点并按确认，再拧到终点并按确认，之后程序才把当前位置折算成 0 到 100 的行程百分比。",
quality="没有完成两点确认，不得输出合格行程。确认值写进工单，不能只留在内存里口头说已经标定。",
knowledge="电位器分压、map 线性映射、量程端点。未标定时没有百分比。",
skill="能采集机械起点和终点，并把中间位置映射到 0 到 100。",
prep=PREP_UNO + "无需额外库。",
parts="Arduino Uno、10k 电位器、按键两只。",
wiring="电位器两端接 5V 和 GND，中间抽头接 A0。起点键接 D2 与 GND，终点键接 D3 与 GND，均使用内部上拉。",
point="D2 记录当前原始值为起点，D3 记录终点。终点必须比起点至少大 20，否则认为行程没有分开。",
evidence="完成两点确认后，拧到约一半，val 落在 40 到 60。未按键前不得出现 ok=1。",
handoff="上行 item=span，单位 pct。起点和终点的原始值抄在工单上，不上传。",
pitfalls=["map 的起点大于终点，百分比会反。程序要求 rawHi 比 rawLo 大 20。", "按键没去抖导致端点被连记几次。本课用 delay(200) 只放在按键分支里。", "把电位器当成立即可用的角度传感器。没有两点确认就没有本课的百分比。"],
explain="""电位器的原始值取决于安装角度，不同工装的起点不一样，所以程序不允许使用固定的 0 和 1023 当作机械端点。学生把旋钮拧到真正的起点，按 D2，程序记下 rawLo；拧到终点，按 D3，记下 rawHi。

两个端点拉开 20 以上，才认为标定完成。map 把当前原始值从这段区间折到 0 到 100，constrain 防止轻微超出。ok 的教室初始条件是行程落在 10 到 90，用来确认旋钮没有顶死在两端。这个范围写在工单上。

没标定完成时，程序只打印提示，不调用 emitNum，因此边侧不会收到半成品数据。""",
code=sketch("", """
const int POT = A0;
const int BTN_LO = 2;
const int BTN_HI = 3;
int rawLo = 0;
int rawHi = 1023;
bool gotLo = false;
bool gotHi = false;
""", """
  pinMode(BTN_LO, INPUT_PULLUP);
  pinMode(BTN_HI, INPUT_PULLUP);
""", """
  int raw = analogRead(POT);
  if (digitalRead(BTN_LO) == LOW) {
    rawLo = raw;
    gotLo = true;
    Serial.print(F("lo="));
    Serial.println(rawLo);
    delay(200);
  }
  if (digitalRead(BTN_HI) == LOW) {
    rawHi = raw;
    gotHi = true;
    Serial.print(F("hi="));
    Serial.println(rawHi);
    delay(200);
  }
  if (!(gotLo && gotHi && rawHi > rawLo + 20)) {
    Serial.println(F("wait for two end points"));
    delay(100);
    return;
  }
  int span = constrain(map(raw, rawLo, rawHi, 0, 100), 0, 100);
  int ok = (span >= 10 && span <= 90) ? 1 : 0;
  emitNum("span", span, "pct", ok);
  delay(200);
"""))

add(
id="端06", title="外壳间隙超声波测距", semester="1", must=True,
domain="传感器应用技术", support="物联网设备装调与维护方向的端侧测量",
item="dist",
scene="外壳扣合后，用超声波看安装间隙是否落在教学区间里。单次测距会跳，本课取 5 次有效值的中值再输出。",
quality="超时的 0 微秒不得算作 0 厘米。无效次数要能从记录里看出来。",
knowledge="触发脉冲、回响时间、声速粗算厘米、中值。pulseIn 超时要单独处理。",
skill="能发出 10 微秒触发脉冲，把回响时间换成厘米，并对 5 次结果取中值。",
prep=PREP_UNO + "无需额外库。测量面尽量正对平整外壳，斜射会偏大。",
parts="Arduino Uno、HC-SR04、杜邦线。",
wiring="VCC 接 5V，GND 接 GND，Trig 接 D9，Echo 接 D10。",
point="Trig 先低再高 10 微秒。pulseIn 最长等 30 毫秒，返回 0 表示这次无效。",
evidence="对 5 厘米、10 厘米两块教学垫块各测 10 次，中值与垫块相差在工单允许的 2 厘米以内。用手挡住时应出现无效或明显变小，不能长期停在旧值。",
handoff="上行一行 item=dist，单位 cm，val 是中值。5 次原始值留在端侧串口，供装调复核。",
pitfalls=["Echo 直接接在 3.3V 主控上会损坏芯片。本课主控是 Uno，Echo 是 5V，问题不大；接到 ESP32 前必须分压。", "把超时当成 0 厘米，间隙会被判成合格或异常顶死。", "中值没有先排序。"],
explain="""HC-SR04 要先给 Trig 一个 10 微秒高脉冲，模块才开始测量。Echo 高电平维持的时间就是往返时间。程序用 pulseIn 测量这段时间，上限 30 毫秒，避免对面没有物体时一直等待。返回 0 就记成无效，不参与中值。

厘米的教室算法是微秒除以 58，这是声速的粗算，工单上要写明“教学估算，不是计量检定”。连续取 5 次有效值，冒泡排序后取中间一个，避开偶然的跳点。有效次数不足 5 次就输出 ok=0。

合格区间的教室初始值是 4 到 12 厘米，对应教学垫块，不是某个产品的图纸公差。教师更换垫块时同步改 MIN_CM 和 MAX_CM，并写上工单。""",
code=sketch("", """
const int TRIG = 9;
const int ECHO = 10;
const float MIN_CM = 4.0;
const float MAX_CM = 12.0;

long readCm() {
  digitalWrite(TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);
  unsigned long us = pulseIn(ECHO, HIGH, 30000);
  if (us == 0) return -1;
  return (long)(us / 58);
}

long median5(long *a) {
  for (int i = 0; i < 4; i++) {
    for (int j = 0; j < 4 - i; j++) {
      if (a[j] > a[j + 1]) {
        long t = a[j];
        a[j] = a[j + 1];
        a[j + 1] = t;
      }
    }
  }
  return a[2];
}
""", """
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
""", """
  long vals[5];
  int n = 0;
  for (int i = 0; i < 5; i++) {
    long cm = readCm();
    Serial.println(cm);
    if (cm > 0 && n < 5) vals[n++] = cm;
    delay(60);
  }
  if (n < 5) {
    emitNum("dist", 0, "cm", 0);
    return;
  }
  long mid = median5(vals);
  int ok = (mid >= MIN_CM && mid <= MAX_CM) ? 1 : 0;
  emitNum("dist", mid, "cm", ok);
"""))

add(
id="端07", title="传送到位红外检测", semester="1", must=True,
domain="传感器应用技术", support="专业核心课端侧；只在状态变化时输出",
item="arrive",
scene="小型传送到位检测：产品进入光电对射或红外避障的范围，算到位；离开后再算下一次。电平没变化时不重复输出，避免边侧把一条静止记录当成许多台。",
quality="模块极性以工单为准。极性没确认之前，不把 ok 交给下一层。",
knowledge="数字量传感器、电平有效极性、状态变化沿。",
skill="能只在到位和离开的变化时刻各输出一行。",
prep=PREP_UNO + "无需额外库。先用一张纸确认模块是遮挡时输出低电平还是高电平。",
parts="Arduino Uno、红外避障或光电开关模块、杜邦线。",
wiring="VCC 接 5V，GND 接 GND，OUT 接 D2。",
point="用 ACTIVE_LOW 表示“低电平代表到位”。只有当前判断与上一次不同才 emit。",
evidence="产品模型放入、拿开各 5 次，串口应各有对应变化行，静止时不再刷屏。",
handoff="item=arrive，到位 val=1，离开 val=0。边侧用变化行做节拍，不按行数直接当产量，产量仍以端01的确认键为准。",
pitfalls=["不同模块极性相反。必须先做一次纸片试验再改 ACTIVE_LOW。", "loop 里每次都输出，边侧会把静止工位记成高速来料。", "传感器靠太近，外壳未到就已触发。距离写进工单。"],
explain="""到位传感器只回答“现在有没有挡住”。产量不能靠它每秒刷多少行来数，所以程序保存 lastPresent。这一轮的判断和上一轮相同，就什么都不发送。

ACTIVE_LOW 为 true 时，D2 读到低电平才算到位。纸片试验若发现挡住时是高电平，学生把这个常数改成 false，并在工单写明模块型号和极性。不写极性，这组 ok 不能交给边侧。

到达时 val=1、ok=1；离开时 val=0、ok=1，表示“离开这件事也被正确看到”。传感器故障不在本课里用 ok=0 覆盖，避免和“离开”混在一起。""",
code=sketch("", """
const int OUT_PIN = 2;
const bool ACTIVE_LOW = true;
int lastPresent = -1;

int presentNow() {
  int level = digitalRead(OUT_PIN);
  if (ACTIVE_LOW) return level == LOW ? 1 : 0;
  return level == HIGH ? 1 : 0;
}
""", """
  pinMode(OUT_PIN, INPUT);
""", """
  int present = presentNow();
  if (present != lastPresent) {
    emitNum("arrive", present, "state", 1);
    lastPresent = present;
  }
  delay(20);
"""))

add(
id="端08", title="工位有人感应与停机提示", semester="1", must=True,
domain="物联网设备装调与维护", support="专业核心课端侧；安全相关的本地联锁提示",
item="person",
scene="老化或点检工位旁边有人进入时，本地指示灯亮，并在一段锁定时间内只报一次。人离开且锁定时间结束后才允许下一次报告。本课只做提示，不驱动任何运动机构。",
quality="锁定时间内重复挥手不得记成多个人。灯的状态要和数据行一致。",
knowledge="热释电传感器需要预热和锁定时间，不能当成瞬时开关。",
skill="能读取 HC-SR501，并在锁定时间内屏蔽重复触发。",
prep=PREP_UNO + "无需额外库。上电后先静置约 30 秒再开始记录，这段预热写进工单。",
parts="Arduino Uno、HC-SR501、LED、220 欧电阻。",
wiring="SR501 的 VCC 接 5V，GND 接 GND，OUT 接 D2。LED 正极经 220 欧接 D13 的位置改为接 D8，负极接 GND。若 D13 已被占用就用 D8。",
point="检测到高电平且已经过了锁定时间，才输出有人。锁定时间教室初始值 3 秒。",
evidence="预热结束后，进入一次只产生一行 val=1。3 秒内挥手不再产生新行。超时后再次进入才有第二行。",
handoff="item=person，val=1 表示一次有效进入。边侧不得把本行当成产量。",
pitfalls=["刚上电就记数，预热阶段会误报。", "锁定时间设成 0，传感器自身的重复脉冲会变成多个人。", "用本传感器直接切断电机。本课只点灯和发数据。"],
explain="""HC-SR501 检测到人体红外变化时 OUT 为高。它内部还有封锁时间，课堂程序再加一层 3 秒锁定，保证一次进入只形成一条教学记录。锁定用 millis 比较，不用 delay 把整个程序停住，灯可以保持到锁定结束。

上电提示行不是 @E 数据。学生工单要写上开始记录的时刻，避免把预热误报抄进去。ok 在有效进入时为 1。

这只传感器不能代替安全光幕，也不能在本课里切断设备电源。它只给工位一个“有人靠近”的教学信号。真正的停机逻辑不在端侧这一课里展开。""",
code=sketch("", """
const int PIR = 2;
const int LED = 8;
const unsigned long LOCK_MS = 3000;
unsigned long lastReport = 0;
""", """
  pinMode(PIR, INPUT);
  pinMode(LED, OUTPUT);
  Serial.println(F("wait 30s for sensor"));
""", """
  unsigned long ms = millis();
  if (digitalRead(PIR) == HIGH && ms - lastReport > LOCK_MS) {
    lastReport = ms;
    digitalWrite(LED, HIGH);
    emitNum("person", 1, "event", 1);
  }
  if (ms - lastReport > LOCK_MS) digitalWrite(LED, LOW);
  delay(50);
"""))

add(
id="端09", title="三色灯状态机", semester="1", must=False,
domain="物联网嵌入式技术", support="专业核心课端侧的本地状态指示",
item="lamp",
scene="工位用黄灯表示待测，绿灯表示本台通过，红灯表示本台不通过，蜂鸣器只在不合格时短响。三个状态用状态机切换，避免多层 if 互相覆盖。",
quality="灯的颜色必须和数据行里的状态编号一致，不能绿灯亮着却报不合格。",
knowledge="有限状态、同一时刻只有一个状态、输出由状态决定而不是由按键直接决定。",
skill="能用两个按键切换待测、通过、不通过，并让灯和蜂鸣器只反映当前状态。",
prep=PREP_UNO + "无需额外库。tone 使用 D8，不要和本课以外的舵机库同时占用定时器，本课不使用舵机。",
parts="Arduino Uno、LED 三只、220 欧电阻三只、有源或无源蜂鸣器。本代码按无源蜂鸣器使用 tone。",
wiring="黄灯 D3、绿灯 D4、红灯 D5，均串 220 欧到 GND。通过键 D6 到 GND，不通过键 D7 到 GND，内部上拉。蜂鸣器正极 D8，负极 GND。",
point="按键只负责提出新状态，灯和声音统一在 apply 函数里按状态刷新。",
evidence="三种状态各进入一次，灯色正确，只有不通过时蜂鸣器响，串口状态值为 0、1、2 各至少一行。",
handoff="item=lamp，val 0 待测、1 通过、2 不通过。边侧只显示，不在本课里重新判断产品。",
pitfalls=["每个按键分支里各自 digitalWrite，后写的分支会把灯盖掉。", "有源蜂鸣器再用 tone，声音会异常。模块类型写进工单。", "按键抖动导致状态连跳。按键分支里有短延时。"],
explain="""三个状态分别是待测、通过和不通过。按键处理只修改变量 st，不直接操作某一盏灯。无论状态从哪来，都调用同一次刷新：先把三盏灯关掉，再打开当前状态对应的那一盏。这样不可能两盏灯因为分支顺序同时被点亮。

不通过时才 tone(800, 200)。通过和待测时 noTone。数据行的 val 用状态编号，ok 只有通过才是 1。待测和不通过都不是“本台通过”。

这是本地人机提示，不是最终质检结论。最终结论要能回到测量数据，不能只靠一盏绿灯。""",
code=sketch("", """
const int YEL = 3, GRN = 4, RED = 5, BTN_OK = 6, BTN_NG = 7, BUZ = 8;
enum State { WAITING = 0, PASS = 1, FAIL = 2 };
State st = WAITING;

void applyState() {
  digitalWrite(YEL, LOW);
  digitalWrite(GRN, LOW);
  digitalWrite(RED, LOW);
  noTone(BUZ);
  if (st == WAITING) digitalWrite(YEL, HIGH);
  if (st == PASS) digitalWrite(GRN, HIGH);
  if (st == FAIL) {
    digitalWrite(RED, HIGH);
    tone(BUZ, 800, 200);
  }
  emitNum("lamp", st, "state", st == PASS ? 1 : 0);
}
""", """
  pinMode(YEL, OUTPUT);
  pinMode(GRN, OUTPUT);
  pinMode(RED, OUTPUT);
  pinMode(BUZ, OUTPUT);
  pinMode(BTN_OK, INPUT_PULLUP);
  pinMode(BTN_NG, INPUT_PULLUP);
  applyState();
""", """
  if (digitalRead(BTN_OK) == LOW) { st = PASS; applyState(); delay(200); }
  else if (digitalRead(BTN_NG) == LOW) { st = FAIL; applyState(); delay(200); }
"""))

add(
id="端10", title="本地工位液晶看板", semester="1", must=False,
domain="物联网嵌入式技术", support="端侧本地显示，边侧看板出现之前先在工位上看见",
item="span",
scene="旋钮行程的结果除了串口，还要给站着操作的人看。1602 液晶显示百分比和合格与否。地址不对时先扫描地址，不更换测量程序。",
quality="屏幕上的数和同一时刻的串口行必须相同。",
knowledge="I2C 地址、液晶的行列、显示缓冲需要清行。",
skill="能驱动 I2C 1602，把行程百分比和 ok 显示在两行内。",
prep=PREP_UNO + "库管理器安装 LiquidCrystal I2C（Frank de Brabander）。地址先试 0x27，不行再试 0x3F。",
parts="Arduino Uno、10k 电位器、I2C 转接的 LCD1602。",
wiring="LCD 的 VCC、GND 接 Uno。SDA 接 A4，SCL 接 A5。电位器接法与端05相同，抽头接 A0。",
point="先完成与端05相同的两点标定，再把同一份 span 写到串口和液晶。液晶第二行先清空再写，避免残字。",
evidence="标定后三个位置的屏幕数值与串口 val 一致，各记入工单一次。",
handoff="上行内容仍是 item=span。液晶只是端侧显示，边侧不读取液晶。",
pitfalls=["地址设错会全不亮或全亮方块，先改地址，不要重写业务。", "第二行残留上一次的字符。", "SDA、SCL 接反。Uno 上 A4 是 SDA，A5 是 SCL。"],
explain="""本课把端05的行程计算放到液晶上。测量部分没有新的合格标准，新的技能点是 I2C 显示。LiquidCrystal_I2C 的地址随机供模块可能是 0x27 或 0x3F，学生改一处常量即可。

setCursor(0, 0) 写第一行百分比，setCursor(0, 1) 前先打印 16 个空格把旧内容盖掉，再回到行首写 OK 或 NG。这样两位数变成一位数时不会留下尾巴。

串口 emitNum 使用和屏幕相同的 span、ok。教师核对时看同一时刻，而不是先看屏幕、过几秒再看串口。""",
code=sketch("""#include <Wire.h>
#include <LiquidCrystal_I2C.h>""", """
LiquidCrystal_I2C lcd(0x27, 16, 2);
const int POT = A0;
const int BTN_LO = 2;
const int BTN_HI = 3;
int rawLo = 0, rawHi = 1023;
bool gotLo = false, gotHi = false;
""", """
  pinMode(BTN_LO, INPUT_PULLUP);
  pinMode(BTN_HI, INPUT_PULLUP);
  lcd.init();
  lcd.backlight();
""", """
  int raw = analogRead(POT);
  if (digitalRead(BTN_LO) == LOW) { rawLo = raw; gotLo = true; delay(200); }
  if (digitalRead(BTN_HI) == LOW) { rawHi = raw; gotHi = true; delay(200); }
  lcd.setCursor(0, 0);
  if (!(gotLo && gotHi && rawHi > rawLo + 20)) {
    lcd.print(F("calibrate knob "));
    delay(100);
    return;
  }
  int span = constrain(map(raw, rawLo, rawHi, 0, 100), 0, 100);
  int ok = (span >= 10 && span <= 90) ? 1 : 0;
  lcd.print(F("span="));
  lcd.print(span);
  lcd.print(F("%   "));
  lcd.setCursor(0, 1);
  lcd.print(ok ? F("OK          ") : F("NG          "));
  emitNum("span", span, "pct", ok);
  delay(200);
"""))

add(
id="端11", title="夹具舵机开合", semester="1", must=False,
domain="物联网设备装调与维护", support="端侧执行机构，只在教学角度内动作",
item="clamp",
scene="小型夹具用舵机开合。角度限制在 30 度和 80 度，并分步转动，避免一下子打到机械尽头。按键在两个角度之间切换。",
quality="不得把角度改到 0 或 180 去“试试最大”。机械极限由教师在工装上设定。",
knowledge="舵机脉宽由 Servo 库产生；Uno 上该库会占用与 9、10 脚相关的定时资源。",
skill="能让舵机在两个教学角度间分步往返，并把当前角度输出为一行数据。",
prep=PREP_UNO + "使用自带的 Servo 库。舵机电源若抖动，改用独立 5V，地与 Uno 共地，信号仍接 D9。",
parts="Arduino Uno、SG90 舵机、按键、独立 5V 电源（电流不足时使用）。",
wiring="信号线接 D9，舵机红线接 5V，棕线接 GND。按键接 D2 与 GND。",
point="目标角度只有 30 和 80。当前角度每次向目标靠近 2 度，而不是一次 write 到位。",
evidence="连续开合 10 次，串口角度只出现向 30 或 80 移动的过程，夹具不撞击端点。",
handoff="item=clamp，val 为当前角度，单位 deg。到位且目标为夹紧 80 度时 ok=1。边侧不直接驱动这只舵机。",
pitfalls=["用 Uno 的 5V 同时带多个舵机，会造成复位。本课一只，仍建议独立供电。", "一次 write(180) 打齿轮。", "本课若再使用 tone，定时器会冲突。本课不用蜂鸣器。"],
explain="""夹具的教学行程事先定成 30 度打开、80 度夹紧。这两个数写在工单上，并和实物限位对照过。程序内部用 cur 保存现在的角度，tgt 保存要去的角度。每次 loop 只移动 2 度，所以学生能看见过程，齿轮也不会被一步命令打到底。

按键只切换目标，不直接 write 一个新角度。输出行始终报告 cur。ok 在已经到达夹紧角时为 1，表示夹具处于夹紧侧，不表示产品合格。

Servo 库在 Uno 上占用定时器。本项目不再使用 tone。若刷新后舵机不动，先查供电和 D9，不要把角度范围放大来排查。""",
code=sketch("#include <Servo.h>", """
Servo arm;
const int SERVO_PIN = 9;
const int BTN = 2;
const int OPEN_ANG = 30;
const int SHUT_ANG = 80;
int cur = OPEN_ANG;
int tgt = OPEN_ANG;
int lastBtn = HIGH;
""", """
  pinMode(BTN, INPUT_PULLUP);
  arm.attach(SERVO_PIN);
  arm.write(cur);
""", """
  int btn = digitalRead(BTN);
  if (lastBtn == HIGH && btn == LOW) {
    tgt = (tgt == OPEN_ANG) ? SHUT_ANG : OPEN_ANG;
    delay(200);
  }
  lastBtn = btn;
  if (cur < tgt) cur += 2;
  if (cur > tgt) cur -= 2;
  arm.write(cur);
  int ok = (cur == SHUT_ANG) ? 1 : 0;
  emitNum("clamp", cur, "deg", ok);
  delay(30);
"""))

add(
id="端12", title="老化架直流上电计时", semester="1", must=False,
domain="物联网设备装调与维护", support="端侧对 5V 小负载的定时上电，不接触市电",
item="power",
scene="教学老化架只给 5V 指示灯或小风扇通电 10 秒，到时必须断开，期间不能再次触发。用来练习“先保证断开、到时必断、过程可记录”。",
quality="上电前继电器处于释放。任何情况下不把市电接入课堂回路。",
knowledge="低电平触发继电器模块的上电默认状态、millis 计时、互锁。",
skill="能让 5V 负载通电达到设定秒数后自动断开，并输出开始和结束两行数据。",
prep=PREP_UNO + "无需额外库。教师课前确认负载是 5V 直流，并在setup 之前检查模块触发极性。",
parts="Arduino Uno、5V 继电器模块、5V LED 灯或小风扇、独立 5V 电源。",
wiring="继电器信号接 D7。模块 VCC 接 Uno 5V 仅用于光耦侧。负载电源独立，经继电器常开触点，不经过 Uno。若模块是低电平吸合，按代码先写 HIGH。",
point="启动时若是低电平吸合模块，必须先把引脚写成释放电平，再 pinMode，避免上电瞬间吸合。",
evidence="触发后约 10 秒负载断电，串口有 val=1 和 val=0 各一行。10 秒内再次按键不会延长。",
handoff="item=power，开始 val=1，结束 val=0。云侧不根据这一行远程合闸。",
pitfalls=["先 pinMode 再写高，低电平模块会闪吸一次。", "把 220V 灯接进触点。本课明确禁止。", "用 delay(10000) 虽然能计时，但按键互锁看不清楚。本课用 millis。"],
explain="""许多继电器模块是低电平吸合。Uno 复位时引脚是输入，模块输入脚可能被自己的电路拉低，触点会抖一下。所以 setup 里先 digitalWrite(RELAY, HIGH)，再 pinMode 成输出。学生要在实物上确认：没按键时负载是灭的。

按下后 onUntil 设成当前时间加 10 秒，并立刻输出 power=1。loop 里只要还没到时，就保持吸合；到时写释放并输出 power=0。到时之前按键被 busy 挡住，不能续时。

10 秒是教室初始值，可在工单上改成 5 秒做一次对照。负载只用 5V。这个项目练的是时序和默认安全状态，不是强电控制。""",
code=sketch("", """
const int BTN = 2;
const int RELAY = 7;
const unsigned long ON_MS = 10000;
unsigned long onUntil = 0;
int lastBtn = HIGH;
bool busy = false;
""", """
  digitalWrite(RELAY, HIGH);
  pinMode(RELAY, OUTPUT);
  pinMode(BTN, INPUT_PULLUP);
  digitalWrite(RELAY, HIGH);
""", """
  unsigned long ms = millis();
  int btn = digitalRead(BTN);
  if (!busy && lastBtn == HIGH && btn == LOW) {
    busy = true;
    onUntil = ms + ON_MS;
    digitalWrite(RELAY, LOW);
    emitNum("power", 1, "state", 1);
    delay(200);
  }
  lastBtn = btn;
  if (busy && ms >= onUntil) {
    digitalWrite(RELAY, HIGH);
    busy = false;
    emitNum("power", 0, "state", 1);
  }
"""))
