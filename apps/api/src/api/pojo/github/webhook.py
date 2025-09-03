from typing import Optional, List

from pydantic import BaseModel, Field


class WebhookConfig(BaseModel):
    """webhook 配置"""

    content_type: Optional[str] = Field(None, description="Webhook 请求的内容类型 (如 json, form)")

    insecure_ssl: Optional[str] = Field(None, description="是否允许不安全的 SSL：'0'=false, '1'=true")

    url: Optional[str] = Field(None, description="Webhook 的回调 URL")


class WebhookLastResponse(BaseModel):
    """webhook 最近一次响应"""

    code: Optional[int] = Field(None, description="最近一次请求的 HTTP 状态码")

    status: str = Field(..., description="最近一次请求的状态，例如 'unused'")

    message: Optional[str] = Field(None, description="错误信息或提示内容")


class Webhook(BaseModel):
    """webhook"""

    id: int = Field(..., description="Webhook 唯一 ID")

    type: str = Field(..., description="Webhook 类型（例如 Repository）")

    name: str = Field(..., description="Webhook 名称")

    active: bool = Field(..., description="是否处于激活状态")

    events: List[str] = Field(..., description="监听的事件列表（如 push, pull_request 等）")

    config: WebhookConfig = Field(..., description="Webhook 配置信息")

    updated_at: str = Field(..., description="Webhook 最后更新时间")

    created_at: str = Field(..., description="Webhook 创建时间")

    url: str = Field(..., description="该 Webhook 的 API 地址")

    test_url: str = Field(..., description="Webhook 测试触发的 API 地址")

    ping_url: str = Field(..., description="Webhook ping 测试 API 地址")

    deliveries_url: str = Field(..., description="Webhook 投递记录 API 地址")

    last_response: WebhookLastResponse = Field(..., description="最近一次请求的响应信息")
