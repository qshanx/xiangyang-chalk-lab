# 向阳学力 · 金色板书课

用一道题生成木纹试卷、动态演示、同步粉笔板书和云扬普通话讲解。输出 MP4 和能分步播放的离线网页。1440 × 1080，30 fps，云扬语速 +6%。

![肺泡里的气体交换示例](assets/preview.jpg)

## 复制给 Codex

> 请从 https://github.com/qshanx/xiangyang-chalk-lab 的 v1.0.0 版本安装这个 Skill，先检查依赖，不覆盖同名目录。按 README 用 examples/lung.json 生成《肺泡里的气体交换》的 MP4 和互动网页，检查画面和音频后给我本地文件。

## 手动安装

已在 macOS 验证。先检查脚本再运行。以下命令不带覆盖参数，若有同名目录请先核对版本。

    mkdir -p "$HOME/.codex/skills"
    git clone --branch v1.0.0 --depth 1 https://github.com/qshanx/xiangyang-chalk-lab.git "$HOME/.codex/skills/xiangyang-chalk-lab"
    cd "$HOME/.codex/skills/xiangyang-chalk-lab"
    sh scripts/setup.sh
    python3 scripts/build.py examples/lung.json "$HOME/xiangyang-lung-demo"

也可[下载压缩包](https://github.com/qshanx/xiangyang-chalk-lab/releases/download/v1.0.0/xiangyang-chalk-lab.zip)，解压后把整个 xiangyang-chalk-lab 放进 ~/.codex/skills/，跳过 git clone。

成功后在主目录的 xiangyang-lung-demo 中打开 lesson.mp4 或 lesson.html。点试卷播放，检查两种气体的箭头方向、配音和板书。

## 换题范围

现有专用动画包括肺泡气体交换、圆锥体积。其他学科可复用六步板书与流程图。需要新结构或立体模型时，让 Codex 按 SKILL.md 补充绘图代码。只运行你信任的脚本。

解压后将整个 xiangyang-chalk-lab 文件夹放到 ~/.codex/skills/，重新打开 Codex 会话。也能不安装 Skill，直接在本目录运行。示例提示词如下。

> 用 $xiangyang-chalk-lab 做一道七年级生物课，演示肺泡气体交换。给我中文配音视频和离线互动网页。

## 首次运行（Mac 或 Linux）
需要 Python 3.10+、Node.js 20+、npm、ffmpeg（含 libx264）、ffprobe、中文宋体和楷体。Mac 在字体册启用宋体、楷体；Linux 安装 Noto CJK 和可用的中文楷体。桌面浏览器建议 Chrome。未验证 Windows。

    sh scripts/setup.sh
    python3 scripts/build.py examples/lung.json ./out-lung
    python3 scripts/build.py examples/cone.json ./out-cone
    python3 scripts/build.py examples/flow.json ./out-flow

脚本将依赖放在 ~/.cache/xiangyang-chalk-lab，可在安装和运行时设置同一个 CHALK_HOME。Chrome 不在默认位置时可设置 CHALK_CHROME 为可执行路径。安装需要联网，首次合成会通过 edge-tts 向微软在线语音服务提交旁白文本。只用可公开讲解的内容，不含学生身份信息。无可用语音服务时停止，不换音色。网络恢复后重跑同一命令，已成功的片段按内容复用。下载前请遵守相关服务条款。

输出目录建议每个题目独立使用。lesson.mp4 是云扬讲解版，lesson.html 是内嵌语音的单文件网页，点试卷开始，再点暂停、进度条或步骤，report.json 和 step-*.jpg 用于检查。--web-only 验证网页并截取关键帧，--voice-only 仅合成。脚本不自动发群。不同字体、浏览器和在线音色更新会影响画面或声音，归档时同时保留输出目录及题目文件。更换题目请读 SKILL.md。模板为教学示意，未包含教材或第三方视频。
