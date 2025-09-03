from api.constant.platform import PLATFORM_GITEE
from api.platform.base import GitPlatform
from api.platform.factory import register_platform


@register_platform(PLATFORM_GITEE)
class GiteeGitPlatform(GitPlatform):
    """Gitee 实现的代码仓库平台"""

    def __init__(self):
        self.platform_name = PLATFORM_GITEE

    def get_pr_info(self, repo_name: str, pr_number: int):
        pass
