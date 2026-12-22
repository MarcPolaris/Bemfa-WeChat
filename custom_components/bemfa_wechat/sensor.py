"""Sensor platform for Bemfa WeChat: last send result per entry."""
import logging

from homeassistant.components.sensor import SensorEntity, SensorStateClass
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceInfo
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.util import dt as dt_util

from . import SIGNAL_SEND_RESULT
from .const import DOMAIN, device_labels

_LOGGER = logging.getLogger(__name__)


async def async_setup_entry(
    hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback
) -> None:
    """Set up the last-send sensor for one entry."""
    info = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([BemfaWeChatLastSendSensor(hass, entry, info)])


class BemfaWeChatLastSendSensor(SensorEntity):
    """Shows the result of the last notification sent to this WeChat."""

    _attr_should_poll = False
    _attr_state_class = None
    _attr_native_value = "尚未发送"

    def __init__(self, hass, entry, info) -> None:
        self._hass = hass
        self._entry_id = entry.entry_id
        self._attr_unique_id = f"{entry.entry_id}_last_send"
        self._attr_translation_key = "last_send"
        mfr, model = device_labels(hass.config.language)
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=info["name"],
            manufacturer=mfr,
            model=model,
        )
        self._attr_has_entity_name = True
        self._attr_extra_state_attributes = {}
        entry.async_on_unload(
            async_dispatcher_connect(
                hass, f"{SIGNAL_SEND_RESULT}_{entry.entry_id}", self._on_result
            )
        )

    async def _on_result(self, data: dict) -> None:
        self._attr_native_value = data["state"]
        self._attr_extra_state_attributes = {
            **data,
            "time": dt_util.now().isoformat(),
        }
        self.async_write_ha_state()
