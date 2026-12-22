"""Config flow for Bemfa WeChat: add / reconfigure / options."""
from typing import Any

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.data_entry_flow import FlowResult
from homeassistant.helpers.selector import SelectOptionDict, SelectSelector, SelectSelectorConfig

from .const import (
    CONF_DEFAULT_DEVICE,
    CONF_DEFAULT_GROUP,
    CONF_DEFAULT_TYPE,
    CONF_NAME,
    CONF_UID,
    DOMAIN,
    TYPE_ALERT,
    TYPE_WARN,
)


class BemfaWeChatConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Bemfa WeChat."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        """Handle the initial setup step."""
        if user_input is not None:
            uid = user_input[CONF_UID].strip()
            name = user_input.get(CONF_NAME, "").strip() or f"微信-{uid[-4:]}"
            # 每个条目独立：不按 uid 去重，允许同一把 key 配多个条目
            return self.async_create_entry(
                title=name,
                data={CONF_UID: uid, CONF_NAME: name},
            )

        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_UID): str,
                    vol.Optional(CONF_NAME): str,
                }
            ),
        )

    async def async_step_reconfigure(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        """Handle reconfiguration (change uid / name without re-adding)."""
        entry = self.hass.config_entries.async_get_entry(self.context["entry_id"])
        assert entry is not None
        errors: dict[str, str] = {}

        if user_input is not None:
            uid = user_input[CONF_UID].strip()
            name = user_input.get(CONF_NAME, "").strip() or entry.data.get(CONF_NAME, "")
            if uid:
                return self.async_update_reload_and_abort(
                    entry,
                    data={CONF_UID: uid, CONF_NAME: name},
                )
            errors[CONF_UID] = "invalid_uid"

        return self.async_show_form(
            step_id="reconfigure",
            data_schema=vol.Schema(
                {
                    vol.Required(CONF_UID, default=entry.data[CONF_UID]): str,
                    vol.Required(CONF_NAME, default=entry.data.get(CONF_NAME, "")): str,
                }
            ),
            errors=errors,
        )

    @staticmethod
    @callback
    def async_get_options_flow(
        config_entry: config_entries.ConfigEntry,
    ) -> BemfaWeChatOptionsFlow:
        """Create the options flow (the gear button)."""
        return BemfaWeChatOptionsFlow(config_entry)


class BemfaWeChatOptionsFlow(config_entries.OptionsFlow):
    """Options flow: default notification type / group / device name."""

    def __init__(self, config_entry: config_entries.ConfigEntry) -> None:
        self.entry = config_entry

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> FlowResult:
        """Manage the options."""
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        opts = self.entry.options
        return self.async_show_form(
            step_id="init",
                data_schema=vol.Schema(
                    {
                        # 用 SelectSelector + 中文 label：下拉里直接显示中文，
                        # 翻译文件里的 options 可按界面语言覆盖
                        vol.Required(
                            CONF_DEFAULT_TYPE, default=opts.get(CONF_DEFAULT_TYPE, TYPE_ALERT)
                        ): SelectSelector(
                            SelectSelectorConfig(
                                options=[
                                    SelectOptionDict(value=TYPE_ALERT, label="设备预警通知"),
                                    SelectOptionDict(value=TYPE_WARN, label="设备提醒消息"),
                                ]
                            )
                        ),
                        vol.Optional(
                            CONF_DEFAULT_GROUP, default=opts.get(CONF_DEFAULT_GROUP, "default")
                        ): str,
                        vol.Optional(
                            CONF_DEFAULT_DEVICE, default=opts.get(CONF_DEFAULT_DEVICE, "")
                        ): str,
                    }
                ),
        )
