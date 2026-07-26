# Cursor 启动 Prompt — 老板直接复制粘贴

> **用法**:打开 Cursor → New Composer (Ctrl+Shift+I) → 选 **Agent 模式** → 粘贴下方"Prompt 1"→ 回车
> **预期**:AI 会从 0 搭 Odoo 18 + PostgreSQL 16 + Docker Compose,跑通后告诉你下一步
> **时间**:今晚 ~30 分钟开始,AI 跑 1-2 小时后,老板周末晚上审阅

---

## Prompt 1:Task 1 — 基础架构 + Odoo 18 骨架

```markdown
# 角色

你是一名资深 Python/Odoo 工程师,擅长用 Odoo 18 CE 搭企业级应用。

# 项目背景

我要做一个"车链 MES"(Chain-MES)— 给汽车零部件中小厂用的开箱即用 MES。
技术栈:**Odoo 18 CE + Python 3.12 + PostgreSQL 16 + Docker**
第一版目标:派工→报工→完工→入库 闭环跑通,可 demo 给客户。

# 任务:Task 1 — 基础架构(只做这个,不要超出范围)

请帮我:

## 1. 创建项目目录结构

在当前工作目录下创建:

```
chain-mes/
├── docker-compose.yml
├── .env.example
├── .gitignore
├── README.md
├── addons/
│   ├── chain_mes_mdm/          # 主数据
│   │   ├── __manifest__.py
│   │   ├── __init__.py
│   │   └── models/
│   │       └── __init__.py
│   ├── chain_mes_production/   # 生产订单
│   ├── chain_mes_dispatch/     # 派工
│   ├── chain_mes_report/       # 报工
│   ├── chain_mes_quality/      # 质量
│   ├── chain_mes_equipment/    # 设备
│   ├── chain_mes_bi/           # 看板 BI
│   └── chain_mes_plc/          # PLC 集成
├── pda-web/                    # 工位 PDA 前端(占位)
├── bigscreen/                  # 车间大屏前端(占位)
├── plc-collector/              # PLC 采集服务(占位)
└── config/
    └── odoo.conf
```

## 2. docker-compose.yml

创建 `docker-compose.yml`,包含:
- postgres:16 服务
- odoo:18.0 服务
- 共享网络
- 卷挂载
- 健康检查

## 3. .env.example

创建 `.env.example`,包含:
- POSTGRES_DB=chain_mes
- POSTGRES_USER=chain
- POSTGRES_PASSWORD=***
- ODOO_ADMIN_PASSWORD=***

## 4. 每个 addons 子模块的 `__manifest__.py`

每个模块创建 `__manifest__.py`,包含:
- name(中文友好名,如"车链 MES - 主数据管理")
- version: 18.0.1.0.0
- depends: ['base']
- data: [] (暂时空)
- installable: True
- author: "车链 MES"
- summary: 一句话中文说明
- description: 详细说明

## 5. config/odoo.conf

创建 Odoo 配置文件:
- admin_passwd = $ODOO_ADMIN_PASSWORD
- db_host = postgres
- db_port = 5432
- db_user = chain
- db_password = $POSTGRES_PASSWORD
- addons_path = /mnt/extra-addons
- data_dir = /var/lib/odoo
- log_level = info

## 6. README.md

写一份**中文开发者文档**,包括:
- 项目介绍(1 段)
- 快速开始(3 步:clone / docker-compose up / 登录)
- 模块清单
- 开发指南

## 7. .gitignore

```
__pycache__/
*.pyc
.venv/
.env
*.log
node_modules/
dist/
build/
*.sqlite
```

# 验收标准

完成后我应该能:
1. `docker-compose up -d` 启动成功
2. 浏览器打开 `http://localhost:8069`,看到 Odoo 登录页
3. 用 admin / admin123 登录,看到"Apps"菜单
4. 看到 8 个 `chain_mes_*` 模块(可安装状态)
5. 每个模块的 `__manifest__.py` 都正确,Odoo 不报错

# 不要做的事(明确范围)

❌ 不要写 SQL DDL(那是 Task 2)
❌ 不要写 API endpoint(那是 Task 3+)
❌ 不要写前端代码(PDA/大屏是 Task 8/9)
❌ 不要安装额外 Python 包
❌ 不要做 GitHub Actions CI(那是后期)

# 完成后

请告诉我:
1. 项目结构是否创建完成
2. docker-compose 能否启动
3. 8 个模块的 manifest 是否合法
4. 下一步建议(应该是 Task 2:SQL DDL)
```

---

## Prompt 2:Task 5(核心)— 报工 + 完工 API(等 Prompt 1 跑完再用)

```markdown
# 任务:Task 5 — 报工 + 完工 API(核心)

承接 Task 1-4 完成的项目。

# 你的工作

## 1. SQL DDL

在 `addons/chain_mes_report/migrations/1.0/` 创建:

