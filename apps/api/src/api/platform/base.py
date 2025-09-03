from abc import ABC, abstractmethod


class GitPlatform(ABC):
    """代码仓库平台"""

    platform_name: str

    @abstractmethod
    def get_pr_info(self, repo_name: str, pr_number: int):
        pass
