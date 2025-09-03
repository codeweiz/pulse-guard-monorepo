from typing import Optional, List

from pydantic import BaseModel, Field

from api.pojo.github.user import User


class CommitUserInfo(BaseModel):
    """提交者/作者信息"""

    name: str = Field(..., description="提交者/作者姓名")
    email: str = Field(..., description="提交者/作者邮箱")
    date: str = Field(..., description="提交时间/作者时间")


class CommitTree(BaseModel):
    """提交记录树"""

    url: str = Field(..., description="对应树对象的 API 地址")

    sha: str = Field(..., description="树对象的 SHA 值")


class CommitVerification(BaseModel):
    """提交验证"""

    verified: bool = Field(..., description="是否已验证签名")

    reason: str = Field(..., description="未验证原因或验证说明")

    signature: Optional[str] = Field(None, description="签名内容，如果有的话")

    payload: Optional[str] = Field(None, description="签名原始数据，如果有的话")

    verified_at: Optional[str] = Field(None, description="验证的时间戳")


class CommitDetail(BaseModel):
    """提交详情"""

    url: str = Field(..., description="Commit 的 API 地址")

    author: CommitUserInfo = Field(..., description="作者信息（来自提交内容）")

    committer: CommitUserInfo = Field(..., description="提交者信息（来自提交内容）")

    message: str = Field(..., description="提交信息")

    tree: CommitTree = Field(..., description="commit 对应的树对象")

    comment_count: int = Field(..., description="评论数量")

    verification: CommitVerification = Field(..., description="验证信息")


class CommitItem(BaseModel):
    """提交记录"""

    url: str = Field(..., description="commit 的 API 地址")

    sha: str = Field(..., description="commit 的 SHA 值")

    node_id: str = Field(..., description="commit 的节点 ID")

    html_url: str = Field(..., description="commit 的网页链接")

    comments_url: str = Field(..., description="commit 的评论 API 链接")

    commit: CommitDetail = Field(..., description="commit 的详细信息块")

    author: Optional[User] = Field(None, description="作者用户信息（关联 GitHub 账户）")

    committer: Optional[User] = Field(None, description="提交用户信息（关联 GitHub 账户）")

    parents: List[CommitTree] = Field(..., description="父提交列表")
