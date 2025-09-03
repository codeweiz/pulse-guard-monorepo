.PHONY: install install-dev clean lint format test test-common test-api run-backend ngrok

# 安装依赖
install:
	uv sync

# 安装开发依赖
install-dev:
	uv sync
	uv sync --extra dev

# 清理项目
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

# 代码检查
lint:
	uv run ruff check .
	uv run black --check .
	uv run isort --check .

# 代码格式化
format:
	uv run ruff check --fix .
	uv run black .
	uv run isort .

# 运行测试
test:
	make test-common
	make test-api

# 测试 common 模块
test-common:
	uv run --package common pytest packages/common/tests/

# 测试 api 模块
test-api:
	uv run --package api pytest apps/api/tests/

# 启动后端接口
run-backend:
	uv run uvicorn api.main:app --host localhost --port 8000 --reload

# 启动 ngrok 反向代理
ngrok:
	ngrok http 8000