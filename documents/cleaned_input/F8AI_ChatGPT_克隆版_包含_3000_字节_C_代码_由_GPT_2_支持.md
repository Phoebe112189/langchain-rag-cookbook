---
eid: ed0b64fddf02
is_stale: false
matched_chains:
- pcb:EMC
- asic:TPU
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:13'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPEdA9ciazgDwnhtXCEq6kL8J3drQ0y0iaSoAHATD9GrAn7uU9Kw7TbICQ/0?wx_fmt=jpeg)

ChatGPT 克隆版，包含 3000 字节 C 代码，由 GPT-2 支持
======================================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

该程序是 GPT-2 的无依赖实现。它从原始 TensorFlow 文件中加载权重矩阵和 BPE 文件，使用简单的字节对编码器对输入进行标记，使用矩阵数学运算实现基本的线性代数包，定义转换器架构，执行转换器推理，并使用 BPE 解码器对输出进行反标记。全部用大约 3000 字节的 C 语言编写。

它经过了足够有效的优化，因此 GPT-2 Small 在任何现代机器上每次回复只需几秒钟。为此，我实现了 KV 缓存和高效的矩阵乘法算法，并具有可选的 OMP 并行性。

然后，您可以使用它来创建类似 Chat GPT 的东西——只要您不关心输出的质量。（客观地说，它的输出实际上非常糟糕……但它确实可以运行。）有一些怪癖（尤其是处理 UTF-8 字符时），并且在长上下文长度下运行 XL 尺寸模型可能需要大约 100GB 的 RAM。但如果您只是使用 GPT2-Small 输入 ASCII，它应该可以在任何地方运行。

我已将代码上传至 GitHub，因此请随意尝试并在那里使用它。

该程序由以下主要块组成（将鼠标悬停在每个块上可查看相应的代码）：基本矩阵数学库（700 字节） 快速矩阵乘法（300字节） 神经网络层（300 字节） Transformer 模型（600 字节） 字节对编码（400字节） 输入/输出（200 字节） 重量加载（300字节） 字节对编码加载（300字节）

#include<stdio.h>

#include<stdlib.h>

#include<string.h>

#include<math.h>

int U,C,K,c,d,S,zz;char\*bpe;typedef struct{float\*i;int j,k;} A;void\*E,\*n;A\*f;FILE\*fp;

#define N(i,j)for(int i\=0; i<j; i++)

A o(int j,int k,int i){float\*a\=E;E+=S=4\*j\*k;memset(a,0,S\*i);A R\={ a,j,k} ;return R;}

#define I(R,B)A R(A a,float k){ N(i,a.j\*a.k){ float b\=a.i\[i\]; a.i\[i\]=B; } return a; }

I(l,b/k)I(q,b+k)I(u,1./sqrt(b))I(z,exp(b))I(r,a.i\[(i/a.k)\*a.k\])I(P,(i/k<i%(int)k)?0:exp(b/8))I(Q,b/2\*(1+tanh(.7978845\*(b+.044715\*b\*b\*b))))

#define F(R,B)A R(A a,A b){ N(i,a.j\*a.k){ a.i\[i\]=a.i\[i\]B b.i\[i\]; } return a; }

F(V,+)F(v,\*)F(H,/)F(at,+b.i\[i%a.k\];)F(mt,\*b.i\[i%a.k\];)A X(A a){A R\=o(a.j,a.k,1);N(i,a.j\*a.k)R.i\[(i/a.k)\*a.k\]+=a.i\[i\];r(R,0);return R;}A p(A a){A R\=o(a.k,a.j,1);N(i,a.j\*a.k)R.i\[i%a.k\*a.j+i/a.k\]=a.i\[i\];return R;}

