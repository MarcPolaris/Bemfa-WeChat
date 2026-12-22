<div align="center">

# Bemfa WeChat 微信通知

**Home Assistant 的巴法云微信推送集成**  
一个条目一路微信 · 预警 / 提醒两种通知 · notify 实体直发 · 无需小囤云

[![Release](https://img.shields.io/github/v/release/MarcPolaris/Bemfa-WeChat?style=for-the-badge&logo=github&color=41BDF5)](https://github.com/MarcPolaris/Bemfa-WeChat/releases)
[![License](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)](LICENSE)
[![Marketplace](https://img.shields.io/badge/Home%20Assistant-Marketplace-41BDF5?style=for-the-badge)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=MarcPolaris&repository=Bemfa-WeChat&category=integration)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2025.10%2B-41BDF5.svg?style=for-the-badge)](https://www.home-assistant.io/)

[![通知-预警/提醒](https://img.shields.io/badge/通知-设备预警%20·%20设备提醒-D73A4A?style=flat-square)](#两种通知接口的区别)
[![实体-按钮·notify·sensor](https://img.shields.io/badge/实体-按钮%20·%20notify%20·%20sensor-41BDF5?style=flat-square)](#实体清单)
[![多微信-独立设备](https://img.shields.io/badge/多微信-条目独立不合并-7B68EE?style=flat-square)](#功能特点)
[![中/EN](https://img.shields.io/badge/语言-简体中文%20%2F%20English-D29922?style=flat-square)](README.en.md)

[快速开始](#快速开始) · [功能特点](#功能特点) · [工作原理](#工作原理) · [安装](#安装) · [集成选项](#集成选项) · [实体清单](#实体清单) · [自动化示例](#自动化示例) · [日志与排查](#日志与排查) · [致谢与由来](#致谢与由来) · [反馈](#反馈与交流)

**简体中文** | [English](README.en.md)

</div>

> **适用范围**：通过[巴法云](https://cloud.bemfa.com/docs/src/api_wechat.html)官方微信接口推送。巴法云的免费额度足以覆盖家庭使用；同一个巴法云账号可以添加多个条目，对应你微信里不同的消息入口。

---

<a id="快速开始"></a>
## 🚀 快速开始

三步接入：**添加仓库 → 安装集成 → 添加微信**

1. **添加仓库**：设置 → Marketplace → 右上角「从链接添加」→ 粘贴本仓库地址，内容类型选「集成」。
2. **安装**：打开仓库页面点 **安装**；若提示重启，从「修复」里重启 Home Assistant。
3. **添加微信**：设置 → 设备与服务 → 添加集成 → 搜索 **Bemfa WeChat** → 填入巴法云密钥（uid），点几个微信就重复添加几次。

[![在 Marketplace 中打开此仓库](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=MarcPolaris&repository=Bemfa-WeChat&category=integration)

<a id="功能特点"></a>
## ✨ 功能特点

| 能力 | 说明 |
| :-- | :-- |
| 📱 **多微信互不干扰** | 一个配置条目 = 一路独立微信。设备标识用条目 ID 而不是密钥，多个条目即使填同一把 key 也各自生成独立设备，不会像旧版那样被合并掉。 |
| 🔔 **预警 / 提醒两种通知** | 对应巴法云官方「设备预警通知」和「设备提醒」两套接口，按钮、notify 实体、服务三种方式都能发。 |
| 💌 **notify 实体直发** | 每个微信条目生成一个 notify 实体，自动化里 `action: notify.xxx` 一行就能发，和手机通知用法完全一样。 |
| 📊 **发送结果可查** | 每个微信条目一个「最后发送结果」传感器，成功 / 失败、通知类型、消息内容、时间都有，排查一眼见分晓。 |
| 🔄 **改密钥不用删** | 条目三点菜单里点 *重新配置* 就能换 uid 或改名，实体、历史记录都保留。 |
| 🧩 **兼容旧自动化** | 旧版的 `device_entity` / `message` / `group` / `url` 参数原样保留；不填 `type` 默认走预警，老自动化不用改一个字。 |
| 🌍 **多语言** | 简体中文、English，界面文字随 HA 语言切换。 |

**实体平台**：button · notify · sensor

<a id="工作原理"></a>
## 🔌 工作原理

| 配置 | 发送 |
| :-- | :-- |
| 1. 填写巴法云密钥（uid）和备注名<br>2. 备注名留空自动用 `Bemfa微信-密钥尾4位` | 1. 按通知类型调巴法云接口（预警 `wechatAlertJson` / 提醒 `wechatWarnJson`）<br>2. 全局共享一个网络会话，失败严格判定<br>3. 结果写进对应条目的传感器 |

```mermaid
flowchart LR
    A["自动化 / 按钮 / 服务"] --> C["bemfa_wechat"]
    C -->|"设备预警 wechatAlertJson"| B["巴法云"]
    C -->|"设备提醒 wechatWarnJson"| B
    B --> W["微信服务通知"]
    C --> S["最后发送结果传感器"]
    style C fill:#e8f4fd,stroke:#41BDF5
    style B fill:#fff4e8,stroke:#D29922
    style W fill:#e8f4fd,stroke:#41BDF5
    style S fill:#e8f4fd,stroke:#41BDF5
```

> 消息由巴法云转发到「微信服务通知」公众号，手机上以公众号消息形式出现；点击消息可跳转 `url` 参数指定的链接（选填）。

<a id="安装"></a>
## 📦 安装

**环境要求**：Home Assistant ≥ 2025.10；需要一个[巴法云](https://cloud.bemfa.com)账号（控制台首页的**用户密钥**就是要填的 uid）。

**Marketplace（推荐，2026.11 及更新）**

1. **设置 → Marketplace → 右上角「从链接添加」**。
2. 粘贴本仓库地址，内容类型选「集成」。
3. 打开仓库页面，点 **安装**，若提示需要重启，从「修复」里重启。
4. 到 **设置 → 设备与服务** 添加集成。

<details>
<summary>Home Assistant 2026.10 及更早（HACS）</summary>

1. HACS → 右上角 ⋮ → **自定义存储库** → 添加本仓库地址，类别选**集成**。
2. 搜索 **Bemfa WeChat** 并安装。
3. 重启 Home Assistant。

</details>

**手动安装**：将 `custom_components/bemfa_wechat` 复制到 HA 的 `config/custom_components/` 目录并重启。手动安装不会收到更新通知。

<a id="集成选项"></a>
## ⚙️ 集成选项

集成一共有三个配置入口，各管各的：

| 入口 | 在哪点 | 能改什么 |
| :-- | :-- | :-- |
| **添加集成** | 设置 → 设备与服务 → 添加集成 → Bemfa WeChat | 填 **uid**（巴法云密钥，必填）和 **名称**（选填，建议填「家里微信」「公司微信」好认）。一个微信加一次，想发几个微信就加几个条目。 |
| **⚙️ 齿轮（选项）** | 集成卡片上点齿轮 | 设置这一路微信的**默认值**：默认通知类型（预警 / 提醒）、默认分组、默认设备名。notify 实体发送时用的就是这些默认值；服务调用里没写对应参数时也用它们。只影响发送的默认行为，**不会**动密钥。 |
| **↻ 重新配置** | 集成条目三点菜单 → 重新配置 | 改 **uid** 和 **名称** 本身——换巴法云账号、密钥重置了、想改备注名，在这改，不用删了重建，实体和自动化都保留。 |

**一句话记**：齿轮管「默认怎么发」，重新配置管「密钥和名字」。

<a id="实体清单"></a>
## 📊 实体清单

每个微信条目生成 4 个实体：

| 实体 | 类型 | 说明 |
| :-- | :-- | :-- |
| 发送设备预警通知 | button | 点一下走「设备预警通知」接口发测试消息 |
| 发送设备提醒消息 | button | 点一下走「设备提醒」接口发测试消息 |
| notify 实体 | notify | 自动化里 `action: notify.xxx` 直发，标题用 `title` 参数 |
| 最后发送结果 | sensor | 状态为最后一次发送结果，属性含通知类型、消息内容、时间 |

<a id="自动化示例"></a>
## 🤖 自动化示例

**方式一：notify 实体（推荐，最简）**

```yaml
action: notify.jia_li_weixin   # 你的微信条目
data:
  message: "车库门未关"
  title: "安防提醒"
```

通知类型、分组、设备名用齿轮里的默认值。

**方式二：服务调用（要临时切类型或指定微信时用）**

| 参数 | 必填 | 说明 |
| :-- | :-- | :-- |
| `message` | 是 | 消息内容 |
| `type` | 否 | `alert` 设备预警通知（默认）/ `warn` 设备提醒消息 |
| `target` | 否 | 配置条目 ID，指定发到哪个微信；不填用第一个 |
| `device_entity` | 否 | 选填，填了会自动把实体名称和状态拼进消息（兼容旧自动化） |
| `device` | 否 | 消息里显示的设备名 |
| `group` | 否 | 消息分组，不填用齿轮里的默认分组 |
| `url` | 否 | 点击消息跳转的链接 |

```yaml
action: bemfa_wechat.send_message
data:
  message: "车库门未关"
  type: warn
  target: 01KA5HN114XYPM3GQ83B1MK4FM
  group: 安防
```

**方式三：点按钮**——设备页点「发送设备预警通知 / 发送设备提醒消息」，适合手动测试。

**如何拿到 target（条目 ID）**：设置 → 设备与服务 → 点开对应集成，浏览器地址栏末尾一串就是。

<a id="两种通知接口的区别"></a>
## 🔔 两种通知接口的区别

| 类型 | 接口 | 说明 |
| :-- | :-- | :-- |
| 设备预警通知 | `wechatAlertJson` | 官方「设备预警通知」，适合告警类：入侵、超温、设备离线 |
| 设备提醒消息 | `wechatWarnJson` | 官方「设备提醒」，适合日常推送：日报、状态变化、提醒事项 |

两类消息在微信里都是「微信服务通知」公众号消息，样式略有差异（预警带红色标记），按场景选即可。

<a id="日志与排查"></a>
## 🧯 日志与排查

| 现象 | 排查 |
| :-- | :-- |
| 收不到消息 | 先看该条目的「最后发送结果」传感器：失败会写明原因；`code != 0` 通常是 uid 错或巴法云额度用完 |
| 发送结果一直是「未知」 | 从没用服务方式发送过（notify 实体发送不更新传感器），点一次按钮或用服务发一条 |
| 加了条目但设备没出现 | 检查 HA 版本 ≥ 2025.10；重启 HA 后到设备页刷新 |
| 消息乱序 / 重复 | 检查自动化里是不是同时配置了 notify 实体和服务调用两路发送 |

调试日志：**设置 → 系统 → 日志**，设置 `custom_components.bemfa_wechat` 为 `debug` 可看每次发送详情。

<a id="致谢与由来"></a>
## 🙏 致谢与由来

本集成的思路来自 [xuyajian198787/bemfa_wechat](https://github.com/xuyajian198787/bemfa_wechat)，感谢原作者的开创性工作。

原作者仓库自 2024 年底起未再更新，且存在一些限制（如配置多个条目时只有一个条目显示设备）。本集成在其基础上重写，版本自 2.0.0 起；各版本改动见 [Release 说明](https://github.com/MarcPolaris/Bemfa-WeChat/releases)。

<a id="反馈与交流"></a>
## 💬 反馈与交流

遇到问题或有功能建议，欢迎[提 issue](https://github.com/MarcPolaris/Bemfa-WeChat/issues)。觉得好用点个 ⭐ 是对作者最大的支持。

## 许可证

[MIT](LICENSE)
