import os

from pydantic import BaseModel, Field

from .db_config import DatabaseConfig
from .gitea_config import GiteaConfig
from .gitee_config import GiteeConfig
from .github_config import GithubConfig
from .langsmith_config import LangSmithConfig
from .llm_config import LLMConfig


class AppConfig(BaseModel):
    """
    应用配置
    """

    llm: LLMConfig = Field(default_factory=LLMConfig)
    database: DatabaseConfig = Field(default_factory=DatabaseConfig)
    langsmith: LangSmithConfig = Field(default_factory=LangSmithConfig)
    gitea: GiteaConfig = Field(default_factory=GiteaConfig)
    gitee: GiteeConfig = Field(default_factory=GiteeConfig)
    github: GithubConfig = Field(default_factory=GithubConfig)


# 全局配置实例
appConfig = AppConfig()

# 设置不需要 Auth 校验
os.environ["DANGEROUSLY_OMIT_AUTH"] = "true"

# 设置 LangSmith 环境变量
if appConfig.langsmith.tracing:
    os.environ["LANGCHAIN_TRACING"] = "true"
    os.environ["LANGCHAIN_API_KEY"] = appConfig.langsmith.api_key
    os.environ["LANGCHAIN_PROJECT"] = appConfig.langsmith.project
