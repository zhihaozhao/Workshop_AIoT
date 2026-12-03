# -*- coding: utf-8 -*-
"""B3 机器视觉方向 6 个项目：边29-边34。

承担课程暂用通用名《机器视觉技术应用》（培养方案无同名课程，
最近者为《机器学习技术应用》，待培养方案修订时对齐）。
全部资源池选做，树莓派 + OpenCV，经典视觉方法（非神经网络），
与边21（板端 AI 推理）形成"传统算法↔AI 推理"对照链。
原图与原视频不出边侧，输出只有类别/状态文本（item 复用白名单）。
"""
from edge_projects import add as add_edge

CV_COURSE = "《机器视觉技术应用》"
CV_PREP = "树莓派已装 Python 3，执行 pip install opencv-python-headless numpy。"

add_edge(
id="边29", title="OpenCV 图像采集与基础操作", semester="3", must=False, mcu="树莓派",
lang="python", course=CV_COURSE,
domain="物联网应用开发", support="机器视觉方向入门（课名为通用名，待对齐）；从边17留样照片读起",
item="photo",
scene="边17 的 ESP32-CAM 在 SD 卡留了不少不良品照片。本课把这些照片拷到树莓派，练视觉课的第一步：读图、看尺寸和通道、转灰度、另存。摄像头作为没有照片时的备用取图途径。",
quality="照片只在边侧处理，不拷出实训室、不进公网。打印的尺寸、通道数要和看图软件一致，不凭感觉。",
knowledge="图像在程序里的样子（高度×宽度×通道的数组）、BGR 与灰度、imread/imwrite 的路径纪律。",
skill="能读取一张留样照片，打印尺寸与通道，输出一张灰度图。",
prep=CV_PREP + "把边17 SD 卡中的 2-3 张留样照片拷到本课目录，命名 sample.jpg。USB 摄像头备用。",
parts="树莓派、留样照片若干、USB 摄像头（备用）。",
wiring="摄像头插 USB。无其他接线。",
point="imread 找不到文件返回 None 而不是报错，必须先判空再用。摄像头读图要检查 ret。",
evidence="终端打印出照片的尺寸与通道数；目录里多出 gray.jpg，与看原图软件的尺寸一致；拔掉照片改走摄像头也能出图。",
handoff="本课的读图与判空是边30-34 的统一入口。照片处理完留在本机，灰度图作为后续预处理的对照基准。",
pitfalls=["路径写中文或带空格，imread 静默返回 None。", "以为 OpenCV 读出来是 RGB，其实是 BGR，颜色类处理全错。", "摄像头被别的程序占用，read 一直失败。"],
explain="""视觉项目的第一步永远是把图读进来并确认读对了。OpenCV 的图是一个三维数组：高、宽、3 个通道，通道顺序是 BGR 不是 RGB——这个顺序后面所有颜色处理都会遇到。

imread 的坑在于静默失败：路径错了不抛异常，返回 None。本课立两条纪律：imread 后必判空，VideoCapture.read 必看 ret。这两条纪律在边30-34 每一课都用。

灰度化 cvtColor 是大多数预处理的第一步：三个通道变一个，后面阈值、轮廓都建立在灰度上。本课保存的 gray.jpg 是边30 的输入，文件留好。""",
code=r'''import cv2

img = cv2.imread("sample.jpg")
if img is None:
    cap = cv2.VideoCapture(0)
    ok, img = cap.read()
    cap.release()
    if not ok:
        raise SystemExit("读不到图像：检查 sample.jpg 或摄像头")
h, w, c = img.shape
print("size", w, "x", h, "channels", c)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite("gray.jpg", gray)
print("saved gray.jpg")
''')

