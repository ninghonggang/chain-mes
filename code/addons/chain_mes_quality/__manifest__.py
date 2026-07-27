# -*- coding: utf-8 -*-
{
    'name': '车链 MES — 质量管理',
    'version': '18.0.1.0.0',
    'summary': 'OQC/IPQC + 不良代码 + 检验记录',
    'description': """
        车链 MES — 质量管理
        ==================

        - 不良代码字典(defect.code)
        - 首件检验(FQC)/ 巡检(IPQC)/ 出厂检验(OQC)
        - 检验结果记录 + 自动判定(MIL-STD-105E 可选)
        - 完工入库强制 OQC 通过(BR-006)
        - 主机厂质量数据导出(CSV/Excel)

        依赖:chain_mes_report(报工触发 IPQC)、chain_mes_mdm(工序)
    """,
    'author': '车链 MES',
    'website': 'https://github.com/ninghonggang/chain-mes',
    'category': 'Manufacturing',
    'depends': ['base', 'chain_mes_report', 'chain_mes_mdm'],
    'data': [],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}