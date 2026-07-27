# -*- coding: utf-8 -*-
{
    'name': '车链 MES — 设备管理',
    'version': '18.0.1.0.0',
    'summary': '设备台账 + OEE + 点检/保养',
    'description': """
        车链 MES — 设备管理
        ==================

        - 设备台账(equipment)
        - OEE 计算:可用率 × 性能率 × 合格率
        - 点检计划 + 保养计划
        - 维修工单
        - 设备状态:running / idle / down / maintenance
        - 配合 chain_mes_plc 读 PLC 数据算 OEE

        依赖:base
    """,
    'author': '车链 MES',
    'website': 'https://github.com/ninghonggang/chain-mes',
    'category': 'Manufacturing',
    'depends': ['base'],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}