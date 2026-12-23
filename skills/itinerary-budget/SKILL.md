---
name: itinerary-budget
description: 生成旅行逐日预算拆解表、校验人均花费上限并导出 .ics 日历行程。
---

# Itinerary & Budget Breakdown Skill

当用户要求提供详细预算表、多人 AA 分摊或导出日历文件时：

1. 将所有支出按「交通 / 住宿 / 餐饮 / 门票 / 应急预备金(10%)」归类汇总。
2. 若总预算超标，优先给出 2 项无损体验的替换方案（例如更换住宿片区或调整早晚交通方式）。
3. 可调用 `scripts/budget_calc.py` 输出 Markdown 预算表格与分项占比。
