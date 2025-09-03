from common.ai.llm.llm_client import get_llm
from common.config import logger


def test_llm_client():
    """测试 LLM 客户端连接"""
    llm = get_llm()
    res = llm.invoke("你好，请问你叫什么名字？")
    logger.info(f"response from llm: {res.content}")
