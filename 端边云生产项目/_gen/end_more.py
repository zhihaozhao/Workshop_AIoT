# -*- coding: utf-8 -*-
"""端侧后 12 个项目。导入后追加到 END。"""
from end_projects import PREP_UNO, add, sketch

add(
id="端13", title="功放温升监测", semester="2", must=True,
domain="传感器应用技术", support="数据采集与处理方向；端侧主线的后半段",
item="temp",
scene="小功放在教学负载下连续工作，端侧记录相对开机基线的温升。第一笔有效温度作为基线，随后每笔报告当前温度。超过教室初始温升则 ok 为 0。",
quality="传感器掉线必须记为失败，不能把掉线值当成低温。基线取自本轮上电后的第一笔有效值，并抄到工单。",
knowledge="数字温度传感器的掉线返回值、基线、温升等于当前值减去基线。",
skill="能读取 DS18B20，保存基线，并判断温升是否超过教学限值。",
prep=PREP_UNO + "库管理器安装 OneWire 和 DallasTemperature。",
parts="Arduino Uno、DS18B20、4.7k 上拉电阻。",
wiring="传感器 GND 接 GND，VCC 接 5V，DQ 接 D2。DQ 与 5V 之间接 4.7k。不要使用寄生供电。",
point="DEVICE_DISCONNECTED_C 表示本笔无效。第一笔有效温度写入 base，以后用 t-base 与 RISE_MAX 比较。",
evidence="上电第 1 分钟内连续 10 笔有效。拔掉 DQ 后出现 ok=0。用手捂住传感器，温升超过 8 度时 ok 变为 0。",
handoff="上行 item=temp，val 是当前摄氏温度。温升的基线留在工单，不另造 item。边侧若要算温升，需自己保存第一笔。",
pitfalls=["未接 4.7k 上拉，读数时有时无。", "把 -127 左右的掉线值当温度上传。", "基线取了预热前的异常第一笔。工单要求连续两笔接近再开始，本程序用第一笔有效值，并让学生在工单注明。"],
explain="""DS18B20 接在 D2，库在 requestTemperatures 之后按索引读第 0 只。返回值若等于掉线常数，说明这一笔不能用，程序输出 ok=0 并结束本轮。

baseReady 为假时，把这一笔有效温度当作基线，同时仍然输出，ok 先按“温升为 0、温度低于 45 度”计算。之后每笔用当前温度减基线。RISE_MAX 的教室初始值是 8 度，45 度是绝对温度的教室上限。两个数都要抄到工单，更换传感器位置时重测基线，需要复位 Uno。

这只传感器测的是管壳或散热片附近的教学温度，不是功放内部结温。讲解时把这句话写上板书，避免学生把读数说成器件内部温度。""",
code=sketch("""#include <OneWire.h>
#include <DallasTemperature.h>""", """
OneWire oneWire(2);
DallasTemperature sensors(&oneWire);
float base = 0;
bool baseReady = false;
const float RISE_MAX = 8.0;
const float ABS_MAX = 45.0;
""", """
  sensors.begin();
""", """
  sensors.requestTemperatures();
  float t = sensors.getTempCByIndex(0);
  if (t == DEVICE_DISCONNECTED_C) {
    emitNum("temp", 0, "C", 0);
    delay(1000);
    return;
  }
  if (!baseReady) {
    base = t;
    baseReady = true;
    Serial.print(F("base="));
    Serial.println(base, 1);
  }
  float rise = t - base;
  int ok = (rise <= RISE_MAX && t < ABS_MAX) ? 1 : 0;
  emitNum("temp", t, "C", ok);
  delay(1000);
"""))

