from typing import Any, Dict

import requests
from api.constant.platform import PLATFORM_GITHUB
from api.constant.rest import REST_METHOD_GET
from api.platform.base import GitPlatform
from api.platform.factory import register_platform
from api.pojo.github.pull_request import PullRequest
from api.pojo.rest.base import GitPlatformRequest
from common.config import appConfig


@register_platform(PLATFORM_GITHUB)
class GithubGitPlatform(GitPlatform):
    """Github 实现的代码仓库平台"""

    def __init__(self):
        self.base_url = appConfig.github.base_url
        self.token = appConfig.github.token

    def request(self, request: GitPlatformRequest) -> Dict[str, Any]:
        url = f"{self.base_url}{request.endpoint}"
        headers = {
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

    def get_pr_info(self, repo_name: str, pr_number: int) -> PullRequest:
        """获取 Pull Request 基本信息"""
        response = self.request(
            GitPlatformRequest(
                method=REST_METHOD_GET,
                endpoint=f"/repos/{repo_name}/pulls/{pr_number}",
            )
        )

        return PullRequest.model_validate(response)
