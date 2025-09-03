from typing import Optional

from pydantic import BaseModel, Field


class FileLinks(BaseModel):
    """GitHub 文件链接"""

    git: str = Field(..., description="指向 Git Blob API 的链接")

    self: str = Field(..., description="指向当前文件内容 API 的链接")

    html: str = Field(..., description="指向 GitHub 网页的链接")


class FileContent(BaseModel):
    """GitHub 文件内容"""

    type: str = Field(..., description="条目的类型，例如 'file' 或 'dir'")

    encoding: Optional[str] = Field(None, description="文件内容的编码方式（通常为 base64）")

    size: int = Field(..., description="文件大小，单位为字节")

    name: str = Field(..., description="文件名")

    path: str = Field(..., description="文件在仓库中的路径")

    content: Optional[str] = Field(None, description="文件内容（Base64 编码）")

    sha: str = Field(..., description="文件 SHA 值")

    url: str = Field(..., description="当前文件内容的 GitHub API URL")

    git_url: str = Field(..., description="Git Blob API 的 URL")

    html_url: str = Field(..., description="GitHub 页面 URL")

    download_url: Optional[str] = Field(None, description="文件下载的原始地址 URL")

    links: FileLinks = Field(..., alias="_links", description="相关链接集合")
