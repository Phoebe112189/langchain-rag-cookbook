---
eid: 2f24c4f50e1fb34ef0d8837981dd9abc475a992a
research_type: T2
priority: 5
is_stale: false
strategic_alert: false
topic_tags: ["ai_supplychain"]
---
皇帝的新衣：如何用 200 行代码编写 Claude Code


Mihail Eric


如今，人工智能编码助手简直就像魔法一样。你只需用有时略显含糊的英语描述你的需求，它们就能读取文件、编辑你的项目并编写出可运行的代码。

但关键在于：这些工具的核心并非魔法，而只是大约 200 行简单的 Python 代码。

让我们从零开始构建一个功能齐全的编码代理。

心智模型
----

在编写任何代码之前，让我们先了解一下使用编码代理时实际发生了什么。它本质上就是与一个功能强大的大语言模型（LLM）进行对话，该模型拥有一个工具箱。

1.  **你**发送一条消息（“创建一个包含 hello world 函数的新文件”）
2.  **LLM**认为需要某种工具，并以结构化的工具请求（或多次工具请求）作为回应。
3.  **你的程序**会在本地执行该工具调用（实际上是创建文件）。
4.  **结果**会返回给 LLM。
5.  **LLM**利用这一背景继续或回应

这就是整个循环。LLM 实际上从未触及你的文件系统。它只是_请求_执行某些操作，而你的代码则负责实现这些操作。

你需要的三种工具
--------

我们的编码代理基本上需要具备三种能力：

*   **读取文件**，以便LLM可以查看您的代码
*   **列出文件**以便它可以浏览您的项目
*   **编辑文件**，以便能够发出创建和修改代码的指令

就是这样。像 Claude Code 这样的制作代理还有一些其他功能，包括……`grep`等等，但就我们的目的而言，我们将看到这三种工具足以完成令人难以置信的事情。`bash``websearch`

搭建脚手架
-----

我们首先从基本导入和 API 客户端开始。这里我使用的是 OpenAI，但这也适用于任何 LLM 提供商：

    import inspectimport jsonimport osimport anthropicfrom dotenv import load_dotenvfrom pathlib import Pathfrom typing import Any, Dict, List, Tupleload_dotenv()claude_client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

为终端输出添加一些颜色，使其更易于阅读：

    YOU_COLOR ="\u001b[94m"ASSISTANT_COLOR ="\u001b[93m"RESET_COLOR ="\u001b[0m"

以及一个用于解析文件路径的实用程序（因此`file.py`变为`/Users/you/project/file.py`）：

    defresolve_abs_path(path_str:str)-> Path:    """    file.py -> /Users/you/project/file.py    """    path = Path(path_str).expanduser()    if not path.is_absolute():        path =(Path.cwd()/ path).resolve()    return path

实施工具
----

请注意，您应该详细说明工具功能的文档字符串，因为LLM会根据这些文档字符串来判断在对话过程中应该调用哪些工具。下文将对此进行更详细的说明。

### 工具 1：读取文件

最简单的工具。接受一个文件名，返回其内容：

    defread_file_tool(filename:str)-> Dict[str, Any]:    """    Gets the full content of a file provided by the user.    :param filename: The name of the file to read.    :return: The full content of the file.    """    full_path = resolve_abs_path(filename)    print(full_path)    withopen(str(full_path),"r")as f:        content = f.read()    return{        "file_path":str(full_path),        "content": content    }

我们返回一个字典，因为 LLM 需要有关所发生事件的结构化上下文。

### 工具 2：列出文件

通过列出目录内容来浏览目录：

    deflist_files_tool(path:str)-> Dict[str, Any]:    """    Lists the files in a directory provided by the user.    :param path: The path to a directory to list files from.    :return: A list of files in the directory.    """    full_path = resolve_abs_path(path)    all_files =[]    for item in full_path.iterdir():        all_files.append({            "filename": item.name,            "type":"file"if item.is_file()else"dir"        })    return{        "path":str(full_path),        "files": all_files    }

### 工具 3：编辑文件

这是最复杂的工具，但仍然简单易懂。它处理两种情况：

*   当文件`old_str`为空时**创建新文件**
*   通过查找`old_str`和替换来**替换文本**`new_str`

    defedit_file_tool(path:str, old_str:str, new_str:str)-> Dict[str, Any]:    """    Replaces first occurrence of old_str with new_str in file. If old_str is empty,    create/overwrite file with new_str.    :param path: The path to the file to edit.    :param old_str: The string to replace.    :param new_str: The string to replace with.    :return: A dictionary with the path to the file and the action taken.    """    full_path = resolve_abs_path(path)    if old_str =="":        full_path.write_text(new_str, encoding="utf-8")        return{            "path":str(full_path),            "action":"created_file"        }    original = full_path.read_text(encoding="utf-8")    if original.find(old_str)==-1:        return{            "path":str(full_path),            "action":"old_str not found"        }    edited = original.replace(old_str, new_str,1)    full_path.write_text(edited, encoding="utf-8")    return{        "path":str(full_path),        "action":"edited"    }

