import base64
from typing import Any, Dict, List

import requests

from api.constant.platform import PLATFORM_GITHUB
from api.constant.rest import REST_METHOD_GET, REST_METHOD_POST
from api.platform.base import GitPlatform
from api.platform.factory import register_platform
from api.pojo.github.commit import CommitItem
from api.pojo.github.file import FileContent
from api.pojo.github.pull_request import PullRequest
from api.pojo.github.pull_request_file import PullRequestFile
from api.pojo.github.webhook import Webhook
from api.pojo.rest.base import GitPlatformRequest
from common.config import appConfig


@register_platform(PLATFORM_GITHUB)
class GithubGitPlatform(GitPlatform):
    """Github 实现的代码仓库平台"""

    def __init__(self):
        self.base_url = appConfig.github.base_url
        self.token = appConfig.github.token

    def request(self, request: GitPlatformRequest) -> Dict[str, Any]:
        """组装 rest 请求"""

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

    def get_pr_files(self, repo_name: str, pr_number: int) -> List[PullRequestFile]:
        """获取 Pull Request 相关文件"""

        response = self.request(
            GitPlatformRequest(
                method=REST_METHOD_GET,
                endpoint=f"/repos/{repo_name}/pulls/{pr_number}/files",
            )
        )

        return [PullRequestFile.model_validate(item) for item in response]

    def get_pr_commits(self, repo_name: str, pr_number: int) -> List[CommitItem]:
        """获取 Pull Request 相关提交记录"""

        response = self.request(
            GitPlatformRequest(
                method=REST_METHOD_GET,
                endpoint=f"/repos/{repo_name}/pulls/{pr_number}/commits",
            )
        )

        return [CommitItem.model_validate(item) for item in response]

    def get_file_content(self, repo_name: str, file_path: str, ref: str) -> FileContent:
        """获取文件内容"""

        response = self.request(
            GitPlatformRequest(
                method=REST_METHOD_GET,
                endpoint=f"/repos/{repo_name}/contents/{file_path}",
                params={"ref": ref},
            )
        )

        file_content = FileContent.model_validate(response)
        if file_content.content:
            file_content.content = base64.b64decode(file_content.content).decode("utf-8")

        return file_content

    def get_webhooks(self, repo_name: str) -> List[Webhook]:
        """获取 webhook 列表"""

        response = self.request(
            GitPlatformRequest(
                method=REST_METHOD_GET,
                endpoint=f"/repos/{repo_name}/hooks",
            )
        )

        return [Webhook.model_validate(item) for item in response]
