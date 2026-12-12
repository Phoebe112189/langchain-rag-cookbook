# 删除报告：华为鲲鹏920和TaiShan_v110_CPU架构_探究华为独特的_L3_设计及其首个内部核心.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/华为鲲鹏920和TaiShan_v110_CPU架构_探究华为独特的_L3_设计及其首个内部核心.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/F8AI250101/_clean_reports/report__920_TaiShan_v110_CPU____L3__38eba2e9.md

## 统计
- 原始行数: 331
- 正则后行数: 188
- 最终行数: 188
- 正则删除行数(估算): 34
- LLM二次删除行数: 0
- 最终删除行数(估算): 34
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4leF9iaONnFBD1dKpvg8WP4ALftJVdpDJdFibfXUficQKbWb22oiaHb0x35A/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4ld9zj9XVnrvclg2b8dIehLR9pia61VQZLAGCntCERQ3sEIZVPVXyXic3w/640?wx_fmt=jpeg&from=appmsg)图片来自华为研究出版物3
- > 
- >     
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lvEEgYn7Kb5ZOicf73V45ay3FJM79ACjczYfXF6HJUOM0UCpGbniaH7WQ/640?wx_fmt=png&from=appmsg)论文4中的图片展示了裸片作为不同的 NUMA 节点暴露的情况。其他来源的 numactl 示例输出也显示每个裸片都充当着一个独立的节点。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lKa0icJ1wibsIuXyr7nGJmtM55R7FslFBrSQUgGgxYibxB1DKD6nMFB3og/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lUYeq3BO44Fic9l5YdNSSiaQIPlsLazDXicu2z0icesuiaicTPAx8ot7KdKtQ/640?wx_fmt=png&from=appmsg)摘自华为论文3
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l6UdcvGSlrUYSqFgguU29uqyic5ibtYRicj8Pw3f1X83ICa4RumibCme5XA/640?wx_fmt=png&from=appmsg)为简单起见，使用索引寻址，减去~1.5 个周期（~.58 ns）即可获得简单寻址的延迟
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4loIibzVpySwrWMTiaU6OWdcibjQFDHMicsq4xXUw9yia4aibw9UQLC64fRUDQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lEVs9DyZonx8suUEafsACZJbG5fI9Sw25MKIeuCHmGEBdq4lozCib0Pg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lcmwa382Pjv5sh9eF0Lh67lxujtTtUm89kHpm9PU30q65mQS1lpKGhA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lBpicaR9OFZdX3ytFTMUAQDhcib4ZSXbOGXy0elXzBz0Zf8OzTq69iajsg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lhZeFqVcqwzpsumLu1D30UIGqibNgKRK6KFQKtnuGDzgXR7uTM2gBbdw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l3U8EYOnTx3wFnvdKYQWvFjJCP6rlib4Eq8LbMNjjGHeBVdHCGBtOyxQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lLveCqg6KjMicvlMJsDRe8ywo7sdVsWg9TsEicibxgpdCKACWzp0sQEw5A/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l1qMaymdLpIoOr7RKbBUZkNJDrsrLB0FIatXvz771cNFsef3Ukshxiag/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4libv6rJYrw9tRlCMlzRY9p8qfnUBE9MpVzNwnzCI13WT5pic0jqoawcNg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lQUkK1z6bHDrz2TCPG5UWYqDadEWU61UuzUYDky6dtw88iaicIiaf1UJRA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lntQyTzQufatKTzzichs34IibFnhkjzRkf3Uryo1a2UdWouX4SHIEdeFg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lrMmqic8GmTDlSqSicmOHe2LLYbBMDicDVxzsklgx2EWBTLzsNIRcQ8uYg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4ltA2kRPOqHx1rlqDIqNpGZZQuwtFibmvHoQPmdWkbXljraiaUSgpYjUuw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lfTMzICHicHUbFy7BPCiaJqMWEMPdTurLwJl9WFpOBdZ5BPhvWJbiaPABg/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l7driaMBjS5ibfInqwpk2rkRRvY45VgkgPZ5XbvMP2BbV8EXJctuHoaUQ/640?wx_fmt=png&from=appmsg)
- ### 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4liar8Fe86upd7TULuibKaNCDvZvxbPawibcO96kpc0e7cbbcDXCLLQ9A6w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lqaDCkIeDOQwsJW3aaqOWeIKjavFnJX07fXwhAicLCqmyibHwjQmlF3FA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l8JyibkaJE8ntyH75Vice5ibmgGBWJhk0jEF2GicZ4IUqybSB9KjdprZzww/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lJVnerMTsgWm0CgpDRlX5W9zQ2j1rZ2Lvp79wJ2hiaxXiaiaZibQiayNovSA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lbEicibzKQknKsQBgawYEbNyRIJc6WU5Lgtom7RahhHWIzcNa1UjX0Hlg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lYR3Xv52mG8NBvA9QtE1Lg5aN9RNvkkia3bbkNiatvO6hiaiaO5cvwYUjzg/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lwPFE2jYqSdgMKYhMyG7FfN5KLoV4Vw111TUyYRrLu6jicDjCjfWaXUg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lMcfX4nmNzkUFF5GBmvBvI5sQXYDWBoJtjxf17ribZIRrnOestoFNZpw/640?wx_fmt=jpeg&from=appmsg)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4leF9iaONnFBD1dKpvg8WP4ALftJVdpDJdFibfXUficQKbWb22oiaHb0x35A/0?wx_fmt=jpeg)
- a8ent a8ent [F8AI](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4ld9zj9XVnrvclg2b8dIehLR9pia61VQZLAGCntCERQ3sEIZVPVXyXic3w/640?wx_fmt=jpeg&from=appmsg)图片来自华为研究出版物3
- > 
- >     
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lvEEgYn7Kb5ZOicf73V45ay3FJM79ACjczYfXF6HJUOM0UCpGbniaH7WQ/640?wx_fmt=png&from=appmsg)论文4中的图片展示了裸片作为不同的 NUMA 节点暴露的情况。其他来源的 numactl 示例输出也显示每个裸片都充当着一个独立的节点。
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lKa0icJ1wibsIuXyr7nGJmtM55R7FslFBrSQUgGgxYibxB1DKD6nMFB3og/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lUYeq3BO44Fic9l5YdNSSiaQIPlsLazDXicu2z0icesuiaicTPAx8ot7KdKtQ/640?wx_fmt=png&from=appmsg)摘自华为论文3
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l6UdcvGSlrUYSqFgguU29uqyic5ibtYRicj8Pw3f1X83ICa4RumibCme5XA/640?wx_fmt=png&from=appmsg)为简单起见，使用索引寻址，减去~1.5 个周期（~.58 ns）即可获得简单寻址的延迟
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4loIibzVpySwrWMTiaU6OWdcibjQFDHMicsq4xXUw9yia4aibw9UQLC64fRUDQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lEVs9DyZonx8suUEafsACZJbG5fI9Sw25MKIeuCHmGEBdq4lozCib0Pg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lcmwa382Pjv5sh9eF0Lh67lxujtTtUm89kHpm9PU30q65mQS1lpKGhA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lBpicaR9OFZdX3ytFTMUAQDhcib4ZSXbOGXy0elXzBz0Zf8OzTq69iajsg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lhZeFqVcqwzpsumLu1D30UIGqibNgKRK6KFQKtnuGDzgXR7uTM2gBbdw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l3U8EYOnTx3wFnvdKYQWvFjJCP6rlib4Eq8LbMNjjGHeBVdHCGBtOyxQ/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lLveCqg6KjMicvlMJsDRe8ywo7sdVsWg9TsEicibxgpdCKACWzp0sQEw5A/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l1qMaymdLpIoOr7RKbBUZkNJDrsrLB0FIatXvz771cNFsef3Ukshxiag/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4libv6rJYrw9tRlCMlzRY9p8qfnUBE9MpVzNwnzCI13WT5pic0jqoawcNg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lQUkK1z6bHDrz2TCPG5UWYqDadEWU61UuzUYDky6dtw88iaicIiaf1UJRA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lntQyTzQufatKTzzichs34IibFnhkjzRkf3Uryo1a2UdWouX4SHIEdeFg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lrMmqic8GmTDlSqSicmOHe2LLYbBMDicDVxzsklgx2EWBTLzsNIRcQ8uYg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4ltA2kRPOqHx1rlqDIqNpGZZQuwtFibmvHoQPmdWkbXljraiaUSgpYjUuw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lfTMzICHicHUbFy7BPCiaJqMWEMPdTurLwJl9WFpOBdZ5BPhvWJbiaPABg/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l7driaMBjS5ibfInqwpk2rkRRvY45VgkgPZ5XbvMP2BbV8EXJctuHoaUQ/640?wx_fmt=png&from=appmsg)
- ### 
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4liar8Fe86upd7TULuibKaNCDvZvxbPawibcO96kpc0e7cbbcDXCLLQ9A6w/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lqaDCkIeDOQwsJW3aaqOWeIKjavFnJX07fXwhAicLCqmyibHwjQmlF3FA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4l8JyibkaJE8ntyH75Vice5ibmgGBWJhk0jEF2GicZ4IUqybSB9KjdprZzww/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lJVnerMTsgWm0CgpDRlX5W9zQ2j1rZ2Lvp79wJ2hiaxXiaiaZibQiayNovSA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lbEicibzKQknKsQBgawYEbNyRIJc6WU5Lgtom7RahhHWIzcNa1UjX0Hlg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lYR3Xv52mG8NBvA9QtE1Lg5aN9RNvkkia3bbkNiatvO6hiaiaO5cvwYUjzg/640?wx_fmt=jpeg&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lwPFE2jYqSdgMKYhMyG7FfN5KLoV4Vw111TUyYRrLu6jicDjCjfWaXUg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhKZlibutuiacP5HvYibEFq6J4lMcfX4nmNzkUFF5GBmvBvI5sQXYDWBoJtjxf17ribZIRrnOestoFNZpw/640?wx_fmt=jpeg&from=appmsg)
