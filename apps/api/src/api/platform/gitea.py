from api.constant.platform import PLATFORM_GITEA
from api.platform.base import GitPlatform
from api.platform.factory import register_platform


@register_platform(PLATFORM_GITEA)
class GiteeGitPlatform(GitPlatform):
    """Gitea 实现的代码仓库平台"""

    def __init__(self):
        self.platform_name = PLATFORM_GITEA

    def get_pr_info(self, repo_name: str, pr_number: int):
        pass