A g(A a,A b){A R\=o(a.j,b.j,!c);{for(int i\=c;i<d;i++){for(int j\=0;j<b.j;j+=4){for(int k\=0;k<a.k;k+=4){N(k2,4)N(j2,4)R.i\[i\*b.j+j+j2\]+=a.i\[i\*a.k+k+k2\]\*b.i\[(j+j2)\*b.k+k+k2\];}}}}return

V(o(R.j,R.k,1),R);}A J(A a,int b,int j,int k){A R\={ a.i+b\*j,j,k} ;return R;}A s(A a,int i){A b\=V(a,l(X(a),-a.k));A k\=l(X(v(V(o(b.j,b.k,1),b),b)),b.k-1);A R\=at(mt(v(V(o(b.j,b.k,1),b),u(q(k,1e-5),0)),f\[i+1\]),f\[i\]);return R;}

#define G(a,i)at(g(a,f\[i+1\]),f\[i\])

A m(int j,int k){j+=!j;k+=!k;A a\=o(j,k,1);fread(a.i,S,1,fp);return p(a);}

int t;int Y(char\*R){if(!\*R)return 0;int B\=1e9,r;N(i,5e4){if(bpe\[999\*i\]&&strncmp(bpe+999\*i,R,S=strlen(bpe+999\*i))==0){int k\=Y(R+S)+i+1e7;if(k<B){B=k;r=i;}}}t=r;return B;}int \*w(char\*q,int\*B){char R\[1000\];int i\=0;while(q\[i\]){int j\=i++;while(47<q\[i\]&&q\[i\]<58||64<q\[i\]){fflush(stdout);i++;}strcpy(R,q+j);R\[i-j\]=0;fflush(stdout);int k\=0;while(R\[k\]){Y(R+k);char\*M\=bpe+t\*999;k+=strlen(M);\*B++=t;}}return B;}

int main(int S,char\*\*D){S=D\[1\]\[5\]+3\*D\[1\]\[7\]+3&3;K=12+4\*S+(S>2);U=K\*64;C=12\*S+12;zz=atoi(D\[4\]);E=malloc(2LL\*U\*U\*C\*zz);

bpe=malloc(1e9);fp=fopen(D\[2\],"r");unsigned char a\[S=999\],b\[S\];N(i,5e4){int k\=i\*S;if(i<93){bpe\[k\]=i+33;bpe\[k+1\]=0;} else if(i>254){fscanf(fp,"%s %s",a,b);strcat((char\*)a,(char\*)b);int j\=0;N(i,a\[i\])bpe\[k+j++\]=a\[i\]^196?a\[i\]:a\[++i\]-128;bpe\[k+j++\]=0;} else if(i>187){bpe\[k\]=i-188;bpe\[k+1\]=0;}}int e\[1024\];d=w(D\[3\],e)-e;int h;N(i,d){if(e\[i\]==18861)h=i+1;}printf("AI");N(i,d-h)printf("%s",bpe+e\[i+h\]\*999);

fp=fopen(D\[1\],"r");A\\

 x\[999\];A\*R\=x;N(i,C){N(j,12)\*R++=m(U+U\*(j?j^8?j^11?0:3:3:2),U\*((j%8==3)+3\*(j%8==1)+(j==9)));}\*R++=m(U,1);\*R++=m(U,1);A QA\=m(1024,U),Z\=p(m(5e4,U));

while(1){char W\[1000\]={ 0} ;int T;strcat(W,"\\nAlice: ");printf("\\n%s: ",bpe+20490\*999);fflush(stdout);fgets(W+8,1000,stdin);printf("AI:");strcat(W,"\\nBob:");d=w(W,e+d)-e;n=E;c=0;

while(1){E=n;T=d+32-d%32;c\*=!!(d%32);A O\=o(T,U,1);N(i,d){N(j,U)O.i\[i\*U+j\]=Z.i\[e\[i\]\*U+j\]+QA.i\[j\*1024+i\];}N(i,C){int y;S=0;N(j,10){if(j==i)y=S;S++;N(k,10\*(j>0)){if(j\*10+k<C&&S++&&i==j\*10+k)y=S;}}f=x+12\*y;A QB\=p(J(G(s(O,4),0),0,T\*3,U));A B\=o(U,T,1);N(k,K){A L\=p(J(QB,k\*3,64\*T,3)),a\=P(g(p(J(L,0,64,T)),p(J(L,T,64,T))),T),R\=p(g(H(a,X(a)),J(L,T\*2,64,T)));memcpy(B.i+64\*T\*k,R.i,64\*T\*4);}O=V(O,G(p(B),2));O=V(O,G(Q(G(s(O,6),8),0),10));}f=x;O=s(O,12\*C);c=0;int S\=d;d=1;A B\=g(p(J(O,S-1,U,1)),Z);c=d=S;S=0;N(i,5e4){if(B.i\[i\]>B.i\[S\])S=i;}if(d==zz){memcpy(e,e+zz/2,S\*2);d-=zz/2;c=0;}e\[d++\]=S;

if(bpe\[S\*999\]==10)break;printf("%s",bpe+S\*999);fflush(stdout);}}}

  

