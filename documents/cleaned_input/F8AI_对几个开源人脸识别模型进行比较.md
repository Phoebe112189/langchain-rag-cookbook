---
eid: 21b54f84d394
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:07'
---

![cover_image](https://mmbiz.qlogo.cn/mmbiz_jpg/XIF3DGOewhJWYopVnsicofw9X4gPFlB4Rx5mDAmiaLdLIRXUJ4NPyz6xAmQVbSvmJ9GIP6uZDiccPicKHwbGv9mVlg/0?wx_fmt=jpeg)

对几个开源人脸识别模型进行比较
===============

原创 jack139 jack139 [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

  

---

#### 算法

1.  face-recognition: https://github.com/ageitgey/face\_recognition 
    
2.  vggface:  https://github.com/rcmalli/keras-vggface 
    
3.  face.evoLVe:  https://github.com/ZhaoJ9014/face.evoLVe.PyTorch 
    
4.  双模型并行识别（sennet50 + IR152）
    
5.  合并特征值（sennet50 + IR152）
    

#### 训练

`python3 src/train.py <algorithm> <train_data_dir> [model_name]`

> <algorithm> 参数：rec, vgg, evo, plus

#### 识别

`python3 src/predict.py <algorithm> <model_name> <test dir or file>`

#### 评估

单模型

`python3 src/evaluate.py <algorithm> <model_name> <test dir>`

双模型并行

`python3 src/evaluate2.py <test dir>`

1.  数据来源：
    
    西方人脸: https://github.com/ZhaoJ9014/face.evoLVe.PyTorch#Data-Zoo 
    
    东方人脸: https://github.com/X-zhangyang/Real-World-Masked-Face-Dataset
    
2.  方法：
    
    从两个人脸库中各选50个人，每人取20张可定位到人脸的照片，10张用于训练，10张用于识别测试。
    
    > 下载数据集：https://github.com/jack139/face-evaluate/releases/download/image-data/image-data.tar.gz
    
3.  结果讨论：
    
    算法模型 （数据集）
    
    最佳分数结果准确率
    
    非最佳分数结果准确率
    
    face-recognition（西方人）
    
    0.971
    
    0.971
    
    face-recognition（东方人）
    
    0.847
    
    0.882
    
    vggface-vgg16（西方人）
    
    0.875
    
    0.900
    
    vggface-vgg16（东方人）
    
    0.690
    
    0.751
    
    vggface-senet50（西方人）
    
    0.916
    
    0.916
    
    vggface-senet50（东方人）
    
    0.931
    
    0.941
    
    vggface-resnet50（西方人）
    
    0.800
    
    0.800
    
    vggface-resnet50（东方人）
    
    0.808
    
    0.818
    
    face.evoLVe-IR50-asia（西方人）
    
    0.902
    
    0.925
    
    face.evoLVe-IR50-asia（东方人）
    
    0.759
    
    0.816
    
    face.evoLVe-IR50-ms1m（西方人）
    
    0.941
    
    0.951
    
    face.evoLVe-IR50-ms1m（东方人）
    
    0.802
    
    0.825
    
    face.evoLVe-IR152（西方人）
    
    0.965
    
    0.967
    
    face.evoLVe-IR152（东方人）
    
    0.904
    
    0.927
    
    senet50 + IR152算法并行（西方人）
    
    0.975
    
    0.976
    
    senet50 + IR152算法并行（东方人）
    
    0.955
    
    0.957
    
    senet50 + IR152特征合并（西方人）
    
    0.939
    
    0.939
    
    senet50 + IR152特征合并（东方人）
    
    0.910
    
    0.912
    
    (1) face-recognition模型的识别准确率，对西方人比东方人要高；
    
    (2) vgg16模型识别准确率较低，尤其对东方人；
    
    (3) senet50和resnet50识别过程中，对出现多个匹配结果情形(multi)，对西方人脸基本未出现，东方人脸大概率出现多个结果，说明模型对东方人特征提取差异不够显著；
    
    (4) 从目前结果观察，senet50模型和IR152模型比较适合东方人脸识别，但要处理好多结果返回和非最佳结果返回；
    
    (5)算法并行识别可以提升准确率，特征值合并不能提升准确率。
    
4.  详细结果：
    
    请见:  https://github.com/jack139/face-evaluate