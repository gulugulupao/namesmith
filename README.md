# 命名工坊 / NameSmith

UGOS Pro 原生应用 · 批量重命名与规则归档 · **v1.0.0 (build 0069)**

先预览、再执行、可一键撤销；绝不覆盖已有文件；所有处理都在 NAS 本地完成。

作者：很多问题的小明同学（GitHub @gulugulupao）／浪里小白龙（绿联社区）

## 下载安装

| 架构 | 安装包 | 适用设备 |
|:--|:--|:--|
| amd64 (x86_64) | [`amd64_nasync_com.clstudio.namesmith_1.0.0.0069.upk`](https://github.com/gulugulupao/namesmith/releases/download/v1.0.0.0069/amd64_nasync_com.clstudio.namesmith_1.0.0.0069.upk) | Intel/AMD 处理器机型 |
| arm64 (aarch64) | [`arm64_nasync_com.clstudio.namesmith_1.0.0.0069.upk`](https://github.com/gulugulupao/namesmith/releases/download/v1.0.0.0069/arm64_nasync_com.clstudio.namesmith_1.0.0.0069.upk) | ARM 处理器机型 |

[→ 全部版本与历史构建](https://github.com/gulugulupao/namesmith/releases)

安装：下载对应架构的 `.upk` → 绿联 NAS 应用中心 → 手动安装 / 本地安装 → 选择该文件。

最低固件版本：`1.13.0.0000`。应用 ID：`com.clstudio.namesmith`，服务端口 `21010`。

## 安装后必须做的一步：授权目录

应用运行在隔离账号下，**只能看到被授权的文件夹**。

控制面板 → 关于本机 → 应用 → 命名工坊 → 可访问文件夹 → 新增

（也可以：应用中心 → 命名工坊 → 更多 → 配置 → 新增可访问文件夹）

不授权时，目录选择器里只会看到系统目录，界面会提示授权入口。

## 三步用法

1. 点目录框右侧「…」选择文件夹（或直接输入绝对路径后回车）；
2. 选规则：模板 / 规则 / 快速替换 三选一，右侧实时显示「原文件名 → 新文件名」；
3. 点「执行重命名」→ 确认 → 完成，可随时整批撤销。

## 三种规则模式

| 模式 | 用途 | 例子 |
|:--|:--|:--|
| 模板 | 控制整体结构 | `{date}-{index:3}-{name}` → `20261203-001-IMG_0002.jpg` |
| 规则 | 面板里勾选组合 | 序号(补零3位) + 日期 + 原名 |
| 快速替换 | 只换其中一段 | 查找 `DSC` 替换 `旅行` → `旅行_0002.jpg` |

可用令牌：`{name}` `{date}` `{index}` `{index:3}` `{parent}` `{exif.camera}`

## 冲突、跳过与无效

- **冲突**：目标名已存在 → 默认自动加 `_1`、`_2`；也可设为「跳过」
- **跳过**：算出来和原名一样，不改
- **无效**：超过 255 字节、或含文件名非法字符
- 系统目录 `#recycle` `@snapshot` `@eaDir` 与隐藏目录会**自动排除**

## 撤销与历史

- 每次执行生成一个批次，可在结果页直接撤销；
- 顶部「历史」可看最近 **100 批**，支持整批撤销与导出 JSON；
- **卸载应用会连同历史一起删除**，需要留档请先导出。

## 隐私

- 不采集、不上传文件名、路径或文件内容；
- 无外部网络请求，前端不加载任何 CDN 资源；
- 本地计数器仅保存在应用数据目录。

## 支持与反馈

- GitHub Issues：<https://github.com/gulugulupao/namesmith/issues>
- 绿联社区：<https://club.ugnas.com>

本应用为社区作品，与绿联官方无关。使用前请自行备份重要数据；批量重命名属于高风险操作，请先在少量测试目录上预览确认。

授权条款见 [LICENSE.txt](LICENSE.txt)。
