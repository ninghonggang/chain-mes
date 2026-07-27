# -*- coding: utf-8 -*-
{
    'name': '车链 MES — 报工 + 完工(P0 核心)',
    'version': '18.0.1.0.0',
    'summary': 'PDA 扫码报工 + 完工入库 + 离线缓存上报',
    'description': """
        车链 MES — 报工(P0 核心)
        ========================

        - PDA 扫码报工(PDA 调用 /api/v1/chain-mes/reports)
        - 离线缓存上报(/api/v1/chain-mes/reports/sync,IndexedDB → 服务端)
        - 完工入库(/api/v1/chain-mes/production/completions)
        - 业务规则:
          * BR-001 工序顺序
          * BR-002 数量守恒
          * BR-004 报工数量 ≤ 派工任务剩余
          * BR-005 不良强制选不良代码
          * BR-006 完工必须 OQC 通过
        - 关键 model:
          * chain.job.report
          * chain.completion
        - 关键 controller:
          * /reports
          * /reports/sync
          * /production/completions

        依赖:chain_mes_dispatch(派工)、chain_mes_production(订单)
    """,
    'author': '车链 MES',
    'website': 'https://github.com/ninghonggang/chain-mes',
    'category': 'Manufacturing',
    'depends': ['base', 'chain_mes_dispatch', 'chain_mes_production'],
    'data': [],
    'installable': True,
    'application': True,   # 报工是用户主入口,标 application 让菜单更显眼
    'auto_install': False,
    'license': 'LGPL-3',
}