这里的约定是：空`old_str`字符串表示“创建此文件”。否则，进行查找和替换。正规的集成开发环境（IDE）在找不到字符串时会提供更完善的回退机制，但这种方法也行得通。

工具注册表
-----

我们需要一种方法来按名称查找工具：

    TOOL_REGISTRY ={"read_file": read_file_tool,"list_files": list_files_tool,"edit_file": edit_file_tool }

向 LLM 讲解我们的工具
-------------

LLM需要知道有哪些工具可用以及如何调用它们。我们会根据函数签名和文档字符串动态生成这些信息：

    defget_tool_str_representation(tool_name:str)->str:    tool = TOOL_REGISTRY[tool_name]    return f"""    Name: {tool_name}    Description: {tool.__doc__}    Signature: {inspect.signature(tool)}    """defget_full_system_prompt():   tool_str_repr =""   for tool_name in TOOL_REGISTRY:               tool_str_repr +="TOOL\n==="+ get_tool_str_representation(tool_name)      tool_str_repr += f"\n{'='*15}\n"   return SYSTEM_PROMPT.format(tool_list_repr=tool_str_repr)

系统提示信息如下：

    SYSTEM_PROMPT ="""You are a coding assistant whose goal it is to help us solve coding tasks. You have access to a series of tools you can execute. Here are the tools you can execute:{tool_list_repr}When you want to use a tool, reply with exactly one line in the format: 'tool: TOOL_NAME({{JSON_ARGS}})' and nothing else.Use compact single-line JSON with double quotes. After receiving a tool_result(...) message, continue the task.If no tool is needed, respond normally."""

关键在于：我们只是告诉 LLM “这是你们的工具，这是调用它们的格式”。至于何时以及如何使用这些工具，则由 LLM 自行决定。

解析工具调用
------

当LLM做出响应时，我们需要检测它是否要求我们运行某个工具：

    defextract_tool_invocations(text:str)-> List[Tuple[str, Dict[str, Any]]]:    """    Return list of (tool_name, args) requested in 'tool: name({...})' lines.    The parser expects single-line, compact JSON in parentheses.    """    invocations =[]    for raw_line in text.splitlines():        line = raw_line.strip()        if not line.startswith("tool:"):            continue        try:            after = line[len("tool:"):].strip()            name, rest = after.split("(",1)            name = name.strip()            if not rest.endswith(")"):                continue            json_str = rest[:-1].strip()            args = json.loads(json_str)            invocations.append((name, args))        except Exception:            continue    return invocations

简单的文本解析。查找以 \`<function\_name>\` 开头的行`tool:`，提取函数名和 JSON 参数。

调用 LLM
-------

API 的一个轻量级封装：

    defexecute_llm_call(conversation: List[Dict[str,str]]):    system_content =""    messages =[]    for msg in conversation:        if msg["role"]=="system":            system_content = msg["content"]        else:            messages.append(msg)    response = claude_client.messages.create(        model="claude-sonnet-4-20250514",        max_tokens=2000,        system=system_content,        messages=messages    )    return response.content[0].text

代理循环
----

现在我们把所有部件组合在一起。这就是“奇迹”发生的地方：

    def run_coding_agent_loop():


结构：

1.  **外层循环**：获取用户输入，添加到对话中
2.  **内循环**：调用 LLM，检查工具调用


*   如果不需要任何工具，则打印响应并跳出内循环。
*   如果需要工具，则执行这些工具，将结果添加到对话中，再次循环

内部循环会一直持续，直到 LLM 未请求任何工具为止。这样，代理就可以链接多个工具调用（读取文件，然后编辑文件，最后确认编辑）。

运行它
---

    if __name__ =="__main__":    run_coding_agent_loop()

现在你可以进行这样的对话：

> **你：**新建一个名为 hello.py 的文件，并在其中实现“Hello World”程序。

Agent 调用_edit\_file，_路径为“hello.py”，旧字符串为“”，新字符串为“print('Hello World')”。

> **助手：**完成！已创建包含“Hello World”程序的 hello.py 文件。

或者多步骤交互：

> **你：**编辑 hello.py 文件，并添加一个用于计算两个数字相乘的函数。

代理调用_read\_file 函数_查看文件当前内容。代理调用_edit\_file_函数添加功能。

> **助手：**在 hello.py 中添加了乘法函数。

我们构建的与生产工具的对比
-------------

这大约有 200 行代码。像 Claude Code 这样的生产工具还会添加：

*   **更好的错误处理**和回退机制
*   **流式响应**以提升用户体验
*   **更智能的上下文管理**（例如，汇总长文件等）
*   **更多工具**（运行命令、搜索代码库等）
*   破坏性操作的**审批流程**

但核心循环呢？它正是我们在这里构建的。LLM 决定做什么，你的代码执行它，结果返回。这就是整个架构。

自己动手试试
------

完整的源代码（https://shorturl.at/HmMeI）大约有 200 行。您可以替换成您偏好的 LLM 提供商，调整系统提示符，或者添加更多工具作为练习。您会惊讶于这个简单模式的功能之强大。

mihaileric.com
