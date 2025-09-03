from api.orm.entity import Content
from common.orm.base_repository import BaseRepository


class ContentRepository(BaseRepository[Content]):
    """内容数据库repository"""

    def __init__(self):
        super().__init__(Content)
