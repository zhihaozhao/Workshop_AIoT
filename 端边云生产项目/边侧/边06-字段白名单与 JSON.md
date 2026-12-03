# 边06 字段白名单与 JSON

| 项 | 内容 |
| --- | --- |
| 层级 | 边侧 |
| 主控 | ESP32 |
| 学时 | 4学时 |
| 建议学期 | 第3教学学期 |
| 排课 | 必做 |
| 承担课程 | 《边缘计算智能应用开发》 |
| 国家教学标准内容领域 | 物联网应用开发 |
| 开题报告中的方向 | 边侧只把约定字段整理成 JSON |

本项目是教学化生产任务，情境取自消费电子产品的采集、装配点检、边缘处理和云端运维。企业名称、内部限值和原始工艺不进入课堂。代码里的阈值是教室初始值，上课时以教师用标准件当场填写的工单为准。

## 1. 生产情境

汇聚到的行里，item 必须属于本项目池约定的名称。名称合法才整理成一条 JSON；不合法的名称整行丢掉。JSON 里的 val 一律加引号，避免卡号被当成数字。

## 2. 本课要形成的能力

- 素质：不在 JSON 里拼接传感器传来的自由句子。白名单写在程序和工单两处，两边要一致。
- 知识：白名单、JSON 字符串、为什么标识符不能来自未经限制的输入。
- 技能：能拒绝名单外的 item，并把合法行打成一条单行 JSON。

## 3. 课前准备

安装 Arduino IDE 的 ESP32 开发板支持包。开发板选 ESP32 Dev Module。串口监视器波特率 115200。学生把 G01 改成自己的网关号。边侧程序不写入公有云密钥。可与边05使用同一套分压接线。本课白名单与总说明中的 item 一致。

## 4. 器材与接线

器材：ESP32、Uno、分压电阻。

接线：

与边05相同。

## 5. 教案

| 环节 | 时间 | 教学内容 | 教师活动 | 学生活动 |
| --- | --- | --- | --- | --- |
| 情境与安全 | 15分钟 | 汇聚到的行里，item 必须属于本项目池约定的名称。名称合法才整理成一条 JSON；不合法的名称整行丢掉。JSON 里的 val 一律加引号，避免卡号被当成数字。 | 交代脱密要求和用电边界，板书本课技能点 | 记下工位号和禁止事项 |
| 接线点检 | 25分钟 | 与边05相同。 | 演示电源、地线和信号方向，上电前看学生的线 | 两人互查后再上电 |
| 关键代码 | 25分钟 | allowed 函数列出可接受的 item。通过后用引号包住每一个来自外部的字符串。 | 只演示本课新出现的那一段，其余让学生自己补 | 指出这段对应哪个技能点 |
| 独立完成 | 50分钟 | 按完整代码把工程做出来并下载 | 巡视，只在卡住时给提示 | 保存工程，文件名用项目编号 |
| 工单取证 | 40分钟 | 发送 temp 出现一行 JSON。把 item 改成 hello 后，该行进入 rejected，不出现 JSON。 | 抽查串口或页面上的原始记录 | 连续记录规定次数，不涂改 |
| 接口 | 15分钟 | JSON 是交给树莓派本地服务的边侧记录。公有云仍不在本课连接。 | 板书下一层要读的字段 | 在工单上抄一条合格数据 |
| 整理 | 10分钟 | 断电、拆线、器件归位 | 检查桌面和电源 | 填写完成情况 |

## 6. 完整代码

```cpp
#include <HardwareSerial.h>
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
```

## 7. 讲解

端侧行进到边侧后，先过 item 白名单。名单就是项目池里已经定义的那些名称，例如 temp、hum、uid、pitch。hello 或一句中文说明不在名单里，整行拒绝。

合法行整理成 JSON 时，id、item、val、unit 都放在引号里，ok 保持数字。键名由程序写死，不使用外来字符串当键，避免一行异常数据改变 JSON 的结构。

教师用 Uno 分别发一条 temp 和一条故意写错的 item，学生在工单贴上接受和拒绝的串口原文。

## 8. 工单与合格证据

发送 temp 出现一行 JSON。把 item 改成 hello 后，该行进入 rejected，不出现 JSON。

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

JSON 是交给树莓派本地服务的边侧记录。公有云仍不在本课连接。

教学数据行格式（端侧和需要上行的边侧都用这一行，字段顺序固定）：

`@E,id=工位号,item=名称,val=数值,unit=单位,ok=0或1`

本项目的 item 为 `temp`。工位号由学生改成自己的编号。边侧只接收这一行，不接收口头说明。上云时由边侧改成编号，不把自由文本送进云平台或大模型。

## 10. 常见问题

- 把 val 直接拼进 JSON 且不加引号，卡号里的字母会破坏格式。
- 白名单漏了 uid，物料课的数据会全部被拒。
- 用外部字符串充当 JSON 的键名。本课键名全部写死。

## 11. 安全

- 主控按本章接线供电。Arduino Uno 是 5V 信号，ESP32 和树莓派 GPIO 是 3.3V。Uno 的发送脚不能直接接到 ESP32 或树莓派的接收脚。
- 本池所有项目禁止接入市电。继电器、电机、风扇只用 5V 直流小负载，电源与主控分开，共地由教师确认后再接。
- 密钥、令牌、企业原始编号不写入代码、工单和截图。
