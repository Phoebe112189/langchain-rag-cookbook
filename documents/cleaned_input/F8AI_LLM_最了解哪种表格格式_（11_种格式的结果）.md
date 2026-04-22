---
eid: ec43e1fcf165
is_stale: false
matched_chains:
- packaging:ASE
priority: 8
research_type: T2
source_account: F8AI
strategic_alert: false
triage_date: '2026-02-01 19:48:09'
---

![cover_image](https://mmbiz.qpic.cn/mmbiz_jpg/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmFo9mxicuQ5bhmnDTpDlyOuq9yRvnj5BSbR0UIRjTZ00z7zQx7041OEA/0?wx_fmt=jpeg)

LLM 最了解哪种表格格式？（11 种格式的结果）
=========================

a8ent a8ent [F8AI](javascript:void\(0\);)

在小说阅读器中沉浸阅读

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmjAyfD858k4ibvMRKXy2LxUbMhdNjIGXknqBBV1fOW6ibAg2F3AnOP2Vg/640?wx_fmt=png&from=appmsg)

在讨论基于人工智能的系统的可靠性时，有一个基本问题没有得到足够的重视：**将数据表传递给 LLM 的最佳格式是什么？**

您应该使用 markdown 表还是 CSV？

JSON 还是 YAML？

或者是否有其他格式比这些格式效果更好？

为什么这个问题很重要
----------

许多 RAG 管道涉及提取包含信息表的文档并将表格信息提供给 LLM。

### 系统精度

如果我们没有以 LLM 易于使用的方式格式化表格信息，那么我们可能会不必要地损害整个系统的准确性。

### 代币成本

LLM 的使用通常按每个 token 收费。选择使用较少 token 的格式或许可以降低成本。

我们的方法
-----

我们设计了一个对照实验来测试一组数据的格式如何影响 LLM 回答有关该数据问题的准确性。

我们的测试包括将 1000 条记录传递给 LLM，并要求它根据数据回答一个问题。然后，我们评估它在每种情况下的回答是否正确。

我们对 1000 个问题重复了此过程，并使用了 11 种不同的数据格式。

*   **数据集**：1,000 条合成员工记录，每条记录包含 8 个属性（ID、姓名、年龄、城市、部门、薪水、经验、项目数量）
*   **问题**：1,000 个关于特定数据点的随机查询
*   **型号**：GPT-4.1-nano
*   **测试格式**：11 种不同的数据表示格式

### 问答对示例

    Q. "How many years of experience does Grace X413 have? (Return just the number, e.g. '12'.)"A. "15"

    Q. "What is Alice W204's salary? (Return just the number, e.g. '85200'.)"A. "131370"

### 方法论说明

_我们选择将相对大量的记录传递给 LLM，以测试其极限。在实践中，对于大型结构化数据集，您通常需要对其进行分块和/或以某种方式查询，以便提取最相关的记录/信息，并仅将较少的上下文传递给 LLM。_

_当使用 CSV、HTML 表格和 Markdown 表格等包含标题的格式时，您可能需要定期重复这些标题（例如每 100 条记录），以帮助理解。为了简单起见，我们在这里没有这样做。_

LLM 对每种格式的理解程度如
---------------

