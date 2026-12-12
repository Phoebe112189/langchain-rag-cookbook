---
eid: 5f966e685bb9
is_stale: false
matched_chains:
- core:CUDA
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:08'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJwt3BiacBQGMmoPDeyQR44CrL3qyBQI9vIRROxeKQHnhWLIZXq8fVDVB8Ohebg2QMWXdibvqWI64ZQ/0?wx_fmt=jpeg)

gpt-oss-120b 仅需 8GB VRAM 即可运行出色！
================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

事情是这样的，专家层在 CPU 上运行得非常好（~17T/s25T/s（14900K 上为 25T/s），您可以使用这个新的 llama-cpp 选项强制执行：--cpu-moe。

您可以将注意力层卸载到 GPU（需要大约 5 到 8GB 的 VRAM）以实现快速预填充。

*   序列的 KV 缓存
*   注意力权重和激活
*   路由表
*   LayerNorms 和其他“非专家”参数
    
      
    

GPU 上没有驻留巨大的 MLP 权重，因此内存使用率保持在较低水平。

对于 120B 型号来说，这套系统性能惊人！即使是 3060Ti 这样的配置也足够出色！最好是支持 BF16 的 GPU（RTX3000+），因为除了 MOE 层（mxfp4）之外，所有层都支持 BF16。

64GB 的系统内存是最低要求，96GB 是理想的选择。（Linux 使用 mmap，因此即使整个模型无法装入内存，也会将“热门”专家保留在内存中）

> 提示评估时间 = 28044.75 毫秒 / 3440 个令牌（每个令牌 8.15 毫秒，每秒 122.66 个令牌）
> 
> 评估时间 = 5433.28 毫秒 / 98 个令牌（每个令牌 55.44 毫秒，每秒 18.04 个令牌）

使用 5GB 的 vram！

说实话，我认为这是这款 120B 型号最大的优势。对于 GPU 性能较差的用户来说，这款型号的运行速度似乎非常快。你可以在 3060Ti 上实现这一点，而且 64GB 的系统内存也很便宜。

编辑：使用此最新 PR：https://github.com/ggml-org/llama.cpp/pull/15157

    ~/build/llama.cpp/build-cuda/bin/llama-server \    -m $LLAMA_MODEL_DIR/gpt-oss-120b-mxfp4-00001-of-00003.gguf \    --n-cpu-moe 36 \    #this model has 36 MOE blocks. So cpu-moe 36 means all moe are running on the CPU. You can adjust this to move some MOE to the GPU, but it doesn't even make things that much faster.    --n-gpu-layers 999 \   #everything else on the GPU, about 8GB    -c 0 -fa \   #max context (128k), flash attention    --jinja --reasoning-format none \    --host 0.0.0.0 --port 8502 --api-key "dummy" \prompt eval time =   94593.62 ms / 12717 tokens (    7.44 ms per token,   134.44 tokens per second)       eval time =   76741.17 ms /  1966 tokens (   39.03 ms per token,    25.62 tokens per second)

仅使用 8GB VRAM 即可达到 25T/s 以上！

与在 GPU 上运行 8 个 MOE 层相比（总共使用约 22GB VRAM）：

    ~/build/llama.cpp/build-cuda/bin/llama-server \    -m $LLAMA_MODEL_DIR/gpt-oss-120b-mxfp4-00001-of-00003.gguf \    --n-cpu-moe 28 \    --n-gpu-layers 999 \    -c 0 -fa \    --jinja --reasoning-format none \    --host 0.0.0.0 --port 8502 --api-key "dummy" \prompt eval time =   78003.66 ms / 12715 tokens (    6.13 ms per token,   163.01 tokens per second)       eval time =   70376.61 ms /  2169 tokens (   32.45 ms per token,    30.82 tokens per second)

说实话，这款 120B 架构非常适合在家用消费级硬件上运行。有人在设计这一切时确实运用了一些巧妙的思路！

https://old.reddit.com/r/LocalLLaMA/comments/1mke7ef/120b\_runs\_awesome\_on\_just\_8gb\_vram/

![OpenAI gpt-oss-120b | Open Source LLM](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJwt3BiacBQGMmoPDeyQR44CrVBhPkasicQpuKamY3Ijh7o1yvfOxaMb7EAbeGKwTugZ4dEOwVf2gVQ/640?wx_fmt=jpeg&from=appmsg)