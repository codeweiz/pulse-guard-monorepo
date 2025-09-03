from typing import Optional

from pydantic import BaseModel, Field


class PullRequestFile(BaseModel):
    """GitHub Pull Request 文件模型"""

    sha: str = Field(..., description="文件的 Git blob SHA 值")

    filename: str = Field(..., description="文件路径")

    status: str = Field(..., description="文件状态（added/modified/removed 等）")

    additions: int = Field(..., description="增加的行数")

    deletions: int = Field(..., description="删除的行数")

    changes: int = Field(..., description="总共修改的行数（additions + deletions）")

    blob_url: str = Field(..., description="文件在 GitHub Web 界面的 blob URL")

    raw_url: str = Field(..., description="文件原始内容的 URL")

    contents_url: str = Field(..., description="文件内容的 API URL")

    patch: Optional[str] = Field(None, description="diff patch 片段（可能为空）")
