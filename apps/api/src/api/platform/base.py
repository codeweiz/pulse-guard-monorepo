from abc import ABC, abstractmethod
from typing import Any, Dict

from api.pojo.rest.base import GitPlatformRequest
from pydantic import BaseModel


class GitPlatform(ABC):
    """代码仓库平台"""

    @abstractmethod
    def request(self, request: GitPlatformRequest) -> Dict[str, Any]:
        pass

    @abstractmethod
    def get_pr_info(self, repo_name: str, pr_number: int) -> BaseModel:
        pass
