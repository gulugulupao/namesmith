# 命名工坊 · NameSmith

给绿联 **UGOS Pro** NAS 用的批量重命名工具 —— 先预览，再执行，随时撤销。

`v1.0.0` · UGOS Pro / NASync · amd64 + arm64 · 纯本地处理，不上传文件名与内容

项目主页：https://gulugulupao.github.io/namesmith/

[功能介绍](https://gulugulupao.github.io/namesmith/) ｜ [帮助文档](https://gulugulupao.github.io/namesmith/support.html) ｜ [隐私政策](https://gulugulupao.github.io/namesmith/privacy.html) ｜ [用户许可协议](https://gulugulupao.github.io/namesmith/eula.html) ｜ [更新记录](https://gulugulupao.github.io/namesmith/changelog.html)

---

## 它解决什么问题

NAS 里的文件往往是「一堆 `DSC_0001`、`IMG_0002`、`未命名`」，按日期、按剧集、按项目重新组织一次，手动改名会非常痛苦。

命名工坊把这件事拆成三步：**选目录 → 定规则 → 看预览**。所有名字变化在执行前就能逐条看到，执行后可以整批撤销；默认"冲突自动加序号，绝不覆盖已有文件"。

## 界面

| 主界面 | 规则模式 |
|:--|:--|
| ![主界面](./assets/01-main.jpg) | ![规则模式](./assets/02-rules.jpg) |

| 快速替换 | 执行结果（可撤销） |
|:--|:--|
| ![快速替换](./assets/03-quick.jpg) | ![执行结果](./assets/04-result.jpg) |

| 手机端列表 | 手机端规则抽屉 |
|:--|:--|
| ![手机端列表](./assets/05-mobile-list.jpg) | ![手机端抽屉](./assets/06-mobile-drawer.jpg) |

## 核心特性

- **三种改名方式**：模板（`{date}-{index:3}-{name}`）、规则（序号/日期/前后缀自由组合）、快速替换（只换其中一段）
- **逐条预览**：原文件名与新文件名并排，差异高亮；状态分为 可改名 / 冲突 / 跳过 / 无效
- **整批撤销**：每次执行生成批次，结果页一键撤销，历史保留最近 100 批并可导出
- **绝不覆盖**：目标名已存在时自动加 `_1`、`_2`；`#recycle`、`@snapshot`、`@eaDir` 自动排除
- **分页与自定义条数**：每页 10 / 15 / 30 / 50 / 100 / 全部，可自定义并记住
- **递归与目录感知**：可选包含子目录（深度上限 16 层），支持按子目录分别编号、`{parent}` 取子目录名
- **本地优先**：扫描、改名、撤销记录全部在本机完成，无外部网络请求

## 安装

| 架构 | 安装包 |
|:--|:--|
| amd64（x86_64） | [amd64_namesmith_1.0.0.0071.upk](https://gulugulupao.github.io/namesmith/downloads/amd64_namesmith_1.0.0.0071.upk) |
| arm64（aarch64） | [arm64_namesmith_1.0.0.0071.upk](https://gulugulupao.github.io/namesmith/downloads/arm64_namesmith_1.0.0.0071.upk) |

> 当前版本 **1.0.0.0071**（已在 UGOS Pro 1.22.1.0022 真机上做过覆盖安装验证：预览 / 执行 / 撤销全通过）。安装包同时存放于 `downloads/` 与 [Releases](https://github.com/gulugulupao/namesmith/releases)，两处内容一致、文件名均为短名。

**安装后必须做的一步：授权目录**

> 控制面板 → 关于本机 → 应用 → 命名工坊 → 可访问文件夹 → 新增

应用运行在隔离账号下，未授权时目录选择器里只能看到 `@appdata`、`@appcache` 这类系统目录。

## 技术栈

- 后端：**Go**（标准库，静态编译，无第三方运行时依赖）
- 前端：**原生 HTML / CSS / JavaScript**（无框架、无构建链、无 CDN）
- 打包：`ugcli pack`（UGOS UPK，双架构签名包）

## 构建

```bash
make build BUILD=1   # 编译 amd64 + arm64
make perm            # 修正文件权限（目录 0755 / 文件 0644 / 二进制 0755）
make check           # ugcli check
make pack BUILD=1    # 出安装包到 build_dir/pkgs/upk/
```

## 仓库结构

```
app-namesmith/
├─ project.yaml          应用清单（版本 / 架构 / 权限 / 启动命令）
├─ Makefile              build · perm · check · pack
├─ backend/              Go 源码（main / browse / rules / metrics）
├─ rootfs_common/www/    前端（index.html / style.css / app.js / i18n.js）
└─ rootfs_{amd64,arm64}/bin/namesmith_serv
```

## 隐私

应用不采集、不上传文件名、文件夹路径或文件内容；不含统计 SDK；界面资源随安装包提供，不加载任何 CDN。

改名记录写在本机 `/volume1/@appdata/com.clstudio.namesmith/batches`，仅用于撤销；卸载应用会一并删除，需要留档可在「历史」里导出 JSON。

## 联系

微信公众号：**很多问题的小明同学**（扫码见 [帮助文档](https://gulugulupao.github.io/namesmith/support.html)）

作者：浪里小白龙 · 授权条款见 [LICENSE.txt](./LICENSE.txt)