add_edge(
id="边30", title="图像预处理三件套", semester="3", must=False, mcu="树莓派",
lang="python", course=CV_COURSE,
domain="物联网应用开发", support="机器视觉方向（课名为通用名，待对齐）；为检测课准备干净输入",
item="photo",
scene="留样照片是在工位随手拍的：光照不均、有阴影、有噪点。直接拿去做检测，轮廓全是碎的。本课练预处理三件套：高斯滤波去噪、自适应二值化抗光照不均、形态学开运算去毛刺，每一步保存一张中间图。",
quality="每个参数只动一格试效果，参数和效果对应记在工单。中间图按步骤命名，不覆盖原图。",
knowledge="卷积与滤波、全局阈值与自适应阈值的差别、形态学开运算、参数对结果的影响方向。",
skill="能对一张光照不均的照片完成滤波-二值化-形态学三步，产出可用于轮廓检测的干净二值图。",
prep="已完成边29，gray.jpg 在本课目录。pip 环境同边29。",
parts="树莓派、边29 的灰度图。",
wiring="无新增接线。",
point="自适应阈值的 31 是邻域大小，5 是常数减项：光照不均越厉害，邻域越不能太小。形态学核 3×3 起步。",
evidence="三张中间图（灰度/二值/去噪后）齐全；去噪后二值图里孤立噪点明显少于未去噪版；工单记录三组参数与效果。",
handoff="干净的二值图是边31 轮廓检测、边32 车牌定位的输入。预处理参数不通用，换一批照片要重调并记录。",
pitfalls=["全局阈值一刀切，阴影区域全黑丢失目标。", "形态学核开太大，小目标连同噪点一起被抹掉。", "预处理直接在原图上改，失败后没有对照基准。"],
explain="""预处理回答一个问题：怎么让后面的检测看到的是"干净的图"。三件套各司其职：高斯滤波把传感器噪点抹平；自适应二值化不按全图统一阈值，而是看每个像素周围 31×31 的邻域定阈值，光照不均的照片靠它保住阴影里的目标；形态学开运算（先腐蚀后膨胀）把二值图里的毛刺和小孔清理掉。

参数没有标准答案，只有方向：噪声大加滤波核，光照差调邻域与常数项，毛刺多加大形态学核。每调一次记一次效果，这是调参的基本功。

三步各存一张中间图是调试纪律：检测出问题，回看三张图就知道是哪一步丢的信息。原图永远不动，对照基准一直在。""",
code=r'''import cv2

img = cv2.imread("gray.jpg")
if img is None:
    raise SystemExit("缺少 gray.jpg（先用边29 生成）")
blur = cv2.GaussianBlur(img, (5, 5), 0)
bw = cv2.adaptiveThreshold(
    blur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY_INV, 31, 5,
)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3))
clean = cv2.morphologyEx(bw, cv2.MORPH_OPEN, kernel)
cv2.imwrite("step1_blur.jpg", blur)
cv2.imwrite("step2_binary.jpg", bw)
cv2.imwrite("step3_clean.jpg", clean)
print("saved 3 step images")
''')

add_edge(
id="边31", title="教学件轮廓检测分类", semester="3", must=False, mcu="树莓派",
lang="python", course=CV_COURSE,
domain="自动识别应用技术", support="机器视觉方向（课名为通用名，待对齐）；与端14同批教学件",
item="vision",
scene="和端14 同批的教学件（圆形、方形、三角形色块）摊在桌面上拍一张。本课用轮廓加多边形逼近判断形状：数顶点，3 个是三角形、4 个是方形、其余按圆形。输出类别文本，全程不用神经网络——这是和边21 AI 路线的对照组。",
quality="检测结果以 @G 行输出，item=vision、val 为类别文本，原图不出边侧。漏检、误检都计数，不报虚数。",
knowledge="轮廓提取、多边形逼近、面积过滤、规则法分类与 AI 分类的适用边界。",
skill="能对一张教学件合影完成轮廓检测分类，三种形状各测 5 次并统计正确率。",
prep="已完成边30。教学件与端14 同批，摆拍合影 pieces.jpg。pip 环境同边29。",
parts="树莓派、教学件若干、pieces.jpg。",
wiring="无新增接线。",
point="approxPolyDP 的 0.04 是逼近精度：越大越粗，顶点数越稳定；面积阈值 800 过滤碎轮廓。",
evidence="三种形状各测 5 次，终端 @G 行类别与实物一致；故意放一个不规则物件，它被数进总数但不影响已分类结果。",
handoff="本课与边21 同一批教学件、同一个 item=vision：边21 用 AI、本课用规则，两边结果可在边34 对照。类别文本经白名单规约可继续上行。",
pitfalls=["背景复杂不预处理就找轮廓，几百个碎轮廓淹掉目标。", "0.04 一刀切所有照片，拍照距离变了顶点数就飘。", "把规则法说成'识别率 100%'，换光照立刻露馅；如实记录条件。"],
explain="""同一个分拣任务有两条技术路线：边21 的 Edge Impulse 板端推理是 AI 路线，本课的轮廓加顶点是规则路线。规则路线的好处是零训练、可解释——每个判定都能指回"数了几个顶点"；坏处是娇气，光照、距离、背景一变就要重调参数。

技术链条：二值图找轮廓（findContours），面积小于 800 的碎轮廓丢掉，剩下的用 approxPolyDP 逼近多边形，顶点数就是形状判据。0.04 的逼近系数和 800 的面积阈值都要随拍照距离重调，这是规则法的常态。

输出走 @G 行、item=vision，与边21 完全同规约。这样两条路线的结果可以在边34 摆在一起对照——什么时候该用规则、什么时候该上 AI，对照完学生自己下结论。""",
code=r'''import cv2

def classify(contour):
    peri = cv2.arcLength(contour, True)
    approx = cv2.approxPolyDP(contour, 0.04 * peri, True)
    n = len(approx)
    if n == 3:
        return "triangle"
    if n == 4:
        return "square"
    return "circle"

img = cv2.imread("pieces.jpg")
if img is None:
    raise SystemExit("缺少 pieces.jpg（教学件合影）")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
_, bw = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
contours, _ = cv2.findContours(bw, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
found = []
for c in contours:
    if cv2.contourArea(c) < 800:
        continue
    found.append(classify(c))
for name in sorted(found):
    print("@G,id=G01,item=vision,val=" + name + ",unit=text,ok=1")
print("total", len(found))
''')

