from abc import ABC
from typing import Any, Dict, List, Type

from common.ai.agent.core import BaseAgentState, BaseNode
from pydantic import BaseModel


class BaseAgentConfig(BaseModel, ABC):
    """Agent配置基类"""

    state_class: Type[BaseAgentState]


class BaseNodeConfig(BaseModel):
    """节点配置"""

    name: str
    node_class: Type[BaseNode]
    params: Dict[str, Any] = {}


class BaseConnectionConfig(BaseModel):
    """连接配置"""

    from_node: str
    to_node: str


class ChainAgentConfig(BaseAgentConfig):
    """链式Agent配置"""

    nodes: List[BaseNodeConfig]


class GraphAgentConfig(BaseAgentConfig):
    """图形Agent配置"""

    nodes: List[BaseNodeConfig]
    connections: List[BaseConnectionConfig]
    entry_node: str