背景：ChatGPT 和 transformers
-------------------------

如果你过去几个月一直与世隔绝，ChatGPT 是一款应用程序，你可以与一种称为“语言模型”的机器学习模型交谈，就像与另一个人交谈一样。它的响应非常好，而支持 ChatGPT 的最新模型 GPT-4 则令人印象深刻。

这个 C 程序使用 2019 年的一个弱得多的模型 GPT-2 实现了 ChatGPT 的行为。尽管它只比 GPT-4 小 2 个字节，但它的功能却相差甚远——但它是开源的。所以它有这个优势。

GPT-2是一种称为“Transformer”的机器学习模型。这些神经网络以固定大小的单词序列作为输入，并预测将出现的下一个单词。通过反复重复该过程，您可以使用它们来生成任意长度的序列。

这篇文章并不是对所有机器学习的介绍，你需要知道_为什么_变压器是这样设计的，但这篇文章的其余部分将致力于描述上述 C 代码的工作原理。

  

演练 C 代码
-------

### 入门：矩阵数学（700 字节）

鉴于神经网络只是矩阵运算。所以我们需要先用尽可能少的字节构建一个矩阵库。

我对矩阵的定义非常简单：

typedef struct {

  float\* dat;

  int rows, cols;

} Matrix;

我们首先会注意到，虽然我们需要实现很多不同的操作，但基本上有两种“类型”的操作。

1.  矩阵常量运算（例如，将矩阵的每个元素加 7）
2.  矩阵-矩阵运算（例如，添加相应的矩阵项）

  

这种相似性使我们能够使用宏将一堆通用逻辑提取到元例程中，该元例程知道如何对例如矩阵对进行操作，而只保留定义的具体运算符实现。

为了在 C 中实现这一点，我将定义函数

#define BINARY(function, operation)

如下所示：

Matrix FUNCTION(Matrix a, Matrix b) {

  for (int i = 0; i < a.rows; i++) {

    for (int j = 0; j < a.cols; j++) {

      a\[i\*a.cols + j\] = a\[i\*a.cols + j\] OPERATION b\[i\*a.cols+j\];

    }

  }

  return a;

}

例如，我们只需写

BINARY(matrix\_elementwise\_add, +);

BINARY(matrix\_elementwise\_multiply, \*);

并使其自动扩展为执行两个矩阵元素加法或乘法的完整操作。我还定义了其他几个易于理解的操作：

现在 C 的 #define 基本上只是美化的正则表达式。因此，当我们实际运行它时，将要发生的事情是，我们将采用以下行

a\[i\*a.cols + j\] = a\[i\*a.cols + j\] OPERATION b\[i\*a.cols+j\];

并展开为乘法的情况，展开为

a\[i\*a.cols + j\] = a\[i\*a.cols + j\] \* b\[i\*a.cols+j\];

但这种替换几乎只是正则表达式替换。我们可以用任何东西代替 OPERATION。这允许我们定义一个函数，例如

BINARY(add\_tile, + b.dat\[i%a.cols\] ; )

乍一看，这看起来相当令人困惑——那里的分号是干什么的？——但如果你只是对它进行正则表达式替换，你会看到它扩展为

 a\[i\*a.cols + j\] = a\[i\*a.cols + j\] + b.dat\[i%a.cols\] ; b\[i\*a.cols+j\];

