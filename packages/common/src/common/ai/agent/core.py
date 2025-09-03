"""Agent核心组件 - 状态和节点抽象"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Generic, Optional, TypeVar

from pydantic import BaseModel


class BaseAgentState(BaseModel):
    """LangGraph 基础状态"""

    # 错误信息
    error: Optional[str] = None

    # 元数据
    metadata: Dict[str, Any] = {}

    # 当前步骤
    step: Optional[str] = None


StateT = TypeVar("StateT", bound=BaseAgentState)


class BaseNode(ABC, Generic[StateT]):
    """基础节点"""

    def __init__(self, name: Optional[str] = None):
        self.name = name or self.__class__.__name__

    @abstractmethod
    def run(self, state: StateT) -> StateT:
        """执行节点逻辑"""
        pass

    def __call__(self, state: StateT) -> StateT:
        """支持直接调用，统一错误处理"""
        try:
            return self.run(state)
        except Exception as e:
            state.error = f"{self.name} processing failed: {e}"

        return state
