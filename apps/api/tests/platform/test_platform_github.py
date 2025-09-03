import unittest

from api.constant.platform import PLATFORM_GITHUB
from api.constant.rest import REST_METHOD_GET
from api.platform.factory import get_git_platform
from api.pojo.rest.base import GitPlatformRequest
from common.config import logger


class TestPlatformGithub(unittest.TestCase):
    """测试 GitHub 平台接口"""

    def setUp(self):
        self.test_owner = "octocat"
        self.test_repo = "Hello-World"

    def test_request(self):
        """测试访问 GitHub 的仓库信息"""
        github_platform = get_git_platform(platform_name=PLATFORM_GITHUB)
        request = GitPlatformRequest(
            method=REST_METHOD_GET,
            endpoint=f"/repos/{self.test_owner}/{self.test_repo}",
        )
        resp = github_platform.request(request)
        logger.info(resp)

    def test_get_pr_info(self):
        """测试获取 Git Pull Request 信息"""
        github_platform = get_git_platform(platform_name=PLATFORM_GITHUB)
        resp = github_platform.get_pr_info(
            repo_name=f"{self.test_owner}/{self.test_repo}", pr_number=1
        )
        logger.info(resp)
