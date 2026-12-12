# 删除报告：深入剖析SRAM在HBM主导时代下的AI推理应用.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/深入剖析SRAM在HBM主导时代下的AI推理应用.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__SRAM_HBM_AI__99b096c4.md

## 统计
- 原始行数: 314
- 正则后行数: 285
- 最终行数: 285
- 正则删除行数(估算): 21
- LLM二次删除行数: 0
- 最终删除行数(估算): 21
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFzJxcwvoko0ljmvv835kKdldlgJJf1u0EHMNSTRKvgaMu0kXOzWXtKw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFhSKBhqdOwZvARGlCoYEyWz82tibCQIr6pWLoOybOEf9msAMF28Aiakhw/640?wx_fmt=png&from=appmsg)  
- 典型的SRAM单元采用六晶体管（6T）结构，如下图所示。该结构包含一个由四个晶体管构成的交叉耦合CMOS反相器（称为“双稳态锁存器”），用于维持位状态；此外还有两个NMOS访问晶体管，负责单元的读写操作。这种6T SRAM结构布置在2×2网格中，通过在行与列上施加特定电压来控制状态。访问晶体管的栅极连接至列线（即位线BL、BL'），同时也受行线（即字线WL）的控制。![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBF2hibaGuyGiatqkKUxCK4oiaVibVEF2UrtgM8leO6p3b2Z3LG8tgU4c76nw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFpxaKDtwz1juW5zY2VgaX9cco9TCibCmrhM0iajNtbhtG5LibRNbdDeiagQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFwcYryabelyTkrvTXCSj30gsXu4dBuDKz2ibicoZssKzTqicCTX3ejhBqA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBF1C2XtHtBevJSAm9iaa9bCaGm3PxhHAtRaxhBHY2VibibvgPCxk37GnAsg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFhibTEsWGuuUDg2wHT85gkSYkxVvsUWp1jhylyib20NeEPIfHL6kkLttw/640?wx_fmt=png&from=appmsg)
- 。![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFRLFfwK71cYxVjR91yh5jDyicNOJnBM6oMibrPjBu5NV8DgNL7D97iaxvA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFFnNdHrgGb5zePg4U58vLMIWJlsE5ROkm9gcMdDFicqwwmLsQyIludMQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFX5QZs3Y3aibwqWG3XAc0UOpGhC1qqDbuOpQ3Wibvfic9KLbu3jxG0stlw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFnHhnpXMzho7Y0zOvurr3w6gQiayM3JibpHTx3HHFVv90CibbibLY5Pe6HA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFRpGia1LW3lrB893zRl9yyscJ8Tfb3HVZGuRAVKWpNcVkO8icfKkWWWFw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFWDI8x8LEzBAN4NGKPBHuZhEytus7BJvHD8MzrAicvl5epnibnFeOkpnA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFLjAklDYZEH5Zuujfuzkslr4JEQwxzMKM60xuC1tbQMnWWGWRz801xg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBF9VlGGSKOibFniaNUqnxAAl66zjr2viaFnPBWEiajLcKXcdbv21S6UPRHicA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFbOmfIZhicUTD4jarTZCyRW1U9Udt4icoiaAmHBxx1NNCBcaeNR8Se8wKQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFjj7297v8rDiaFfkLnvhl13ibrVrjGBVLDj6AeuCtianiaXZoACNiaVlB1rA/640?wx_fmt=png&from=appmsg)
- SRAM绑定昂贵的前沿逻辑节点（N3/N2），其晶圆价格随节点演进指数级上升。而HBM使用专为密度调优的1a/1b/1c内存节点。N3E下1GB SRAM需要约215 mm2芯片面积，按3nm逻辑晶圆保守成本40美元/mm2计算，硬件成本高达8600美元。而HBM3e每Die密度高（200 Mb/mm2），同等容量下HBM仍比SRAM便宜100-200倍。
- ![Image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8L9D6gr6oOQia3LicjOpHiagNul6drqHZzoBkcu0ZicPe9xfo2RSibzZU7FqBlfXnPz4Y96SRrCmu84lQ/640?wx_fmt=jpeg&from=appmsg&watermark=1&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=0)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFzJxcwvoko0ljmvv835kKdldlgJJf1u0EHMNSTRKvgaMu0kXOzWXtKw/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFhSKBhqdOwZvARGlCoYEyWz82tibCQIr6pWLoOybOEf9msAMF28Aiakhw/640?wx_fmt=png&from=appmsg)  
- 典型的SRAM单元采用六晶体管（6T）结构，如下图所示。该结构包含一个由四个晶体管构成的交叉耦合CMOS反相器（称为“双稳态锁存器”），用于维持位状态；此外还有两个NMOS访问晶体管，负责单元的读写操作。这种6T SRAM结构布置在2×2网格中，通过在行与列上施加特定电压来控制状态。访问晶体管的栅极连接至列线（即位线BL、BL'），同时也受行线（即字线WL）的控制。![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBF2hibaGuyGiatqkKUxCK4oiaVibVEF2UrtgM8leO6p3b2Z3LG8tgU4c76nw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFpxaKDtwz1juW5zY2VgaX9cco9TCibCmrhM0iajNtbhtG5LibRNbdDeiagQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFwcYryabelyTkrvTXCSj30gsXu4dBuDKz2ibicoZssKzTqicCTX3ejhBqA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBF1C2XtHtBevJSAm9iaa9bCaGm3PxhHAtRaxhBHY2VibibvgPCxk37GnAsg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFhibTEsWGuuUDg2wHT85gkSYkxVvsUWp1jhylyib20NeEPIfHL6kkLttw/640?wx_fmt=png&from=appmsg)
- 。![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFRLFfwK71cYxVjR91yh5jDyicNOJnBM6oMibrPjBu5NV8DgNL7D97iaxvA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFFnNdHrgGb5zePg4U58vLMIWJlsE5ROkm9gcMdDFicqwwmLsQyIludMQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFX5QZs3Y3aibwqWG3XAc0UOpGhC1qqDbuOpQ3Wibvfic9KLbu3jxG0stlw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFnHhnpXMzho7Y0zOvurr3w6gQiayM3JibpHTx3HHFVv90CibbibLY5Pe6HA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFRpGia1LW3lrB893zRl9yyscJ8Tfb3HVZGuRAVKWpNcVkO8icfKkWWWFw/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFWDI8x8LEzBAN4NGKPBHuZhEytus7BJvHD8MzrAicvl5epnibnFeOkpnA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFLjAklDYZEH5Zuujfuzkslr4JEQwxzMKM60xuC1tbQMnWWGWRz801xg/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBF9VlGGSKOibFniaNUqnxAAl66zjr2viaFnPBWEiajLcKXcdbv21S6UPRHicA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFbOmfIZhicUTD4jarTZCyRW1U9Udt4icoiaAmHBxx1NNCBcaeNR8Se8wKQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p91CSrIx5y0YBPpKpDRicFBFjj7297v8rDiaFfkLnvhl13ibrVrjGBVLDj6AeuCtianiaXZoACNiaVlB1rA/640?wx_fmt=png&from=appmsg)
- SRAM绑定昂贵的前沿逻辑节点（N3/N2），其晶圆价格随节点演进指数级上升。而HBM使用专为密度调优的1a/1b/1c内存节点。N3E下1GB SRAM需要约215 mm2芯片面积，按3nm逻辑晶圆保守成本40美元/mm2计算，硬件成本高达8600美元。而HBM3e每Die密度高（200 Mb/mm2），同等容量下HBM仍比SRAM便宜100-200倍。
- ![Image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p8L9D6gr6oOQia3LicjOpHiagNul6drqHZzoBkcu0ZicPe9xfo2RSibzZU7FqBlfXnPz4Y96SRrCmu84lQ/640?wx_fmt=jpeg&from=appmsg&watermark=1&wxfrom=5&wx_lazy=1&tp=webp#imgIndex=0)
