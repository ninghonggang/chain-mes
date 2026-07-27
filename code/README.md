# 车链 MES(Chain-MES)— Odoo 18 汽车零部件 MES

> 50-500 人汽零厂的"开箱即用"制造执行系统。派工 → 报工 → 完工 → 入库 闭环,差异化在 MES + PLC 集成。
> 第一年目标:30 万(副业,周末 + 晚上)。

---

## 📦 当前状态(Task 1 — 基础架构)

- ✅ Docker Compose 骨架(postgres:16 + odoo:18)
- ✅ 8 个 `chain_mes_*` 模块骨架(仅 `__manifest__.py`,业务逻辑在后续 Task)
- ✅ Odoo 配置 + 中文开发者文档
- ⏳ Task 2:SQL DDL + 业务 model(Task 3-7 各模块)
- ⏳ Task 5:**报工 + 完工 API 核心**(Week 2 重点)
- ⏳ Task 8:PDA 前端(Vue 3 + Vant)
- ⏳ Task 9:车间大屏
- ⏳ Task 10:PC 后台(Odoo 原生 OWL)
- ⏳ Task 11:PLC 集成

---

## 🚀 快速开始(3 步)

### 1) 准备环境

```bash
# Docker ≥ 20.10 + Docker Compose v2
docker --version
docker compose version
```

### 2) 克隆 + 配置

```bash
git clone https://github.com/ninghonggang/chain-mes.git
cd chain-mes/code

cp .env.example .env
# 编辑 .env,把 POSTGRES_PASSWORD 和 ODOO_ADMIN_PASSWORD 改成强密码
```

### 3) 启动

```bash
docker compose up -d

# 等待 ~30 秒(首次拉镜像 + Odoo 初始化)
docker compose logs -f odoo   # 看启动日志,出现 "HTTP service (werkzeug) running on" 即 OK

# 浏览器打开
open http://localhost:18069
# 用 admin / admin123 登录(ODOO_ADMIN_PASSWORD 不对,这是数据库 master password)
```

**首次登录**:
1. 登录页填 `admin` / `admin`(默认账号,首次登录后强制改密码)
2. 进 "Settings → Users & Companies → Users" 确认 `admin` 存在
3. 进 Apps,搜索 "chain_mes",应该看到 8 个模块可安装

---

## 🗂 模块清单

| 模块 | 职责 | 优先级 | 状态 |
|---|---|---|---|
| `chain_mes_mdm` | 主数据(BOM/工艺/工位/班次) | P0 | 骨架 |
| `chain_mes_production` | 生产订单 | P0 | 骨架 |
| `chain_mes_dispatch` | 派工 | P0 | 骨架 |
| `chain_mes_report` | 报工 + 完工 API | P0 | 骨架(Task 5 充实) |
| `chain_mes_quality` | 质量(OQC/IPQC/不良) | P1 | 骨架 |
| `chain_mes_equipment` | 设备(OEE/点检) | P1 | 骨架 |
| `chain_mes_bi` | 看板 BI | P1 | 骨架 |
| `chain_mes_plc` | PLC 集成(差异化) | P2 | 骨架 |

模块依赖图:
```
mdm ──┬──> production ──> dispatch ──> report ──┬──> quality
      │                                          │
      └──> equipment ────────────────────────────┴──> bi
                                                 │
                                                 plc ──┘
```

---

## 🛠 开发指南

### 模块开发流程

```bash
# 进 Odoo 容器
docker compose exec odoo bash

# 创建数据库
odoo-bin -d chain_mes_dev --db-filter=^chain_mes_dev$ --stop-after-init

# 安装/升级模块
odoo-bin -d chain_mes_dev -i chain_mes_mdm --stop-after-init
odoo-bin -d chain_mes_dev -u chain_mes_mdm --stop-after-init
```

### 加新模块

1. 在 `addons/` 下创建 `chain_mes_xxx/`
2. 写 `__manifest__.py`(参考现有模板)
3. `models/__init__.py` + `models/*.py`
4. 容器内 `-i chain_mes_xxx` 安装

### 看日志

```bash
docker compose logs -f odoo           # Odoo 业务日志
docker compose logs -f postgres       # PG 日志
docker compose exec postgres psql -U chain -d chain_mes   # 进库
```

### 重置数据(慎用)

```bash
docker compose down -v   # ⚠️ 同时删卷,数据库清空
docker compose up -d
```

---

## 🏗 三端架构

```
┌─────────────────────────────────────────────────┐
│  PC 后台(管理员/信息化)                          │
│  OWL + Odoo 18 原生前端                          │
│  - 订单管理  - 派工配置  - 报表  - 系统管理       │
└─────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────┐
│  工位 PDA(工人)                                 │
│  Vue 3 + Vant                                   │
│  - 扫码报工  - 异常上报  - 完工确认              │
└─────────────────────────────────────────────────┘
┌─────────────────────────────────────────────────┐
│  车间大屏(车间主任)                              │
│  Vue 3 + ECharts                                │
│  - 工位地图  - OEE  - 产量  - 异常报警           │
└─────────────────────────────────────────────────┘
                        ↕ REST API
┌─────────────────────────────────────────────────┐
│  Odoo 18 后端(8 个 chain_mes_* 模块)            │
└─────────────────────────────────────────────────┘
                        ↕ SQL
┌─────────────────────────────────────────────────┐
│  PostgreSQL 16                                  │
└─────────────────────────────────────────────────┘
                        ↕ Modbus/OPC UA
┌─────────────────────────────────────────────────┐
│  设备层:PLC + 扫码枪 + PDA                      │
└─────────────────────────────────────────────────┘
```

---

## 📅 12 周路线图

详见项目根 `../docs/12周执行表(80h月_副业_30万目标).md`

- W1-2:MVP 闭环(派工 → 报工 → 完工 → 入库)
- W3:扩展模块
- W4:种子客户 PoC
- W6:第一单(2.4-3 万首付款)
- W9:Workshop(+6 万)
- W10-12:第二单 + 收款
- **W12 目标:30 万达成**

---

## 📄 文档索引

- 商业方案:`../reports/2026-07-26_个人赚钱落地方案.md`
- PRD:`../reports/2026-07-26_Odoo汽车零部件MES完整方案.md`
- TDD:`../reports/2026-07-26_车链MES技术设计文档(AI可直接开发).md`
- 12 周执行表:`../docs/12周执行表(80h月_副业_30万目标).md`
- Cursor 启动 Prompt:`../docs/Cursor启动Prompt(老板直接复制粘贴).md`

---

## 📝 License

LGPL-3(继承 Odoo 18 CE)