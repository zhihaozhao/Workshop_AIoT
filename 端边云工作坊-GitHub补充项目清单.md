# 端边云工作坊 GitHub 补充项目清单

> 面向烟台工程职业技术学院《物联网应用技术》教改开题中的「端边云生产项目」资源池。  
> 本文是**可选资源池补充建议**，不改变现有 73 个项目的必做名单、认证准入与学时安排。  
> GitHub Stars、许可证以 **2026-12-03（Asia/Singapore，UTC+8）** 通过 GitHub Repositories / Search API 当场核查的结果为准；未在页面上看到 SPDX 的，记为「GitHub 未标 SPDX」，不强行猜测。

## 1. 目的与用法

现有项目池（端01–端24、边01–边28、云01–云17、综01–综04，共 73 项）技能链条完整，但**生产情境几乎全部落在消费电子装配工位 / 质检产线**。开题希望在不丢掉端–边–云分层的前提下，按八个行业场景组织选题，便于分层教学、毕业设计与综合实训「换皮不换骨架」。

建议用法：

- 必做项目、课程微认证与智联工程师认证名单保持不变。
- 下列建议编号（端25 起、边29 起、云18 起、综05 起）仅供教师审定后入库，入库前仍按现有文档体例改写：教学化情境、教室阈值、`@E`/`@G`/JSON 白名单、OneNET 物模型、通义千问只出草稿。
- 公共开源仓库只作**参考实现与协议样例**，不要整仓搬进课堂；密钥仍放环境变量，实训室 MQTT 不映射公网。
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

总判：池子强在「工位传感–边缘汇聚–OneNET–千问草稿」这条工厂技能链；弱在农业、车辆，以及家居/住宅/校园/安防/养老的**场景化选题**。补项目时应改情境、复用技能，而不是另起一套协议。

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

## 7. 核查说明与未能确认事项

- 星数与许可证核查时间：2026-12-03（Asia/Singapore，UTC+8），数据来自 GitHub API 返回的 `stargazers_count` 与 `license.spdx_id`。
- 下列仓库在 GitHub 上许可证字段为 null 或 `NOASSERTION`，本文写「GitHub 未标 SPDX」，未去翻 LICENSE 文件做法律鉴定：`esphome/esphome`、`letscontrolit/ESPEasy`、`thingsboard/thingsboard`、`emqx/emqx`、`eclipse-mosquitto/mosquitto`、`espressif/esp-who`、`jrowberg/i2cdevlib`、`sparkfun/SparkFun_MAX3010x_Sensor_Library`、`QwenLM/Qwen3`。
- `cm-heclouds/OneNET_AIO_c` 与 `cm-heclouds/studio-acc-sdk-java` 是官方组织下的仓，但 Stars 分别仅为 1 与 4，且多年少有推送，故不作为「热门项目」列入主表，只在文中提示官方组织为 [cm-heclouds](https://github.com/cm-heclouds)。
- 智慧校园方向没有找到同时满足「公开、较热门、仍维护、以 Uno/ESP32/树莓派物联网硬件为主」的仓库；如后续发现，应再核查 Stars 后再入库。
- 未把搜索里大量出现、但与本课无关的高星仓库（如音乐标签器 Picard、智能合约、通用安卓工具）写入推荐。