add_edge(
id="边32", title="教学车牌字符识别", semester="3", must=False, mcu="树莓派",
lang="python", course=CV_COURSE,
domain="自动识别应用技术", support="机器视觉方向（课名为通用名，待对齐）；停车路线车牌识别深化",
item="plate",
scene="边21 能认出"这是一张教学车牌卡"，本课进一步读出牌号。教师打印的教学车牌卡（如"教 A·12345"）拍照后，定位字符块、从左到右排序，逐字与教师制作的字符模板比对，拼出牌号文本。只拍打印卡，不拍真实车辆。",
quality="车牌是打印教学卡，牌号是教学号段。原图不出边侧，输出只有牌号文本；识别不出的字位如实标问号，不猜。",
knowledge="字符区域定位与排序、模板匹配、置信度阈值、文本结果与四键 JSON 的衔接。",
skill="能对 3 张教学卡完成字符识别，结果与卡面一致；对模糊字符能标出问号而不是硬猜。",
prep="已完成边30。教师打印教学车牌卡 3 张（牌号用教学号段），并提供 chars/ 模板目录（每个字符一张 32×64 灰度图）。拍摄 plate.jpg。",
parts="树莓派、教学车牌卡 3 张、chars/ 模板目录。",
wiring="无新增接线。拍摄在固定工位完成。",
point="字符块按 x 坐标排序再识别，顺序错了牌号全错。matchTemplate 分数低于 0.5 的字位输出问号。",
evidence="3 张教学卡的识别结果与卡面牌号一致；遮挡一个字符后该字位输出问号；@G 行 item=plate 的 val 与打印牌号一致。",
handoff="牌号文本（item=plate）交给边19 的文件白名单机制放行，与综04 的链路一致。照片留在边侧，上行的只有文本。",
pitfalls=["用真实车牌拍照练习，隐私边界被破坏；只用打印教学卡。", "字符块没排序就识别，牌号字符顺序错乱。", "阈值设到 0.9 以上，稍有模糊全变问号；0.5 起步按效果调。"],
explain="""边21 的板端推理回答"是不是车牌卡"，本课回答"牌号是什么"。这是停车路线车牌识别的完整两级：先检测到、再读出字。

字符识别走最朴素的模板匹配：把每个字符块缩放到 32×64，与 chars/ 目录里每个模板算 matchTemplate 分数，取最高分且过 0.5 的字符；过不了就输出问号——宁可标问号也不硬猜，这和云05 对账"对不上就标 mismatch"是同一个工程态度。

字符块排序是本课最容易翻车的一步：findContours 返回的顺序是任意的，必须按外接框 x 坐标从左到右排。输出 item=plate、val 为牌号文本，直接进白名单规约，交给边19 的 park-whitelist.txt 比对放行——综04 的链路至此不缺任何一环。""",
code=r'''import cv2, glob, os

def load_templates():
    table = {}
    for path in sorted(glob.glob(os.path.join("chars", "*.png"))):
        ch = os.path.splitext(os.path.basename(path))[0]
        table[ch] = cv2.imread(path, 0)
    return table

img = cv2.imread("plate.jpg")
if img is None:
    raise SystemExit("缺少 plate.jpg（打印教学车牌卡照片）")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, bw = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
contours, _ = cv2.findContours(bw, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
boxes = [cv2.boundingRect(c) for c in contours if cv2.contourArea(c) > 200]
boxes.sort(key=lambda b: b[0])
templates = load_templates()
if not templates:
    raise SystemExit("chars/ 模板目录为空（教师提供）")
plate = ""
for (x, y, w, h) in boxes:
    char_img = cv2.resize(bw[y:y + h, x:x + w], (32, 64))
    best, score = "?", -1.0
    for ch, tpl in templates.items():
        r = cv2.matchTemplate(char_img, cv2.resize(tpl, (32, 64)), cv2.TM_CCOEFF_NORMED)
        if r.max() > score:
            best, score = ch, r.max()
    plate += best if score > 0.5 else "?"
print("plate:", plate)
print("@G,id=G01,item=plate,val=" + plate + ",unit=text,ok=1")
''')

