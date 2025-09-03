from typing import Optional

from api.pojo.github.branch_ref import BranchRef
from api.pojo.github.links import Links
from api.pojo.github.user import User
from pydantic import BaseModel, Field


class PullRequest(BaseModel):
    """GitHub Pull Request 模型"""

    id: int = Field(..., description="PR 唯一 ID")

    url: str = Field(..., description="PR 的 API 地址")

    node_id: str = Field(..., description="PR 节点 ID")

    html_url: str = Field(..., description="PR 网页链接")

    diff_url: str = Field(..., description="PR diff 文件链接")

    patch_url: str = Field(..., description="PR patch 文件链接")

    issue_url: str = Field(..., description="关联 Issue 的 API 地址")

    number: int = Field(..., description="PR 编号")

    state: str = Field(..., description="PR 状态（open/closed）")

    locked: bool = Field(..., description="是否被锁定")

    title: str = Field(..., description="PR 标题")

    user: User = Field(..., description="提交 PR 的用户")

    body: str = Field(..., description="PR 内容正文")

    created_at: str = Field(..., description="创建时间")

    updated_at: str = Field(..., description="最后更新时间")

    closed_at: Optional[str] = Field(None, description="关闭时间")

    merged_at: Optional[str] = Field(None, description="合并时间（如已合并）")

    merge_commit_sha: Optional[str] = Field(None, description="合并时的 commit SHA")

    draft: bool = Field(..., description="是否是草稿 PR")

    commits_url: str = Field(..., description="commits 列表 API 地址")

    review_comments_url: str = Field(..., description="review 评论 API 地址")

    comments_url: str = Field(..., description="普通评论 API 地址")

    statuses_url: str = Field(..., description="状态 API 地址")

    head: BranchRef = Field(..., description="PR 的 head 分支信息")

    base: BranchRef = Field(..., description="PR 的 base 分支信息")

    links: Links = Field(..., alias="_links", description="相关链接集合")

    comments: int = Field(..., description="评论数量")

    review_comments: int = Field(..., description="评审评论数量")

    commits: int = Field(..., description="提交数量")

    additions: int = Field(..., description="新增行数")

    deletions: int = Field(..., description="删除行数")

    changed_files: int = Field(..., description="修改的文件数")