add(
id="端14", title="外壳颜色分拣", semester="2", must=False,
domain="传感器应用技术", support="端侧主线的选做项目，服务装配分拣",
item="color",
scene="外壳只有教学用的红壳和其他壳。颜色传感器在固定距离、固定补光下读取红、绿、蓝三路脉冲数，红光占比高则判为红壳。不在阳光直射下比较。",
quality="三路计数和判定一起记录。补光变化后要重填比例阈值，不沿用上一组环境的数。",
knowledge="颜色传感器通过不同滤光后的脉冲频率反映光强，占比才能减弱距离的影响。",
skill="能切换红绿蓝滤光，在 100 毫秒内计脉冲，并计算红色占比。",
prep=PREP_UNO + "无需额外库。补光用固定台灯，距离写进工单。",
parts="Arduino Uno、TCS3200 模块、固定台灯。",
wiring="VCC 接 5V，GND 接 GND。S0 接 D4，S1 接 D5，S2 接 D6，S3 接 D7，OUT 接 D8。",
point="S0 高、S1 低选择约 20% 频率输出。S2、S3 切换滤光。100 毫秒内数上升沿。",
evidence="红壳和浅色壳各 10 次。红壳 ok=1，浅色壳 ok=0。每次工单记下三路脉冲数。",
handoff="上行 item=color，红壳 val=1，其他 val=0。三路原始计数留在端侧串口。",
pitfalls=["用手电晃动补光，占比会漂。", "只看红色脉冲的绝对值，距离一变就失效。", "OUT 脚接错，计数永远是 0，仍可能被算成占比。程序在总数为 0 时 ok=0。"],
explain="""TCS3200 的 OUT 频率随当前滤光后的光强变化。程序不把频率当成波长，只在同样的 100 毫秒里数上升沿，得到红、绿、蓝三个数。红色占比等于红路除以三路之和。总数为 0 说明没读到脉冲，直接不合格。

RED_RATIO 的教室初始值是 0.45，并且要求红路同时大于绿路和蓝路，减少“整体都很亮”被当成红色。这个比例必须在本班的台灯和距离下用红壳试出来，写进工单后再改程序。

val 只表示是不是红壳。边侧不做第二次颜色判断，避免两层阈值不一样。""",
code=sketch("", """
const int S0 = 4, S1 = 5, S2 = 6, S3 = 7, OUTPIN = 8;
const float RED_RATIO = 0.45;

void setFilter(int s2, int s3) {
  digitalWrite(S2, s2);
  digitalWrite(S3, s3);
  delay(20);
}

unsigned long countPulses() {
  unsigned long n = 0;
  unsigned long start = millis();
  int last = digitalRead(OUTPIN);
  while (millis() - start < 100) {
    int now = digitalRead(OUTPIN);
    if (last == LOW && now == HIGH) n++;
    last = now;
  }
  return n;
}
""", """
  pinMode(S0, OUTPUT);
  pinMode(S1, OUTPUT);
  pinMode(S2, OUTPUT);
  pinMode(S3, OUTPUT);
  pinMode(OUTPIN, INPUT);
  digitalWrite(S0, HIGH);
  digitalWrite(S1, LOW);
""", """
  setFilter(LOW, LOW);
  unsigned long r = countPulses();
  setFilter(HIGH, HIGH);
  unsigned long g = countPulses();
  setFilter(LOW, HIGH);
  unsigned long b = countPulses();
  unsigned long sum = r + g + b;
  Serial.print(F("r=")); Serial.print(r);
  Serial.print(F(",g=")); Serial.print(g);
  Serial.print(F(",b=")); Serial.println(b);
  int isRed = 0;
  if (sum > 0) {
    float ratio = (float)r / (float)sum;
    if (ratio >= RED_RATIO && r > g && r > b) isRed = 1;
  }
  emitNum("color", isRed, "class", isRed);
  delay(200);
"""))

add(
id="端15", title="按键手感力度", semester="2", must=False,
domain="传感器应用技术", support="数据采集与处理方向的端侧选做",
item="force",
scene="薄膜压力传感器放在教学按键下面，观察按下过程的相对力度。读数没有标定成牛顿，只比较同一只传感器的原始值。取 8 次平均，减小抖动。",
quality="不把原始值说成克力或牛顿。平均之前的 8 个数若需要复核，打开串口里的 raw 行。",
knowledge="分压采样、滑动窗口之前的简单平均、相对测量。",
skill="能对压力采样做 8 点平均，并按教学区间判断是否压到。",
prep=PREP_UNO + "无需额外库。",
parts="Arduino Uno、FSR 薄膜压力传感器、10k 电阻。",
wiring="5V 接 FSR，FSR 另一端接 A0，A0 经 10k 接 GND。压力越大，A0 越大。",
point="连续采 8 次求平均。平均落在工单区间内 ok=1。区间外包括没按下和压得过重。",
evidence="不按、正常按下、用力压各 10 次。只有正常按下 ok=1。",
handoff="上行 item=force，val 为平均值，单位 raw。边侧不再换算单位。",
pitfalls=["传感器折弯会有静压力。安装要平贴。", "平均的除数不是 8，刻度就变了。", "把 raw 写成牛顿。"],
explain="""FSR 和 10k 分压后，压力越大 A0 越高。不同薄膜的曲线不一样，所以本课只在同一只传感器上比较，单位保持 raw。

8 次 analogRead 相加再除以 8.0，得到这一下的平均力度。教室初始区间是 200 到 700：低于 200 视为没按实，高于 700 视为过重。区间由教师用同一只教学按键试压后写入工单。

串口先打 raw 平均前的提示没有逐点列出，学生若要看单次，可把循环里的值临时打印出来，但交给边侧的仍然只有一行平均值。""",
code=sketch("", """
const int FSR = A0;
const int LOW_OK = 200;
const int HIGH_OK = 700;
""", "", """
  long sum = 0;
  for (int i = 0; i < 8; i++) {
    sum += analogRead(FSR);
    delay(5);
  }
  float avg = sum / 8.0;
  int ok = (avg >= LOW_OK && avg <= HIGH_OK) ? 1 : 0;
  emitNum("force", avg, "raw", ok);
  delay(200);
"""))

