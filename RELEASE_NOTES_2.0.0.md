# v2.0.0 发版说明（Release 草稿，发布前给用户过目）

> 仓库地址：https://github.com/MarcPolaris/Bemfa-WeChat
> Release 按 2.0.0 发布；正文中文在前、英文对称；不重复 README 安装说明。

---

## 中文

### Bemfa WeChat 2.0.0

本集成思路来自 [xuyajian198787/bemfa_wechat](https://github.com/xuyajian198787/bemfa_wechat)，感谢原作者。原仓库自 2024 年底起未再更新，本版本在其基础上重写。

**修复**

- 配置多个条目时只有一个条目显示设备：旧版按钮 unique_id 写死、设备按密钥合并，第二个条目是空的。现在设备标识改用条目 ID，每个微信各自独立设备
- 发送服务重复注册：旧版每个条目注册一次服务，后加载的覆盖先加载的；现在全局注册一次
- 消息内容为空时的崩溃隐患；网络会话改为全局共享；发送成功严格校验巴法云返回码

**新增**

- 支持官方两种通知接口：「设备预警通知」（wechatAlertJson）和「设备提醒消息」（wechatWarnJson），每个设备两个按钮分别发送
- notify 实体：自动化里 `action: notify.xxx` 一行直发，和手机通知用法一致
- 「最后发送结果」传感器：每个条目一个，记录发送状态、消息内容、时间
- 齿轮选项：设置默认通知类型、默认分组、默认设备名；下拉选项随界面语言显示
- 「重新配置」：改密钥 / 名称不用删除重建，实体和自动化保留
- 简体中文 / English 双语界面

**兼容性**

- 旧自动化参数（`device_entity` / `message` / `group` / `url`）完全兼容；不填 `type` 默认预警，行为与旧版一致
- 从旧版升级：建议删除旧集成后重新添加；数据库中的历史实体记录可手动清理

---

## English

### Bemfa WeChat 2.0.0

The idea for this integration comes from [xuyajian198787/bemfa_wechat](https://github.com/xuyajian198787/bemfa_wechat) — thanks to the original author. The upstream repository has not been updated since late 2024; this release is a rewrite on top of that idea.

**Fixed**

- Configuring multiple entries only created one device: the old code hardcoded button unique IDs and merged devices by key, leaving extra entries empty. Devices are now identified by entry ID, giving every WeChat channel its own device
- The send service was registered once per entry, later ones overwriting earlier ones; it is now registered once globally
- A potential crash on empty messages; the HTTP session is now shared globally; send success is strictly validated against Bemfa's response code

**Added**

- Both official notification interfaces: "Device Alert" (`wechatAlertJson`) and "Device Reminder" (`wechatWarnJson`), with one button per type on each device
- notify entities: send with a single line `action: notify.xxx` in automations, same usage as built-in mobile notifications
- "Last Send Result" sensor per entry, recording status, message content and time
- Gear options: default notification type, group and device name; dropdown labels follow the UI language
- "Reconfigure": change the key or name without deleting — entities and automations are preserved
- Simplified Chinese / English UI

**Compatibility**

- Legacy automation parameters (`device_entity` / `message` / `group` / `url`) are fully compatible; omitting `type` defaults to Alert, matching the old behavior
- Upgrading from the old version: it is recommended to remove the old integration and re-add it; stale entity registry records can be cleaned up manually