因为第二个表达式不做任何事情，所以它相当于

 a\[i\*a.cols + j\] = a\[i\*a.cols + j\] + b.dat\[i%a.cols\] ; b\[i\*a.cols+j\];

（采用具有适当宏的语言。LISP 并不总是比 C 更好！）

### 快速矩阵乘法（300字节）

矩阵乘法的基本实现非常简单：我们只需实现简单的立方时间三个循环：（我的矩阵乘法没有任何智能。如果你知道如何使矩阵乘法快速，你可以继续。）

Matrix matmul(Matrix a, Matrix b) {

  Matrix out = NewMatrix(a.rows, b.rows);

  for (int i = 0; i < a.rows; i++)

    for (int j = 0; j < b.rows; j++)

      for (int k = 0; k < a.cols; k++)

        out.dat\[i \* b.rows + j\] += a.dat\[i \* a.cols + k+k2\] \* b.dat\[(j+j2) \* b.cols + k\];

  

  return out;

}

幸运的是，我们只需几个智能位就可以使其速度更快。由于大多数计算机上内存和缓存的工作方式，反复读取和写入同一块内存的速度要快得多！

Matrix matmul\_t\_fast(Matrix a, Matrix b) {

  Matrix out = NewMatrix(a.rows, b.rows);

  for (int i = 0; i < a.rows; i++)

    for (int j = 0; j < b.rows; j += 4)

      for (int k = 0; k < a.cols; k += 4)

        for (int k2 = 0; k2 < 4; k2 += 1)

          for (int j2 = 0; j2 < 4; j2 += 1)

            out.dat\[i \* b.rows + j+j2\] += a.dat\[i \* a.cols + k+k2\] \* b.dat\[(j+j2) \* b.cols + k+k2\];

  

  return out;

}

稍后，我们将对推理方式进行进一步的改变，并为矩阵乘法添加一个新参数，使我们只将矩阵 A 的一部分乘以矩阵 B，这在我们已经预先计算了乘积的一部分时很有用。

### 神经网络层（300 字节）

为了编写一个转换器，我需要定义几个特殊的神经网络层。其中之一就是GELU激活函数，你可以把它想象成魔法。

 UNARY(GELU, b / 2 \* (1 + tanh(.7978845 \* (b + .044715 \* b \* b \* b))))

我还实现了一个函数来设置矩阵的下对角线（在对值进行指数运算之后）。这对于所谓的_因果注意力_很有用：我们只想关注过去，而不是未来，因此我们使用此函数将注意力矩阵的下对角线设置为零。

 UNARY(tril, (i/k<i%(int)k) ? 0 : exp(b/8))

最后，我们需要一个层归一化函数。（如果您愿意，可以查找另一个神奇的功能。基本上，它的作用是归一化每层的平均值和方差。）

Matrix LayerNorm(Matrix a, int i) {

  Matrix b = add(a, divide\_const(sum(a), -a.cols));

  Matrix k = divide\_const(sum(multiply(

    add(NewMatrix(b.rows,b.cols,1),b), b)), b.cols-1);

  Matrix out = add\_tile(multiply\_tile(

    multiply(add(NewMatrix(b.rows,b.cols,1),b),

    mat\_isqrt(add\_const(k, 1e-5),0)), layer\_weights\[i+1\]),

                        layer\_weights\[i\]);

  

  return out;

}

该模型的最后一部分是线性函数，它仅执行矩阵乘法并添加（平铺）偏差。

#define Linear(a, i) add\_tile(matmul\_t\_fast(a, layer\_weights\[i+1\]), layer\_weights\[i\])

### Transformer 架构（600 字节）

解决完所有这些问题后，我们最终可以仅用 600 个字节来实现我们的变压器。