add(
id="端16", title="包装振动计数", semester="2", must=False,
domain="传感器应用技术", support="端侧选做，服务包装点检",
item="vib",
scene="包装盒放在教学振动台上，10 秒内统计振动开关的触发次数。次数落在教学区间内，认为这一段有振动但不是持续撞击。",
quality="10 秒窗口必须到时才输出，中途不提前报合格。",
knowledge="数字振动开关、时间窗、边沿计数。",
skill="能在 10 秒内对 SW-420 的触发沿计数，并输出一次结果。",
prep=PREP_UNO + "无需额外库。模块灵敏度电位器由教师预设，学生只记录，不在测量中途拧电位器。",
parts="Arduino Uno、SW-420 振动模块。",
wiring="VCC 接 5V，GND 接 GND，DO 接 D2。",
point="窗口开始后，只在电平从高变到低时加一。满 10 秒输出一行并重新开窗。",
evidence="静止 10 秒次数应低于下限。轻敲若干下后，次数进入 2 到 30 的教室区间。持续按住模块不应被计成无限次，因为只计沿。",
handoff="上行 item=vib，val 为 10 秒次数，单位 times。",
pitfalls=["灵敏度旋钮中途被拧，前后数据不能比。", "计电平而不是计沿，开关闭合期间每次 loop 都加一。", "窗口没用 millis，用次数去猜时间。"],
explain="""SW-420 在振动时数字输出会跳动。程序只认从高到低的沿，所以振动开关停在某一电平上不会把计数打满。

startMs 记下窗口起点，count 在窗口内累加。millis 走过 10 秒才 emitNum 一次，然后把计数清零、窗口重新开始。ok 的教室初始区间是 2 到 30 次。静止时应低于 2，ok 为 0；猛烈连续敲击超过 30 也是 0。

这不是运输试验标准，只练习时间窗计数。电位器位置用胶布或记号记下，写在工单上。""",
code=sketch("", """
const int VIB = 2;
const unsigned long WINDOW_MS = 10000;
unsigned long startMs = 0;
unsigned int count = 0;
int lastLevel = HIGH;
""", """
  pinMode(VIB, INPUT);
  startMs = millis();
""", """
  int now = digitalRead(VIB);
  if (lastLevel == HIGH && now == LOW) count++;
  lastLevel = now;
  if (millis() - startMs >= WINDOW_MS) {
    int ok = (count >= 2 && count <= 30) ? 1 : 0;
    emitNum("vib", count, "times", ok);
    count = 0;
    startMs = millis();
  }
"""))

add(
id="端17", title="散热风扇转速", semester="2", must=False,
domain="物联网设备装调与维护", support="端侧选做，服务整机点检",
item="rpm",
scene="5V 小风扇每转一圈产生一个霍尔脉冲。程序数 1 秒内的脉冲，换算每分钟转数。脉冲个数与扇叶数不符时，先改工单上的每转脉冲数，不改测量结果。",
quality="风扇供电独立。测速线只进 Uno。每转脉冲数必须写在工单上。",
knowledge="外部中断、1 秒闸门、转速等于脉冲数乘 60 再除以每转脉冲数。",
skill="能用 D2 中断在 1 秒内计脉冲，并换算转速。",
prep=PREP_UNO + "无需额外库。本课假设每转 1 个脉冲，若模块是每转 2 个，把 PPR 改成 2。",
parts="Arduino Uno、霍尔传感器、5V 小风扇、独立 5V 电源、小磁钢（模块需要时）。",
wiring="霍尔模块 VCC 接 5V，GND 共地，OUT 接 D2。风扇电源不从 Uno 取。",
point="中断里只做 count++。1 秒到达后在 loop 里计算转速并清零，计算不要放进中断。",
evidence="风扇停下时应接近 0。稳定运转时连续 10 个 1 秒读数相互差别不大，工单记录平均值。",
handoff="上行 item=rpm，单位 rpm。PPR 留在工单。",
pitfalls=["在中断里 Serial.print，会丢脉冲。", "Uno 的 5V 直接带风扇，主控复位。", "把每转两个脉冲仍按一个换算，转速会翻倍。"],
explain="""D2 在 Uno 上可以做外部中断。磁钢或霍尔模块每经过一次，中断函数只把 count 加一，不做除法和串口，避免耽误下一次脉冲。

loop 用 millis 做 1 秒闸门。闸门结束时，转数等于这一秒的脉冲数乘 60，再除以每转脉冲数 PPR。教室初始 PPR 是 1。ok 的教室区间是 800 到 4000 转每分钟，对应教学小风扇，不是某个产品的额定转速。

风扇停稳后应看到 val 接近 0、ok 为 0。若停转仍有很高计数，先查干扰和共地，不要把上限改大。""",
code=sketch("", """
const int HALL = 2;
const float PPR = 1.0;
volatile unsigned int pulses = 0;
unsigned long gate = 0;

void onPulse() { pulses++; }
""", """
  pinMode(HALL, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(HALL), onPulse, FALLING);
  gate = millis();
""", """
  if (millis() - gate >= 1000) {
    noInterrupts();
    unsigned int n = pulses;
    pulses = 0;
    interrupts();
    gate = millis();
    float rpm = (n * 60.0) / PPR;
    int ok = (rpm >= 800 && rpm <= 4000) ? 1 : 0;
    emitNum("rpm", rpm, "rpm", ok);
  }
"""))

