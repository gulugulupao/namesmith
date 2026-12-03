# 上传到 GitHub · 执行说明（给 AI / 命令行使用）

> 目标：把 `docs/github/` 整个目录上传到指定 GitHub 仓库，并开启 GitHub Pages，使仓库首页显示 `README.md`、Pages 地址显示 `index.html`。

---

## 0. 先确认三件事

| 项 | 说明 |
|:--|:--|
| 源目录 | 本目录（含 `index.html`、`README.md`、`assets/`、`downloads/`、`support.html`、`privacy.html`、`eula.html`、`changelog.html`） |
| 目标仓库 | `<USER>/<REPO>`（把下面所有占位符替换掉） |
| 凭据 | 已配置 HTTPS PAT 或 `gh auth login`；**不要把 token 写进文件** |

需要的目录体积：约 **5.2 MB**（两个安装包 4 MB + 页面与图片 1.2 MB），远低于 GitHub 单文件 100 MB 限制。

---

## 1. 准备本地仓库

```bash
# 建议在英文路径下操作，避免 Windows 中文路径在部分 git 版本下报错
mkdir -p ~/work/namesmith-site && cd ~/work/namesmith-site

# 把源目录内容复制进来（示例为 Windows 路径，按实际修改）
cp -r "/e/DeepSeekRuntime工作区/5.绿联NAS原生应用开发/docs/github/." .
```

复制后目录应该是：

```
./
├─ index.html          页面主页（截图与二维码已内嵌 base64，单文件可打开）
├─ README.md           仓库首页说明
├─ assets/             6 张截图（jpg，供 README 引用）
├─ downloads/          两个 .upk 安装包
├─ support.html        帮助文档
├─ privacy.html        隐私政策
├─ eula.html           用户许可协议
├─ changelog.html      更新记录
└─ build_page.py       页面生成脚本（可选上传）
```

## 2. 初始化并推送

```bash
git init
git branch -M main
git add .
git commit -m "feat: 命名工坊 NameSmith v1.0.0 站点与安装包"

# 方式 A：有 gh CLI（推荐，会自动建仓）
gh repo create <USER>/<REPO> --public --source=. --remote=origin --push

# 方式 B：仓库已存在
git remote add origin https://github.com/<USER>/<REPO>.git
git push -u origin main
```

## 3. 开启 GitHub Pages

```bash
# 用 gh CLI（推荐）
gh api -X POST "repos/<USER>/<REPO>/pages" \
  -f "source[branch]=main" -f "source[path]=/"
```

或网页操作：仓库 → **Settings → Pages** → Source 选 `Deploy from a branch` → Branch `main` / `/ (root)` → Save。

等待 1–2 分钟后可访问：

```
https://<USER>.github.io/<REPO>/            ← index.html
https://<USER>.github.io/<REPO>/support.html
```

> 注意：GitHub Pages 部署的是**根目录**，所以 `index.html` 必须放在仓库根，而不是子目录。

## 4. 验证

```bash
# 1) 仓库能访问
curl -sI https://raw.githubusercontent.com/<USER>/<REPO>/main/README.md | head -1     # 期望 200

# 2) Pages 生效
curl -sI https://<USER>.github.io/<REPO>/ | head -1                                   # 期望 200

# 3) 图片与安装包可下载
curl -sI https://<USER>.github.io/<REPO>/assets/01-main.jpg | head -1                 # 期望 200
curl -sI https://<USER>.github.io/<REPO>/downloads/amd64_namesmith_1.0.0.0069.upk | head -1
```

再人工看一眼：页面顶部应显示「命名工坊 · NameSmith」，滚动到「界面截图」应看到 6 张图，底部能看到公众号二维码。

## 5. 常见问题

| 现象 | 原因 | 处理 |
|:--|:--|:--|
| Pages 打开是 404 | `index.html` 不在仓库根目录 | 把 `index.html` 移到根，或把 Pages 的目录设成实际所在目录 |
| 页面能开但图片裂了 | 只复制了 `index.html`，没带 `assets/` | README 用的是 `assets/*.jpg` 相对路径，必须一起上传 |
| 安装包点了 404 | `downloads/` 没上传，或文件名大小写不符 | 确认 `downloads/` 下两个 `.upk` 与页面里链接完全一致 |
| push 报 `Permission denied` | 用了密码而不是 PAT | 用 Personal Access Token（勾 `repo` 权限）或 `gh auth login` |
| 中文路径导致 `cp` 失败 | Windows 盘符与中文目录 | 先把文件夹复制到 `~/work/` 这类纯英文路径再操作 |
| Pages 一直 404 | 首次部署有延迟 | 等 2–5 分钟，或看 Actions 里的 `pages build and deployment` 日志 |

## 6. 后续更新页面内容

页面是脚本生成的，改内容不要直接改 `index.html`：

```bash
# 1) 改 build_page.py 里对应的 HTML 片段
# 2) 重新生成（会把截图重新压缩并内嵌）
python build_page.py
# 3) 提交
git add index.html assets && git commit -m "docs: 更新页面" && git push
```

换截图：把新的 6 张图按同名覆盖到 `docs/github/`（脚本输入目录），再跑一次生成脚本。

## 7. 可选：加仓库描述与主题

```bash
gh repo edit <USER>/<REPO> \
  --description "命名工坊 NameSmith：绿联 UGOS Pro NAS 的批量重命名工具，先预览再执行，可整批撤销" \
  --homepage "https://<USER>.github.io/<REPO>/" \
  --add-topic nas --add-topic ugos --add-topic rename --add-topic golang
```
