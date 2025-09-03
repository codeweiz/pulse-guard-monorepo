from abc import ABC, abstractmethod
from typing import Any, Dict, List

from api.pojo.rest.base import GitPlatformRequest

from pydantic import BaseModel


class GitPlatform(ABC):
    """代码仓库平台"""

    @abstractmethod
    def request(self, request: GitPlatformRequest) -> Dict[str, Any]:
        pass

    @abstractmethod
    def get_pr_info(self, repo_name: str, pr_number: int) -> BaseModel:
        """获取 Pull Request 基本信息"""
        pass

    @abstractmethod
    def get_pr_files(self, repo_name: str, pr_number: int) -> List[BaseModel]:
        """获取 Pull Request 相关文件"""
        pass

    @abstractmethod
    def get_pr_commits(self, repo_name: str, pr_number: int) -> List[BaseModel]:
        """获取 Pull Request 相关提交记录"""
        pass

    @abstractmethod
    def get_file_content(self, repo_name: str, file_path: str, ref: str) -> BaseModel:
        """获取文件内容"""
        pass

    @abstractmethod
    def get_webhooks(self, repo_name: str) -> List[BaseModel]:
        """获取 webhook 列表"""
        pass
