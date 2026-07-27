# -*- coding: utf-8 -*-
{
    'name': '车链 MES — 生产订单',
    'version': '18.0.1.0.0',
    'summary': '生产订单 + 工序的创建/分解/排产',
    'description': """
        车链 MES — 生产订单
        ===================

        - 生产订单(sale_order → production_order)
        - 订单工序(BOM + 工艺路线自动分解)
        - 计划数量/完工数量/优先级
        - 订单状态机:draft → planned → released → in_progress → completed → closed

        依赖:chain_mes_mdm(BOM/工艺)
    """,
    'author': '车链 MES',
    'website': 'https://github.com/ninghonggang/chain-mes',
    'category': 'Manufacturing',
    'depends': ['base', 'chain_mes_mdm'],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}