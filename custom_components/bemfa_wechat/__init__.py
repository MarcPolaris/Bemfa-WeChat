"""Bemfa WeChat notification integration."""
import logging
from typing import Any

import voluptuous as vol

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.dispatcher import async_dispatcher_send

from .const import (
    API_ALERT,
    API_WARN,
    CONF_DEFAULT_DEVICE,
    CONF_DEFAULT_GROUP,
    CONF_DEFAULT_TYPE,
    CONF_NAME,
    CONF_TYPE,
    CONF_UID,
    DOMAIN,
    SERVICE_SEND_MESSAGE,
    TYPE_ALERT,
    TYPE_WARN,
)

_LOGGER = logging.getLogger(__name__)

PLATFORMS = ["button", "notify", "sensor"]

# 每个条目发送结果更新后的 dispatcher 信号前缀
SIGNAL_SEND_RESULT = f"{DOMAIN}_send_result"


async def send_wechat_notification(
    hass: HomeAssistant,
    uid: str,
    message: str,
    msg_type: str,
    device_name: str,
    group: str,
    url: str,
) -> str:
    """Send one notification via Bemfa API. Returns a short status string."""
    api = API_WARN if msg_type == TYPE_WARN else API_ALERT
    payload = {
        "uid": uid,
        "device": (device_name or "Home Assistant").replace(".", "_"),
        "message": message,
        "group": group or "default",
        "url": url or "",
    }
    session = async_get_clientsession(hass)
    try:
        async with session.post(api, json=payload) as resp:
            text = await resp.text()
            # 巴法云：HTTP 200 且业务 code==0 才算真正成功
            if resp.status == 200 and '"code":0' in text:
                return "成功"
            return f"失败[{resp.status}] {text.strip()[:120]}"
    except Exception as exc:  # noqa: BLE001
        _LOGGER.exception("Bemfa WeChat: 发送异常: %s", exc)
        return f"异常 {exc}"


async def async_setup(hass: HomeAssistant, config: dict) -> bool:
    """Register the global send_message service (once)."""

    async def handle_send_message(call: ServiceCall) -> None:
        message = str(call.data.get("message") or "").strip()
        if not message:
            _LOGGER.error("Bemfa WeChat: message 不能为空")
            return

        entries = hass.data.get(DOMAIN, {})
        target = call.data.get("target")
        info = entries.get(target) if target else next(iter(entries.values()), None)
        if info is None:
            _LOGGER.error("Bemfa WeChat: 找不到微信条目 %s", target or "(未指定)")
            return

        uid = info["uid"]
        opts = info["options"]
        msg_type = call.data.get(CONF_TYPE) or opts.get(CONF_DEFAULT_TYPE, TYPE_ALERT)
        group = call.data.get("group") or opts.get(CONF_DEFAULT_GROUP, "default")
        url = call.data.get("url", "") or ""

        # 设备名：优先显式 device，其次 device_entity 的友好名（拼进消息），最后默认值
        device_entity = call.data.get("device_entity")
        device_name = call.data.get("device") or opts.get(CONF_DEFAULT_DEVICE, "")
        if device_entity and not call.data.get("device"):
            state = hass.states.get(device_entity)
            if state:
                friendly = state.attributes.get("friendly_name", device_entity)
                device_name = device_name or friendly
                message = f"{friendly}（状态：{state.state}）: {message}"
            else:
                device_name = device_name or device_entity
        if not device_name:
            device_name = "Home Assistant"

        result = await send_wechat_notification(
            hass, uid, message, msg_type, device_name, group, url
        )
        _LOGGER.info("Bemfa WeChat: 发送结果 [%s] target=%s -> %s", msg_type, target, result)

        # 通过 dispatcher 通知该条目的"最后发送结果"sensor
        async_dispatcher_send(
            hass,
            f"{SIGNAL_SEND_RESULT}_{target}",
            {
                "state": result,
                "type": msg_type,
                "message": message,
                "device": device_name,
            },
        )

    hass.services.async_register(
        DOMAIN,
        SERVICE_SEND_MESSAGE,
        handle_send_message,
        schema=vol.Schema(
            {
                vol.Required("message"): str,
                vol.Optional(CONF_TYPE): vol.In([TYPE_ALERT, TYPE_WARN]),
                vol.Optional("target"): str,
                vol.Optional("device_entity"): str,
                vol.Optional("device"): str,
                vol.Optional("group"): str,
                vol.Optional("url"): str,
            }
        ),
    )
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up one WeChat account (one entry = one independent device)."""
    hass.data.setdefault(DOMAIN, {})[entry.entry_id] = {
        "uid": entry.data[CONF_UID],
        "name": entry.data.get(CONF_NAME) or entry.title,
        "options": dict(entry.options),
    }
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(entry.add_update_listener(_update_listener))
    _LOGGER.info("Bemfa WeChat: 条目 %s 初始化完成", entry.entry_id)
    return True


async def _update_listener(hass: HomeAssistant, entry: ConfigEntry) -> None:
    """Reload the entry when data / options change (reconfigure & gear)."""
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload one entry."""
    unloaded = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unloaded:
        hass.data.get(DOMAIN, {}).pop(entry.entry_id, None)
    return unloaded
