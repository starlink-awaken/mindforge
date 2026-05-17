# MindForge → ToolForge (已并入 OntoDerive)

> ⚠️ **本项目已归档。** MindForge 的匹配引擎和工具目录已迁移至 [OntoDerive](../ontoderive/) 的 `engine/toolforge/` 模块。
>
> 新的 `python3 engine/toolforge/matcher.py` 替代了原有的 `python3 engine/matcher.py`。
>
> 工具目录从 30 工具扩展至 53 工具，新增政府治理、教育科技、产业园区三大垂直领域。

## 迁移路径

```bash
# 原用法
cd mindforge && python3 engine/matcher.py "分析新能源汽车市场"

# 新用法
cd ontoderive && python3 engine/toolforge/matcher.py "分析新能源汽车市场" --inference-guide

# 与 OntoDerive 联动
cd ontoderive && python3 engine/derive.py --project . --with-tools --goal "分析新能源汽车市场" --derive
```

## 新能力

- **MCP 服务**: `python3 engine/toolforge/mcp_server.py` → 3 tools: `match` / `select` / `guide`
- **推导指导**: `--inference-guide` 直接生成 OntoDerive 兼容的推导框架约束
- **Agora 注册**: 可作为 MCP 服务注册到 Agora 路由层
- **领域扩展**: 53 工具覆盖通用分析 + 政府治理 + 教育科技 + 产业园区

## 归档信息

- **归档日期**: 2026-05-17
- **目标项目**: [OntoDerive — 渊衍框架](../ontoderive/)
- **新模块**: `engine/toolforge/`
- **原始代码**: 保留于本仓库 `engine/matcher.py` 和 `catalog/catalog.json`，不再维护
