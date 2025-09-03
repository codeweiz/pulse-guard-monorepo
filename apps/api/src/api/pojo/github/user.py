from pydantic import BaseModel, Field


class User(BaseModel):
    """GitHub 用户模型"""

    id: int = Field(..., description="用户唯一ID")

    login: str = Field(..., description="用户登录名（GitHub 用户名）")

    node_id: str = Field(..., description="节点 ID（GitHub 内部使用）")

    avatar_url: str = Field(..., description="用户头像 URL")

    gravatar_id: str = Field(..., description="Gravatar ID，如果没有则为空")

    url: str = Field(..., description="用户 API 地址")

    html_url: str = Field(..., description="用户 GitHub 主页地址")

    followers_url: str = Field(..., description="获取粉丝的 API 地址")

    following_url: str = Field(..., description="获取关注的 API 地址")

    gists_url: str = Field(..., description="获取 Gist 的 API 地址")

    starred_url: str = Field(..., description="获取 Star 的 API 地址")

    subscriptions_url: str = Field(..., description="获取订阅的 API 地址")

    organizations_url: str = Field(..., description="获取组织的 API 地址")

    repos_url: str = Field(..., description="获取仓库的 API 地址")

    events_url: str = Field(..., description="获取事件的 API 地址")

    received_events_url: str = Field(..., description="接收事件的 API 地址")

    type: str = Field(..., description="用户类型（如 User、Bot 等）")

    user_view_type: str = Field(..., description="用户可见类型")

    site_admin: bool = Field(..., description="是否为 GitHub 管理员")
