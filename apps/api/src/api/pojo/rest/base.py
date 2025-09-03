from typing import Any, Dict, Optional

from pydantic import BaseModel, Field


class GitPlatformRequest(BaseModel):
    """Git 平台请求"""

    method: str = Field(..., description="请求方法")

    endpoint: str = Field(..., description="请求端点")

    params: Optional[Dict[str, Any]] = Field(default=None, description="请求参数")

    data: Optional[Dict[str, Any]] = Field(default=None, description="请求体")

    headers: Optional[Dict[str, str]] = Field(default=None, description="请求头")