add_edge(
id="边33", title="跌倒姿态检测教学演练", semester="3", must=False, mcu="树莓派",
lang="python", course=CV_COURSE,
domain="自动识别应用技术", support="机器视觉方向（课名为通用名，待对齐）；养老路线视觉素材",
item="fall",
scene="养老路线的跌倒检测，视觉路线只在严格边界内演练：用教师提供的脱敏教学视频（同事演示、已获授权），不现场拍学生。程序做背景建模，跟踪人体外接框，宽高比持续躺倒判为跌倒嫌疑，输出 0/1 状态。原视频不出边侧。",
quality="素材三条纪律：教师提供、本人授权、用完即删。输出只有 fall 状态，不存帧、不截图、不上行任何画面。",
knowledge="背景建模、运动目标外接框、宽高比特征、视觉方案与多源规则方案（综03）的边界。",
skill="能对两段教学素材（站立/跌倒）运行检测，输出与素材标注一致，并复述三条素材纪律。",
prep="已完成边30。教师提供 fall_stand.mp4 与 fall_down.mp4 两段脱敏教学素材（本人授权、课堂用完即删）。pip 环境同边29。",
parts="树莓派、两段教学视频素材。",
wiring="无新增接线。",
point="宽高比 w/h 大于 1.2 判躺倒嫌疑；人走出画面（无轮廓）不判。阈值和最小面积按素材情况调。",
evidence="站立素材输出 fall=0、跌倒素材输出 fall=1；工单写明素材来源与删除确认；@G 行只有 0/1 状态。",
handoff="fall 状态与综03 的多源规则（端08+边18+边22 合成）互为印证素材：视觉路线作为选做扩展，正式链路仍以多源规则为准。状态经白名单可上行，画面永不出边侧。",
pitfalls=["现场拿手机拍同学练，隐私越界；素材只能教师提供、本人授权。", "人离开画面被判成跌倒；无轮廓时不更新状态。", "把视频帧存下来'留着以后训练用'，与素材纪律冲突。"],
explain="""跌倒检测有两条路线：综03 的多源规则（人体感应加异常声响合成 fall）是正式链路，本课的视觉路线是选做扩展，让学生看见同一种能力的另一种实现，以及它为什么被加上最严的边界。

算法保持朴素：背景建模（MOG2）把运动的人从背景里抠出来，最大轮廓的外接框宽高比大于 1.2——人站着时瘦高、躺下时扁宽——持续成立判跌倒嫌疑。这个方法会误判（蹲下系鞋带也扁），讲解时明确：所以它只作教学演练和印证素材，不作正式判据。

三条素材纪律逐字讲：教师提供、本人授权、用完即删。输出只有 0/1 状态经白名单上行，任何画面、任何帧都不离开边侧。这道边界和边17"照片不入公网"、边22"音频不出边侧"一脉相承。""",
code=r'''import cv2, sys

path = sys.argv[1] if len(sys.argv) > 1 else "fall_stand.mp4"
cap = cv2.VideoCapture(path)
if not cap.isOpened():
    raise SystemExit("打不开素材 " + path + "（教师提供的脱敏教学视频）")
sub = cv2.createBackgroundSubtractorMOG2(history=200, varThreshold=32)
kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
fall = 0
frames = 0
while frames < 300:
    ok, frame = cap.read()
    if not ok:
        break
    frames += 1
    mask = sub.apply(frame)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        continue
    c = max(contours, key=cv2.contourArea)
    if cv2.contourArea(c) < 3000:
        continue
    x, y, w, h = cv2.boundingRect(c)
    if h > 0 and w / h > 1.2:
        fall = 1
cap.release()
print("clip", path, "frames", frames, "fall", fall)
print("@G,id=G01,item=fall,val=" + str(fall) + ",unit=state,ok=1")
''')

