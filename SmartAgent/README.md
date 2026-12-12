# SmartAgent · 自媒体小账号运营与拟人度评估智能体

面向中小商家的自媒体小账号运营与拟人度评估智能体（国家级/校级大创创新训练项目）。
项目成员：郑雨欣（负责人）· 茶春华 · 常康宁 · 谭莘怡 · 张力天

## 一、环境要求

项目环境要求：Python 3.11+, PostgreSQL 15+

| 组件 | 版本要求 | 用途 |
| --- | --- | --- |
| Python | 3.11 及以上 | 后端服务与脚本 |
| PostgreSQL | 15 及以上 | 主数据库 |
| Git | 2.28 及以上 | 版本管理 |
| DBeaver | 24.x（Community 即可） | 图形化查库、验收截图 |
| VS Code | 最新版 | 编辑器（插件：Python、Pylance） |

## 二、目录结构

| 目录 | 责任人 | 职责 |
| --- | --- | --- |
| `backend/` | 张力天 | 核心业务服务、数据库层、异步任务、浏览器自动化 |
| `web/` | 常康宁 | 运营工作台视图层 |
| `agent/` | 茶春华 | 生成、匹配与拟人度评估算法 |
| `tests/` | 常康宁 + 全员 | 测试用例与评测流水线 |
| `docs/` | 谭莘怡、郑雨欣 | 数据字典、接口契约、验收记录 |
| `data/` | 全员 | 脱敏样本数据（大文件不入库） |

## 三、第 15 周（2026.12.07—12.13）：跑通环境与数据库

本周只做最小验证：装好工具、立起仓库、把首张表建起来并跑通增删改查。

1. 克隆仓库并进入目录

   ```bash
   git clone <仓库地址>
   cd SmartAgent
   ```

2. 环境自检（只读检查，不连接数据库、不改任何配置）

   ```bash
   python backend/scripts/check_env.py
   ```

   期望：Python、Git、psql 三项均为 `[OK]`，结尾输出「全部通过」。

3. 创建测试库（编码必须 UTF8）

   ```bash
   psql -U postgres -c "CREATE DATABASE media_agent_db ENCODING 'UTF8' TEMPLATE template0;"
   ```

   若提示「psql 不是内部或外部命令」，先把 `C:\Program Files\PostgreSQL\<版本>\bin` 加入系统 PATH，或直接用完整路径调用 `psql.exe`。

4. 建表并跑一遍增删改查演练

   ```bash
   psql -U postgres -d media_agent_db -f backend/db/001_init_test.sql
   ```

   期望依次出现 `CREATE TABLE`、`INSERT 0 3`、两次 `SELECT` 结果集、`UPDATE 1`、`DELETE 1`。

5. 截图存入 `docs/screenshots/`，按 `docs/第15周验收记录.md` 逐项填写。

## 四、配置约定

- 复制 `.env.example` 为 `.env` 后填写真实值；`.env` 已被 `.gitignore` 忽略，**任何情况下不得提交**。
- 数据库密码、后续的大模型 API Key 只放 `.env`，不写进代码、不写进 README、不发群。
- 第 15 周不写业务代码；第 16 周起引入 FastAPI 与依赖清单。

## 五、分支与提交

- `main` 为主分支，受保护，只接受合并，不直接推功能代码。
- 功能分支命名 `feat/<模块>-<简述>`，例如 `feat/backend-env-init`。
- 提交信息前缀 `feat` / `fix` / `docs` / `chore` / `test`，一句话说清做了什么。
- 合并前须有一名队友按本 README 在自己电脑复现通过。

## 六、文档索引

- `docs/第15周验收记录.md`：本周环境、仓库、数据库三项验收与证据汇总
- `docs/README.md`：docs 目录的归档约定
- `backend/README.md`：backend 分层规划（第 1 周起落地）