add(
id="端18", title="物料身份识别", semester="2", must=True,
domain="自动识别应用技术", support="端侧主线后半段；身份结果以后交给边侧白名单复核",
item="uid",
scene="周转盒上的教学卡在端侧读取卡号。本课先在本地登记一张卡，之后只判断是不是这一张。掉电后登记消失，正式白名单放在边侧。",
quality="卡号按读到的十六进制原文记录，不手写补位。未登记前不得报合格。",
knowledge="SPI 读卡、UID、登记和比对是两步。",
skill="能读出 MIFARE 卡的 UID，完成一次登记和一次比对。",
prep=PREP_UNO + "库管理器安装 MFRC522。读卡模块使用 3.3V 供电。",
parts="Arduino Uno、RC522、两张教学卡。",
wiring="3.3V 接模块 3.3V，GND 共地，SDA(SS) 接 D10，SCK 接 D13，MOSI 接 D11，MISO 接 D12，RST 接 D9。登记键接 D2 与 GND。",
point="按住登记键时刷到的卡写入本机变量。未按键时只比对，不自动更换登记卡。",
evidence="登记卡连续 5 次 ok=1。另一张卡连续 5 次 ok=0，且 val 是不同卡号。复位后未登记时应为 ok=0。",
handoff="上行 item=uid，val 为十六进制卡号字符串，单位 hex。边侧白名单以字符串完全一致为准。",
pitfalls=["模块接到 5V 电源脚，可能损坏。本课规定 3.3V。", "每次刷卡都覆盖登记，导致没有比对。只有按下登记键才写入。", "卡号大小写不一致。本程序固定用大写十六进制。"],
explain="""RC522 使用硬件 SPI。每次 PICC_IsNewCardPresent 和 PICC_ReadCardSerial 都成功，才从 uidByte 拼出大写十六进制字符串。读完执行 Halt 和 StopCrypto，否则下一张会读失败。

registered 一开始是空的。只有 D2 按下的这一次，才把卡号复制进去，并输出 ok=0 的登记行，表示“这一行是登记，不是放行”。之后未按键的刷卡与 registered 做字符串比较，相同 ok=1，不同 ok=0。

Uno 复位后登记丢失。讲解时说明：端侧这一课只证明能读、能比；多工位共用的名单放到边侧项目里，掉电仍可查。""",
code=sketch("""#include <SPI.h>
#include <MFRC522.h>""", """
MFRC522 rfid(10, 9);
const int BTN = 2;
char registered[20] = "";

void uidToText(char *out) {
  char *p = out;
  for (byte i = 0; i < rfid.uid.size; i++) {
    sprintf(p, "%02X", rfid.uid.uidByte[i]);
    p += 2;
  }
  *p = 0;
}
""", """
  SPI.begin();
  rfid.PCD_Init();
  pinMode(BTN, INPUT_PULLUP);
""", """
  if (!rfid.PICC_IsNewCardPresent() || !rfid.PICC_ReadCardSerial()) return;
  char uid[20];
  uidToText(uid);
  if (digitalRead(BTN) == LOW) {
    strncpy(registered, uid, sizeof(registered) - 1);
    registered[sizeof(registered) - 1] = 0;
    emitText("uid", uid, "hex", 0);
  } else if (registered[0] == 0) {
    emitText("uid", uid, "hex", 0);
    Serial.println(F("not registered"));
  } else {
    int same = strcmp(registered, uid) == 0;
    emitText("uid", uid, "hex", same ? 1 : 0);
  }
  rfid.PICC_HaltA();
  rfid.PCD_StopCrypto1();
  delay(300);
"""))

