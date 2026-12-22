<div align="center">

# Bemfa WeChat

**Bemfa Cloud WeChat push for Home Assistant**  
One entry per WeChat target · Alert & Reminder notifications · notify entities · No extra cloud

[![Release](https://img.shields.io/github/v/release/MarcPolaris/Bemfa-WeChat?style=for-the-badge&logo=github&color=41BDF5)](https://github.com/MarcPolaris/Bemfa-WeChat/releases)
[![License](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)](LICENSE)
[![Marketplace](https://img.shields.io/badge/Home%20Assistant-Marketplace-41BDF5?style=for-the-badge)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=MarcPolaris&repository=Bemfa-WeChat&category=integration)
[![Home Assistant](https://img.shields.io/badge/Home%20Assistant-2025.10%2B-41BDF5.svg?style=for-the-badge)](https://www.home-assistant.io/)

[![Notification-Alert/Reminder](https://img.shields.io/badge/Notification-Device%20Alert%20·%20Device%20Reminder-D73A4A?style=flat-square)](#two-notification-interfaces)
[![Entities-button·notify·sensor](https://img.shields.io/badge/Entities-button%20·%20notify%20·%20sensor-41BDF5?style=flat-square)](#entity-list)
[![Multi-WeChat-Independent](https://img.shields.io/badge/Multi%20WeChat-Independent%20Devices-7B68EE?style=flat-square)](#features)
[![中/EN](https://img.shields.io/badge/Language-简体中文%20%2F%20English-D29922?style=flat-square)](README.md)

[Quick Start](#quick-start) · [Features](#features) · [How It Works](#how-it-works) · [Installation](#installation) · [Integration Options](#integration-options) · [Entity List](#entity-list) · [Automation Examples](#automation-examples) · [Troubleshooting](#troubleshooting) · [Acknowledgements](#acknowledgements) · [Feedback](#feedback)

**English** | [简体中文](README.md)

</div>

> **Scope**: Push notifications to WeChat via the official [Bemfa Cloud](https://cloud.bemfa.com/docs/src/api_wechat.html) WeChat API. The free tier covers typical home usage; add one entry per WeChat notification channel.

---

<a id="quick-start"></a>
## 🚀 Quick Start

Three steps: **Add repository → Install integration → Add a WeChat channel**

1. **Add repository**: Settings → Marketplace → ⋮ → "Add by link" → paste this repository URL, category "Integration".
2. **Install**: open the repository page and click **Install**; restart Home Assistant if prompted.
3. **Add channel**: Settings → Devices & Services → Add Integration → search **Bemfa WeChat** → enter your Bemfa user key (uid). Repeat for each WeChat channel.

[![Open your Home Assistant instance and show this repository in the Marketplace](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=MarcPolaris&repository=Bemfa-WeChat&category=integration)

<a id="features"></a>
## ✨ Features

| Capability | Details |
| :-- | :-- |
| 📱 **Independent multi-WeChat** | One config entry = one independent channel. Devices are identified by entry ID instead of the key, so multiple entries sharing the same key each get their own device instead of being merged. |
| 🔔 **Alert / Reminder notifications** | Maps to Bemfa's official "Device Alert" and "Device Reminder" interfaces. Send via buttons, notify entities, or the service. |
| 💌 **notify entities** | Each entry creates a notify entity — just `action: notify.xxx` in automations, same usage as mobile notifications. |
| 📊 **Send results visible** | Each entry has a "Last Send Result" sensor with status, notification type, message content and time. |
| 🔄 **Change keys without deleting** | Use *Reconfigure* from the entry's three-dot menu to change uid or name — entities and history are preserved. |
| 🧩 **Backwards compatible** | Legacy `device_entity` / `message` / `group` / `url` service parameters are unchanged; omitting `type` defaults to Alert, matching the old behavior. |
| 🌍 **Multi-language** | Simplified Chinese and English, following the HA UI language. |

**Entity platforms**: button · notify · sensor

<a id="how-it-works"></a>
## 🔌 How It Works

| Configure | Send |
| :-- | :-- |
| 1. Enter your Bemfa key (uid) and an optional name<br>2. Name left empty becomes `Bemfa WeChat-<last 4 of uid>` | 1. Calls Bemfa by notification type (`wechatAlertJson` / `wechatWarnJson`)<br>2. Shares one global HTTP session; strict success checking<br>3. Writes the result to that entry's sensor |

```mermaid
flowchart LR
    A["Automations / Buttons / Service"] --> C["bemfa_wechat"]
    C -->|"Device Alert wechatAlertJson"| B["Bemfa Cloud"]
    C -->|"Device Reminder wechatWarnJson"| B
    B --> W["WeChat Service Notifications"]
    C --> S["Last Send Result sensor"]
    style C fill:#e8f4fd,stroke:#41BDF5
    style B fill:#fff4e8,stroke:#D29922
    style W fill:#e8f4fd,stroke:#41BDF5
    style S fill:#e8f4fd,stroke:#41BDF5
```

> Messages are delivered by Bemfa to the "WeChat Service Notifications" official account; `url` (optional) is the link opened when tapping the message.

<a id="installation"></a>
## 📦 Installation

**Requirements**: Home Assistant ≥ 2025.10; a [Bemfa Cloud](https://cloud.bemfa.com) account (the **user key** on the console home page is the uid).

**Marketplace (recommended, 2026.11+)**

1. **Settings → Marketplace → ⋮ → "Add by link"**.
2. Paste this repository URL, category "Integration".
3. Click **Install** on the repository page; restart via the "Repair" panel if prompted.
4. Add the integration under **Settings → Devices & Services**.

<details>
<summary>Home Assistant 2026.10 and earlier (HACS)</summary>

1. HACS → ⋮ → **Custom repositories** → add this repository URL, category **Integration**.
2. Search **Bemfa WeChat** and install.
3. Restart Home Assistant.

</details>

**Manual**: copy `custom_components/bemfa_wechat` into HA's `config/custom_components/` directory and restart. Manual installs receive no update notifications.

<a id="integration-options"></a>
## ⚙️ Integration Options

Three configuration surfaces, each with its own job:

| Surface | Where | What it changes |
| :-- | :-- | :-- |
| **Add integration** | Settings → Devices & Services → Add Integration → Bemfa WeChat | Enter **uid** (Bemfa key, required) and an optional **name** (recommended, e.g. "Home WeChat"). One entry per WeChat channel. |
| **⚙️ Gear (Options)** | Gear icon on the integration card | Per-entry **defaults**: default notification type (Alert / Reminder), default group, default device name. notify entities and omitted service parameters use these. Does **not** change the key. |
| **↻ Reconfigure** | Entry three-dot menu → Reconfigure | Change **uid** and **name** themselves — swap accounts or rename without deleting, entities and automations kept. |

**In short**: the gear controls "how to send by default", Reconfigure controls "the key and the name".

<a id="entity-list"></a>
## 📊 Entity List

Each entry creates 4 entities:

| Entity | Type | Purpose |
| :-- | :-- | :-- |
| Send Device Alert | button | Fires one test message through the Alert interface |
| Send Device Reminder | button | Fires one test message through the Reminder interface |
| notify entity | notify | `action: notify.xxx` in automations; `title` supported |
| Last Send Result | sensor | State is the last send result; attributes include type, message, time |

<a id="automation-examples"></a>
## 🤖 Automation Examples

**Option 1: notify entity (recommended)**

```yaml
action: notify.jia_li_weixin   # your entry
data:
  message: "Garage door open"
  title: "Security"
```

Type, group and device name come from the gear defaults.

**Option 2: service call (switch type or target on the fly)**

| Parameter | Required | Description |
| :-- | :-- | :-- |
| `message` | yes | Message content |
| `type` | no | `alert` Device Alert (default) / `warn` Device Reminder |
| `target` | no | Config entry ID of the target channel; defaults to the first |
| `device_entity` | no | Optional; appends the entity name and state to the message (legacy compat) |
| `device` | no | Device name shown in the message |
| `group` | no | Message group; defaults to the gear setting |
| `url` | no | Link opened when tapping the message |

```yaml
action: bemfa_wechat.send_message
data:
  message: "Garage door open"
  type: warn
  target: 01KA5HN114XYPM3GQ83B1MK4FM
  group: Security
```

**Option 3: buttons** — press "Send Device Alert / Send Device Reminder" on the device page for quick testing.

**Finding the target (entry ID)**: Settings → Devices & Services → open the integration — the trailing string in the address bar is the entry ID.

<a id="two-notification-interfaces"></a>
## 🔔 Two Notification Interfaces

| Type | Interface | Use case |
| :-- | :-- | :-- |
| Device Alert | `wechatAlertJson` | Bemfa's official "Device Alert" — for alarms: intrusion, overheating, offline |
| Device Reminder | `wechatWarnJson` | Bemfa's official "Device Reminder" — for daily pushes: reports, state changes, to-dos |

Both arrive as "WeChat Service Notifications" account messages; the alert style carries a red marker. Pick per scenario.

<a id="troubleshooting"></a>
## 🧯 Troubleshooting

| Symptom | Check |
| :-- | :-- |
| Message not received | Look at the entry's "Last Send Result" sensor; `code != 0` usually means a wrong uid or exhausted Bemfa quota |
| Sensor stuck at "unknown" | The service call path has never run (notify sends don't update the sensor) — press a button or send via the service once |
| Entry added but no device | Verify HA ≥ 2025.10; restart HA and refresh the device page |
| Duplicated / out-of-order messages | Check whether an automation sends via both a notify entity and the service |

Debug logging: **Settings → System → Logs**, set `custom_components.bemfa_wechat` to `debug` for per-send details.

<a id="acknowledgements"></a>
## 🙏 Acknowledgements

The original idea comes from [xuyajian198787/bemfa_wechat](https://github.com/xuyajian198787/bemfa_wechat) — thanks to the original author for the pioneering work.

The upstream repository has not been updated since late 2024 and has some limitations (e.g. only one entry gets a device when configuring multiple entries). This integration is a rewrite on top of that idea, starting at version 2.0.0; see the [release notes](https://github.com/MarcPolaris/Bemfa-WeChat/releases) for per-version changes.

<a id="feedback"></a>
## 💬 Feedback

Found a bug or want a feature? Please [open an issue](https://github.com/MarcPolaris/Bemfa-WeChat/issues). A ⭐ is the best support.

## License

[MIT](LICENSE)
