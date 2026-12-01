
# 第一阶段：构建依赖
FROM python:3.12-slim AS builder

# 复制 uv
COPY --from=ghcr.io/astral-sh/uv:0.13.0 /uv /uvx /bin/

WORKDIR /app

# 先复制依赖定义文件
COPY pyproject.toml uv.lock ./

# 安装生产依赖，不安装开发依赖和项目本身
RUN uv sync --frozen --no-dev --no-install-project


# 第二阶段：正式运行
FROM python:3.12-slim AS runtime

# Python 运行配置
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PATH="/app/.venv/bin:$PATH"

WORKDIR /app

# 创建非 root 用户
RUN groupadd --system app \
    && useradd --system --gid app --create-home app

# 复制虚拟环境
COPY --from=builder --chown=app:app /app/.venv /app/.venv

# 复制项目代码
COPY --chown=app:app . .

# 创建数据目录
RUN mkdir -p /app/data \
    && chown -R app:app /app

# 不使用 root 启动应用
USER app

# 暴露端口
EXPOSE 8000

# 启动 FastAPI
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
