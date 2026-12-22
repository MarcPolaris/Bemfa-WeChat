"""Notify platform for Bemfa WeChat.

Each config entry becomes a notify entity, so automations can send via
`action: notify.bemfa_wechat_xxx` just like built-in mobile notifications.
"""
import logging

from homeassistant.components.notify import NotifyEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from . import send_wechat_notification
from .const import (
    CONF_DEFAULT_DEVICE,
    CONF_DEFAULT_GROUP,
    CONF_DEFAULT_TYPE,
    CONF_NAME,
    DOMAIN,
    device_labels,
)

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up one notify entity per entry."""
    info = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([BemfaWeChatNotify(hass, entry, info)])


class BemfaWeChatNotify(NotifyEntity):
    """One WeChat notification channel."""

    _attr_should_poll = False

    def __init__(self, hass, entry, info) -> None:
        self._hass = hass
        self._entry_id = entry.entry_id
        self._info = info
        self._attr_unique_id = f"{entry.entry_id}_notify"
        mfr, model = device_labels(hass.config.language)
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=info["name"],
            manufacturer=mfr,
            model=model,
        )
        self._attr_has_entity_name = True

    async def async_send_message(self, message: str, title: str | None = None) -> None:
        """Send the message to this entry's WeChat."""
        opts = self._info["options"]
        text = f"{title}\n{message}" if title else message
        result = await send_wechat_notification(
            self._hass,
            self._info["uid"],
            text,
            opts.get(CONF_DEFAULT_TYPE, "alert"),
            opts.get(CONF_DEFAULT_DEVICE, "") or self._info["name"],
            opts.get(CONF_DEFAULT_GROUP, "default"),
            "",
        )
        _LOGGER.info("Bemfa WeChat notify %s -> %s", self.entity_id, result)
