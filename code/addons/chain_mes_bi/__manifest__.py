# -*- coding: utf-8 -*-
{
    'name': '车链 MES — 看板 BI',
    'version': '18.0.1.0.0',
    'summary': '生产日报/周报/月报 + 车间大屏数据',
    'description': """
        车链 MES — 看板 BI
        =================

        - 车间大屏数据源(大屏本身是前端 pda-web/bigscreen)
        - 产能/质量/设备综合 KPI
        - 生产日报/周报/月报自动生成
        - 导出 Excel(主机厂审核用)
        - ECharts 数据 API

        依赖:chain_mes_report(报工/完工)、chain_mes_equipment(OEE)
    """,
    'author': '车链 MES',
    'website': 'https://github.com/ninghonggang/chain-mes',
    'category': 'Manufacturing',
    'depends': ['base', 'chain_mes_report', 'chain_mes_equipment'],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}