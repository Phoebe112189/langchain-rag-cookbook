# 删除报告：_论文_DAOS在HPC中的应用_存储性能分析与优化.md
- 源文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_论文_DAOS在HPC中的应用_存储性能分析与优化.md
- 报告文件: /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents/微信公众号md/维护清单/微信.rar 15-01-19-813/Andy730240101原创/_clean_reports/report__DAOS_HPC__ad045151.md

## 统计
- 原始行数: 141
- 正则后行数: 74
- 最终行数: 74
- 正则删除行数(估算): 30
- LLM二次删除行数: 0
- 最终删除行数(估算): 30
- LLM开关: 关闭

## 正则阶段删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9YVic5P2MDZkmw3IkGnsu6F6RPtXpoticK1qvUFt0ydpk1ib3YPgTHicbdXhOXXicKafUXJNaIoEGTedQ/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9YVic5P2MDZkmw3IkGnsu6FOlHoGPh8EaClIz2J80YEjOc8zHyBSSWA6FBzpCbia1kaniahNYfFwzHA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9YVic5P2MDZkmw3IkGnsu6FsSqYoibVXaB40oPxbPL4WjicPbSVPLjnEVoib9r4SqwVahrmAosPZYdGQ/640?wx_fmt=png&from=appmsg)**图1**：IOR测试结果（每进程一个文件）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9YVic5P2MDZkmw3IkGnsu6Fx8C9DBkZSpQ1cStIxNZszPrLNquG81wBePAibZmK44htpmga4iaHZUUQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9YVic5P2MDZkmw3IkGnsu6F2yOGZMTuAvcX9LlS5eQFJNvSLqtztNLG0AJhCbRicbLNaBib4TIAfvGg/640?wx_fmt=png&from=appmsg)**图2**：IOR测试结果（共享文件）
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=jpeg&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1)
- **参考文献**
- *   \[1\] G. Lockwood, ”What’s so bad about POSIX I/O?”. The Next Platform 2017. https://www.nextplatform.com/2017/09/11/whats-bad-posix-io/
- *   \[2\] Z. Liang, J. Lombardi, M. Chaarawi, M. Hennecke, ”DAOS: A ScaleOut High Performance Storage Stack for Storage Class Memory” In: Panda, D. (eds) Supercomputing Frontiers. SCFA 2020. Lecture Notes in Computer Science(), vol 12082. Springer, Cham. DOI:10.1007/9783-030-48842-0 3.
- *   \[3\] J. Kunkel, J. Ben, J. Lofstead, G. Markomanolis, ”Establishing the IO500 Benchmark”, White Paper, 2016
- *   \[4\] K. Jeong, C. Duffy, J. -S. Kim and J. Lee, ”Optimizing theCeph Distributed File System for High Performance Computing” 2019 27th Euromicro International Conference on Parallel, Distributed and Network-Based Processing (PDP), 2019, pp. 446-451, DOI:10.1109/EMPDP.2019.8671563.
- *   \[5\] S. Narasimhamurthy, N. Danilov, S. Wu, G. Umanesan, S. Chien, S. Rivas-Gomez, I. Peng, E. Laure, S. Witt, D. Pleiter, and S. Markidis. ”The SAGE project: a storage centric approach for exascale computing: invited paper”. In Proceedings of the 15th ACM International Conference on Computing Frontiers (CF ’18). Association for Computing Machinery, New York, NY, USA, 287–292. DOI:10.1145/3203217.3205341.
- *   \[6\] A. Dilger, D. Hildebrand, J. Kunkel, J. Lofstead, and G. Markomanolis, ”IO500 10 node list Supercomputing 2022”, November 2022. https://io500.org/list/sc22/ten?sort=io500 md&direction=desc
- *   \[7\] S. Smart, T. Quintino, and B. Raoult ”A Scalable Object Store for Meteorological and Climate Data”. In Proceedings of the Platform for Advanced Scientific Computing Conference (PASC ’17). Association for Computing Machinery, New York, NY, USA, Article 13, 1–8. DOI:10.1145/3093172.3093238.
- *   \[8\] S. Smart, T. Quintino, and B. Raoult. ”A High-Performance Distributed Object-Store for Exascale Numerical Weather Prediction and Climate”.In Proceedings of the Platform for Advanced Scientific Computing Conference (PASC ’19). Association for Computing Machinery, New York, NY, USA, Article 16, 1–11. DOI:10.1145/3324989.3325726.
- *   \[9\] Vef, MA., Moti, N., Suß, T. et al. ”GekkoFS — A Temporary Burst¨ Buffer File System for HPC Applications”. J. Comput. Sci. Technol. 35, 72–91 (2020). DOI:10.1007/s11390-020-9797-6.
- *   \[10\] O. Tatebe, K. Obata, K. Hiraga, and H. Ohtsuji. 2022. ”CHFS: Parallel Consistent Hashing File System for Node-local Persistent Memory”. In International Conference on High Performance Computing in AsiaPacific Region (HPCAsia2022). Association for Computing Machinery, New York, NY, USA, 115–124. DOI:10.1145/3492805.3492807.
- *   \[11\] A. Miranda, A. Jackson, T. Tocci, I. Panourgias and R. Nou, ”NORNS: Extending Slurm to Support Data-Driven Workflows through Asynchronous Data Staging” 2019 IEEE International Conference on Cluster Computing (CLUSTER), pp. 1-12,DOI:10.1109/CLUSTER.2019.8891014.
- *   \[12\] N. Manubens, S. Smart, T. Quintino and A. Jackson, ”Performance Comparison of DAOS and Lustre for Object Data Storage Approaches”, 2022 IEEE/ACM International Parallel Data Systems Workshop (PDSW).DOI:10.1109/PDSW56643.2022.00007.
- *   \[13\] ”DAOS Architecture”, 2023.https://docs.daos.io/latest/overview/architecture
- *   \[14\] ”HPC IO Benchmark Repository”, 2022, GitHub repository. https://github.com/hpc/ior
- *   \[15\] N. Manubens, A. Jackson, T. Quintino, S. Smart and E. Danovaro, ”DAOS weather field I/O tests”, 2023, GitHub repository ecmwfprojects/daos-tests (0.1.1). DOI:10.5281/zenodo.7559332.
- *   \[16\] ”NEXTGenIO User Guide and Applications”, 2023.https://ngioproject.github.io/nextgenio-docs/html/index.html
- *   \[17\] ”benchio”,2023,https://github.com/adrianjhpc/benchio \[18\] Weil, S., Brandt, S., Miller, E., Long, D. & Maltzahn, C. Ceph: A Scalable, High-Performance Distributed File System. 7th USENIX Symposium On Operating Systems Design And Implementation (OSDI 06). (2006,11), https://www.usenix.org/conference/osdi-06/cephscalable-high-performance-distributed-file-system
- *   \[19\] https://www.ornl.gov/news/frontier-supercomputer-debuts-worldsfastest-breaking-exascale-barrier
- *   \[20\] N. Manubens, T. Quintino, S. D. Smart, E. Danovaro and A. Jackson, ”DAOS as HPC Storage: a View From Numerical Weather Prediction,” 2023 IEEE International Parallel and Distributed Processing Symposium (IPDPS), St. Petersburg, FL, USA, 2023, pp. 1029-1040, doi: 10.1109/IPDPS54959.2023.00106.
- *   \[21\] Kordenbrock, Todd, Templet, Gary, Ulmer, Craig, and Widener, Patrick. Viability of S3 Object Storage for the ASC Program at Sandia. United States: N. p., 2022. Web. doi:10.2172/1895203.
- [阅读原文](javascript:;)

