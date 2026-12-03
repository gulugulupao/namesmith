import base64, io, os
from PIL import Image

SRC = r"C:\dsh-stage\gh"
OUT = r"E:\DeepSeekRuntime工作区\5.绿联NAS原生应用开发\docs\github"
ASSETS = os.path.join(OUT, "assets")
QR = r"E:\DeepSeekRuntime工作区\5.绿联NAS原生应用开发\docs\support\assets\wechat-qr.png"

os.makedirs(ASSETS, exist_ok=True)

SHOTS = [
    ("01-main.png", "主界面：左边定规则，右边实时预览每一条改名结果"),
    ("02-rules.png", "规则模式：序号 / 日期 / 前后缀 自由组合，勾选即生效"),
    ("03-quick.png", "快速替换：查找与替换带实时示例，默认只替换、保留原名其余部分"),
    ("04-result.png", "执行结果：逐条展示「原文件名 → 新文件名」，失败标红，可整批撤销"),
    ("05-mobile-list.png", "手机端：单列卡片，原名/新名对照 + 状态一眼可见"),
    ("06-mobile-drawer.png", "手机端：左缘「规则与范围」抽屉，淡入淡出"),
]


def enc(path, maxw=1500, quality=80):
    im = Image.open(path).convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=quality, optimize=True, progressive=True)
    data = buf.getvalue()
    # 同时保存一份到 assets 目录，方便 GitHub 仓库/README 复用
    base = os.path.splitext(os.path.basename(path))[0] + ".jpg"
    with open(os.path.join(ASSETS, base), "wb") as f:
        f.write(data)
    return "data:image/jpeg;base64," + base64.b64encode(data).decode(), len(data)


shots = []
total = 0
for name, cap in SHOTS:
    uri, size = enc(os.path.join(SRC, name))
    total += size
    shots.append((uri, cap))
print("images total bytes:", total)

with open(QR, "rb") as f:
    qr_uri = "data:image/png;base64," + base64.b64encode(f.read()).decode()

gallery = "\n".join(
    f'''      <figure class="shot">
        <img src="{uri}" alt="{cap}" loading="lazy" />
        <figcaption>{cap}</figcaption>
      </figure>''' for uri, cap in shots
)