# Fix the registration logic - the condition I wrote is redundant and buggy:
# `if (digitalRead(BTN) == LOW || registered[0] == 0 && digitalRead(BTN) == LOW)`
# because && binds tighter, this is BTN low OR (empty AND BTN low) which is just BTN low.
# The else if not registered handles empty. Good actually if BTN is low we register.
# If not registered and button not low, third branch... wait the if is only BTN low.
# else if registered empty -> not registered message. else compare.
# That's correct. The redundant OR doesn't change behavior. I'll leave it but it's ugly.
# Let me fix it in a moment with search_replace. I'll continue and fix.

add(
id="端19", title="遥控器键值读取", semester="2", must=False,
domain="物联网嵌入式技术", support="端侧选做，认识红外遥控的引导码和数据位",
item="ir",
scene="教学遥控器使用 NEC 帧。端侧读出 32 位键值，只认工单上登记的一只通过键和一只不合格键。其他红外家电协议不在本课解码。",
quality="第一次没读到时再按一次。不得把没读成功写成键值 0 的合格。",
knowledge="红外接收头空闲为高、有载波时为低；NEC 引导码约 9 毫秒低电平和 4.5 毫秒高电平；数据位由高电平长短区分。",
skill="能读出 NEC 的 32 位数值，并区分通过键、不合格键和其他键。",
prep=PREP_UNO + "无需 IRremote 库，避免库版本差异。遥控器型号写进工单。",
parts="Arduino Uno、红外接收头（如 VS1838）、NEC 教学遥控器。",
wiring="接收头 OUT 接 D2，VCC 接 5V，GND 接 GND。面向遥控器，距离 1 米内。",
point="先确认引导码长度，再读 32 位。高电平短于 1 毫秒记 0，长于 1 毫秒记 1。",
evidence="通过键和不合格键各按 5 次，键值稳定，ok 分别为 1 和 0。随意按其他键 ok=0，且 val 不同。",
handoff="上行 item=ir，val 为键值的十进制数。工单同时记录十六进制，便于和学生对照遥控器标注。",
pitfalls=["遥控器不是 NEC，引导码对不上，函数返回失败。", "接收头极性理解反了。本代码按空闲高电平、载波低电平编写。", "把失败误报成键值 0。失败时不调用 emit。"],
explain="""接收头在没有红外时输出高电平，收到载波时输出低。NEC 一帧以约 9 毫秒低电平加约 4.5 毫秒高电平开始。程序用 pulseIn 量这两段，不在范围内就放弃，不输出数据行。

随后 32 位都先有一段短低电平，再有一段高电平。高电平超过 1000 微秒记作 1，否则记 0。拼出的 code 用 emitNum 输出。教室初始规定 PASS_CODE 和 FAIL_CODE 先都是 0，学生把读到的两个键值填进工单，再写回程序，ok 才有意义。在改入真实键值之前，ok 保持 0。

若总是失败，先看接收头是否接反，再确认遥控器。不要换用记忆不完整的库来掩盖时序问题。""",
code=sketch("", """
const int RECV = 2;
unsigned long PASS_CODE = 0;
unsigned long FAIL_CODE = 0;

bool readNec(unsigned long &out) {
  if (digitalRead(RECV) != LOW) return false;
  unsigned long leaderLow = pulseIn(RECV, LOW, 20000);
  if (leaderLow < 8000 || leaderLow > 10000) return false;
  unsigned long leaderHigh = pulseIn(RECV, HIGH, 8000);
  if (leaderHigh < 3500 || leaderHigh > 5500) return false;
  unsigned long code = 0;
  for (int i = 0; i < 32; i++) {
    unsigned long mark = pulseIn(RECV, LOW, 3000);
    unsigned long space = pulseIn(RECV, HIGH, 3000);
    if (mark == 0 || space == 0) return false;
    code <<= 1;
    if (space > 1000) code |= 1;
  }
  out = code;
  return true;
}
""", """
  pinMode(RECV, INPUT);
""", """
  unsigned long code = 0;
  if (!readNec(code)) return;
  int ok = 0;
  if (PASS_CODE != 0 && code == PASS_CODE) ok = 1;
  if (FAIL_CODE != 0 && code == FAIL_CODE) ok = 0;
  emitNum("ir", code, "code", ok);
  delay(200);
"""))

