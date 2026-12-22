# Bemfa WeChat 微信通知

Home Assistant 自定义集成，通过[巴法云](https://cloud.bemfa.com/docs/src/api_wechat.html)向微信推送通知。

## 功能（v2.0.0）

- **每个配置条目 = 一个独立设备**：设备标识改用配置条目 ID，不再用 uid。多个条目即使填同一把 key，也会各自生成独立设备，不再合并成一个。
- **每个条目两个按钮**：`发送设备预警通知`、`发送设备提醒消息`，分别对应巴法云两种接口。
- **每个条目一个 notify 实体**：和手机通知一样直接在自动化里发送，见下文。
- **每个条目一个传感器**：显示该微信最后一次发送结果。
- **服务可选目标与类型**：`bemfa_wechat.send_message` 新增 `target`（发到哪个微信条目）和 `type`（alert 预警 / warn 提醒）参数。
- **齿轮选项**：条目上点齿轮可设置默认通知类型、默认分组、默认设备名。
- **重新配置**：集成页面点「重新配置」可改 uid 和名称，无需删除重建。
- **完全兼容旧自动化**：原来的 `device_entity` / `message` / `group` / `url` 参数保持不变；不填 `type` 默认预警（和旧版行为一致）。

## 安装

把 `custom_components/bemfa_wechat` 目录复制到 HA 配置目录的 `custom_components/` 下，重启 HA。

## 配置

设置 → 设备与服务 → 添加集成 → 搜索 `Bemfa WeChat`。

- `uid`：巴法云用户密钥
- `name`：备注名称，选填，用来区分不同微信（建议填，比如「家里微信」「公司微信」）

可以重复添加多个条目，每个条目是一路独立的微信通知渠道。

## 使用

### 方式一：点按钮

每个微信条目下有两个按钮，点一下就发一条测试通知：

- 发送设备预警通知 → 走 `wechatAlertJson`
- 发送设备提醒消息 → 走 `wechatWarnJson`

### 方式二：notify 实体（自动化推荐）

每个微信条目生成一个 notify 实体（如 `notify.jia_li_weixin`），和手机通知用法完全一样：

```yaml
action: notify.jia_li_weixin
data:
  message: "车库门未关"
  title: "安防提醒"
```

通知类型、分组、设备名用条目齿轮里的默认值。要在一条自动化里切换类型，用方式三。

### 方式三：服务调用

动作：`bemfa_wechat.send_message`

| 参数 | 必填 | 说明 |
|---|---|---|
| `message` | 是 | 消息内容 |
| `type` | 否 | `alert` 设备预警通知（默认）/ `warn` 设备提醒消息 |
| `target` | 否 | 配置条目 ID，指定发到哪个微信；不填发到默认第一个 |
| `device_entity` | 否 | 选填，填了会自动把实体名称和状态拼进消息（兼容旧自动化） |
| `device` | 否 | 消息里显示的设备名 |
| `group` | 否 | 消息分组，不填默认 `default` |
| `url` | 否 | 点击消息跳转的链接 |

示例：给指定微信发一条设备提醒消息：

```yaml
action: bemfa_wechat.send_message
data:
  message: "车库门未关"
  type: warn
  target: 01KA5HN114XYPM3GQ83B1MK4FM
  group: 安防
```

### 查看发送结果

每个微信条目下有一个「最后发送结果」传感器，状态是最后一次发送的结果（成功/失败），属性里带通知类型、消息内容和时间。服务方式发送后查它即可确认；notify 实体方式发送不更新该传感器。

### 如何拿到 target（配置条目 ID）

设置 → 设备与服务 → 点开对应的 Bemfa WeChat 集成 → 浏览器地址栏末尾的一串就是条目 ID。

## 两种通知接口的区别

| 类型 | 接口 | 说明 |
|---|---|---|
| 设备预警通知 | `wechatAlertJson` | 官方「设备预警通知」 |
| 设备提醒消息 | `wechatWarnJson` | 官方「设备提醒」，GET 方式需 `type=2`，本集成用 POST 无需额外参数 |
