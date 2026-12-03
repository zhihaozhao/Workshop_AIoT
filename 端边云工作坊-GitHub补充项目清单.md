# 端边云工作坊 GitHub 补充项目清单

> 面向烟台工程职业技术学院《物联网应用技术》教改开题中的「端边云生产项目」资源池。  
> 本文是**可选资源池补充建议**，不改变现有 73 个项目的必做名单、认证准入与学时安排。  
> GitHub Stars、许可证以 **2026-12-03（Asia/Singapore，UTC+8）** 通过 GitHub Repositories / Search API 当场核查的结果为准；未在页面上看到 SPDX 的，记为「GitHub 未标 SPDX」，不强行猜测。  
> 第 8 节为**官方网站教程与示例**增补（乐鑫 / 通义千问 / 扣子 / OneNET / Arduino / Ultralytics / 树莓派等）。URL 以 **2026-12-03（Asia/Singapore，UTC+8）** 当场访问核查为准：记录最终有效地址与页面标题（或官方 page-data 中的教程标题）。未读到正文的页面不当作已核实教程。  
> 开题提出的八个场景是起点，不是封闭清单。仅当存在经核实的官方教程/示例、且契合本课端–边–云栈与课堂边界时，才增列场景（本次增加：智慧工厂、智慧零售）。

## 1. 目的与用法

现有项目池（端01–端24、边01–边28、云01–云17、综01–综04，共 73 项）技能链条完整，但**生产情境几乎全部落在消费电子装配工位 / 质检产线**。开题希望在不丢掉端–边–云分层的前提下，按行业场景组织选题，便于分层教学、毕业设计与综合实训「换皮不换骨架」。八个场景（智能家居、智慧住宅、智慧农业、智能车辆、智慧交通、智慧校园、智慧养老、智慧安防）是起点；若官方材料扎实，可增列场景，但不要为凑数而拆出与现有池或已有场景高度重复的条目。

建议用法：

- 必做项目、课程微认证与智联工程师认证名单保持不变。
- 下列建议编号（端25 起、边29 起、云18 起、综05 起）仅供教师审定后入库，入库前仍按现有文档体例改写：教学化情境、教室阈值、`@E`/`@G`/JSON 白名单、OneNET 物模型、通义千问只出草稿。
- 公共开源仓库只作**参考实现与协议样例**，不要整仓搬进课堂；密钥仍放环境变量，实训室 MQTT 不映射公网。
- 官方网站教程优先于个人博客。用作对照教材与示例索引，仍须改写成现有工单体例；厂商云与本课 OneNET / 本地 MQTT 不一致时，只学协议与操作步骤，不把课堂必做平台换成厂商云。
- 智能家居（Smart Home）指户内设备：灯、电器、室内环境、语音入口。智慧住宅（Smart Residence）指小区 / 楼宇：门禁、物业、公共设施、社区监控。若某开源项目两者都沾，文中会说明并归入更合适的一侧。

课堂边界（沿用 `00-项目如何落到学期与课程.md`）：

- 禁止接入市电；风扇、灯、继电器、水泵只使用 **5V 直流小负载**。
- Uno 的 TX 须分压或改走 USB 串口，才能接到 ESP32 / 树莓派。
- 本地 MQTT 不暴露到公网；OneNET / DashScope / Coze 密钥不进固件和日志。
- 通义千问（qwen-plus）只根据给定数字写草稿，教师确认前不进已审、不能驱动设备。
- 允许继续往后传的 item 已包含 `fall`、`heart`、`plate`、`park`、`person`、`photo`、`vision`、`sound`、`alarm` 等，补项目时应优先复用这些字段，不另造句子进 JSON。

## 2. 现有覆盖与缺口

| 场景 | 覆盖判断 | 已有可迁移项目（工位情境，技能可复用） | 缺口 |
| --- | --- | --- | --- |
| 1. 智能家居 Smart Home | **有综合雏形，端侧情境仍是工位** | **综02** 灯光告警与语音入口（规划了端侧无线控制、云端场景联动、语音入口落地）；端02 照度、端03 温湿度、端08 有人感应、端09 三色灯、端12 直流上电、端19 遥控器；边03 本地告警、边11 MQTT；云02 / 云11 / 云16 | 缺室内无线节点固件、场景联动、可上课的语音入口落地 |
| 2. 智慧住宅 Smart Residence | **偏薄，主要是门禁一条线** | **综01** 门禁刷卡复核；端18 RFID、边19 白名单、端11 舵机开门；云04 多设备巡检、云15 大屏 | 缺小区/楼宇视角：多户门禁、物业工单、公共区域监控、楼宇协议网关 |
| 3. 智慧农业 Smart Agriculture | **基本缺失** | 仅能迁移端03 温湿度、端02 照度、端22 漏液、边02 滑动平均、边03 告警、边07 断网缓存 | 无土壤墒情、灌溉（5V 模拟）、LoRa 远距、棚室边缘调控与农情说明 |
| 4. 智能车辆 Smart Vehicle | **基本缺失** | 端06 超声波、端20 姿态倾角、端07 红外到位；无可运行的车载/教学小车链路 | 缺避障小车、姿态/OBD 教学件、车端视觉推理（须避开市电与大功率电机） |
| 5. 智慧交通 Smart Traffic | **停车一条线较完整，路口交通偏薄** | **综04** 教学车牌放行与车位；边21 视觉分拣、边17 留样、端07 到位、端11 道闸舵机；**云14** 车位看板 | 缺路口灯态、行人/车辆检测教学件；车牌识别可从「颜色分拣」升级到开源中文车牌算法 |
| 6. 智慧校园 Smart Campus | **情境缺失（公开热门硬件仓也少）** | 可拼装：端02/03 教室环境、端08 人员、端09 灯、端18+边19+综01 当作出勤/门禁，云04/云16 | 几乎没有高星、仍在维护、且以物联网硬件为主的「智慧校园」开源项目；不宜把低星学生 Web 管理系统当作热门补充 |
| 7. 智慧养老 Smart Elderly Care | **有综合雏形，健康传感仍是规划路线** | **综03** 久未活动与异常声响；端08 PIR、端20 倾角、边18/边22 声音；数据白名单已预留 `fall`、`heart` | 缺跌倒初判（倾角/视觉）、脉搏教学采集、看护说明草稿与教师确认通知 |
| 8. 智慧安防 Smart Security | **有门禁与留样，缺安防产品化链路** | 综01、端07/端08、边17 照片、边19 白名单、边21 视觉、ESP32-CAM | 缺移动侦测录像、本地目标检测/人脸教学件（须脱敏）、安防告警说明草稿 |
| 9. 智慧工厂 Smart Factory（本次增列） | **池子本身就是工厂工位，不必再抄一遍 73 项** | 端01–端24、边01–边28、云01–云15、质检与分拣类综合技能均可贴标签 | 缺「场景标签」与官方产线视觉计数、工业总线（Modbus）协议教学；不要把整池再写一套工厂项目 |
| 10. 智慧零售 Smart Retail（本次增列） | **池子无零售情境** | 可迁移边21 视觉、边17 留样、边28/云15 看板 | 缺客流热力/分区计数类官方边侧示例（须用教学视频，不拍摄真实顾客） |

总判：池子强在「工位传感–边缘汇聚–OneNET–千问草稿」这条工厂技能链，故智慧工厂适合作为**标签层**而不是第二套项目池；弱在农业、车辆，以及家居/住宅/校园/安防/养老/零售的**场景化选题**。补项目时应改情境、复用技能，而不是另起一套协议。