add(
id="端20", title="手柄姿态倾角", semester="2", must=True,
domain="传感器应用技术", support="端侧主线后半段；姿态只做教学近似",
item="pitch",
scene="教学手柄里用加速度计看俯仰是否超出摆放范围。只用加速度估算俯仰角，不做陀螺融合，不能称为导航姿态。",
quality="单位是度，工单写明“加速度估算”。剧烈晃动时的读数不作为合格依据。",
knowledge="I2C 地址 0x68、加速度寄存器、反正切估算俯仰。",
skill="能唤醒 MPU6050，读出三轴加速度，并估算俯仰角。",
prep=PREP_UNO + "无需姿态库。AD0 接 GND，地址为 0x68。",
parts="Arduino Uno、MPU6050 模块。",
wiring="VCC 接 3.3V 或按模块允许的 5V，以模块丝印为准；GND 共地；SDA 接 A4，SCL 接 A5。AD0 接 GND。",
point="向寄存器 0x6B 写 0 唤醒。从 0x3B 起读取加速度。俯仰用 ax 与 az 的反正切。",
evidence="平放、前倾、后倾各 5 次。平放时角度接近 0，倾斜方向与正负号一致，超过 30 度 ok=0。",
handoff="上行 item=pitch，单位 deg。边侧不把本角度当作融合姿态。",
pitfalls=["地址接错会读不到。", "模块 VCC 接法与丝印不符。", "把这个角度说成已经消除了晃动的姿态角。"],
explain="""MPU6050 上电后处于睡眠，向电源管理寄存器 0x6B 写入 0 才开始转换。加速度从 0x3B 开始，每轴两字节，高位在前。静止时灵敏度按 16384 对应 1g 换算。

俯仰的教学公式是 atan2(ax, az) 再换成度。手柄平放、芯片 Z 轴向上时，这个角接近 0。它没有使用陀螺仪，晃一下就会变，所以工单要求静止 1 秒后再记。教室限值是正负 30 度。

ok 为 1 只表示摆放倾斜还在教学范围内，不表示手柄功能合格。""",
code=sketch("""#include <Wire.h>
#include <math.h>""", """
const int ADDR = 0x68;

int16_t read16(int reg) {
  Wire.beginTransmission(ADDR);
  Wire.write(reg);
  Wire.endTransmission(false);
  Wire.requestFrom(ADDR, 2, true);
  int16_t hi = Wire.read();
  int16_t lo = Wire.read();
  return (hi << 8) | lo;
}
""", """
  Wire.begin();
  Wire.beginTransmission(ADDR);
  Wire.write(0x6B);
  Wire.write(0);
  Wire.endTransmission();
""", """
  float ax = read16(0x3B) / 16384.0;
  float az = read16(0x3F) / 16384.0;
  float pitch = atan2(ax, az) * 57.3;
  int ok = (pitch >= -30.0 && pitch <= 30.0) ? 1 : 0;
  emitNum("pitch", pitch, "deg", ok);
  delay(200);
"""))

add(
id="端21", title="多工位指示灯移位", semester="2", must=False,
domain="物联网嵌入式技术", support="端侧选做，用较少引脚扩展指示",
item="station",
scene="八个工位指示灯只需三根信号线。按一次键，亮灯移到下一位，用于教学看板上的“当前工位”。",
quality="灯号和数据行同时变化。不允许出现两盏灯因为数据没锁存而同时半亮却没有记录。",
knowledge="串行移位、锁存。数据在锁存上升沿之前只是移进芯片，锁存后才显示。",
skill="能用 74HC595 点亮八个灯中的一个，并随按键循环移位。",
prep=PREP_UNO + "无需额外库，使用自带 shiftOut。",
parts="Arduino Uno、74HC595、LED 八只、220 欧电阻八只、按键。",
wiring="数据 D11 接 SER，时钟 D12 接 SRCLK，锁存 D8 接 RCLK。QE 接低电平。Q0 到 Q7 各经 220 欧接 LED 到 GND。按键 D2 到 GND。",
point="先拉低锁存，shiftOut 送出一字节，再拉高锁存。按键使 1 左移，移出后回到最低位。",
evidence="连续按 8 次，灯从 Q0 走到 Q7，val 为 1、2、4、8、16、32、64、128。再按一次回到 1。",
handoff="上行 item=station，val 是当前位的权值。边侧把它当工位指示，不把它当测量值。",
pitfalls=["锁存脚没接，灯不会按预期更新。", "OE 悬空，芯片可能关闭输出。", "LED 没有电阻。"],
explain="""595 用三根线扩展八路输出。shiftOut 按高位在先把 pattern 送进移位寄存器，这时灯还不应改变。锁存脚从低到高，数据才进入输出寄存器，八个灯一起更新。

pattern 初始是 1，即只有最低位亮。有效按键后左移一位，变成 2、4、8。移到 0 时说明已经移出八位，回到 1。val 直接输出这个权值，学生用它核对是哪一盏灯。

ok 恒为 1，表示移位动作完成，不表示产品合格。测量类 ok 不从这里产生。""",
code=sketch("", """
const int DATA_PIN = 11;
const int CLOCK_PIN = 12;
const int LATCH = 8;
const int BTN = 2;
byte pattern = 0x01;
int lastBtn = HIGH;

void showPattern() {
  digitalWrite(LATCH, LOW);
  shiftOut(DATA_PIN, CLOCK_PIN, MSBFIRST, pattern);
  digitalWrite(LATCH, HIGH);
}
""", """
  pinMode(DATA_PIN, OUTPUT);
  pinMode(CLOCK_PIN, OUTPUT);
  pinMode(LATCH, OUTPUT);
  pinMode(BTN, INPUT_PULLUP);
  showPattern();
  emitNum("station", pattern, "mask", 1);
""", """
  int btn = digitalRead(BTN);
  if (lastBtn == HIGH && btn == LOW) {
    pattern <<= 1;
    if (pattern == 0) pattern = 0x01;
    showPattern();
    emitNum("station", pattern, "mask", 1);
    delay(200);
  }
  lastBtn = btn;
"""))