for (int i = 0; i < NLAYER; i++) {

  layer\_weights = weights + 12\*permute;

  // Compute the keys, queries, and values all at once with a big multiply

  Matrix qkv = transpose(slice(Linear(LayerNorm(line, 4), 0), 0, T\*3, DIM));

  // Make space for the output of the computation 

  Matrix result = NewMatrix(DIM, T, 1);

  for (int k = 0; k < NHEAD; k++) {

    // Split the qkv into each of the heads 

    Matrix merge = transpose(slice(qkv, k\*3, 64\*T, 3)),

      // perform the product of the queries and keys and then exponentiate

      a = tril(matmul\_t\_fast(transpose(slice(merge, 0, 64, T)),

                             transpose(slice(merge, T, 64, T))), T),

      // finally multiply the softmax output (a/sum(a)) with the values matrix

      out = transpose(matmul\_t\_fast(divide(a, sum(a)), slice(merge, T\*2, 64, T)));

    // and copy the output to the proper location in the result matrix

    memcpy(result.dat+64\*T\*k, out.dat, 64\*T\*4);

  }

  // Residual connection

  line = add(line,Linear(transpose(result), 2));

  // Activation function and residual connection

  line = add(line, Linear(GELU(Linear(LayerNorm(line, 6), 8), 0), 10));

}

// Reset layer weights so we can do the last layer norm 

layer\_weights = weights;

line = LayerNorm(line, 12\*NLAYER);

Matrix result = matmul\_t\_fast(transpose(slice(line, tmp-1, DIM, 1)), wte);

  

现在，这里有一个关于 Transformer 推理可能不太明显的事实：一旦您调用模型生成一个 token，您实际上不必重新计算整个函数来生成下一个 token。事实上，您只需做少量额外的工作即可生成每个额外的 token。

这是因为，一旦您根据所有标记的输出（直到第 N 个标记）计算了变换器的输出，您就可以重新使用几乎所有这些输出来计算第 N+1 个标记（需要做更多的工作）。

为了真正实现这一点，我让代码中的所有分配都按顺序在同一块内存中发生，以保证每个矩阵乘法始终使用完全相同的内存。然后，在循环的每次迭代中，我可以在下一次迭代之前不将内存清零，并且内存将已经包含上一次迭代的结果。我只需要运行第 N+1 行的计算。

### 字节对编码（400字节）

构建语言模型最简单的方法是基于单词序列。但由于单词总数本质上是无限的，而语言模型需要有固定大小的输入，因此有必要用特殊的 \[OUT OF DISTRIBUTION\] 标记替换足够少见的单词。这不好。

虽然一个简单的“修复”方法是使用只了解单个字母的字符级语言模型，但这会成为一个问题，因为这意味着模型必须从头开始学习每个单词的含义，并且还会将语言模型的有效上下文大小降低到平均词长的倍数。

因此，为了解决这个问题，GPT-2 等语言模型通过从“单词片段”中创建标记来工作。有些单词可能本身就是标记，但罕见单词会被分解成更小的部分。例如，“nicholas”这个词可能会被分解成“nich”、“o”、“las”。

实现该算法的一般方法相当简单：给定一个我们想要标记的单词，我们首先将其拆分为单个字符。然后，我们寻找应该合并的相邻标记对，并将它们合并在一起。我们重复此操作，直到没有更多可能的合并。

该算法很简单，但不幸的是用 C 语言实现起来相当困难，因为它需要大量的分配，并且需要跟踪标记的树状结构。

因此，我们将把相当简单的线性时间算法变成潜在的指数时间算法，但节省大量代码。我们的基本思想在类似 C 的伪代码中将像这样工作：

word\_tokenize(word) {

  if len(word) == 0 { return (0, 0); }

  result = (1e9, -1);

  for (int i = 0; i < VOCAB\_LEN; i++) {

    if (is\_prefix(bpe\[i\]), word) {

      sub\_cost = word\_tokenize(word+len(bpe\[i\]))\[0\] + i + 1e7;

      result = min(result, (sub\_cost, i));

    }

  }

  return result;

}

也就是说，为了标记一个单词，我们会尝试词汇表中每个可能的单词，看看它是否是当前单词的前缀。如果是，我们会尝试将其用作第一个标记，然后递归尝试标记该单词的其余部分。我们会跟踪迄今为止见过的最佳标记（根据长度判断，根据词汇表中标记的索引打破平局），然后返回该标记。

### 重量加载（300字节）