HTML = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>命名工坊 NameSmith · UGOS Pro 批量重命名</title>
<meta name="description" content="命名工坊 NameSmith：为绿联 UGOS Pro NAS 打造的批量重命名工具。模板 / 规则 / 快速替换三种方式，先预览再执行，整批可撤销，所有处理都在本地完成。" />
<style>
  :root{--tx:#101820;--tx2:#4d5a67;--tx3:#8694a3;--line:#e4e9ef;--bg:#f7f9fc;--card:#fff;--accent:#2563eb;--accent2:#38bdf8;--dark:#0f172a}
  *{box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{margin:0;background:var(--bg);color:var(--tx);font:16px/1.75 "Microsoft YaHei","PingFang SC",system-ui,-apple-system,"Segoe UI",sans-serif;-webkit-font-smoothing:antialiased}
  a{color:var(--accent);text-decoration:none}
  a:hover{text-decoration:underline}
  .wrap{max-width:1080px;margin:0 auto;padding:0 22px}
  /* hero */
  .hero{padding:64px 0 44px;background:linear-gradient(180deg,#eef4ff 0%,var(--bg) 100%);border-bottom:1px solid var(--line)}
  .hero .wrap{display:flex;gap:26px;align-items:center;flex-wrap:wrap}
  .mark{width:72px;height:72px;border-radius:18px;background:var(--dark);display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px #0f172a2e;flex:0 0 auto}
  h1{font-size:34px;margin:0 0 6px;letter-spacing:.5px}
  .tag{color:var(--tx2);font-size:16px;margin:0}
  .badges{display:flex;gap:8px;flex-wrap:wrap;margin-top:14px}
  .badge{font-size:12.5px;color:var(--tx2);background:#fff;border:1px solid var(--line);border-radius:999px;padding:3px 11px}
  .badge b{color:var(--tx)}
  .cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:20px}
  .btn{display:inline-flex;align-items:center;gap:8px;padding:11px 20px;border-radius:10px;font-size:14.5px;border:1px solid var(--line);background:#fff;color:var(--tx);text-decoration:none;transition:.15s}
  .btn:hover{text-decoration:none;border-color:#c9d6e6;transform:translateY(-1px)}
  .btn.pri{background:var(--accent);border-color:var(--accent);color:#fff;box-shadow:0 8px 20px #2563eb33}
  .btn.pri:hover{background:#1d4ed8}
  /* sections */
  section{padding:46px 0}
  section + section{border-top:1px solid var(--line)}
  h2{font-size:23px;margin:0 0 6px}
  .lead{color:var(--tx2);margin:0 0 22px}
  h3{font-size:16px;margin:22px 0 8px}
  p{margin:10px 0;color:var(--tx2)}
  /* feature grid */
  .grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}
  .feat{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 18px 16px;box-shadow:0 4px 14px #0b122010}
  .feat h3{margin:0 0 6px;font-size:15px;color:var(--tx)}
  .feat p{margin:0;font-size:13.5px;line-height:1.7}
  .ico{width:30px;height:30px;border-radius:9px;background:#eaf1ff;color:var(--accent);display:flex;align-items:center;justify-content:center;font-size:15px;margin-bottom:10px}
  /* shots */
  .shot{margin:0;background:var(--card);border:1px solid var(--line);border-radius:14px;overflow:hidden;box-shadow:0 6px 22px #0b122012}
  .shot img{display:block;width:100%;height:auto}
  .shot figcaption{padding:11px 14px;font-size:13px;color:var(--tx3);border-top:1px solid var(--line)}
  .gallery{display:grid;grid-template-columns:1fr 1fr;gap:16px}
  .gallery .wide{grid-column:1 / -1}
  /* table */
  table{width:100%;border-collapse:collapse;font-size:14px;background:#fff;border:1px solid var(--line);border-radius:12px;overflow:hidden}
  th,td{padding:12px 14px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
  th{background:#f2f6fb;font-weight:600;font-size:13px;color:var(--tx2)}
  tr:last-child td{border-bottom:0}
  code{background:#eef2f7;border-radius:6px;padding:1.5px 6px;font-size:13px;font-family:Consolas,Menlo,monospace;color:#28405c}
  pre{background:#0f172a;color:#d6e2f0;border-radius:12px;padding:16px 18px;overflow:auto;font-size:13px;line-height:1.65}
  pre code{background:transparent;color:inherit;padding:0}
  .note{background:#fff8e6;border:1px solid #f1e2b6;border-radius:12px;padding:13px 16px;color:#8a6a1f;font-size:14px}
  .cols{display:grid;grid-template-columns:1.1fr .9fr;gap:22px;align-items:start}
  .qr{text-align:center}
  .qr img{width:100%;max-width:420px;border:1px solid var(--line);border-radius:12px;background:#fff}
  .qr p{font-size:13px;color:var(--tx3);margin-top:8px}
  footer{padding:30px 0 46px;color:var(--tx3);font-size:13px;text-align:center;border-top:1px solid var(--line);background:#fff}
  @media (max-width:820px){
    h1{font-size:27px}
    .gallery{grid-template-columns:1fr}
    .cols{grid-template-columns:1fr}
    .hero{padding:44px 0 34px}
    section{padding:34px 0}
  }
</style>
</head>
<body>

<header class="hero">
  <div class="wrap">
    <div class="mark">
      <svg viewBox="0 0 24 24" width="40" height="40" aria-hidden="true">
        <path d="M5 8.5h8M5 12h11M5 15.5h6" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>
        <circle cx="18.5" cy="8.5" r="1.8" fill="#38bdf8"/>
      </svg>
    </div>
    <div style="flex:1;min-width:260px">
      <h1>命名工坊 · NameSmith</h1>
      <p class="tag">给绿联 UGOS Pro NAS 用的批量重命名工具 —— 先预览，再执行，随时撤销。</p>
      <div class="badges">
        <span class="badge">版本 <b>1.0.0</b></span>
        <span class="badge">平台 <b>UGOS Pro / NASync</b></span>
        <span class="badge">架构 <b>amd64 · arm64</b></span>
        <span class="badge">权限 <b>仅本地文件</b></span>
        <span class="badge">不上传 <b>文件名与内容</b></span>
      </div>
      <div class="cta">
        <a class="btn pri" href="#download">下载安装包</a>
        <a class="btn" href="#shots">看界面</a>
        <a class="btn" href="#source">源码结构</a>
        <a class="btn" href="./support.html">帮助文档</a>
      </div>
    </div>
  </div>
</header>

<main>

<section id="intro">
  <div class="wrap">
    <h2>它解决什么问题</h2>
    <p class="lead">NAS 里的文件往往是「一堆 DSC_0001、IMG_0002、未命名」，按日期、按剧集、按项目重新组织一次，手动改名会非常痛苦。</p>
    <p>命名工坊把这件事拆成三步：<b>选目录 → 定规则 → 看预览</b>。所有名字变化在执行前就能逐条看到，执行后可以整批撤销；默认"冲突自动加序号，绝不覆盖已有文件"。</p>
    <p>整个应用是一个静态编译的 Go 二进制 + 原生前端，不依赖 Node、Python、数据库，也不发起任何外部网络请求。</p>
  </div>
</section>

<section id="features">
  <div class="wrap">
    <h2>核心特性</h2>
    <p class="lead">围绕"改名前能看清、改错了能回来"设计。</p>
    <div class="grid">
      <div class="feat"><div class="ico">◱</div><h3>三种改名方式</h3><p>模板（{date}-{index}-{name}）、规则（序号/日期/前后缀自由组合）、快速替换（只换其中一段）。</p></div>
      <div class="feat"><div class="ico">◉</div><h3>逐条预览</h3><p>原文件名与新文件名并排，差异部分高亮；状态分为可改名 / 冲突 / 跳过 / 无效。</p></div>
      <div class="feat"><div class="ico">↺</div><h3>整批撤销</h3><p>每次执行生成一个批次，结果页可一键撤销，也能在「历史」里回溯最近 100 批。</p></div>
      <div class="feat"><div class="ico">✚</div><h3>绝不覆盖</h3><p>目标名已存在时自动加 _1、_2；系统目录（#recycle、@snapshot、@eaDir）自动排除。</p></div>
      <div class="feat"><div class="ico">☰</div><h3>分页与自定义条数</h3><p>每页 10 / 15 / 30 / 50 / 100 / 全部，也可自定义并记住；上万文件也不会卡住界面。</p></div>
      <div class="feat"><div class="ico">⌗</div><h3>递归与目录感知</h3><p>可选包含子目录（深度上限 16 层），支持按子目录分别编号、{parent} 取子目录名。</p></div>
      <div class="feat"><div class="ico">🌙</div><h3>深色 / 浅色</h3><p>跟随系统或手动切换；手机端单列卡片、规则抽屉淡入淡出。</p></div>
      <div class="feat"><div class="ico">中</div><h3>中英文自动切换</h3><p>跟随系统语言，英文环境下界面自动显示英文标签。</p></div>
      <div class="feat"><div class="ico">✓</div><h3>本地优先</h3><p>扫描、改名、撤销记录全部在本机完成，不上传文件名、路径或内容。</p></div>
    </div>
  </div>
</section>

<section id="shots">
  <div class="wrap">
    <h2>界面截图</h2>
    <p class="lead">全部取自真实设备（UGOS Pro 1.22.x，1360–1440 宽与 430 宽手机视口）。</p>
    <div class="gallery">
__GALLERY__
    </div>
  </div>
</section>

<section id="modes">
  <div class="wrap">
    <h2>三种改名方式</h2>
    <table>
      <tr><th style="width:110px">模式</th><th>适合场景</th><th>例子</th></tr>
      <tr><td><b>模板</b></td><td>要控制整体结构，比如"日期在前、序号补零、保留原名"</td><td><code>{date}-{index:3}-{name}</code> → <code>20261203-001-IMG_0002.jpg</code></td></tr>
      <tr><td><b>规则</b></td><td>不想记占位符，在面板里勾选组合即可</td><td>序号（补零 3 位）+ 日期 + 原名</td></tr>
      <tr><td><b>快速替换</b></td><td>只改文件名中的一段，其余保持不动</td><td>查找 <code>DSC</code> → 替换 <code>旅行</code> → <code>旅行_0002.jpg</code></td></tr>
    </table>
    <h3>可用占位符</h3>
    <p><code>{name}</code> 原名 · <code>{date}</code> 修改日期 · <code>{index}</code> 序号 · <code>{index:3}</code> 补零 3 位 · <code>{parent}</code> 所在子目录名 · <code>{exif.camera}</code> 相机型号</p>
    <div class="note">文件名中的中文、空格、括号、Emoji 都会原样保留；只有 <code>/ \\ : * ? " &lt; &gt; |</code> 这类系统不允许的字符会被替换成下划线。</div>
  </div>
</section>

<section id="download">
  <div class="wrap">
    <h2>安装</h2>
    <p class="lead">适用于绿联 NASync 系列（UGOS Pro）。从应用中心安装，或手动上传安装包。</p>
    <table>
      <tr><th style="width:120px">架构</th><th>安装包</th><th style="width:150px">大小</th></tr>
      <tr><td>amd64（x86_64）</td><td><a href="./downloads/amd64_namesmith_1.0.0.0071.upk">amd64_namesmith_1.0.0.0071.upk</a></td><td>2.07 MB</td></tr>
      <tr><td>arm64（aarch64）</td><td><a href="./downloads/arm64_namesmith_1.0.0.0071.upk">arm64_namesmith_1.0.0.0071.upk</a></td><td>1.80 MB</td></tr>
    </table>
    <h3>安装后必须做的一步：授权目录</h3>
    <p>应用运行在隔离账号下，只能看到被授权的文件夹。</p>
    <p><b>控制面板 → 关于本机 → 应用 → 命名工坊 → 可访问文件夹 → 新增</b></p>
    <p>不授权时，目录选择器里只会看到 <code>@appdata</code>、<code>@appcache</code> 这类系统目录，界面会提示授权入口。</p>
  </div>
</section>

<section id="source">
  <div class="wrap">
    <h2>源码与技术栈</h2>
    <div class="cols">
      <div>
        <h3>技术栈</h3>
        <p>后端：<b>Go</b>（标准库，静态编译，无第三方运行时依赖）<br />
           前端：<b>原生 HTML / CSS / JavaScript</b>，无框架、无构建链、无 CDN<br />
           打包：<code>ugcli pack</code>（UGOS UPK，双架构签名包）</p>
        <h3>仓库结构</h3>
<pre><code>app-namesmith/
├─ project.yaml          应用清单（版本 / 架构 / 权限 / 启动命令）
├─ Makefile              build · perm · check · pack
├─ backend/
│  ├─ main.go            路由、执行与撤销、并发锁、版本注入
│  ├─ browse.go          目录浏览、扩展名统计、权限判定
│  ├─ rules.go           扫描、模板展开、冲突处理、批次保留
│  └─ rules_test.go      单元测试
├─ rootfs_common/www/
│  ├─ index.html         界面结构
│  ├─ style.css          样式与动效
│  ├─ app.js             交互逻辑
│  └─ i18n.js            中英文
└─ rootfs_{amd64,arm64}/bin/namesmith_serv</code></pre>
      </div>
      <div>
        <h3>后端接口</h3>
        <table>
          <tr><th>接口</th><th>作用</th></tr>
          <tr><td><code>GET /api/health</code></td><td>存活与版本</td></tr>
          <tr><td><code>GET /api/list</code></td><td>目录浏览</td></tr>
          <tr><td><code>GET /api/exts</code></td><td>扩展名统计</td></tr>
          <tr><td><code>POST /api/preview</code></td><td>生成改名计划</td></tr>
          <tr><td><code>POST /api/apply</code></td><td>执行改名</td></tr>
          <tr><td><code>POST /api/undo</code></td><td>撤销批次</td></tr>
          <tr><td><code>GET /api/batches</code></td><td>历史批次</td></tr>
        </table>
        <h3>构建</h3>
<pre><code>make build BUILD=1   # 编译 amd64 + arm64
make perm            # 修正文件权限
make check           # ugcli check
make pack BUILD=1    # 出安装包</code></pre>
      </div>
    </div>
  </div>
</section>

<section id="privacy">
  <div class="wrap">
    <h2>隐私</h2>
    <p>应用不采集、不上传文件名、文件夹路径或文件内容；不包含统计 SDK；界面资源随安装包提供，不加载任何 CDN。</p>
    <p>改名记录写在本机 <code>/volume1/@appdata/com.clstudio.namesmith/batches</code>，仅用于撤销；卸载应用会一并删除，需要留档可在「历史」里导出 JSON。</p>
    <p>详见 <a href="./privacy.html">隐私政策</a> 与 <a href="./eula.html">用户许可协议</a>。</p>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <h2>反馈与支持</h2>
    <div class="cols">
      <div>
        <p>遇到问题先看 <a href="./support.html">帮助文档</a>，里面覆盖了"看不到目录""全是跳过""冲突/无效""怎么撤销"等常见情况。</p>
        <p>仍无法解决时，扫码关注公众号，或在微信「搜一搜」里搜索 <b>很多问题的小明同学</b>。</p>
        <p>反馈时请一并说明：NAS 型号、命名工坊版本、出问题的目录类型，以及界面上的提示原文。</p>
        <p style="color:var(--tx3);font-size:13px">请勿发送无关隐私信息；如需截图，请先遮挡家庭地址、联系方式等敏感内容。</p>
      </div>
      <div class="qr">
        <img src="__QR__" alt="微信公众号二维码：很多问题的小明同学" />
        <p>微信扫一扫 · 很多问题的小明同学</p>
      </div>
    </div>
  </div>
</section>

</main>

<footer>
  <div class="wrap">
    命名工坊 NameSmith · v1.0.0 · 作者 浪里小白龙<br />
    所有文件处理均在你的 NAS 本地完成，不上传文件名、路径或文件内容
  </div>
</footer>

</body>
</html>
"""

html = HTML.replace("__GALLERY__", gallery).replace("__QR__", qr_uri)
path = os.path.join(OUT, "index.html")
with open(path, "w", encoding="utf-8") as f:
    f.write(html)
print("written:", path, os.path.getsize(path), "bytes")
