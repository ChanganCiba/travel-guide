# Travel Guide Agent

一个面向自由行与定制游场景的存量 AI 旅行规划智能体工程（用于验证 Managed Agents 存量迁移导入链路）。

## 包含内容

- `CLAUDE.md`：智能旅行规划师的系统指令、行程编排规范与预算约束
- `.mcp.json`：高德地图远程 MCP、天气查询远程 MCP 与本地日历 `stdio` MCP 配置
- `requirements.txt` / `package.json`：地理距离计算、预算表格分析与时间处理依赖
- `.env` / `.env.example`：地图、天气与汇率接口所需的凭据配置（含测试用占位与示例密钥，迁移时将自动拦截脱敏并转交 Vault）