![](https://mmbiz.qpic.cn/mmbiz_png/XIF3DGOewhLYzbxerXAxsibDhUqYDgWHmxCT14DvBSpazaoVamOTxaEic1S4Dc0X3RbCIJAmLmbnYA7RHpxd0hqA/640?wx_fmt=png&from=appmsg)

亮点


------

1.  **格式似乎很重要**：我们发现不同格式之间的理解存在显著差异。
2.  **CSV 和 JSONL 表现不佳**：这表明如果您当前默认使用其中一种格式，则有可能快速获胜。
3.  **Markdown-KV 拔得头筹**，准确率达到 60.7%，比 CSV 高出约 16 个百分点。_（Markdown-KV 是我们用来指代 Markdown 中一种以“键:值”对为特征的非标准化格式的术语。）_
4.  **准确度成本标记**：性能最佳的 Markdown-KV 格式使用的标记数量是标记效率最高的格式 CSV 的 2.7 倍。

评估的数据格式
-------

**1\. JSON**

**`[     {       "id": 1,       "name": "Diana A0",       "age": 46,       "city": "London",       "department": "Engineering",       "salary": 141015,       "years_experience": 7,       "project_count": 17     },     {       "id": 2,       "name": "Grace B1",       "age": 59,       "city": "Berlin",       "department": "Engineering",       "salary": 100066,       "years_experience": 11,       "project_count": 32     },     {       "id": 3,       "name": "Grace C2",       "age": 64,       "city": "Dubai",       "department": "Engineering",       "salary": 91727,       "years_experience": 9,       "project_count": 49     }   ]`**

  

**2\. CSV**

    id,name,age,city,department,salary,years_experience,project_count1,Diana A0,46,London,Engineering,141015,7,172,Grace B1,59,Berlin,Engineering,100066,11,323,Grace C2,64,Dubai,Engineering,91727,9,49

**3\. XML**

    <?xml version="1.0" ?><employees>  <employee id="1">    <name>Diana A0</name>    <age>46</age>    <city>London</city>    <department>Engineering</department>    <salary>141015</salary>    <years_experience>7</years_experience>    <project_count>17</project_count>  </employee>  <employee id="2">    <name>Grace B1</name>    <age>59</age>    <city>Berlin</city>    <department>Engineering</department>    <salary>100066</salary>    <years_experience>11</years_experience>    <project_count>32</project_count>  </employee>  <employee id="3">    <name>Grace C2</name>    <age>64</age>    <city>Dubai</city>    <department>Engineering</department>    <salary>91727</salary>    <years_experience>9</years_experience>    <project_count>49</project_count>  </employee></employees>

**4\. YAML**

    records:  - id: 1    name: "Diana A0"    age: 46    city: "London"    department: "Engineering"    salary: 141015    years_experience: 7    project_count: 17  - id: 2    name: "Grace B1"    age: 59    city: "Berlin"    department: "Engineering"    salary: 100066    years_experience: 11    project_count: 32  - id: 3    name: "Grace C2"    age: 64    city: "Dubai"    department: "Engineering"    salary: 91727    years_experience: 9    project_count: 49

**5\. HTML**

    <h1>Employee Records</h1><table>  <thead>    <tr>      <th>id</th>      <th>name</th>      <th>age</th>      <th>city</th>      <th>department</th>      <th>salary</th>      <th>years_experience</th>      <th>project_count</th>    </tr>  </thead>  <tbody>    <tr>      <td>1</td>      <td>Diana A0</td>      <td>46</td>      <td>London</td>      <td>Engineering</td>      <td>141015</td>      <td>7</td>      <td>17</td>    </tr>    <tr>      <td>2</td>      <td>Grace B1</td>      <td>59</td>      <td>Berlin</td>      <td>Engineering</td>      <td>100066</td>      <td>11</td>      <td>32</td>    </tr>    <tr>      <td>3</td>      <td>Grace C2</td>      <td>64</td>      <td>Dubai</td>      <td>Engineering</td>      <td>91727</td>      <td>9</td>      <td>49</td>    </tr>  </tbody></table>

**6\. Markdown 表格**

    | id | name | age | city | department | salary | years_experience | project_count || --- | --- | --- | --- | --- | --- | --- | --- || 1 | Diana A0 | 46 | London | Engineering | 141015 | 7 | 17 || 2 | Grace B1 | 59 | Berlin | Engineering | 100066 | 11 | 32 || 3 | Grace C2 | 64 | Dubai | Engineering | 91727 | 9 | 49 |

**7\. Markdown KV**

    # Employee Database## Record 1```id: 1name: Charlie A0age: 56city: New Yorkdepartment: Operationssalary: 67896years_experience: 7project_count: 1```## Record 2```id: 2name: Grace B1age: 59city: Mumbaidepartment: Marketingsalary: 47248years_experience: 0project_count: 43```## Record 3```id: 3name: Eve C2age: 50city: Singaporedepartment: Salessalary: 102915years_experience: 14project_count: 11```

**8\. INI**

    [employee_1]id = 1name = Diana A0age = 46city = Londondepartment = Engineeringsalary = 141015years_experience = 7project_count = 17[employee_2]id = 2name = Grace B1age = 59city = Berlindepartment = Engineeringsalary = 100066years_experience = 11project_count = 32[employee_3]id = 3name = Grace C2age = 64city = Dubaidepartment = Engineeringsalary = 91727years_experience = 9project_count = 49

**9\. 管道分隔符**

    id: 1 | name: Diana A0 | age: 46 | city: London | department: Engineering | salary: 141015 | years_experience: 7 | project_count: 17id: 2 | name: Grace B1 | age: 59 | city: Berlin | department: Engineering | salary: 100066 | years_experience: 11 | project_count: 32id: 3 | name: Grace C2 | age: 64 | city: Dubai | department: Engineering | salary: 91727 | years_experience: 9 | project_count: 49

**10\. JSONL**

    {"id": 1, "name": "Diana A0", "age": 46, "city": "London", "department": "Engineering", "salary": 141015, "years_experience": 7, "project_count": 17}{"id": 2, "name": "Grace B1", "age": 59, "city": "Berlin", "department": "Engineering", "salary": 100066, "years_experience": 11, "project_count": 32}{"id": 3, "name": "Grace C2", "age": 64, "city": "Dubai", "department": "Engineering", "salary": 91727, "years_experience": 9, "project_count": 49}

**11.自然语言**

    Employee Records Summary:Diana A0 (ID: 1) is a 46-year-old employee working in the Engineering department in London. They earn $141,015 with 7 years of experience and have completed 17 projects.Grace B1 (ID: 2) is a 59-year-old employee working in the Engineering department in Berlin. They earn $100,066 with 11 years of experience and have completed 32 projects.Grace C2 (ID: 3) is a 64-year-old employee working in the Engineering department in Dubai. They earn $91,727 with 9 years of experience and have completed 49 projects.

实用指导
----

根据我们的实验结果：

*   如果您大量使用表格数据，请考虑测试将该数据转换为不同的格式是否可以提高准确性。
*   在准确性至关重要的情况下，Markdown-KV 看起来是一个很好的默认设置。
*   当您需要在可读性和成本之间取得平衡时，请考虑降价表。
*   小心默认使用 CSV 或 JSONL - 这些常见格式可能会损害系统的准确性。

局限性和进一步研究的领域
------------

*   **模型与提供商：**我们仅测试了 OpenAI 的 GPT-4.1 nano。其他模型（尤其是来自其他提供商的模型）可能在不同的数据格式下效果最佳（例如，训练该模型时最常用的格式）。
*   **数据内容：**我们仅测试了一种数据模式。其他数据模式的结果可能会有所不同。
*   **数据结构**：我们只测试了简单的表格数据。使用嵌套数据（例如 JSON 配置和带有合并单元格的表格）进行测试会很有趣。
*   **表格大小和标题重复**：为了强调模型，我们使用了一个相对较大的数据表，并且没有重复任何标题。我们预计较小的表格和/或重复的标题行会带来更高的准确率，尤其是对于 CSV、HTML 和 Markdown 表格格式（这些格式都包含标题行）。
*   **问题类型**：我们的每个测试问题都对应检索给定记录中某个字段的值。测试其他类型的问题也很有趣。

结束语
---

我们对输入数据格式的重要性感到惊讶。

我们的研究结果表明，在某些情况下，实施简单的数据转换可以成为提高基于 LLM 的系统准确性的简单方法。

improvingagents.com

修改于