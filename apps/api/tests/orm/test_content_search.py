import unittest
from typing import List

from api.orm.entity import Content
from api.orm.repo.content_repository import ContentRepository
from common.config import logger


class TestContentSearch(unittest.TestCase):
    """测试内容搜索"""

    def test_search_limit_10(self):
        """测试搜索结果数量限制"""
        content_repository = ContentRepository()
        content_list: List[Content] = content_repository.get_all(limit=10)
        logger.info(content_list)

    def test_count(self):
        """测试计数"""
        content_repository = ContentRepository()
        count = content_repository.count()
        logger.info(count)

    def test_get_by_filters(self):
        """根据过滤器获取记录"""
        content_repository = ContentRepository()
        content_codes = ["3127819", "1484201"]
        contents: List[Content] = content_repository.get_by_filters(
            {"content_code__in": content_codes}
        )
        logger.info(contents)
