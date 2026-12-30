# tingwan-layer-studio · 全免费 Live2D 分层 PSD 流水线

**全免费、本地运行、图不出本机。** 把一张立绘拆成 Cubism 规范分组 PSD（1600×1600），唯一缺点是多了一步手动：遮挡补画需要你把提示词发给豆包生成，再把结果图放回来。

雪鸮成品：`tingwan-snowyowl-live2d.psd`，25 层、5 组。默认可见层重组与定版图差值 0.0。

## 四步流水线

### 第一步：拆配件
先把立绘拆成配件层：头发/刘海、羽耳/呆毛、发饰、眼镜、蓝挑染、衣服、袖口手套、尾翼、鞋袜等。雪鸮直接用已有的统一画布分层件。通用陌生立绘：先按颜色/区域程序化切大件，配件优先、脸部最后，整画布对齐、保留透明。

### 第二步：脸部细拆
- 眼睛按颜色分：眼白 / 虹膜 / 睫毛（左右各三层，程序化分色，边缘有少量混色，如实标注）
- 闭眼层、张嘴层从已有表情素材对齐提取（隐藏层，绑定时切换）
- 闭嘴层为定版猫嘴
- 眉毛：原图刘海下眉毛极淡，未单独拆出，列入补画缺口 G07，不造假图层

### 第三步：规范分组组装 PSD
参考 MakeVTuber 样张的分组命名结构（只学结构，不抄素材）：
- `01_Back_Hair_and_Tail`：tail_wing_back、head_back_base
- `02_Lower_Body`：body_base、socks/shoes/shorts（粉色备用装，默认隐藏）
- `03_Upper_Body`：dress/coat/paw_gloves（备用装，默认隐藏）
- `04_Head_and_Face`：face_base、eyewhite/iris/eyelash ×L/R、mouth_closed、mouth_open（隐藏）、eye_closed_L/R（隐藏）
- `05_Front_Hair_and_Accessories`：front_bangs、ahoge_and_feather_ears、blue_strand、glasses_on_forehead（隐藏）、hairpin_infinity（隐藏）

注：粉色服装件与定版灰外套不是同一套，默认隐藏作换装备用；眼镜/发饰件位置与定版略有偏移，同样默认隐藏。

### 第四步：豆包补画遮挡缺口
见下节。缺口共 8 个（G01–G08），`补画任务包/` 里每个缺口一张红框参考图 + 一段提示词，一一对应。

## 用豆包补画

1. 打开豆包 App 或网页版 doubao.com，进 AI 生图/图片编辑。
2. 上传 `补画任务包/G0x-xxx-参考图.jpg`（红框标的是要补的区域）。
3. 打开同编号 `G0x-xxx-提示词.txt`，把提示词整段粘贴发送。
4. 生成后下载原图，改名为 `G0x-result.png`，放回 `补画任务包/` 目录。
5. 把结果图发给听晚，听晚抠图、对齐、并入 PSD 重新打包；或自己在 Cubism/PS 里把补画层放到对应组。

缺口清单：G01 额头发际线、G02 后发完整发团、G03 脖子衣领、G04 外套下身体手臂、G05 完整虹膜、G06 张嘴口型、G07 眉毛、G08 尾翼根部。补画前这些层大幅移动会露空，小幅动作靠 head_back_base/body_base 兜底。

## 导入 Cubism 后绑定步骤
1. Cubism Editor 新建模型，导入 PSD，确认 5 组 25 层都在、隐藏层保留。
2. 先绑头部：face_base + 眼睛三层组 + 嘴，参数 Angle X/Y/Z。
3. 眨眼：eye_closed 层与 eyewhite/iris/eyelash 做显隐切换或变形。
4. 口型：mouth_closed / mouth_open 切换。
5. 头发物理：front_bangs、blue_strand、ahoge_and_feather_ears 分开加物理。
6. 身体呼吸、尾翼摆动、换装组按需启用。

## 借鉴来源
- LangCore Live2D Studio（Misakago/langcore-live2d-studio，代码 AGPL-3.0）：借鉴拆层思路与程序化降级切层经验，未复制其代码与素材。
- MakeVTuber（makevtuber.com 在线服务）：借鉴规范分组命名与脸部细拆结构（眼白/虹膜/睫毛/闭眼/开闭嘴），未复制其代码与样张素材。

## 新增功能
四步流水线先拆配件、表情素材提取脸部层、1600 高清画布、豆包补画提示词流程、全免费本地运行。

## 优点与缺点
优点：全免费、本地、图不出本机、1600 高清、雪鸮特征件齐全（羽耳/蓝挑染/∞发饰/眼镜/肉垫袖口/尾翼）。
缺点：多了一步手动补画（豆包生成要手动操作）。

## 已知限制
- 无绑定、无 moc3，导入 Cubism 后需自己绑。
- 遮挡补画未做前，大幅转头/移动会露空（缺口 G01–G08）。
- 眼睛分色边缘有少量混色；眉毛未单独拆出。
- 通用陌生立绘拆分精度有限，配件切分需人工核对。
- 粉色备用装与定版服装不一致，换装需整套切换。

## 测试结果
见 `测试报告.md`。
