import base64
from typing import Any, Dict, List

import requests
from api.constant.platform import PLATFORM_GITEE
from api.constant.rest import REST_METHOD_GET
from api.platform.base import GitPlatform
from api.platform.factory import register_platform
from api.pojo.platform.gitee import (CommitItem, FileContent, PullRequest,
                                     PullRequestFile, Webhook)
from api.pojo.rest.base import GitPlatformRequest
from common.config import appConfig
from pydantic import BaseModel


@register_platform(PLATFORM_GITEE)
class GiteeGitPlatform(GitPlatform):
    """Gitee 实现的代码仓库平台"""

    def __init__(self):
        self.base_url = appConfig.gitee.base_url
        self.token = appConfig.gitee.token

    def request(self, request: GitPlatformRequest) -> Dict[str, Any]:
        url = f"{self.base_url}{request.endpoint}"
        headers = {"Content-Type": "application/json", "Accept": "application/json"}
        params = {"access_token": self.token}
        if request.params:
            params.update(request.params)

        resp = requests.request(
            method=request.method,
            url=url,
            params=params,
            json=request.data,
            headers=headers,
        )
        resp.raise_for_status()
        return resp.json()

    def get_pr_info(self, repo_name: str, pr_number: int) -> PullRequest:
        response = self.request(
            GitPlatformRequest(
                method=REST_METHOD_GET,
                endpoint=f"/repos/{repo_name}/pulls/{pr_number}",
            )
        )

        return PullRequest.model_validate(response)

    def get_pr_files(self, repo_name: str, pr_number: int) -> List[PullRequestFile]:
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
        response = self.request(
            GitPlatformRequest(
                method=REST_METHOD_GET,
                endpoint=f"/repos/{repo_name}/contents/{file_path}",
                params={"ref": ref},
            )
        )

        file_content = FileContent.model_validate(response)
        if file_content.content:
            file_content.content = base64.b64decode(file_content.content).decode(
                "utf-8"
            )

        return file_content

    def get_webhooks(self, repo_name: str) -> List[BaseModel]:
        """获取 webhook 列表"""

        response = self.request(
            GitPlatformRequest(
                method=REST_METHOD_GET,
                endpoint=f"/repos/{repo_name}/hooks",
            )
        )

        return [Webhook.model_validate(item) for item in response]