```sql
-- chain_dispatch_task 派工任务表
CREATE TABLE chain_dispatch_task (
    id BIGSERIAL PRIMARY KEY,
    task_no VARCHAR(64) UNIQUE NOT NULL,
    -- 完整字段见 TDD §4.1.3
);

-- chain_job_report 报工记录表
CREATE TABLE chain_job_report (
    id BIGSERIAL PRIMARY KEY,
    report_no VARCHAR(64) UNIQUE NOT NULL,
    -- 完整字段见 TDD §4.1.4
);

-- chain_completion 完工入库表
CREATE TABLE chain_completion (
    id BIGSERIAL PRIMARY KEY,
    completion_no VARCHAR(64) UNIQUE NOT NULL,
    -- 完整字段见 TDD §4.1.5
);
```

(完整字段见项目 docs/TDD.md §4.1.3-4.1.5)

## 2. Odoo Models

在 `addons/chain_mes_report/models/` 创建:
- `chain_dispatch_task.py` — 派工任务 model
- `chain_job_report.py` — 报工记录 model
- `chain_completion.py` — 完工入库 model
- `chain_order_op.py` — 订单工序 model(在 production 模块)

每个 model:
- 继承 `models.Model`
- 定义 `_name`、`_description`、`_rec_name`
- 定义所有字段(类型、string、required、index)
- 定义 `_sql_constraints`(UNIQUE / CHECK)
- 不写 compute / onchange(Task 6 再做)

## 3. REST API(在 `controllers/`)

实现以下 endpoints(完整规范见 TDD §5.2.4 + §5.2.5):

```python
# chain_mes_report/controllers/main.py
from odoo import http
from odoo.http import request
import json

class ChainMesReportController(http.Controller):

    @http.route('/api/v1/chain-mes/reports', type='json', auth='user', methods=['POST'], csrf=False)
    def create_report(self, **kwargs):
        """POST /reports - 提交报工(PDA 主用)
        请求/响应 schema 见 TDD §5.3
        """
        pass  # 实现
        
    @http.route('/api/v1/chain-mes/reports/sync', type='json', auth='user', methods=['POST'], csrf=False)
    def sync_offline_reports(self, **kwargs):
        """POST /reports/sync - 离线缓存上报"""
        pass

    @http.route('/api/v1/chain-mes/production/completions', type='json', auth='user', methods=['POST'], csrf=False)
    def create_completion(self, **kwargs):
        """POST /production/completions - 完工入库"""
        pass
```

## 4. 业务逻辑(关键!)

实现以下方法,放在 models 里的 model class:

### `chain.job.report.action_submit()`
报工提交时的核心逻辑:
```python
def action_submit(self):
    """报工提交时触发"""
    for record in self:
        # 1. 更新派工任务 completed_qty / scrap_qty
        # 2. 更新订单工序 completed_qty
        # 3. 更新生产订单 completed_qty
        # 4. 如果任务完成 → status = 'done'
        # 5. 如果订单所有工序完成 → 建议完工入库
        # 6. 写 chain_job_report 记录(已创建)
        # 7. 返回更新后的进度
        pass
```

### `chain.completion.action_confirm()`
完工入库逻辑:
```python
def action_confirm(self):
    """完工入库"""
    for record in self:
        # 1. 校验订单已完成所有工序
        # 2. 生成批次号 batch_no = f"B-{date}-{seq}"
        # 3. 创建入库记录
        # 4. 触发 OQC 检验
        # 5. 更新订单状态 completed
        pass
```

## 5. 业务规则(TDD §6.3)

实现以下约束:

- **BR-001 工序顺序**:前工序未完成,后工序不能开始
- **BR-002 数量守恒**:订单完工数量 ≤ 各工序合格数量之和
- **BR-004 报工数量限制**:单次报工数量 ≤ 派工任务剩余数量
- **BR-005 不良强制记录**:报工有不良必须选不良代码
- **BR-006 完工检验**:完工入库必须经过 OQC 判定

## 6. 单元测试(在 `tests/`)

创建 `test_report.py`,测试:
- 正常报工流程
- 报工数量超限被拒
- 不良代码缺失被拒
- 完工入库完整流程
- 工序顺序校验

每个测试 5-10 行,覆盖 happy path + 异常路径。

# 验收标准

完成后我应该能:
1. 在 Odoo 升级模块:`odoo-bin -u chain_mes_report -d chain_mes`
2. 用 curl 调 `POST /api/v1/chain-mes/reports`,返回正确响应
3. 单元测试通过 `pytest`
4. 数据正确写入数据库
5. 状态机按预期转换

# 不要做的事

❌ 不要写 PDA 前端(那是 Task 8)
❌ 不要写 PLC 集成(那是 Task 11)
❌ 不要做 UI 视图(那是 Task 10)
❌ 不要优化性能(后期再做)

# 完成后

