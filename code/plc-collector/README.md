# plc-collector — PLC 采集服务(占位)

Python 3.12 微服务 + asyncio

## 职责

- 轮询 PLC(Modbus TCP / OPC UA)
- 解析数据 → 写入 Kafka/Redis
- Odoo 端 `chain_mes_plc` 订阅消费

## 技术栈

- Python 3.12 + asyncio
- pymodbus / asyncua(协议)
- aiokafka(消息)
- prometheus_client(自监控)

## 状态

Task 11 才会初始化,Week 4。