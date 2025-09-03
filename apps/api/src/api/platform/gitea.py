from typing import Any, Dict, List

import requests
from pydantic import BaseModel

from api.constant.platform import PLATFORM_GITEA
from api.platform.base import GitPlatform
from api.platform.factory import register_platform
from api.pojo.rest.base import GitPlatformRequest
from common.config import appConfig


@register_platform(PLATFORM_GITEA)
class GiteeGitPlatform(GitPlatform):
    """Gitea 实现的代码仓库平台"""

    def __init__(self):
        self.base_url = appConfig.gitea.base_url
        self.token = appConfig.gitea.token

    def request(self, request: GitPlatformRequest) -> Dict[str, Any]:
        url = f"{self.base_url}{request.endpoint}"
        headers = {
            **request.headers,
            "Accept": "application/vnd.github.v3+json",
            "Authorization": f"token {self.token}",
        }

        resp = requests.request(
            method=request.method,
            url=url,
            params=request.params,
            json=request.data,
            headers=headers,
        )
        resp.raise_for_status()
        return resp.json()

    def get_pr_info(self, repo_name: str, pr_number: int) -> BaseModel:
        pass

    def get_pr_files(self, repo_name: str, pr_number: int) -> List[BaseModel]:
        pass

    def get_pr_commits(self, repo_name: str, pr_number: int) -> List[BaseModel]:
        pass

    def get_file_content(self, repo_name: str, file_path: str, ref: str) -> BaseModel:
        pass

    def get_webhooks(self, repo_name: str) -> List[BaseModel]:
        """获取 webhook 列表"""
        pass