我们快完成了！我们需要做的最后一件事是从磁盘加载神经网络的实际权重。这实际上非常简单，因为权重以简单的二进制格式存储，在 C 中很容易读取：它只是 32 位浮点数的完全平面序列化。

我们唯一需要知道的是各种矩阵有多大。幸运的是，这也很容易弄清楚。每个 GPT-2 模型大小都具有相同的架构，权重以相同的顺序保存，所以我们需要做的就是从磁盘读取正确形状的矩阵。

最后还有一件烦人的事情。神经网络的各层在磁盘上的存储顺序并不是你所期望的，即先是第 0 层，然后是第 1 层，然后是第 2 层。相反，第一层是第 0 层，然后是第 1 层，然后是第 10 层！（然后是第 11 层，然后是第 12 层。）这是因为权重是按字典顺序存储的。按照字典顺序，“0”在“1”之前，但“10”在“2”之前。因此，我们必须做一些工作，使用以下代码将权重排列成正确的顺序

int permute;

tmp=0;

for (int j = 0; j < 10; j++) {

  if (j == i) {

    permute = tmp;

  }

  tmp++;

  for (int k = 0; k < 10\*(j>0); k++) {

    if (j\*10+k < NLAYER && tmp++ && i == j\*10+k) {

      permute = tmp;

    }

  }

}

### 字节对编码加载（300字节）

为了真正执行字节对编码，我们需要首先从磁盘加载字节对编码词汇表。在理想情况下，我们实际上只会以某种合理的 C 可读格式存储词汇表中所有单词的列表，但由于原始文件 (a) 旨在用 Python 读取，并且 (b) 不打算以尽可能少的字节轻松解析，因此我们必须在这里做一些工作。

您可能以为文件格式只是一个接一个的单词列表，但实际上它是字节对编码的列表。这意味着不能将“Hello”读作一个标记，而是将行读作“H”“ello”，这意味着我们应该将标记“H”和“ello”合并为单个标记“Hello”。

另一个挑战是，文件采用平滑的 UTF-8 编码（但不完全一样），原因如下。所有可打印的 ascii 字符都编码为自身，但 0-31 之间的不可打印字符则编码为值 188+字符。例如，空格被编码为标记“Ä”。但现在的问题是“Ä”在磁盘上的 UTF8 编码为 0xc4 0xa0，因此在读取时，我们必须做一些繁琐的工作才能将其转换回空格。

虽然这些实际上都不难做到，但仍然需要相当多的代码，当你试图将所有内容压缩得很小时，这会很烦人。

unsigned char a\[tmp=999\],b\[tmp\];

for (int i = 0; i < 5e4; i++) {

  int k = i\*tmp;

  if (i < 93) {

    // The first 92 tokens are just the printable ascii characters

    bpe\[k\] = i + 33;

    bpe\[k+1\] = 0;

  } else if (i > 254) {

    // Ones above 254 are from the BPE file. Load those 

    fscanf(fp, "%s %s", a, b);

    strcat((char\*)a, (char\*)b);

    int j = 0;

  for (int i = 0; a\[i\]; i++) {

    // UTF8 encoding makes life hard so handle that here

      bpe\[k+j++\] = a\[i\] ^ 196 ? a\[i\] : a\[++i\]-128;

    }

    bpe\[k+j++\] = 0;

  } else if (i > 187) {

    // Tokens above 187 are the nonprintable asii character from 0-32 

    bpe\[k\] = i-188;

    bpe\[k+1\] = 0;

  }

}

结论
--

你能将机器学习数十年的进步浓缩到几千字节中，这真是太了不起了。这里基本上没有缺少任何运行最先进的神经网络所需的一切（除了实际的模型权重）。虽然我主要是为了好玩才把它拼凑起来的，但它很好地展示了神经网络实际上是多么_简单。_

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhJad7SUYuMxkS6doZ03aCxPqP2q4YHXibbJG5lBTZXEiaB8z11icsgliaKOopF7ZjiayVKnQE9HSNNySgw/640?wx_fmt=png&from=appmsg)

Nicholas Carlini