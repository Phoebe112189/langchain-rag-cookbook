# 删除报告：论文_CXL在云原生数据库内存解耦中的潜力研究.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/论文_CXL在云原生数据库内存解耦中的潜力研究.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__CXL__94f1ad18.md

## 统计
- 原始行数: 324
- 正则后行数: 278
- 最终行数: 278
- 正则删除行数(估算): 34
- LLM二次删除行数: 0
- 最终删除行数(估算): 34
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XzY0HT03abPMfctP0BO2aeuZLz08iczw4PtHibOBrKNfgLOjKsibgk3lMw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- *   作者： Xinjun Yang, Yingqiang Zhang, Hao Chen, Feifei Li, Gerry Fan, Yang Kong, Bo Wang, Jing Fang, Yuhui Wang, Tao Huang, Wenpu Hu, Jim Kao, Jianping Jiang
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1Xnvia4NAIeASuLfTpx6S4wjmZaGgok9ibxLZF67nGib9qCePyibiaKUficPibA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XULqVXfttzx42D4ibOAicXPicc9uDibEJhIImSH4KFj780WwskGTh1633zw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1X7J52sJBlaF62a0ram3kCWQehtKDoCapqibZI8P8xQGPOUqswHQtlgaQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XtAJM0mqeIic5aTgyAXicicRjU4vSuerV6Px27QWib7dtEytlPiczciaK0VKQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XPJJrdMRp1iarQs1VBtub6PJYsOXk1HwwTB6LsSzibPXxKCU09iaLkYQYw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XzNWS0BvRPftsHicGB9373XgMRKEkVsKRxbib3lXfp6kM0U3XAcGjpIjA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1X1JXGtia3SxanW9HI1GBFjqCoWmVWBURrm1UoWFgQTJoEbk4kpiauTiboA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XrDNDDgNIMXtIDOcT5r82NChcia0L7WK4lcex3ia1h50mBeZcp3ECoAdA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XOfQ0yW3KjrYJWxcw3tZTuXIGk03mwNzqpgfjQG2Dscjcz76mc1vFRg/640?wx_fmt=png&from=appmsg)
- 基于CXL的缓冲池：在数据库启动期间，实例计算缓冲池所需内存并从CXL内存管理器分配CXL内存。收到偏移量后，实例使用mmap将CXL dax设备映射到指定偏移量。分配的CXL内存逻辑上分为块，每块存储一个数据库页面及其元数据。这些块通过两个链表管理：空闲列表（表示可用块）和使用列表（表示已用于数据库页面的块）。当事务引擎请求页面时，若页面在列表中，直接返回数据指针给事务引擎；否则，从空闲列表分配块，执行I/O操作将页面加载到内存，返回数据指针。事务引擎可直接操作数据指针，无需知道其指向本地DRAM还是CXL内存。此设计对事务引擎影响最小，仅需在内存分配时稍作修改，保持系统稳定性和兼容性。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XxT8AOeiaBFia6EA7queibSE0zXh6nQ7dgKywvlibxd1CCGnS2gVRTfwEIA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XadX0zicxC22Fgic9Sc0lSAI4IVLPfs65oVZXY7JCXibJ3qFJgAsiaRZyFw/640?wx_fmt=png&from=appmsg)
- 后台回收：DBP分配的CXL内存有限，因此缓冲融合服务器启用后台线程回收最少使用的页面，从使用列表移至空闲列表。回收页面前，服务器需通过获取页面独占锁确保页面未被任何数据库节点使用。页面回收后，服务器为页面活跃的所有节点设置removal标志。此标志更新通过CXL内存单次存储操作执行，通常仅需几百纳秒。节点检测到页面removal标志置位时，识别页面已被服务器移除，并通过RPC获取页面新CXL地址。此外，数据库端后台线程定期扫描页面元数据缓冲区，回收removal标志置位的元数据条目。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XxCCIXiaicK8vLZVD5hyWwjByiaBZC1ssicztJqdaFUPDZlGgIRFm0tkib6g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XlsCXrPv4PjwibuOgwjsiboLnqIWiacYrjfyDsZjsPCwTibKNRBZeMl0nxQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XJQmsL0LNxhTIknTyWgBSBibSN9zfXvCWfTvClZgThRytDzNebaPYhnA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XEACIVrjiaiblIaUGicpPATBQXia4hhjScwBCUKA1ibyUXwhH5kXuuXO4YJQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XMy5v2GHlZcNKibOTY2f7ibCHlgxTC91e8RewicpJQfEJhFzhmVyMapgUw/640?wx_fmt=png&from=appmsg)
- 4.3 PolarRecv恢复性能  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1X1PY2Vv14yibax837fibrcko5L3uPUExQicrZo98u5U8lf3t3Q77x7u39Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1X7EFwkn0wuYs2xPzX0H5siaic7Ow5maLrBZI6xcaUB2F3zOXibibbBXVGqw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XiaKJ8JFrGw4mPaicFLjJpStskPZqXzWQ8xHl7Txa7liaa5KasCj5boj4A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XMPzc6DdgafRRQFozlvARibeJ0QMlicR0huMxKrzmXwKLia5afd6gPft0g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XSTSPDbcZvYEkxvpuWYO4g4icagR243emZTM6fBWoAwObaxwl9ibTxDRQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XJH0VEfzYsUaFCcicF31ibJS72mVdfJ90My6taEHicvXtJPDrdY4VrTIxQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XzX5SXOhC3wNB6zoAeQiaUp8PWgq3W74baxZr8ENrxgC420afoPwEGlQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XA52AiaIVbMictYJ8PGclReOEfCFpSibQkN9chqCFCG42f05rQPwibU7lYQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XWiciavhupiauN3zRoGahHsickGHmYYsPpjkgg7SzCJBBdSA8uQLanY71tw/640?wx_fmt=png&from=appmsg)
- ![Image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XzY0HT03abPMfctP0BO2aeuZLz08iczw4PtHibOBrKNfgLOjKsibgk3lMw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- *   作者： Xinjun Yang, Yingqiang Zhang, Hao Chen, Feifei Li, Gerry Fan, Yang Kong, Bo Wang, Jing Fang, Yuhui Wang, Tao Huang, Wenpu Hu, Jim Kao, Jianping Jiang
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1Xnvia4NAIeASuLfTpx6S4wjmZaGgok9ibxLZF67nGib9qCePyibiaKUficPibA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XULqVXfttzx42D4ibOAicXPicc9uDibEJhIImSH4KFj780WwskGTh1633zw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1X7J52sJBlaF62a0ram3kCWQehtKDoCapqibZI8P8xQGPOUqswHQtlgaQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XtAJM0mqeIic5aTgyAXicicRjU4vSuerV6Px27QWib7dtEytlPiczciaK0VKQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XPJJrdMRp1iarQs1VBtub6PJYsOXk1HwwTB6LsSzibPXxKCU09iaLkYQYw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XzNWS0BvRPftsHicGB9373XgMRKEkVsKRxbib3lXfp6kM0U3XAcGjpIjA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1X1JXGtia3SxanW9HI1GBFjqCoWmVWBURrm1UoWFgQTJoEbk4kpiauTiboA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XrDNDDgNIMXtIDOcT5r82NChcia0L7WK4lcex3ia1h50mBeZcp3ECoAdA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XOfQ0yW3KjrYJWxcw3tZTuXIGk03mwNzqpgfjQG2Dscjcz76mc1vFRg/640?wx_fmt=png&from=appmsg)
- 基于CXL的缓冲池：在数据库启动期间，实例计算缓冲池所需内存并从CXL内存管理器分配CXL内存。收到偏移量后，实例使用mmap将CXL dax设备映射到指定偏移量。分配的CXL内存逻辑上分为块，每块存储一个数据库页面及其元数据。这些块通过两个链表管理：空闲列表（表示可用块）和使用列表（表示已用于数据库页面的块）。当事务引擎请求页面时，若页面在列表中，直接返回数据指针给事务引擎；否则，从空闲列表分配块，执行I/O操作将页面加载到内存，返回数据指针。事务引擎可直接操作数据指针，无需知道其指向本地DRAM还是CXL内存。此设计对事务引擎影响最小，仅需在内存分配时稍作修改，保持系统稳定性和兼容性。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XxT8AOeiaBFia6EA7queibSE0zXh6nQ7dgKywvlibxd1CCGnS2gVRTfwEIA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XadX0zicxC22Fgic9Sc0lSAI4IVLPfs65oVZXY7JCXibJ3qFJgAsiaRZyFw/640?wx_fmt=png&from=appmsg)
- 后台回收：DBP分配的CXL内存有限，因此缓冲融合服务器启用后台线程回收最少使用的页面，从使用列表移至空闲列表。回收页面前，服务器需通过获取页面独占锁确保页面未被任何数据库节点使用。页面回收后，服务器为页面活跃的所有节点设置removal标志。此标志更新通过CXL内存单次存储操作执行，通常仅需几百纳秒。节点检测到页面removal标志置位时，识别页面已被服务器移除，并通过RPC获取页面新CXL地址。此外，数据库端后台线程定期扫描页面元数据缓冲区，回收removal标志置位的元数据条目。
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XxCCIXiaicK8vLZVD5hyWwjByiaBZC1ssicztJqdaFUPDZlGgIRFm0tkib6g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XlsCXrPv4PjwibuOgwjsiboLnqIWiacYrjfyDsZjsPCwTibKNRBZeMl0nxQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XJQmsL0LNxhTIknTyWgBSBibSN9zfXvCWfTvClZgThRytDzNebaPYhnA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XEACIVrjiaiblIaUGicpPATBQXia4hhjScwBCUKA1ibyUXwhH5kXuuXO4YJQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XMy5v2GHlZcNKibOTY2f7ibCHlgxTC91e8RewicpJQfEJhFzhmVyMapgUw/640?wx_fmt=png&from=appmsg)
- 4.3 PolarRecv恢复性能  
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1X1PY2Vv14yibax837fibrcko5L3uPUExQicrZo98u5U8lf3t3Q77x7u39Q/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1X7EFwkn0wuYs2xPzX0H5siaic7Ow5maLrBZI6xcaUB2F3zOXibibbBXVGqw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XiaKJ8JFrGw4mPaicFLjJpStskPZqXzWQ8xHl7Txa7liaa5KasCj5boj4A/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XMPzc6DdgafRRQFozlvARibeJ0QMlicR0huMxKrzmXwKLia5afd6gPft0g/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XSTSPDbcZvYEkxvpuWYO4g4icagR243emZTM6fBWoAwObaxwl9ibTxDRQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XJH0VEfzYsUaFCcicF31ibJS72mVdfJ90My6taEHicvXtJPDrdY4VrTIxQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XzX5SXOhC3wNB6zoAeQiaUp8PWgq3W74baxZr8ENrxgC420afoPwEGlQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XA52AiaIVbMictYJ8PGclReOEfCFpSibQkN9chqCFCG42f05rQPwibU7lYQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0picSFP0YpSyOj4ichL76Yun1XWiciavhupiauN3zRoGahHsickGHmYYsPpjkgg7SzCJBBdSA8uQLanY71tw/640?wx_fmt=png&from=appmsg)
- ![Image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=other&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1&tp=webp)
- [阅读原文](javascript:;)
