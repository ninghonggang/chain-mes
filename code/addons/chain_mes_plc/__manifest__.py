# -*- coding: utf-8 -*-
{
    'name': '车链 MES — PLC 集成(差异化)',
    'version': '18.0.1.0.0',
    'summary': 'Modbus/OPC UA 接入 + 设备数据采集',
    'description': """
        车链 MES — PLC 集成(差异化卖点)
        ===============================

        - 支持 Modbus TCP/RTU(西门子/三菱/欧姆龙主流 PLC)
        - 支持 OPC UA(西门子 S7-1500 / 罗克韦尔 ControlLogix)
        - plc-collector 微服务:轮询 → Kafka → Odoo
        - 采集数据:温度/压力/转速/计数/开关量
        - 配合 chain_mes_equipment 自动算 OEE
        - 异常告警(温度超限 → 推钉钉/企业微信)

        依赖:chain_mes_equipment(设备台账)
    """,
    'author': '车链 MES',
    'website': 'https://github.com/ninghonggang/chain-mes',
    'category': 'Manufacturing',
    'depends': ['base', 'chain_mes_equipment'],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}