请告诉我:
1. 3 张表是否创建成功
2. 3 个 model 是否升级通过
3. 3 个 API 是否能 curl 调用
4. 单元测试是否全部通过
5. 下一步建议(应该是 Task 6:质量 + 设备)
```

---

## Prompt 3:Task 8 — PDA 前端(等 Task 5 跑完再用)

```markdown
# 任务:Task 8 — PDA 前端(Vue 3 + Vant)

承接 Task 5 完成的后端 API。

# 你的工作

在 `pda-web/` 创建 Vue 3 + Vant 项目,实现以下 5 个页面(完整 UI 见 TDD §7.2):

1. **登录页**:工号 + 密码(POST /pda/login)
2. **首页(我的任务)**:今日任务列表(GET /pda/my-tasks)
3. **扫码报工页**:**核心页面**(POST /pda/scan + POST /reports)
4. **完工确认页**:完工数量输入 + 提交
5. **异常上报页**:选异常类型 + 拍照 + 提交

# 技术栈

- Vue 3 + Composition API
- Vant 4(移动端 UI)
- Vite 4(构建)
- Pinia(状态管理)
- Vue Router 4
- Axios(API)
- localforage(离线缓存)
- zxing-js(扫码)
- vitest(测试)

# 项目结构

```
pda-web/
├── package.json
├── vite.config.ts
├── index.html
├── tsconfig.json
├── src/
│   ├── main.ts
│   ├── App.vue
│   ├── router/
│   │   └── index.ts
│   ├── stores/
│   │   ├── auth.ts
│   │   └── tasks.ts
│   ├── api/
│   │   ├── index.ts
│   │   ├── reports.ts
│   │   └── tasks.ts
│   ├── views/
│   │   ├── LoginView.vue
│   │   ├── HomeView.vue
│   │   ├── ScanReportView.vue   # 核心
│   │   ├── CompleteView.vue
│   │   └── ExceptionView.vue
│   ├── components/
│   │   ├── TaskCard.vue
│   │   ├── QtyInput.vue
│   │   └── PhotoUpload.vue
│   ├── utils/
│   │   ├── scanner.ts
│   │   └── storage.ts
│   └── __tests__/
│       ├── ScanReportView.spec.ts
│       └── stores/
│           └── tasks.spec.ts
└── public/
```

# 验收标准

完成后我应该能:
1. `npm install && npm run dev`,启动 `http://localhost:5175`
2. 登录页能工号 + 密码登录
3. 首页能看到今日任务(从后端拉)
4. 扫码报工页能调起摄像头扫码 + 提交报工
5. 离线时数据存 localforage,网络恢复后自动同步
6. Playwright 测试通过

# 不要做的事

❌ 不要写 PC 端(那是 Task 10)
❌ 不要写车间大屏(那是 Task 9)
❌ 不要写后端 API(已经做完)
```

---

## 老板使用说明

### 第一次启动(Tonight)

1. **装 Cursor**:https://cursor.sh/(免费版够用)
2. **新建项目目录**:`mkdir -p ~/projects/chain-mes && cd ~/projects/chain-mes`
3. **打开 Cursor**:`cursor .`(在项目目录下)
4. **Ctrl+Shift+I** 打开 Composer
5. 选 **Agent** 模式
6. **粘贴 Prompt 1** → 回车
7. AI 会问你"是否允许执行命令"→ 一律选"Allow"
8. 等 AI 跑完(1-2 小时),周末晚上审阅

### 第二次启动(周末晚上)

- 检查 AI 生成的代码
- 跑 `docker-compose up -d` 看是否启动
- 复制 **Prompt 2**,让 AI 跑 Task 5(报工核心)
- 同样让 AI 跑 1-2 小时,下周晚上审

### 第三次启动(下周末)

- 复制 **Prompt 3**,让 AI 跑 PDA 前端
- 录 demo 视频(老板声音)

### 常见问题

**Q: AI 输出质量差怎么办?**
A: 老板用我的 prompt 风格再追加约束(具体到字段、具体到路径)

**Q: AI 跑得太慢?**
A: Cursor 切到 `gpt-4` 或 `claude-3.5-sonnet`(更快更准)

**Q: AI 报错怎么办?**
A: 复制错误信息 → 加到 prompt 里问 AI:"这个错误怎么修?"

**Q: 老板自己写代码怎么办?**
A: 不要写!你的时间只用来审 + 销售 + 培训。代码让 AI 写。

---

## 老板 12 周后 30 万的路径

```
W1   Cursor 装 + Prompt 1 + Task 1 跑完
W2   Prompt 2 + Task 5 跑完
W3-4 Prompt 3-12 + 全部模块跑完
W5-6 PoC + 第一单(2.4-3 万首付款)
W7-8 实施 + 第一单中期款(4-7 万)
W9   workshop(+6 万)
W10-12 第二单(18 万,分 3 期)

✅ 累计 32-36 万 = 30 万目标达成
```

**老板今晚唯一的前置动作:装 Cursor。**

装完粘 Prompt 1,让 AI 跑,我来审。周末晚上见。