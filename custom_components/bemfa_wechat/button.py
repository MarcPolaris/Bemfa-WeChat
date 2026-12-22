"""Buttons for Bemfa WeChat: one device per entry, two notification buttons."""
import logging

from homeassistant.components.button import ButtonEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import (
    CONF_NAME,
    DOMAIN,
    TYPE_ALERT,
    TYPE_WARN,
    device_labels,
)

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up the two test buttons for one entry."""
    info = hass.data[DOMAIN][entry.entry_id]
    async_add_entities(
        [
            BemfaWeChatButton(hass, entry, info["name"], TYPE_ALERT),
            BemfaWeChatButton(hass, entry, info["name"], TYPE_WARN),
        ]
    )


class BemfaWeChatButton(ButtonEntity):
    """A button that sends one type of notification to this entry's WeChat."""

    _attr_should_poll = False

    def __init__(self, hass, entry, account_name, msg_type):
        self._hass = hass
        self._entry_id = entry.entry_id
        self._msg_type = msg_type
        self._account_name = account_name
        # 设备标识用 entry_id —— 每个条目一个独立设备，不再因 uid 相同而合并
        mfr, model = device_labels(hass.config.language)
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=account_name,
            manufacturer=mfr,
            model=model,
        )
        self._attr_has_entity_name = True
        # unique_id 用 entry_id + 类型 —— 不同条目、不同类型各自独立
        self._attr_unique_id = f"{entry.entry_id}_{msg_type}"
        # 名称走翻译文件（strings.json / translations）
        self._attr_translation_key = (
            "send_alert" if msg_type == TYPE_ALERT else "send_warn"
        )

    async def async_press(self) -> None:
        _LOGGER.info("BemfaWeChatButton pressed: entry=%s type=%s", self._entry_id, self._msg_type)
        await self._hass.services.async_call(
            DOMAIN,
            "send_message",
            {
                "message": f"测试消息（{'设备预警通知' if self._msg_type == TYPE_ALERT else '设备提醒消息'}）",
                "type": self._msg_type,
                "target": self._entry_id,
                "device": self._account_name,
            },
            blocking=False,
        )
