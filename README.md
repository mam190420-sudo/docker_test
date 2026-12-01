# Agent API

FastAPI 聊天服务使用 MySQL 保存账号、消息和 LangGraph 检查点。

## 本地启动

1. 准备 `uv`、Python 3.12 和 MySQL 8.4。在 MySQL 中创建 `agent_db`（字符集 `utf8mb4`），并为应用账号授予该库的读写权限和建表、改表权限。已有数据库可直接复用。
2. 在项目根目录运行 `uv sync --locked`。首次配置时，用 `Copy-Item .env.example .env`（PowerShell）生成 `.env`，填入两条 MySQL 连接地址、模型名称和 API 密钥。运行 `uv run --locked python cli.py` 生成随机值，填入 `JWT_SECRET_KEY`。已有 `.env` 时可直接使用现有配置。
3. 在项目根目录执行迁移并启动服务。

   ```powershell
   uv run --locked alembic upgrade head
   uv run --locked uvicorn app.main:app
   ```

服务启动后，可以在浏览器打开 [接口文档](http://127.0.0.1:8000/docs)，或访问 [健康检查](http://127.0.0.1:8000/health) 确认返回 `{"status":"ok"}`。聊天接口需要通过 `/auth/login` 获取的 Bearer 令牌。
