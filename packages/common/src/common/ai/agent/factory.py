from typing import List, Type

from common.ai.agent.builder import AgentBuilder
from common.ai.agent.config import (BaseAgentConfig, ChainAgentConfig,
                                    GraphAgentConfig)
from common.ai.agent.core import BaseAgentState, BaseNode
from langgraph.graph import END
from langgraph.graph.state import CompiledStateGraph


class AgentFactory:
    """Agent工厂类 - 提供便利的创建方法"""

    @staticmethod
    def create_simple_chain(
        state_class: Type[BaseAgentState], nodes: List[BaseNode]
    ) -> CompiledStateGraph:
        """创建简单的链式Agent

        Args:
            state_class: 状态类
            nodes: 节点列表，会按顺序链接

        Returns:
            编译后的Agent图
        """
        if not nodes:
            raise ValueError("At least one node is required")

        builder = AgentBuilder(state_class)

        # 添加所有节点
        for i, node in enumerate(nodes):
            node_name = f"node_{i}" if not hasattr(node, "name") else node.name
            builder.add_node(node_name, node)

        # 设置入口节点
        first_node_name = "node_0" if not hasattr(nodes[0], "name") else nodes[0].name
        builder.set_entry(first_node_name)

        # 链式连接
        for i in range(len(nodes) - 1):
            from_name = f"node_{i}" if not hasattr(nodes[i], "name") else nodes[i].name
            to_name = (
                f"node_{i + 1}"
                if not hasattr(nodes[i + 1], "name")
                else nodes[i + 1].name
            )
            builder.connect(from_name, to_name)

        # 连接到END
        last_node_name = (
            f"node_{len(nodes) - 1}"
            if not hasattr(nodes[-1], "name")
            else nodes[-1].name
        )
        builder.connect(last_node_name, END)

        return builder.build()

    @staticmethod
    def create_with_chain_config(config: ChainAgentConfig) -> CompiledStateGraph:
        """基于链式配置创建Agent"""
        nodes = []
        for node_config in config.nodes:
            node = node_config.node_class(**node_config.params)
            if hasattr(node, "name") and not node.name:
                node.name = node_config.name
            nodes.append(node)

        return AgentFactory.create_simple_chain(config.state_class, nodes)

    @staticmethod
    def create_with_graph_config(config: GraphAgentConfig) -> CompiledStateGraph:
        """基于图配置创建Agent"""
        builder = AgentBuilder(config.state_class)

        # 添加所有节点
        nodes = {}
        for node_config in config.nodes:
            node = node_config.node_class(**node_config.params)
            if hasattr(node, "name") and not node.name:
                node.name = node_config.name
            builder.add_node(node_config.name, node)
            nodes[node_config.name] = node

        # 设置入口
        builder.set_entry(config.entry_node)

        # 添加连接
        for conn in config.connections:
            to_node = END if conn.to_node == "END" else conn.to_node
            builder.connect(conn.from_node, to_node)

        return builder.build()

    @staticmethod
    def create_with_config(config: BaseAgentConfig) -> CompiledStateGraph:
        """基于配置创建Agent"""
        if isinstance(config, ChainAgentConfig):
            return AgentFactory.create_with_chain_config(config)
        elif isinstance(config, GraphAgentConfig):
            return AgentFactory.create_with_graph_config(config)
        else:
            raise ValueError(f"Unsupported config type: {type(config)}")


class BaseAgent:
    """Agent基类 - 提供便利方法"""

    def __init__(self, agent: CompiledStateGraph):
        self.agent = agent

    def invoke(self, state: BaseAgentState) -> dict:
        """执行Agent"""
        return self.agent.invoke(state)

    def stream(self, state: BaseAgentState):
        """流式执行Agent"""
        return self.agent.stream(state)

    @classmethod
    def create(cls, config: BaseAgentConfig) -> "BaseAgent":
        """基于配置创建Agent实例"""
        agent = AgentFactory.create_with_config(config)
        return cls(agent)

    @classmethod
    def create_simple_chain(
        cls, state_class: Type[BaseAgentState], nodes: List[BaseNode]
    ) -> "BaseAgent":
        """创建简单链式Agent"""
        agent = AgentFactory.create_simple_chain(state_class, nodes)
        return cls(agent)