add_edge(
id="边34", title="留样照片批量复检", semester="3", must=False, mcu="树莓派",
lang="python", course=CV_COURSE,
domain="自动识别应用技术", support="机器视觉方向（课名为通用名，待对齐）；边17照片与边21结果的对照闸",
item="vision",
scene="边17 一天能在 SD 卡存几十张不良品留样照片。本课把它们批量过一遍边30/31 的预处理加轮廓检测，每张照片生成一行复检结论（检出什么形状、几个件），汇成 recheck.csv，再和边21 的板端记录对照差异。",
quality="逐张处理逐张记录，读不出的照片标 unreadable 不跳过。对照差异如实列，不为了好看抹平。",
knowledge="批量文件遍历、函数复用（边31 的 classify）、CSV 报告、两种技术路线的结果对照方法。",
skill="能对一批留样照片生成复检 CSV，并列出与边21 板端结果不一致的清单。",
prep="已完成边31。边17 的 SD 卡照片拷到 photos/ 目录。教师提供边21 的板端记录（每张一行：文件名、类别）。",
parts="树莓派、photos/ 照片目录、边21 板端记录。",
wiring="无新增接线。",
point="分类函数从边31 原样搬来，不改参数。每张一行 CSV：文件名、检出类别、件数。",
evidence="recheck.csv 行数与照片数一致（含 unreadable 行）；抽查 5 行与人工看图结论一致；与边21 记录的不一致清单已列出。",
handoff="复检 CSV 是"规则路线对照 AI 路线"的证据材料，供边38 联调和综合实训分析使用。照片仍不出边侧。",
pitfalls=["为对齐边21 结果偷偷调 classify 参数，对照失去意义。", "读不出的照片直接跳过，CSV 行数对不上照片数。", "把 CSV 发到群里，照片虽没出去，文件名和结论也是边侧数据。"],
explain="""本课把边30 的预处理、边31 的检测串成流水线，处理对象从一张变成一批。每张留样照片走同样的流程：读图、判空、二值化、找轮廓、分类，结论写进 CSV 的一行。读不出的照片也有行——unreadable，行数永远等于照片数，这是批量处理的账目纪律。

复检的价值在对照：边21 的板端推理（AI 路线）和本课的规则路线对同一批照片各出一份结论，不一致的行就是两种方法边界的活教材——光照差的规则法输、形状不规则的 AI 法没准。这些差异在边38 联调和综合实训里分析。

CSV 只进边侧档案，不外发。文件名和结论同样是边侧数据，和照片同纪律。""",
code=r'''import csv, glob, cv2

def classify(c):
    peri = cv2.arcLength(c, True)
    n = len(cv2.approxPolyDP(c, 0.04 * peri, True))
    if n == 3:
        return "triangle"
    if n == 4:
        return "square"
    return "circle"

rows = []
for path in sorted(glob.glob("photos/*.jpg")):
    img = cv2.imread(path)
    if img is None:
        rows.append((path, "unreadable", 0))
        continue
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    _, bw = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    contours, _ = cv2.findContours(bw, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    big = [c for c in contours if cv2.contourArea(c) >= 800]
    kinds = ",".join(sorted(classify(c) for c in big)) if big else "none"
    rows.append((path, kinds, len(big)))
with open("recheck.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["photo", "kinds", "count"])
    w.writerows(rows)
print("rechecked", len(rows))
''')