## 3. 场景 × 层次对照表

单元格为建议优先引用的公开仓库（名称 + 链接）。Stars 见第 4 节各表。

| 场景 | 端侧 Terminal | 边侧 Edge | 云侧 Cloud |
| --- | --- | --- | --- |
| 智能家居 | [Tasmota](https://github.com/arendst/Tasmota)、[ESPHome](https://github.com/esphome/esphome)、[WLED](https://github.com/wled/WLED)、[xiaozhi-esp32](https://github.com/78/xiaozhi-esp32) | [OpenMQTTGateway](https://github.com/1technophile/OpenMQTTGateway)、[Home Assistant](https://github.com/home-assistant/core)、[Node-RED](https://github.com/node-red/node-red)、[Mosquitto](https://github.com/eclipse-mosquitto/mosquitto) | [Qwen（通义千问）](https://github.com/QwenLM/Qwen) + 已有 OneNET 物模型（云01–云06）；可选对照 [ThingsBoard](https://github.com/thingsboard/thingsboard) |
| 智慧住宅 | [esp-rfid](https://github.com/omersiar/esp-rfid)、[miguelbalboa/rfid](https://github.com/miguelbalboa/rfid) | [Zigbee2MQTT](https://github.com/Koenkk/zigbee2mqtt)、[Frigate](https://github.com/blakeblackshear/frigate)（需裁剪） | [ThingsBoard](https://github.com/thingsboard/thingsboard)、官方 [cm-heclouds/MQTT](https://github.com/cm-heclouds/MQTT)（仅作协议参考）+ 云04/云15 |
| 智慧农业 | [arduino-LoRa](https://github.com/sandeepmistry/arduino-LoRa) + 现有温湿度/照度/模拟量技能 | [Mycodo](https://github.com/kizniche/Mycodo) | OneNET + [Qwen](https://github.com/QwenLM/Qwen)；[FarmBot Web App](https://github.com/FarmBot/Farmbot-Web-App) 仅作认知 |
| 智能车辆 | [i2cdevlib](https://github.com/jrowberg/i2cdevlib)、[ELMduino](https://github.com/PowerBroker2/ELMduino) | [donkeycar](https://github.com/autorope/donkeycar)、[tflite-micro](https://github.com/tensorflow/tflite-micro)、[esp-dl](https://github.com/espressif/esp-dl) | Qwen 诊断说明草稿；[openpilot](https://github.com/commaai/openpilot) **过重，仅认知** |
| 智慧交通 | 复用端09 三色灯、端07 到位（不必强造新仓库） | [EasyPR](https://github.com/liuruoze/EasyPR)、[HyperLPR](https://github.com/szad670401/HyperLPR)、[中文车牌 YOLO](https://github.com/we0091234/Chinese_license_plate_detection_recognition)、[Ultralytics YOLO](https://github.com/ultralytics/ultralytics) | 云14 + Qwen 放行说明；[Eclipse SUMO](https://github.com/eclipse-sumo/sumo) 为软件仿真选做 |
| 智慧校园 | 公开热门硬件仓稀缺：复用端02/03/08/09/18 | Mosquitto、Node-RED、树莓派本地库（边12） | OneNET 多教室巡检（云04）+ 微信小程序（云16）+ Qwen 播报草稿（云06/云11） |
| 智慧养老 | [i2cdevlib](https://github.com/jrowberg/i2cdevlib)、[SparkFun MAX3010x](https://github.com/sparkfun/SparkFun_MAX3010x_Sensor_Library) | [yolov8-pose 跌倒检测](https://github.com/zhahoi/yolov8-pose-fall-detection)、[HumanFallDetection](https://github.com/taufeeque9/HumanFallDetection)（需裁剪） | Qwen 看护说明 + 云02 教师确认（禁止模型直接告警外呼） |
| 智慧安防 | 复用端07/端08；可选 Tasmota/ESPHome 做门磁/人体节点 | [esp32-camera](https://github.com/espressif/esp32-camera)、[ESP32-CAM_MJPEG2SD](https://github.com/s60sc/ESP32-CAM_MJPEG2SD)、[ESP-WHO](https://github.com/espressif/esp-who)、[motionEye](https://github.com/motioneye-project/motioneye)、[Frigate](https://github.com/blakeblackshear/frigate) | YOLO / Qwen 告警说明草稿；事件上云走 OneNET，不下发未确认指令 |

跨场景基础库（不必每个场景单列，但课堂高频用到）：

- MQTT 客户端：[knolleary/pubsubclient](https://github.com/knolleary/pubsubclient)（4018 Stars，MIT）
- 本地代理：[eclipse-mosquitto/mosquitto](https://github.com/eclipse-mosquitto/mosquitto)（11527 Stars；GitHub 未标 SPDX，项目页为 EPL/EDL 系开源许可，课堂已用于边11）
- 可扩展代理：[emqx/emqx](https://github.com/emqx/emqx)（16978 Stars；GitHub 未标 SPDX；功能强于实训室需求，可参观、不必替换 Mosquitto）

---

## 4. 分场景说明

### 4.1 智能家居 Smart Home

**已有覆盖。** 综02 已把端09、端12、边03、云02、云11 装成家居教学场景，但文档写明「端侧无线控制、云端场景联动、语音入口正式落地」仍是规划路线。端侧传感（照度、温湿度、人体、红外遥控）技能已有，只是情境写的是工位。

| 仓库 | Stars | 许可证 | 层次 | 建议补充项目 | 对应已有项目 | 可行性 |
| --- | ---: | --- | --- | --- | --- | --- |
| [arendst/Tasmota](https://github.com/arendst/Tasmota) | 25056 | GPL-3.0 | 端/边 | **端25 室内灯光与插座节点配网上报**（5V LED / 5V 继电器教学件） | 边01 配网、端09 灯态、端12 上电 | 课堂可行。用 WebUI+本地 MQTT，不要打到公有云。 |
| [esphome/esphome](https://github.com/esphome/esphome) | 12235 | GitHub 未标 SPDX | 端/边 | **端26 YAML 描述温湿度与人体节点** | 端03、端08、边02 | 课堂可行，但 YAML 编译链比 Tasmota 重，可作提高项。 |
| [wled/WLED](https://github.com/wled/WLED) | 19162 | EUPL-1.2 | 端 | **端27 室内氛围灯带状态上报**（教学用短灯带、5V） | 端09、端21 | 课堂可行。只取开关/亮度状态打成 `lamp` 行，不做炫光表演课。 |
| [78/xiaozhi-esp32](https://github.com/78/xiaozhi-esp32) | 34169 | MIT | 端/边 | **综05 智能家居语音入口落地** | 综02、云11、云02 | **可裁剪后使用**。ESP32 语音很适合补综02 的规划缺口，但默认常连云端大模型且可能通过 MCP 控设备。课堂必须：密钥进环境变量；模型输出只当申请草稿；教师按云02 确认前不得驱动灯/继电器。 |
| [1technophile/OpenMQTTGateway](https://github.com/1technophile/OpenMQTTGateway) | 4135 | GPL-3.0 | 边 | **边29 红外与蓝牙信标汇聚到本地 MQTT** | 边10、边11、端19 | 课堂可行。正好练协议桥接，对应综02「无线控制」缺口。 |
| [home-assistant/core](https://github.com/home-assistant/core) | 92697 | Apache-2.0 | 边 | **边30 树莓派本地家居看板与场景（只读+申请）** | 边27、边28、综02 | **可裁剪**。功能极全，整系统偏重，建议教师预装演示机，学生只做：MQTT 实体发现、一个灯光场景、把动作写成「待确认」而不是自动执行。不要把 HA Cloud 绑定进课堂。 |
| [node-red/node-red](https://github.com/node-red/node-red) | 23922 | Apache-2.0 | 边 | **边31 本地场景联动流（灯+人体+告警）** | 边03、综02 | 课堂可行，比完整 HA 更适合 4 学时低代码联动。联动结果仍不得绕过教师确认去控大负载。 |
| [QwenLM/Qwen](https://github.com/QwenLM/Qwen) | 22102 | Apache-2.0 | 云 | **云18 室内环境班组说明草稿** | 云06、云11 | 课堂可行。继续走 DashScope `qwen-plus` 与 `DASHSCOPE_API_KEY`，不要在教室下载/训练权重。 |

**不要整仓上课的：** Home Assistant 核心仓库体量很大；xiaozhi 若按网红教程默认「语音直接开关灯」，违反「模型不控制设备」。

### 4.2 智慧住宅 Smart Residence

**已有覆盖。** 综01 已是门禁三层联调，最接近小区出入口。云04、云15 可改为物业巡检大屏。与智能家居的分界：户内灯与语音归 4.1；楼宇门禁、Zigbee 楼层网关、公共区域摄像机归本场景。Home Assistant、Frigate 两者都能做，但住宅侧更强调**多户、白名单、公共区域**。

| 仓库 | Stars | 许可证 | 层次 | 建议补充项目 | 对应已有项目 | 可行性 |
| --- | ---: | --- | --- | --- | --- | --- |
| [miguelbalboa/rfid](https://github.com/miguelbalboa/rfid) | 3052 | Unlicense | 端 | 作为端18 的常用库对照，不必单独立项 | 端18、综01 | 课堂可行（库级参考）。 |
| [omersiar/esp-rfid](https://github.com/omersiar/esp-rfid) | 1497 | MIT | 端/边 | **端28 小区门禁节点（RC522 + 本地 Web/MQTT）** | 端18、边19、综01 | 课堂可行。原项目偏 ESP8266，可迁到实验室 ESP32；白名单仍由教师文件维护，名单外转云02。 |
| [Koenkk/zigbee2mqtt](https://github.com/Koenkk/zigbee2mqtt) | 15880 | GPL-3.0 | 边 | **边32 楼宇 Zigbee 网关桥接到本地 MQTT** | 边11、边15 | **可裁剪**。需要 USB 协调器（如 CC2652），不是现有四件套标配，可作拓展课协议教学，不必每组一套。 |
| [blakeblackshear/frigate](https://github.com/blakeblackshear/frigate) | 38186 | MIT | 边 | **边33 小区出入口本地目标检测（教学视频流）** | 边17、边21、综01 | **偏重**。完整 NVR 常配合 Coral/GPU。课堂建议：教师机跑精简配置，学生只读「人/车」事件并写成 `person`/`park` 行；或改用 ESP32-CAM + 树莓派 YOLO 小模型。 |
| [thingsboard/thingsboard](https://github.com/thingsboard/thingsboard) | 22753 | GitHub 未标 SPDX | 云 | **云19 物业多设备巡检与小区看板（对照练习）** | 云04、云14、云15 | **可裁剪**。和 OneNET 对照很好，但自建偏重。建议教师演示或用公共演示，不把 ThingsBoard 云主机密钥写进学生固件；正式上云仍以 OneNET 物模型为准。 |

**过重/需注意：** Frigate 全量部署；ThingsBoard 企业版功能与付费插件不要引入课堂。

### 4.3 智慧农业 Smart Agriculture

**已有覆盖。** 近乎空白。只能从端03/端02/端22、边02/边03/边07「换情境」。数据项可用 `temp`、`hum`、`lux`、`leak`，土壤湿度建议仍用现有模拟量口径（先分档，不伪称 kPa）。

| 仓库 | Stars | 许可证 | 层次 | 建议补充项目 | 对应已有项目 | 可行性 |
| --- | ---: | --- | --- | --- | --- | --- |
| [sandeepmistry/arduino-LoRa](https://github.com/sandeepmistry/arduino-LoRa) | 1939 | MIT | 端 | **端29 棚室墒情 LoRa 短包上报**（Uno 或 ESP32 + LoRa 模块，教室内对传） | 端03、端05、边07 | 课堂可行。只做教室两端短距演示，遵守当地无线电规定，不架户外网关、不接市电泵。 |
| [kizniche/Mycodo](https://github.com/kizniche/Mycodo) | 3309 | GPL-3.0 | 边 | **边34 棚室环境边缘监测与 5V 通风指示** | 边02、边03、边28 | **可裁剪**。树莓派环境监控很贴切；其调控逻辑往往接继电器/交流负载，课堂只许 5V 小风扇或指示灯，阈值由教师工单填写。 |
| [QwenLM/Qwen](https://github.com/QwenLM/Qwen) | 22102 | Apache-2.0 | 云 | **云20 农情记录生成管护说明草稿** | 云06、云07 | 课堂可行。只根据温湿度/墒情分档数字写草稿。 |
| [FarmBot/farmbot-arduino-firmware](https://github.com/FarmBot/farmbot-arduino-firmware) / [farmbot_os](https://github.com/FarmBot/farmbot_os) / [Farmbot-Web-App](https://github.com/FarmBot/Farmbot-Web-App) | 452 / 1181 / 981 | MIT | 端/边/云 | 不立项，参观「开源农场机器人」分层 | — | **过重**。依赖 FarmBot 专用龙门与整套云服务，不适合现有器材。 |
| [OpenSprinkler/OpenSprinkler-Firmware](https://github.com/OpenSprinkler/OpenSprinkler-Firmware) | 574 | GPL-3.0 | 端（参考） | 不直接搬固件 | 端12 | **电压不符**。开源喷灌控制器常面向 24V AC 阀，禁止按原方案接入。最多借鉴「按时刻浇灌、到时必断」的状态机，执行器仍用 5V 教学件。 |

公开 GitHub 上「ESP32 智能温室」完整成品仓多数 Stars 不高、维护不稳定，故不推荐具体小仓，以免链接失效。优先用本池技能 + 上述成熟库。

### 4.4 智能车辆 Smart Vehicle

**已有覆盖。** 几乎没有车辆情境。端06、端20、端07 可改为「教学小车避障/倾角/到位」。注意：实验室禁止市电，小车请用电池组且电流由教师确认；若不便开车，可只做「超声波+姿态+摄像头推理、舵机转向演示」，不跑底盘。

| 仓库 | Stars | 许可证 | 层次 | 建议补充项目 | 对应已有项目 | 可行性 |
| --- | ---: | --- | --- | --- | --- | --- |
| [jrowberg/i2cdevlib](https://github.com/jrowberg/i2cdevlib) | 4270 | GitHub 未标 SPDX | 端 | **端30 教学小车姿态倾角与侧翻提示** | 端20 | 课堂可行。MPU6050 是端20 的常规库，车辆情境下增加俯仰/横滚阈值，输出可沿用 `pitch`。 |
| [PowerBroker2/ELMduino](https://github.com/PowerBroker2/ELMduino) | 956 | MIT | 端/边 | **端31 教学 OBD 报文解码（模拟器或教师演示车）** | 边06、云06 | **可裁剪**。教室不宜接真实上路车辆。用 ELM327 模拟器或录好的串口样本解码，再把少量字段上报；密钥与 VIN 等标识脱敏。 |
| [autorope/donkeycar](https://github.com/autorope/donkeycar) | 3554 | MIT | 边 | **边35 树莓派小车车道/循线推理（可不上路）** | 边21、端06、端11 | **可裁剪**。教学口碑好，但整车涉及电机与电池。可先在支架上只跑摄像头推理，舵机模拟转向；完整开跑需教师另申电池与场地，仍禁止市电。 |
| [tensorflow/tflite-micro](https://github.com/tensorflow/tflite-micro) / [espressif/esp-dl](https://github.com/espressif/esp-dl) | 3174 / 1250 | Apache-2.0 / MIT | 边 | **边36 端侧/边侧小模型障碍物分类** | 边21 | 课堂可行（提高项）。用现成示例模型，不在教室做 GPU 训练。 |
| [sunfounder/picar-x](https://github.com/sunfounder/picar-x) | 83 | GPL-2.0 | 边 | 若学院已购该套件可作器材说明书，不作「热门仓」主推 | — | 套件可用，但 Stars 明显低于 donkeycar，且绑定厂家硬件。 |
| [commaai/openpilot](https://github.com/commaai/openpilot) | 64293 | MIT | — | 不立项 | — | **过重**。面向实车自动驾驶计算平台，远超高职课堂与现有板卡。只可作专业认知视频，禁止接入任何实车控制。 |

### 4.5 智慧交通 Smart Traffic

**已有覆盖。** 综04 + 云14 已覆盖「教学车牌 + 车位 + 道闸舵机」，是八个场景里除家居/养老外最完整的一条。缺口在路口灯态，以及把边21「颜色/形状分拣」升级为开源中文车牌识别。

| 仓库 | Stars | 许可证 | 层次 | 建议补充项目 | 对应已有项目 | 可行性 |
| --- | ---: | --- | --- | --- | --- | --- |
| （不必新仓）复用端09、端07 | — | — | 端 | **端32 路口三色灯与到位检测教学件** | 端09、端07、综04 | 课堂可行。用印刷「停车线」与教学灯，输出 `lamp`/`arrive`。 |
| [liuruoze/EasyPR](https://github.com/liuruoze/EasyPR) | 6433 | Apache-2.0 | 边 | **边37 教学车牌边缘识别（传统视觉）** | 边21、综04 | **可裁剪**。经典中文车牌库，维护不如新 YOLO 方案活跃，适合讲清传统流程；在树莓派上实时性有限，用打印车牌、固定距离。 |
| [szad670401/HyperLPR](https://github.com/szad670401/HyperLPR) | 6297 | Apache-2.0 | 边 | 与 EasyPR 二选一作对照 | 边21、综04 | 可裁剪。同样偏经典方案。 |
| [we0091234/Chinese_license_plate_detection_recognition](https://github.com/we0091234/Chinese_license_plate_detection_recognition) | 1897 | GPL-3.0 | 边 | **边38 教学车牌 YOLO 识别**（推荐作为边21 提高项） | 边21、综04 | **可裁剪**。更贴近当前工程实践。只做推理，不在教室训练；照片留样沿用边17，名单外转云02。注意仅使用教师印发的教学牌，不上路拍摄真实社会车牌做数据集。 |
| [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | 63972 | AGPL-3.0 | 边/云 | **边39 路口行人与车辆检测教学件** | 边21 | **可裁剪**。用官方 nano 模型在树莓派上做低帧率演示。AGPL 对分发衍生作品有要求，若学生作品对外发布需教师把关。不要上云端付费训练平台。 |
| [eclipse-sumo/sumo](https://github.com/eclipse-sumo/sumo) | 4306 | EPL-2.0 | 云/仿真 | 选做：路口灯态仿真认知 | 端32 | 无硬件，适合理论课或毕业设计，不替代端边云联调。 |
| [openalpr/openalpr](https://github.com/openalpr/openalpr) | 11495 | AGPL-3.0 | 边 | 不主推 | — | 星多但项目偏旧，中文牌场景不如上述国内方案贴切。 |

云侧直接扩展 **云14**，并用 Qwen 生成「放行/拒绝说明草稿」（云06 口径）。

### 4.6 智慧校园 Smart Campus

**已有覆盖。** 没有校园情境的正式项目，但技能可拼装：教室环境（端02、端03、端08、端09）、出勤/门禁（端18、边19、综01）、多教室巡检与小程序（云04、云16）、播报草稿（云06、云11）。

**公开项目稀缺说明（本清单最需要诚实写下的一点）：** 以 `智慧校园` / `smart campus` 检索 GitHub，能找到的多是课程作业或校园 Web 管理系统，Stars 通常在数十到一百出头，且多数不是 Arduino/ESP32/树莓派硬件项目，例如 `opooc/SmartCampus`（142 Stars，2017 年齐鲁软件设计大赛，已久未更新）。**这些仓不足以作为「热门公开项目」推荐**，也不应让学生去克隆来交综合实训。

建议补项目（用已有技能 + 通用平台，不绑定低星校园仓）：

| 建议编号 | 名称 | 层次 | 硬件 | 延伸自 | 说明 |
| --- | --- | --- | --- | --- | --- |
| 端33 | 教室照度温湿度与有人感应 | 端 | Arduino Uno | 端02、端03、端08 | 只改情境与工位号字段含义，输出 `lux`/`temp`/`hum`/`person` |
| 边40 | 教室环境本地告警与出勤入库 | 边 | ESP32 + 树莓派 | 边03、边12、边19 | 照度/CO₂ 或温湿度超限本地告警；刷卡当作出勤，白名单由教师维护 |
| 云21 | 多教室巡检与课前环境播报草稿 | 云 | 树莓派 | 云04、云06、云11、云16 | OneNET 多设备巡检 + 千问草稿 + 可选小程序只读；播报须教师确认 |

协议与平台仍用 Mosquitto、Node-RED、OneNET。不要为「校园」另接一套商业锁死云。

### 4.7 智慧养老 Smart Elderly Care

**已有覆盖。** 综03 已把「久未活动 + 异常声响」做成核心规则，并写明健康传感与家属通知是规划路线。白名单字段已预留 `fall`、`heart`，补项目正好填这两环。必须强调：**教学件不是医疗器械，读数不标定、不做诊断、不自动外呼家属。**

| 仓库 | Stars | 许可证 | 层次 | 建议补充项目 | 对应已有项目 | 可行性 |
| --- | ---: | --- | --- | --- | --- | --- |
| [jrowberg/i2cdevlib](https://github.com/jrowberg/i2cdevlib) | 4270 | GitHub 未标 SPDX | 端 | **端34 姿态倾角跌倒初判** | 端20、综03 | 课堂可行。手腕/胸前教学佩戴件，超过教室倾角阈值且保持若干秒则 `fall=1`。用教师演示动作，不做真实跌倒考核。 |
| [sparkfun/SparkFun_MAX3010x_Sensor_Library](https://github.com/sparkfun/SparkFun_MAX3010x_Sensor_Library) | 289 | GitHub 未标 SPDX | 端 | **端35 脉搏教学采集** | 综03（规划中的健康传感） | 课堂可行。MAX30102 输出只作相对值 `heart`，工单写明「未标定、非诊疗」。Stars 不及平台级仓库，但是该传感器事实上的常用库。 |
| [zhahoi/yolov8-pose-fall-detection](https://github.com/zhahoi/yolov8-pose-fall-detection) | 138 | Apache-2.0 | 边 | **边41 视觉跌倒辅助识别（教学视频）** | 边21、综03 | **可裁剪**。Stars 不高，但技术路线清楚（姿态关键点 + 规则），比从零写合适。只在树莓派对教学录像/教师表演推理，画面不上传公网、不进大模型。 |
| [taufeeque9/HumanFallDetection](https://github.com/taufeeque9/HumanFallDetection) | 357 | MIT | 边 | 对照用的多路视觉方案 | 综03 | **偏重**。多路摄像头实时检测超出单组课时，可作演示。 |
| [QwenLM/Qwen](https://github.com/QwenLM/Qwen) / 可选 [Qwen-Agent](https://github.com/QwenLM/Qwen-Agent)（17307 Stars，Apache-2.0） | 22102 | Apache-2.0 | 云 | **云22 看护说明草稿与教师确认通知** | 云06、云02、综03 | 课堂可行。草稿只根据 `person`/`fall`/`sound`/`heart` 数字生成；教师确认前不得短信/电话/控制设备。Qwen-Agent 不要打开可执行工具。 |

### 4.8 智慧安防 Smart Security

**已有覆盖。** 门禁（综01）与照片留样（边17）、视觉分类（边21）、人体感应（端08）已具备安防元件，缺「侦测–留样–本地识别–说明草稿」的产品化情境。公共区域监控也可服务智慧住宅，本场景更强调安防事件本身。

| 仓库 | Stars | 许可证 | 层次 | 建议补充项目 | 对应已有项目 | 可行性 |
| --- | ---: | --- | --- | --- | --- | --- |
| [espressif/esp32-camera](https://github.com/espressif/esp32-camera) | 2863 | Apache-2.0 | 边 | 边17 的官方驱动对照 | 边17 | 课堂可行（库级）。 |
| [s60sc/ESP32-CAM_MJPEG2SD](https://github.com/s60sc/ESP32-CAM_MJPEG2SD) | 1808 | AGPL-3.0 | 边 | **边42 移动侦测短视频/JPEG 留样** | 边17 | 课堂可行。把「不良品留样」改成「安防事件留样」；SD 卡不出校、画面不含真实访客脸部也可用玩偶/纸板目标。注意 AGPL。 |
| [espressif/esp-who](https://github.com/espressif/esp-who) | 2188 | GitHub 未标 SPDX | 边 | **边43 教学人脸检测（非识别考勤上云）** | 边21、综01 | **可裁剪**。只做「有人脸/无人脸」教学判定，或仅用教师提供的教学照片。禁止采集学生生物特征上传 OneNET 或大模型。名单放行仍用 RFID（综01），不要用识别分数直接开门。 |
| [motioneye-project/motioneye](https://github.com/motioneye-project/motioneye) | 4740 | GPL-3.0 | 边 | **边44 树莓派本地摄像头看板** | 边16、边17 | 课堂可行。比 Frigate 轻，适合「能看、能留样、能本地告警」。服务仅监听实训室内网。 |
| [blakeblackshear/frigate](https://github.com/blakeblackshear/frigate) / [ultralytics/ultralytics](https://github.com/ultralytics/ultralytics) | 38186 / 63972 | MIT / AGPL-3.0 | 边 | 提高项：本地人物检测 | 边21 | Frigate 全量偏重；YOLO nano 在树莓派上更贴近课时。 |
| [QwenLM/Qwen](https://github.com/QwenLM/Qwen) | 22102 | Apache-2.0 | 云 | **云23 安防事件说明草稿** | 云06、云02 | 课堂可行。只根据事件计数与时间写草稿，模型不见原图为宜。 |

---

## 5. 过重、锁死与合规（汇总）

| 类型 | 仓库或做法 | 建议 |
| --- | --- | --- |
| 实车自动驾驶，远超课堂 | [commaai/openpilot](https://github.com/commaai/openpilot)（64293 Stars，MIT） | 仅认知，禁止接入实车 |
| 专用农场机器人 + 自有云 | FarmBot 三件套 | 参观分层即可 |
| 完整家居/安防操作系统 | Home Assistant 全家桶、Frigate 全量 NVR | 教师演示机或精简配置，不作为 4 学时必做 |
| 24V AC 灌阀 / 市电负载 | OpenSprinkler 原方案、Mycodo 默认可控交流负载 | 只保留逻辑，执行器改 5V |
| 大模型本地训练 / GPU | 下载 Qwen3 权重、YOLO 大规模训练、Ultralytics 付费云平台 | 推理用现成小模型；文本用 DashScope `qwen-plus` |
| 官方 OneNET SDK 星少且偏旧 | [cm-heclouds/MQTT](https://github.com/cm-heclouds/MQTT)（120 Stars，BSD-3-Clause，最后推送约 2019-02） | 可作协议对照，课堂仍以现有云01 物模型上报与官方在线文档为准，不要把过期 SDK 当唯一教材 |
| 语音助手默认控设备 | xiaozhi-esp32、Qwen-Agent 工具调用 | 必须改成「申请 + 教师确认」 |
| 人脸/真实车牌/健康数据 | ESP-WHO、车牌 YOLO、MAX30102、跌倒视频 | 教学目标与教学牌，不出公网，不进大模型，不做诊疗与自动开门 |
| 许可证需留意 | Ultralytics、ESP32-CAM_MJPEG2SD、openalpr 为 AGPL-3.0 | 若作品对外发布，教师需说明传染性义务 |

## 6. 如何放进工作坊（不改必做）

1. **资源池选做，不进第 1–4 学期必做表。** 与现有「资源池项目仍按学期建议使用」的写法一致。
2. **综合实训允许「同一技能、更换情境」。** 例如把综02 做成完整家居（加边29/边31/综05），把综01 扩展为住宅门禁+公共区域留样，把综03 补上端34/端35，把综04 的识别从颜色分拣升级到边38。新综合项目建议：综06 棚室管护、综07 教学小车避障、综08 教室环境与出勤。
3. **先改情境与工单，再引入开源仓。** 学生仍输出 `@E`/`@G` 与白名单 JSON；开源仓只提供驱动、网关或推理思路。
4. **一个场景选 1 条端–边–云短链即可**，不要在同一学期堆 HA + Frigate + ThingsBoard。
5. **教师预装与脱敏。** LoRa 模块、Zigbee 协调器、小车底盘、ESP32-CAM 支架、MAX30102、打印车牌/教学卡，均列入选做器材，不摊进必做预算。
6. **编号审定后再写课程标准。** 上文端25 起的编号是草案，避免与后续院内扩容冲突。
7. **官方文档与开源仓分工。** 开源仓提供可运行参考；官方教程提供正当、可引用的步骤与协议说明。两者都是资源池选做教材，不改变必做项目。涉及「模型/语音直接控设备」的官方页（如百炼指令模块、RainMaker 语音助手、扣子可写插件）只作认知，课堂仍走「草稿 + 教师按云02 确认」。

## 7. 核查说明与未能确认事项

- 星数与许可证核查时间：2026-12-03（Asia/Singapore，UTC+8），数据来自 GitHub API 返回的 `stargazers_count` 与 `license.spdx_id`。
- 下列仓库在 GitHub 上许可证字段为 null 或 `NOASSERTION`，本文写「GitHub 未标 SPDX」，未去翻 LICENSE 文件做法律鉴定：`esphome/esphome`、`letscontrolit/ESPEasy`、`thingsboard/thingsboard`、`emqx/emqx`、`eclipse-mosquitto/mosquitto`、`espressif/esp-who`、`jrowberg/i2cdevlib`、`sparkfun/SparkFun_MAX3010x_Sensor_Library`、`QwenLM/Qwen3`。
- `cm-heclouds/OneNET_AIO_c` 与 `cm-heclouds/studio-acc-sdk-java` 是官方组织下的仓，但 Stars 分别仅为 1 与 4，且多年少有推送，故不作为「热门项目」列入主表，只在文中提示官方组织为 [cm-heclouds](https://github.com/cm-heclouds)。
- 智慧校园方向没有找到同时满足「公开、较热门、仍维护、以 Uno/ESP32/树莓派物联网硬件为主」的仓库；如后续发现，应再核查 Stars 后再入库。
- 未把搜索里大量出现、但与本课无关的高星仓库（如音乐标签器 Picard、智能合约、通用安卓工具）写入推荐。

## 8. 官方网站教程与示例项目（2026-12-03 增补）

本节补开题提出的第二类来源：乐鑫（ESP32）、通义千问（阿里云百炼 / DashScope）、扣子（Coze）、中国移动 OneNET，以及与本课栈匹配的 Arduino 官方文档、Ultralytics YOLO 官方指南、树莓派官方文档。前面第 3–7 节的 GitHub 推荐全部保留，互为补充。

约定：

- 类型分为 **教程系列**（分步 workshop / built-in example）、**文档指南**（协议或 API 说明，常带示例）、**官方示例索引**（官方维护的 example 列表）。
- 优先中文官方页；若只有英文官方页，在表中注明。
- 课堂边界不变：禁止市电、仅 5V 小负载；密钥进环境变量；本地 MQTT 不映射公网；通义千问与扣子只出草稿，教师确认前不进已审、不能驱动设备。
- 下列链接均在 2026-12-03（Asia/Singapore，UTC+8）访问得到 HTTP 200，并核对了页面标题或官方 `page-data` 中的教程标题。树莓派摄像机软件文档在普通 curl 下会遇到站点防护页，改由可读取的页面正文核对。

### 8.1 按厂商：最值得进课堂的官方页

**乐鑫 Espressif（端 / 边）。** 入门用 [ESP-IDF 快速入门（中文）](https://docs.espressif.com/projects/esp-idf/zh_CN/stable/esp32/get-started/index.html)；配网对照 [统一配网](https://docs.espressif.com/projects/esp-idf/zh_CN/stable/esp32/api-reference/provisioning/provisioning.html) 与边01；MQTT 用 [ESP-MQTT 中文指南](https://docs.espressif.com/projects/esp-mqtt/zh_CN/latest/esp32/index.html) 与 [ESP-Techpedia MQTT 示例](https://docs.espressif.com/projects/esp-techpedia/zh_CN/latest/esp-friends/get-started/case-study/protocols-examples/mqtt-examples/index.html) 对照边11。动手课可参考官方 [ESP-IDF Workshop: Basic](https://developer.espressif.com/workshops/esp-idf-basic/)（HTTP 控灯 + 环境传感器网关，灯只用 5V）。边缘推理看 [ESP-DL 入门指南（中文）](https://docs.espressif.com/projects/esp-dl/zh_CN/latest/getting_started/readme.html) 与 [esp-dl 官方示例列表](https://components.espressif.com/components/espressif/esp-dl/examples)（含 YOLO 检测/姿态、行人、运动检测等）。语音入口对照 [ESP-SR 入门指南（中文）](https://docs.espressif.com/projects/esp-sr/zh_CN/latest/esp32/getting_started/readme.html)，只作识别与草稿，不直接控设备。Arduino-ESP32 有官方 [Tutorials 索引](https://docs.espressif.com/projects/arduino-esp32/en/latest/tutorials/tutorials.html)（英文）。[IoT Introduction with RainMaker](https://developer.espressif.com/workshops/iot-introduction-with-rainmaker/) 是完整家居云实训，但云平台是乐鑫 RainMaker 而非 OneNET，且含 Google Home 语音控设备——只作对照，不改本课云平台，语音不得绕过云02。

**通义千问 / 阿里云百炼（云）。** 与云06 最贴近的是：[获取与配置 API Key](https://help.aliyun.com/zh/model-studio/get-api-key)（官方亦要求把 Key 放到环境变量）、[OpenAI 兼容 Chat](https://help.aliyun.com/zh/model-studio/qwen-api-via-openai-chat-completions)、[如何通过 OpenAI 接口调用千问](https://help.aliyun.com/zh/model-studio/compatibility-of-openai-with-dashscope)、[文本生成](https://help.aliyun.com/zh/model-studio/text-generation)、[多轮对话](https://help.aliyun.com/zh/model-studio/multi-round-conversation)、[模型大全](https://help.aliyun.com/zh/model-studio/models)（用于核对 `qwen-plus`）。视觉草稿可参考 [视觉理解](https://help.aliyun.com/zh/model-studio/vision) 与 [通义千问 VL 的 OpenAI 调用](https://help.aliyun.com/zh/model-studio/qwen-vl-compatible-with-openai)，只用教师提供的教学图，原图尽量不进模型。[Function Calling](https://help.aliyun.com/zh/model-studio/qwen-function-calling)、[指令模块控制硬件](https://help.aliyun.com/zh/model-studio/device-control) 与 [设备端 C SDK](https://help.aliyun.com/zh/model-studio/mmi-rtos-sdk) **不得按原文把模型接到灯/继电器**，仅作能力认知。

**扣子 Coze（云，对应云11）。** 直接对应本课 HTTPS 调用的是 [执行工作流](https://docs.coze.cn/developer_guides_workflow_run) 与 [通过 API 运行应用工作流](https://docs.coze.cn/guides_run_app_as_api)。令牌按 [添加个人访问令牌](https://docs.coze.cn/developer_guides_pat)、[准备工作](https://docs.coze.cn/developer_guides_preparation)、[鉴权方式概述](https://docs.coze.cn/developer_guides_authentication)、[API 介绍](https://docs.coze.cn/developer_guides_coze_api_overview) 配置到 `COZE_API_KEY`，工作流编号走 `COZE_WORKFLOW_ID`。编排概念见 [低代码工作流介绍](https://docs.coze.cn/guides_workflow) 与 [使用低代码工作流](https://docs.coze.cn/guides_use_workflow)。官方已说明低代码开发平台不再向部分新用户开放，课堂以 **API 运行已发布工作流** 为主，输出仍只是播报/说明草稿。

**OneNET（云，对应云01–云05、云09–云10）。** 主线按物模型走：[什么是物模型？](https://open.iot.10086.cn/doc/iot_platform/book/device-connect&manager/thing-model/introduce.html)、[设备接入流程](https://open.iot.10086.cn/doc/iot_platform/book/device-connect&manager/device-process.html)、[接入安全认证](https://open.iot.10086.cn/doc/iot_platform/book/device-connect&manager/device-auth.html)（与本课 `version=2018-10-31`、HMAC-SHA1 令牌一致）、[MQTT 最佳实践](https://open.iot.10086.cn/doc/iot_platform/book/device-connect&manager/MQTT/mqtt-example.html)、[设备属性/事件](https://open.iot.10086.cn/doc/iot_platform/book/device-connect&manager/thing-model/protocol/OneJSON/property&event.html)、[通信主题](https://open.iot.10086.cn/doc/iot_platform/book/device-connect&manager/MQTT/topic.html)。产品定义可对照 [物模版库](https://open.iot.10086.cn/doc/iot_platform/book/device-connect&manager/thing-template.html)。平台总览见 [功能介绍](https://open.iot.10086.cn/doc/iot_platform/book/introduce/introduce.html)。另有较旧的 [MQTT 接入说明](https://open.iot.10086.cn/doc/book/device-develop/multpro/MQTT/MQTT-manual.html)（数据流 / `$dp` 风格），不要与物模型主题混用；课堂以物模型文档为准。

**Arduino 官方（端）。** 已核实的内置教程（英文，标题来自官方 page-data）：[Built-in Examples 索引](https://docs.arduino.cc/built-in-examples/)、[Debounce on a Pushbutton](https://docs.arduino.cc/built-in-examples/digital/Debounce/)（端01）、[How to Wire and Program a Button](https://docs.arduino.cc/built-in-examples/digital/Button/)、[Analog Input](https://docs.arduino.cc/built-in-examples/analog/AnalogInput/)（端05）、[Ping Ultrasonic Range Finder](https://docs.arduino.cc/built-in-examples/sensors/Ping)（端06）、[Servo Motor Basics with Arduino](https://docs.arduino.cc/learn/electronics/servo-motors)（端11，仅 5V 舵机）。Arduino 库登记页（DHT、IRremote、MFRC522 等）本次未能从页面正文核出稳定标题，故不列入，以免把未核实页当成教程。

**Ultralytics YOLO 官方指南（边，可辅云侧说明草稿）。** 部署看 [Raspberry Pi Setup Guide](https://docs.ultralytics.com/guides/raspberry-pi)；任务基础看 [Object Detection](https://docs.ultralytics.com/tasks/detect)、[Pose Estimation](https://docs.ultralytics.com/tasks/pose)、[Track](https://docs.ultralytics.com/modes/track)。场景型指南（均为官方 Solution / Guide，属教程型文档而非单独硬件仓）：[Parking Management](https://docs.ultralytics.com/guides/parking-management) 对综04/云14；[Security Alarm System](https://docs.ultralytics.com/guides/security-alarm-system) 对智慧安防；[Object Counting](https://docs.ultralytics.com/guides/object-counting) 与 [Region Counting](https://docs.ultralytics.com/guides/region-counting) 对智慧工厂（官方写明传送带计数、生产区域）；[Speed Estimation](https://docs.ultralytics.com/guides/speed-estimation) 对智慧交通；[Heatmaps](https://docs.ultralytics.com/guides/heatmaps) 对智慧零售（官方写明 Retail Heatmap）；[Distance Calculation](https://docs.ultralytics.com/guides/distance-calculation) 可作工厂安全距离的教学演示（像素距离，未标定）。农业仅有 [Global Wheat Head 数据集说明](https://docs.ultralytics.com/datasets/detect/globalwheat2020)，不是完整端边云项目，只可作认知，不在教室训练。推理用现成小模型；注意 AGPL。

**树莓派官方（边）。** 已核对正文：[Cameras software 文档](https://www.raspberrypi.com/documentation/accessories/camera-software.html)（Picamera2 / `rpicam-still` 等）、[Getting started with the Camera Module](https://projects.raspberrypi.org/en/projects/getting-started-with-picamera)（官方项目，拍照与短视频，可延伸边17）。二者均应只在实训室内网使用。Foundation 上还有 Physical Computing、Parent Detector、Weather Logger 等项目入口，但本次抓取只得到需 JavaScript 的空壳，**未列入已核实教程**。

### 8.2 场景 × 层次：官方页对照（含增列场景）

单元格只放本节已核实的官方页；GitHub 仓仍见第 3 节矩阵。智慧校园仍然偏薄。

| 场景 | 端侧 | 边侧 | 云侧 |
| --- | --- | --- | --- |
| 智能家居 | Arduino 按键/模拟量/舵机教程；Arduino-ESP32 Tutorials 索引 | ESP-IDF Workshop、统一配网、ESP-MQTT / Techpedia MQTT、ESP-SR（语音只出草稿）；RainMaker 工作坊仅对照 | 百炼 API Key / Chat / 文本 / 多轮；扣子执行工作流；OneNET 物模型。勿用指令模块或 RainMaker 语音直接控设备 |
| 智慧住宅 | 同上（门禁执行仍用本池 RFID+舵机，缺已核实的官方门禁教程） | 配网、MQTT、ESP-DL 行人检测示例；YOLO 检测/区域计数 | OneNET 多设备与物模版；千问巡检说明草稿；扣子播报草稿 |
| 智慧农业 | Arduino Analog Input、DHT 类技能仍用本池端03（官方 DHT 库页未核实） | ESP-IDF Workshop 传感器网关；ESP-DL 示例；小麦数据集只作认知 | OneNET 属性上报 + 千问农情草稿 |
| 智能车辆 | Ping 超声波、舵机教程（避障教学件，5V / 电池须教师确认） | YOLO 检测与跟踪、距离估算（教学视频，不上路） | 千问诊断/说明草稿；OneNET 上报少量字段 |
| 智慧交通 | 复用本池三色灯/到位，官方端侧无路口专题 | [Parking Management](https://docs.ultralytics.com/guides/parking-management)、[Speed Estimation](https://docs.ultralytics.com/guides/speed-estimation)、Track、检测 | 云14 + OneNET + 千问放行说明草稿 |
| 智慧校园 | 官方几乎无「智慧校园」专题：复用 Arduino 按键/模拟量与本池教室环境 | 树莓派摄像文档、YOLO 区域计数可改教室占用（教学视频） | OneNET 多设备巡检 + 千问/扣子课前播报草稿。**官方硬件教程稀缺** |
| 智慧养老 | Arduino 无跌倒专题：仍用本池端20 倾角 | ESP-DL YOLO 姿态示例、[Pose Estimation](https://docs.ultralytics.com/tasks/pose)；画面不上传 | 千问看护草稿 + 云02；禁用 Function Calling 外呼 |
| 智慧安防 | 本池人体/到位；无额外已核实官方端侧安防课 | [Security Alarm System](https://docs.ultralytics.com/guides/security-alarm-system)、ESP-DL 行人/运动检测、树莓派摄像文档与 Camera Module 入门 | 千问事件说明（不宜见原图）+ OneNET 事件上报 |
| 智慧工厂（增列） | 本池工位项目已覆盖传感与执行，用官方 Debounce/Ping/Servo 作对照教材即可 | [Object Counting](https://docs.ultralytics.com/guides/object-counting)、[Region Counting](https://docs.ultralytics.com/guides/region-counting)、[Distance Calculation](https://docs.ultralytics.com/guides/distance-calculation)、ESP-DL 检测示例；[ESP-Modbus](https://docs.espressif.com/projects/esp-modbus/en/stable/esp32/) 只作协议教学 | OneNET 物模型对账与千问班组说明（云05/云06），不要再复制整套工厂项目 |
| 智慧零售（增列） | 无必须新做的端侧；人感/计数可复用端08、端01 | [Heatmaps](https://docs.ultralytics.com/guides/heatmaps)、区域计数（官方写明零售客流）；只用教学录像，不拍摄真实顾客 | 千问客流说明草稿 + 云15 类看板；模型不见原视频为宜 |

### 8.3 建议如何接到已有项目编号

| 官方资源 | 类型 | 层次 | 主要对应 | 课堂用法要点 |
| --- | --- | --- | --- | --- |
| ESP-IDF 快速入门（中文） | 教程系列 | 边 | 边01 及后续 ESP32 课 | 环境安装对照，不改变本课数据行格式 |
| 统一配网（中文） | 文档指南 | 边 | 边01 | 学 BLE/SoftAP 配网思路，密钥与 Wi-Fi 口令不写进固件仓库 |
| ESP-MQTT / Techpedia MQTT 示例 | 文档指南 / 教程系列 | 边 | 边11 | 只连实训室本地代理，不映射公网 |
| ESP-IDF Workshop: Basic | 教程系列 | 边 | 边03、边09、综02 | HTTP 控 5V LED、读环境传感器；不要接市电负载 |
| ESP-DL 入门 + esp-dl examples | 教程系列 / 官方示例索引 | 边 | 边21、安防、养老、工厂 | 用现成示例做推理；人脸/行人只用教学目标 |
| ESP-SR 入门（中文） | 教程系列 | 边 | 综02、综05 | 语音识别结果转申请草稿，不直接开关灯；可能需官方音频开发板 |
| RainMaker IoT 工作坊 | 教程系列 | 端/边/云对照 | 综02 | 不替换 OneNET；禁止语音助手直接控设备 |
| ESP-Modbus 编程指南 | 文档指南 | 边 | 智慧工厂协议选做 | 用 USB-RS485 或串口模拟，禁止接市电柜与工业强电 |
| Arduino Debounce / Button | 教程系列 | 端 | 端01 | 官方去抖与按键接线对照 |
| Arduino Analog Input | 教程系列 | 端 | 端05 | 旋钮/模拟量分档对照 |
| Arduino Ping 超声波 | 教程系列 | 端 | 端06 | 测距对照；交通/车辆避障可换情境 |
| Arduino Servo Basics | 教程系列 | 端 | 端11 | 仅 5V 舵机，角度限制沿用工单 |
| OneNET 物模型 / 接入流程 / 属性事件 / Topic | 文档指南 | 云 | 云01、云02、云10 | 本课上云主教材 |
| OneNET 接入安全认证 | 文档指南 | 云 | 云01、云09 | 令牌算法对照；产品号与密钥只放环境变量 |
| OneNET MQTT 最佳实践 | 教程系列 | 云 | 云01 | 用 MQTT 客户端做属性上报演示后，再回到树莓派程序 |
| OneNET 物模版库 / 功能介绍 | 文档指南 | 云 | 云04 及场景化产品定义 | 选模版时仍用教室字段，不导入企业保密功能点 |
| 百炼获取 API Key、Chat、文本生成、多轮、模型大全 | 文档指南 / 教程系列 | 云 | 云06、云07、云08、云18 等草稿课 | `DASHSCOPE_API_KEY`，模型 `qwen-plus`，只写草稿 |
| 百炼视觉理解 / VL 接口 | 文档指南 | 云 | 综04、安防说明草稿（选做） | 只用教学图；确认前不进已审 |
| 百炼 Function Calling、指令模块、设备端 SDK | 文档指南 | 云（认知） | — | **禁止**按文档把工具/指令接到执行器 |
| 扣子 PAT / 准备工作 / 执行工作流 API | 文档指南 / 教程系列 | 云 | 云11 | `COZE_API_KEY`、`COZE_WORKFLOW_ID`；输出当播报草稿 |
| Ultralytics Raspberry Pi 指南、Detect / Pose / Track | 文档指南 | 边 | 边21、综03、综04 | 小模型推理，不在教室训练 |
| Ultralytics Parking / Security / Counting / Heatmaps / Speed | 文档指南（场景方案） | 边 | 综04、安防、工厂、零售、交通 | 教学视频或打印件；注意 AGPL |
| 树莓派 Camera software 与 Camera Module 入门项目 | 文档指南 / 官方项目 | 边 | 边17 | 内网留样，不出校、不进大模型为宜 |

### 8.4 为何增列智慧工厂、智慧零售

**智慧工厂 Smart Factory。** 现有 73 项几乎都写的是装配工位与质检，技能链其实已经是工厂方向，再按「工厂」重写一遍项目会造成重复。增列的理由是：给这条主线一个与开题八场景并列的**场景标签**，并补上池子里较弱、但有官方教材的两环——传送带/区域计数（Ultralytics Object Counting、Region Counting）和工业总线认知（ESP-Modbus）。端侧继续用端01–端24，不必新编一套工位项目；云侧继续用云05 对账、云06 班组说明。物流仓储的传送带计数在官方 Object Counting 页中作为应用出现，与工厂高度重叠，**不单列智慧物流**，以免把同一篇指南拆成两个场景。

**智慧零售 Smart Retail。** 池子没有零售情境，但 Ultralytics 官方 [Heatmaps](https://docs.ultralytics.com/guides/heatmaps) 明确给出 Retail Heatmap，Region Counting 也可用于货架/通道占用。适合作为边侧选做：树莓派对教学录像做热力或分区计数，再把计数写成白名单字段，由千问写说明草稿。约束：不拍摄真实顾客，不做生物识别，画面不出公网。

### 8.5 评估后未单列的场景

| 候选场景 | 结论 | 原因 |
| --- | --- | --- |
| 智慧物流 / 仓储 | **并入智慧工厂，不单列** | 已核实的官方材料主要是 Ultralytics 传送带计数，与工厂同一指南 |
| 智慧医疗 | **不单列** | 未找到契合本课板卡、可上课的官方 AIoT 医疗项目；健康传感仍放在智慧养老，并坚持「非医疗器械、不诊疗、不自动外呼」 |
| 智慧能源 | **不单列** | RainMaker 文档提到 energy monitoring 品类，但未找到可独立上课的官方电能计量实训（且会把云平台从 OneNET 拉开）；工业电表还涉及市电，与课堂边界冲突 |
| 智慧环保 | **不单列（本轮）** | 检索到树莓派 Weather Logger / Weather Station 等官方项目入口，但页面为前端空壳，正文未能核实，故暂不入库 |
| 智慧园区 | **不单列** | 与校园、住宅、安防、交通重叠，缺少独立的官方硬件教程 |

智慧校园仍然是官方与 GitHub 两边都偏薄的方向：用本池教室环境 + 出勤拼装，配 OneNET 巡检与千问/扣子草稿即可。

### 8.6 本节核查与未核实项

- 核查日：2026-12-03（Asia/Singapore，UTC+8）。乐鑫、百炼、扣子、OneNET、Ultralytics 页均为 HTTP 200 且标题可核对。Arduino 内置教程除页面 200 外，用官方 `page-data.json` 核对了英文标题（Debounce on a Pushbutton、How to Wire and Program a Button、Analog Input、Ping Ultrasonic Range Finder、Servo Motor Basics with Arduino）。
- [模型大全](https://help.aliyun.com/zh/model-studio/models) 由 `.../getting-started/models` 重定向而来，表中写最终地址。
- `https://docs.espressif.com/projects/esp-modbus/zh_CN/stable/esp32/` 返回 404，故只推荐已核实的[英文 ESP-Modbus 指南](https://docs.espressif.com/projects/esp-modbus/en/stable/esp32/)。
- Arduino 内置 `.../digital/Blink/` 返回 404，未列入。Arduino 库登记页（DHT、IRremote、MFRC522 等）未能核出稳定正文标题，未列入。
- `raspberrypi.com` 文档在 curl 下可能出现防护页；[Camera software](https://www.raspberrypi.com/documentation/accessories/camera-software.html) 已通过可读取的页面正文核实。[getting-started-with-picamera](https://projects.raspberrypi.org/en/projects/getting-started-with-picamera) 同样核到了项目正文。同站 Physical Computing、Parent Detector、Weather Logger、Build your own weather station 等入口本次只返回需 JavaScript 的空壳，**不算已核实**，也因此未把智慧环保写成正式场景。
- 未把厂商市场首页上的「工业 / 能源 / 环保解决方案」宣传语当作可上课教程。