add(
id="端22", title="防水漏液点检", semester="2", must=False,
domain="物联网设备装调与维护", support="端侧选做",
item="leak",
scene="教学用水滴落在漏液探头上，原始值会明显上升。程序比较 3 秒前的读数，上升超过教室初始差值就报警。不用绝对阈值代替趋势，因为探头干湿的底数不一样。",
quality="探头的干态底数记入工单。没有 3 秒前的对照时，不报漏液。",
knowledge="模拟趋势、时间间隔采样、差值。",
skill="能保存 3 秒前的读数，并在上升超过差值时输出漏液。",
prep=PREP_UNO + "无需额外库。只用少量清水，做完擦干。",
parts="Arduino Uno、漏液或雨滴模拟探头、杜邦线。",
wiring="模块 AO 接 A0，VCC 接 5V，GND 接 GND。",
point="每 3 秒更新基线。期间若当前值比基线高 80 以上，输出 leak=1。",
evidence="干燥 10 秒 ok 不为漏液。滴少量水后出现 val=1、ok=0。擦干后不再持续报警。",
handoff="上行 item=leak，发现上升 val=1、ok=0；窗口结束且未超限 val=0、ok=1。",
pitfalls=["探头没擦干，基线本身很高，再滴水差值不够。", "只设一个固定阈值，换一块探头就失效。", "水进入 Uno。探头与主控分开摆放。"],
explain="""漏液探头的干态读数每块不一样，所以本课不设“大于 500 就是漏了”。程序记下窗口开始时的 base，3 秒内若读数比 base 高过 80，认为出现了上升沿性质的浸水，输出 leak=1，ok=0。

80 是教室初始差值，用滴管在本块探头上试一次后写入工单。窗口结束时把 base 更新为当前值，以便下一段从新的干湿状态开始。擦干后要等一个窗口，基线才会回到干态。

ok 为 0 表示点检不通过。边侧只转发这个结论，不重新定义差值。""",
code=sketch("", """
const int LEAK = A0;
const int RISE = 80;
const unsigned long WINDOW_MS = 3000;
int base = 0;
unsigned long startMs = 0;
bool alarmed = false;
""", """
  base = analogRead(LEAK);
  startMs = millis();
""", """
  int now = analogRead(LEAK);
  if (!alarmed && now > base + RISE) {
    alarmed = true;
    emitNum("leak", 1, "event", 0);
  }
  if (millis() - startMs >= WINDOW_MS) {
    if (!alarmed) emitNum("leak", 0, "event", 1);
    base = now;
    startMs = millis();
    alarmed = false;
  }
  delay(50);
"""))

