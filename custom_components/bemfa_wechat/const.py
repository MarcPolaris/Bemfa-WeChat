"""Constants for the Bemfa WeChat integration."""

DOMAIN = "bemfa_wechat"

CONF_UID = "uid"
CONF_NAME = "name"
CONF_TYPE = "type"

# 通知类型（值是接口语义，文案走翻译文件）
TYPE_ALERT = "alert"  # 设备预警通知 -> wechatAlertJson
TYPE_WARN = "warn"    # 设备提醒消息 -> wechatWarnJson

# 巴法云官方接口
API_ALERT = "https://apis.bemfa.com/vb/wechat/v1/wechatAlertJson"
API_WARN = "https://apis.bemfa.com/vb/wechat/v1/wechatWarnJson"

SERVICE_SEND_MESSAGE = "send_message"

# 通知类型选项（服务/配置流程共用）
TYPE_OPTIONS = [TYPE_ALERT, TYPE_WARN]

# Options flow（齿轮）可配置项
CONF_DEFAULT_TYPE = "default_type"      # 默认通知类型
CONF_DEFAULT_GROUP = "default_group"    # 默认消息分组
CONF_DEFAULT_DEVICE = "default_device"  # 默认设备名
