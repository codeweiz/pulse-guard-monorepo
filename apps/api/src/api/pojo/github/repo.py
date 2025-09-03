from typing import Optional

from api.pojo.github.user import User
from pydantic import BaseModel, Field


class Repo(BaseModel):
    """GitHub REPO 模型"""

    id: int = Field(..., description="仓库唯一 ID")

    node_id: str = Field(..., description="节点 ID")

    name: str = Field(..., description="仓库名")

    full_name: str = Field(..., description="仓库全名（包含用户名/组织名）")

    private: bool = Field(..., description="是否为私有仓库")

    owner: User = Field(..., description="仓库所有者信息")

    html_url: str = Field(..., description="仓库主页地址")

    description: Optional[str] = Field(None, description="仓库描述")

    fork: bool = Field(..., description="是否为 fork 仓库")

    url: str = Field(..., description="仓库 API 地址")

    created_at: str = Field(..., description="仓库创建时间")

    updated_at: str = Field(..., description="仓库更新时间")

    pushed_at: str = Field(..., description="最近推送时间")

    git_url: str = Field(..., description="Git 协议克隆地址")

    ssh_url: str = Field(..., description="SSH 协议克隆地址")

    clone_url: str = Field(..., description="HTTPS 克隆地址")

    svn_url: str = Field(..., description="SVN 地址")

    homepage: Optional[str] = Field(None, description="仓库主页/网站")

    size: int = Field(..., description="仓库大小（KB）")

    stargazers_count: int = Field(..., description="Star 数量")

    watchers_count: int = Field(..., description="Watch 数量")

    language: Optional[str] = Field(None, description="主要编程语言")

    has_issues: bool = Field(..., description="是否启用 Issues")

    has_projects: bool = Field(..., description="是否启用 Projects")

    has_downloads: bool = Field(..., description="是否启用下载")

    has_wiki: bool = Field(..., description="是否启用 Wiki")

    has_pages: bool = Field(..., description="是否启用 GitHub Pages")

    forks_count: int = Field(..., description="Fork 数量")

    archived: bool = Field(..., description="是否已归档")

    disabled: bool = Field(..., description="是否禁用")

    open_issues_count: int = Field(..., description="打开的 Issue 数量")

    visibility: str = Field(..., description="仓库可见性（public/private）")

    default_branch: str = Field(..., description="默认分支")
