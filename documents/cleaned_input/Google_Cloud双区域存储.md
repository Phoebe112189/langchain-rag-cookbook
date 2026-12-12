---
eid: 5fc7463d5a83058cc65c50496c8cf9c51e9b2d0b
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
Google Cloud双区域存储
=================


**RPO/RTO承诺**

*   恢复时间目标（RTO）：为零，意味着在发生区域故障时，用户可以立即访问数据，无需手动干预。

*   恢复点目标（RPO）：提供两种选项：


*   默认复制：99.9%的新写入对象提供一个小时的RPO目标，100%的新写入对象提供12小时的RPO目标。

*   快速复制：提供15分钟的RPO，确保100%的新写入对象在15分钟内复制到双区域中。


**技术细节&优势**

*   存储架构：双区域存储桶将数据异步复制到两个不同的地理区域，确保在一个区域发生故障时，另一个区域仍然可以访问数据。这种设计增强了数据的可靠性和可用性。

*   高可用性：由于数据存储在两个地理位置，双区域存储能够提供更高的可用性和容错能力。如果一个区域出现问题，系统会自动切换到另一个区域。

*   性能优化：双区域存储结合了单区域和多区域存储的优点，能够在保证高性能的同时，降低因区域故障导致的数据不可用风险。

*   灵活性与扩展性：用户可以根据业务需求选择不同的存储类别（如标准、近线、冷线和归档），以优化成本和性能。

*   适应性强：适合各种应用场景，包括金融服务、在线交易和关键业务应用等。


参考资料：Bhargava, S. (2024, August 23). A guide to dual-region storage in Google Cloud Storage, now available in Frankfurt, London, Zurich and Belgium. Google Cloud Blog. https://cloud.google.com/blog/products/storage-data-transfer/using-dual-region-buckets-in-google-cloud-storage


更多交流，可加本人微信

（请附中文姓名/公司/关注领域）


[阅读原文](javascript:;)
