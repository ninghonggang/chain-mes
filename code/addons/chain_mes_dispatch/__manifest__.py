# -*- coding: utf-8 -*-
{
    'name': '车链 MES — 派工',
    'version': '18.0.1.0.0',
    'summary': '派工任务生成 + 工位/工人分配',
    'description': """
        车链 MES — 派工
        ==============

        - 派工任务(dispatch.task)从生产订单工序拆分
        - 自动/手动分配工位 + 工人
        - 派工状态:planned → assigned → started → done
        - 大屏看板视图

        依赖:chain_mes_production(订单)、chain_mes_mdm(工位/工人)
    """,
    'author': '车链 MES',
    'website': 'https://github.com/ninghonggang/chain-mes',
    'category': 'Manufacturing',
    'depends': ['base', 'chain_mes_production', 'chain_mes_mdm'],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}