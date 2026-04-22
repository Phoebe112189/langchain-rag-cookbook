---
eid: 5b4fd079fb70
is_stale: false
matched_chains: []
priority: 5
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:23'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhL28N5VTVCvVkbL3IPDicdWoqNLFlSrDnkCWRKOTvwDQDqERaWbLwMibaiaN5oSjkt8mLDPR5uBkAcPw/0?wx_fmt=jpeg)

提升稳定性：修复行置换下的 XGBoost 不稳定性
==========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhL28N5VTVCvVkbL3IPDicdWo44XBxrB9pLz3crp75XSNSuN6CSmwTMALKR3fWZszx9yF63PoeqbsgQ/640?wx_fmt=png&from=appmsg)

打乱你的训练数据，XGBoost 可能会给你一个不同的模型。即使你保留特征、超参数和`random_state`固定值。这种行为违背了大多数从业者的合理预期：模型应该对行排列保持不变。并且可能导致静默漂移、不稳定的测试和虚假警报。

然而，这并不是一个实现上的怪癖。它反映了速度和确定性之间的权衡。

### 影响

在一些模拟数据上，我们对同一份数据运行了 15 次 XGBoost，但在每次拟合之前都对行进行了打乱。即使使用相同的种子，它仍然产生了不同的预测。两次运行之间的平均样本外预测 RMSE 约为 3 个百分点。

### 根本原因

**直方图分箱**才是真正的罪魁祸首——特别是XGBoost 使用多线程训练时使用的_并行_`tree_method='hist'`分位数草图。当一个线程构建直方图时，分箱的切点是确定性的，并且行序稳定。使用多线程时，每个工作线程都会绘制一组行。当这些草图合并时，最终的分箱取决于这些行的形成方式，因此取决于行序。

启用行子采样 ( `subsample < 1`) 会使情况变得更糟：对行进行混洗现在会改变_哪些_示例参与每一轮提升**，以及**它们的值如何被分箱。即使使用`random_state`固定值，RNG 也会以不同的顺序推进，因为它会以不同的顺序遍历行。

列子采样（`colsample_bytree < 1`）增加了一个较小的二阶噪声源：随机特征子集在每次运行中可能会有所不同，从而推动分割选择——即使是固定的`random_state`。

### 解决方案

1.  **强制确定性**。
    
      
    最简单的解决方案是消除根本原因。设置`tree_method='exact'`为完全避免直方图分箱，设置`subsample=1`和`colsample_bytree=1`关闭采样，并使用固定的`random_state`
    

    params = {    'tree_method': 'exact',      # Skip histogram approximation    'subsample': 1.0,            # Use all rows    'colsample_bytree': 1.0,     # Use all features    'random_state': 42           # Fix random seed}

通过这种设置，我们确认对训练行进行打乱可以在重新训练时产生相同的预测。

1.  **拥抱受控随机性。**如果您愿意容忍速度方面的细微差异，请使用`tree_method='hist'`一些随机拟合（简单集成）的平均预测值。您可能还希望跟踪不同再训练过程中的预测方差作为质量指标，并对预期方差设定明确的预期。
2.  **切换算法**。对于默认寻求稳定训练的从业者，可以考虑以下替代方案：

*   **CatBoost**，采用有序提升，开箱即用，具有确定性
*   **LightGBM**带有`deterministic=True`
    
     **和** `force_row_wise=True`（分类特征所需）
    

### 结论

这并非 bug，而是刻意为之的工程选择。XGBoost 牺牲了精确的可重复性，换取了使其在实际数据集上实用的速度。但这种权衡会影响可重复性、可调试性和合规性。

更多信息： https: //github.com/finite-sample/stableboost

### **后记**

XGBoost 并非孤例。许多其他监督算法在典型使用情况下也表现出行序敏感性：

*   **随机森林**：引导样本或数据分片可能取决于行位置
*   **基于 SGD 的模型**（例如神经网络、小批量逻辑回归）：不同顺序 → 不同批次 → 不同路径
*   **坐标下降**（例如，随机套索）：排序会影响收敛和解决方案

pps 最流行的无监督算法 - k-means、DBSCAN（在参数/数据组合留下模糊边界点的区域，通常具有较小的 eps 或较大的 min\_samples）、高斯混合模型、t-SNE、自动编码器等 - 是不稳定的。

  

 Gaurav