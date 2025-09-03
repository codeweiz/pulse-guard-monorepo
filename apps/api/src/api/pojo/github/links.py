from typing import Dict

from pydantic import BaseModel, Field


class Links(BaseModel):
    """GitHub 链接模型"""

    self: Dict[str, str] = Field(..., description="PR 自身的 API 链接")

    html: Dict[str, str] = Field(..., description="PR 网页链接")

    issue: Dict[str, str] = Field(..., description="相关 Issue 链接")

    comments: Dict[str, str] = Field(..., description="评论链接")

    review_comments: Dict[str, str] = Field(..., description="代码 Review 评论链接")

    review_comment: Dict[str, str] = Field(..., description="单个 Review 评论链接")

    commits: Dict[str, str] = Field(..., description="提交记录链接")

    statuses: Dict[str, str] = Field(..., description="PR 状态检查链接")
