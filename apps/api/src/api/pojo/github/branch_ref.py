from api.pojo.github.repo import Repo
from api.pojo.github.user import User
from pydantic import BaseModel, Field


class BranchRef(BaseModel):
    """GitHub 分支模型"""

    label: str = Field(..., description="分支标签（例如 'user:branch'）")

    ref: str = Field(..., description="分支名")

    sha: str = Field(..., description="分支对应的 commit SHA")

    user: User = Field(..., description="分支所属的用户")

    repo: Repo = Field(..., description="分支所属的仓库")
