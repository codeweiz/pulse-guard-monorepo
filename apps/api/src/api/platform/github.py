from api.constant.platform import PLATFORM_GITHUB
from api.platform.base import GitPlatform
from api.platform.factory import register_platform
from common.config import appConfig
from github import Github


@register_platform(PLATFORM_GITHUB)
class GithubGitPlatform(GitPlatform):
    """Github 实现的代码仓库平台"""

    def __init__(self):
        self.platform_name = PLATFORM_GITHUB
        self.github_client = Github(auth=appConfig.github.token)

    def get_pr_info(self, repo_name: str, pr_number: int):
        pass