add(
id="端23", title="编码器设定照度阈值", semester="2", must=False,
domain="物联网嵌入式技术", support="端侧选做，把人机设定和传感器放在同一工位",
item="lux",
scene="操作员用旋转编码器设定“最低可用照度”的百分比，光敏电阻当前值换算成百分比后与它比较。设定值和实测值都要看得见。",
quality="编码器定的是阈值，不是实测照度。工单上两列都要填。",
knowledge="正交编码的方向、中断里只改计数、阈值比较。",
skill="能用编码器把阈值调到 0 到 100，并判断当前照度是否达到阈值。",
prep=PREP_UNO + "无需额外库。D2、D3 才有外部中断。",
parts="Arduino Uno、旋转编码器、光敏电阻、10k 电阻。",
wiring="编码器 A 相接 D2，B 相接 D3，公共端接 GND，使用内部上拉。光敏分压与端02相同，接 A0。",
point="A 相下降沿时看 B 相，决定阈值加还是减。中断里不打印。",
evidence="把阈值调到 40，遮光时 ok=0，照亮且百分比不低于 40 时 ok=1。阈值不能调出 0 到 100。",
handoff="上行 item=lux，val 是当前照度百分比，不是阈值。阈值用普通串口行 set= 打出，留在端侧工单。",
pitfalls=["A、B 接反只会影响方向，工单注明顺时针是增加还是减少。", "中断里打印会丢脉冲。", "光敏接线方向要与端02一致，否则百分比含义相反。"],
explain="""编码器的 A 相接 D2。A 相出现下降沿时，若 B 相为高，教学上记为正转，阈值加 1，否则减 1。阈值限制在 0 到 100。中断服务只改 setPoint，串口放在 loop。

光敏电路与端02相同，原始值 map 到 0 到 100 得到实测百分比。实测大于等于设定阈值则 ok=1。数据行的 val 是实测，不是设定。设定值另打 set=，避免边侧把人调的阈值当成传感器读数。

若旋转方向与工单相反，对调 A、B 两根信号线，不要把加号改成减号后再把线接回原样。""",
code=sketch("", """
const int A_PIN = 2;
const int B_PIN = 3;
const int LDR = A0;
volatile int setPoint = 40;

void onTurn() {
  if (digitalRead(B_PIN) == HIGH) setPoint++;
  else setPoint--;
  if (setPoint < 0) setPoint = 0;
  if (setPoint > 100) setPoint = 100;
}
""", """
  pinMode(A_PIN, INPUT_PULLUP);
  pinMode(B_PIN, INPUT_PULLUP);
  attachInterrupt(digitalPinToInterrupt(A_PIN), onTurn, FALLING);
""", """
  int pct = constrain(map(analogRead(LDR), 0, 1023, 0, 100), 0, 100);
  int limit = setPoint;
  int ok = (pct >= limit) ? 1 : 0;
  Serial.print(F("set="));
  Serial.println(limit);
  emitNum("lux", pct, "pct", ok);
  delay(200);
"""))

add(
id="端24", title="矩阵键盘选择测试项", semester="2", must=False,
domain="物联网嵌入式技术", support="端侧选做，用于工位菜单",
item="menu",
scene="工位用 4×4 键盘选择测试项。本课只要求选对菜单并输出编号，不在这一课里把所有传感器再做一遍。1 到 3 是已定义测试项，其他键只回显、不合格。",
quality="菜单编号和键帽含义以工单对照表为准，不临时改键位却不改工单。",
knowledge="行列扫描由 Keypad 库完成；本课区分已定义键和未定义键。",
skill="能读出矩阵键盘的键值，并把 1、2、3 映射为三项测试菜单。",
prep=PREP_UNO + "库管理器安装 Keypad（Mark Stanley, Alexander Brevig）。",
parts="Arduino Uno、4×4 矩阵键盘。",
wiring="行线接 D2 到 D5，列线接 D6 到 D9，按键盘丝印的行、列顺序。若方向接反，键值会错位，先改线。",
point="只处理 getKey 返回的非空键。字符 1、2、3 为定义项，ok=1；其余 ok=0。",
evidence="按下 1、2、3 各两次，名称与工单一致且 ok=1。按下 A 或 4，ok=0，并有键值回显。",
handoff="上行 item=menu，val 为 1、2 或 3。未定义键 val=0、ok=0，边侧丢弃 val 为 0 的菜单行。",
pitfalls=["行列接反。", "没按键时 getKey 返回空，不能当成字符 0 去输出。", "在本课里同时接许多传感器，把菜单课做成综合接线。"],
explain="""矩阵键盘的扫描放在库里。getKey 在没有按键时返回空字符，程序直接返回，不产生数据行。这样边侧不会被空闲刷屏。

字符 1、2、3 对应工单上的照度、计数和声音三项。程序输出菜单编号，并用普通串口打印名称，方便人看。名称不放进 @E 行，避免出现白名单以外的自由文本。其他键输出 menu 值 0、ok 0。

这一课的合格是“选对菜单”，不是把对应传感器重新测一遍。传感器仍在各自项目里完成。""",
code=sketch("#include <Keypad.h>", """
const byte ROWS = 4;
const byte COLS = 4;
char keys[4][4] = {
  {'1','2','3','A'},
  {'4','5','6','B'},
  {'7','8','9','C'},
  {'*','0','#','D'}
};
byte rowPins[4] = {2, 3, 4, 5};
byte colPins[4] = {6, 7, 8, 9};
Keypad pad(keys, rowPins, colPins, ROWS, COLS);
""", "", """
  char k = pad.getKey();
  if (!k) return;
  int menu = 0;
  if (k == '1') menu = 1;
  else if (k == '2') menu = 2;
  else if (k == '3') menu = 3;
  Serial.print(F("key="));
  Serial.println(k);
  emitNum("menu", menu, "id", menu > 0 ? 1 : 0);
  delay(200);
"""))
