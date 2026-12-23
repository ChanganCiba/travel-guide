# Travel Guide Agent（多角色智能旅行规划工程）

一个模拟真实生产环境的存量旅行规划 Agent 工程，融合了 `CLAUDE.md`、CrewAI 多角色 YAML、Skill 规范、远程 + 本地 stdio MCP、`Dockerfile` / `requirements.txt` / `package.json` 三栈依赖以及 `.env` 凭据配置，用于端到端验证 Managed Agents 存量迁移导入与真实会话体验。

## 工程结构

- `CLAUDE.md`：主旅行规划师系统提示词、5 阶段行程编排方法论与安全守则
- `agents/travel-crew.yaml`：CrewAI 多角色配置（行程架构师 + 预算审计员）与联网检索工具声明
- `skills/itinerary-budget/SKILL.md`：行程预算核算与 `.ics` 日历导出技能说明
- `.mcp.json`：2 个远程 HTTP(S) MCP（高德地图 `amap_maps`、酒店比价 `booking_search`）+ 1 个本地 `stdio` MCP（`local_flights_cli`）
- `Dockerfile` / `requirements.txt` / `package.json`：`apt` + `pip` + `npm` 三生态依赖
- `.env` / `.env.example`：地图、天气、汇率与 GitHub 同步凭据（均为测试占位/非真实示例值，迁移时强制拦截脱敏并转交 Vault）
- `scripts/budget_calc.py`：预算核验与分项占比计算脚本
