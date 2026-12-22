# Bemfa WeChat

Home Assistant custom integration that pushes notifications to WeChat via [Bemfa Cloud](https://cloud.bemfa.com/docs/src/api_wechat.html).

## Features (v2.0.0)

- **One config entry = one independent device**: devices are identified by config entry ID instead of uid. Multiple entries sharing the same key no longer merge into a single device.
- **Two buttons per entry**: `Send device alert` and `Send device reminder`, mapped to the two Bemfa endpoints.
- **One notify entity per entry**: send from automations just like built-in mobile notifications, see below.
- **One sensor per entry**: shows the result of the last notification sent to that WeChat.
- **Service can pick target and type**: `bemfa_wechat.send_message` gains `target` (which WeChat entry) and `type` (alert / warn).
- **Gear options**: set the default notification type, group, and device name per entry.
- **Reconfigure**: change uid and name from the integration page without deleting the entry.
- **Backward compatible**: the old `device_entity` / `message` / `group` / `url` fields are unchanged; omitting `type` defaults to alert (same as the old version).

## Installation

Copy `custom_components/bemfa_wechat` into your HA config's `custom_components/` folder, then restart HA.

## Configuration

Settings → Devices & Services → Add Integration → search `Bemfa WeChat`.

- `uid`: your Bemfa user key
- `name`: optional note to tell channels apart (recommended, e.g. "Home WeChat", "Work WeChat")

Multiple entries can be added; each one is an independent WeChat notification channel.

## Usage

### Option 1: buttons

Each WeChat entry has two buttons that send a test notification:

- Send device alert → `wechatAlertJson`
- Send device reminder → `wechatWarnJson`

### Option 2: notify entity (recommended for automations)

Each WeChat entry gets a notify entity (e.g. `notify.home_weixin`), used exactly like built-in mobile notifications:

```yaml
action: notify.home_weixin
data:
  message: "Garage door left open"
  title: "Security"
```

Notification type, group, and device name come from the entry's gear options. To switch types inside one automation, use option 3.

### Option 3: service call

Action: `bemfa_wechat.send_message`

| Field | Required | Description |
|---|---|---|
| `message` | yes | Message text |
| `type` | no | `alert` device alert (default) / `warn` device reminder |
| `target` | no | Config entry ID; omit to send to the default (first) entry |
| `device_entity` | no | Optional; entity name and state are appended to the message (legacy automations) |
| `device` | no | Device name shown in the message |
| `group` | no | Message group, defaults to `default` |
| `url` | no | Link opened when the message is tapped |

Example — send a device reminder to a specific WeChat entry:

```yaml
action: bemfa_wechat.send_message
data:
  message: "Garage door left open"
  type: warn
  target: 01KA5HN114XYPM3GQ83B1MK4FM
  group: security
```

### Checking send result

Each WeChat entry has a "Last send result" sensor. Its state is the result of the last send (success/failure), with attributes for type, message, and time. Check it after service-based sends; notify-entity sends do not update it.

### Getting the target (config entry ID)

Settings → Devices & Services → open the Bemfa WeChat integration → the ID is the token at the end of the browser address bar.

## The two notification types

| Type | Endpoint | Notes |
|---|---|---|
| Device alert | `wechatAlertJson` | Bemfa "device alert notification" |
| Device reminder | `wechatWarnJson` | Bemfa "device reminder"; GET requires `type=2`, POST needs no extra parameter |