## LLM二次删除内容
无

## 最终删除内容（估算）
- ![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9YVic5P2MDZkmw3IkGnsu6F6RPtXpoticK1qvUFt0ydpk1ib3YPgTHicbdXhOXXicKafUXJNaIoEGTedQ/0?wx_fmt=jpeg)
- 原创 常华Andy 常华Andy [Andy730](javascript:void\(0\);)
- 在小说阅读器中沉浸阅读
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9YVic5P2MDZkmw3IkGnsu6FOlHoGPh8EaClIz2J80YEjOc8zHyBSSWA6FBzpCbia1kaniahNYfFwzHA/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9YVic5P2MDZkmw3IkGnsu6FsSqYoibVXaB40oPxbPL4WjicPbSVPLjnEVoib9r4SqwVahrmAosPZYdGQ/640?wx_fmt=png&from=appmsg)**图1**：IOR测试结果（每进程一个文件）
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9YVic5P2MDZkmw3IkGnsu6Fx8C9DBkZSpQ1cStIxNZszPrLNquG81wBePAibZmK44htpmga4iaHZUUQ/640?wx_fmt=png&from=appmsg)
- ![](https://mmbiz.qpic.cn/mmbiz_png/HUEhIB7p0p9YVic5P2MDZkmw3IkGnsu6F2yOGZMTuAvcX9LlS5eQFJNvSLqtztNLG0AJhCbRicbLNaBib4TIAfvGg/640?wx_fmt=png&from=appmsg)**图2**：IOR测试结果（共享文件）
- ![](https://mmbiz.qpic.cn/mmbiz_jpg/HUEhIB7p0p9AWsRxwJVhuIoCWC7JMS181ww4jXeuRTOxo89IlQF5FX9Y5TX6kq6GroqoPuFbO8NcSO7M3OldRw/640?wx_fmt=jpeg&from=appmsg&wxfrom=5&wx_lazy=1&wx_co=1)
- **参考文献**
- *   \[1\] G. Lockwood, ”What’s so bad about POSIX I/O?”. The Next Platform 2017. https://www.nextplatform.com/2017/09/11/whats-bad-posix-io/
- *   \[2\] Z. Liang, J. Lombardi, M. Chaarawi, M. Hennecke, ”DAOS: A ScaleOut High Performance Storage Stack for Storage Class Memory” In: Panda, D. (eds) Supercomputing Frontiers. SCFA 2020. Lecture Notes in Computer Science(), vol 12082. Springer, Cham. DOI:10.1007/9783-030-48842-0 3.
- *   \[3\] J. Kunkel, J. Ben, J. Lofstead, G. Markomanolis, ”Establishing the IO500 Benchmark”, White Paper, 2016
- *   \[4\] K. Jeong, C. Duffy, J. -S. Kim and J. Lee, ”Optimizing theCeph Distributed File System for High Performance Computing” 2019 27th Euromicro International Conference on Parallel, Distributed and Network-Based Processing (PDP), 2019, pp. 446-451, DOI:10.1109/EMPDP.2019.8671563.
- *   \[5\] S. Narasimhamurthy, N. Danilov, S. Wu, G. Umanesan, S. Chien, S. Rivas-Gomez, I. Peng, E. Laure, S. Witt, D. Pleiter, and S. Markidis. ”The SAGE project: a storage centric approach for exascale computing: invited paper”. In Proceedings of the 15th ACM International Conference on Computing Frontiers (CF ’18). Association for Computing Machinery, New York, NY, USA, 287–292. DOI:10.1145/3203217.3205341.
- *   \[6\] A. Dilger, D. Hildebrand, J. Kunkel, J. Lofstead, and G. Markomanolis, ”IO500 10 node list Supercomputing 2022”, November 2022. https://io500.org/list/sc22/ten?sort=io500 md&direction=desc
- *   \[7\] S. Smart, T. Quintino, and B. Raoult ”A Scalable Object Store for Meteorological and Climate Data”. In Proceedings of the Platform for Advanced Scientific Computing Conference (PASC ’17). Association for Computing Machinery, New York, NY, USA, Article 13, 1–8. DOI:10.1145/3093172.3093238.
- *   \[8\] S. Smart, T. Quintino, and B. Raoult. ”A High-Performance Distributed Object-Store for Exascale Numerical Weather Prediction and Climate”.In Proceedings of the Platform for Advanced Scientific Computing Conference (PASC ’19). Association for Computing Machinery, New York, NY, USA, Article 16, 1–11. DOI:10.1145/3324989.3325726.
- *   \[9\] Vef, MA., Moti, N., Suß, T. et al. ”GekkoFS — A Temporary Burst¨ Buffer File System for HPC Applications”. J. Comput. Sci. Technol. 35, 72–91 (2020). DOI:10.1007/s11390-020-9797-6.
- *   \[10\] O. Tatebe, K. Obata, K. Hiraga, and H. Ohtsuji. 2022. ”CHFS: Parallel Consistent Hashing File System for Node-local Persistent Memory”. In International Conference on High Performance Computing in AsiaPacific Region (HPCAsia2022). Association for Computing Machinery, New York, NY, USA, 115–124. DOI:10.1145/3492805.3492807.
- *   \[11\] A. Miranda, A. Jackson, T. Tocci, I. Panourgias and R. Nou, ”NORNS: Extending Slurm to Support Data-Driven Workflows through Asynchronous Data Staging” 2019 IEEE International Conference on Cluster Computing (CLUSTER), pp. 1-12,DOI:10.1109/CLUSTER.2019.8891014.
- *   \[12\] N. Manubens, S. Smart, T. Quintino and A. Jackson, ”Performance Comparison of DAOS and Lustre for Object Data Storage Approaches”, 2022 IEEE/ACM International Parallel Data Systems Workshop (PDSW).DOI:10.1109/PDSW56643.2022.00007.
- *   \[13\] ”DAOS Architecture”, 2023.https://docs.daos.io/latest/overview/architecture
- *   \[14\] ”HPC IO Benchmark Repository”, 2022, GitHub repository. https://github.com/hpc/ior
- *   \[15\] N. Manubens, A. Jackson, T. Quintino, S. Smart and E. Danovaro, ”DAOS weather field I/O tests”, 2023, GitHub repository ecmwfprojects/daos-tests (0.1.1). DOI:10.5281/zenodo.7559332.
- *   \[16\] ”NEXTGenIO User Guide and Applications”, 2023.https://ngioproject.github.io/nextgenio-docs/html/index.html
- *   \[17\] ”benchio”,2023,https://github.com/adrianjhpc/benchio \[18\] Weil, S., Brandt, S., Miller, E., Long, D. & Maltzahn, C. Ceph: A Scalable, High-Performance Distributed File System. 7th USENIX Symposium On Operating Systems Design And Implementation (OSDI 06). (2006,11), https://www.usenix.org/conference/osdi-06/cephscalable-high-performance-distributed-file-system
- *   \[19\] https://www.ornl.gov/news/frontier-supercomputer-debuts-worldsfastest-breaking-exascale-barrier
- *   \[20\] N. Manubens, T. Quintino, S. D. Smart, E. Danovaro and A. Jackson, ”DAOS as HPC Storage: a View From Numerical Weather Prediction,” 2023 IEEE International Parallel and Distributed Processing Symposium (IPDPS), St. Petersburg, FL, USA, 2023, pp. 1029-1040, doi: 10.1109/IPDPS54959.2023.00106.
- *   \[21\] Kordenbrock, Todd, Templet, Gary, Ulmer, Craig, and Widener, Patrick. Viability of S3 Object Storage for the ASC Program at Sandia. United States: N. p., 2022. Web. doi:10.2172/1895203.
- [阅读原文](javascript:;)
