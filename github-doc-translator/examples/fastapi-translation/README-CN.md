# FastAPI 中文文档

<div align="center">
  <img src="https://fastapi.tiangolo.com/img/logo-margin/logo-teal.png" alt="FastAPI">
</div>

<p align="center">
    <em>FastAPI 框架，高性能，易于学习，快速编码，生产就绪</em>
</p>

---

**文档**: <a href="https://fastapi.tiangolo.com" target="_blank">https://fastapi.tiangolo.com</a>

**源代码**: <a href="https://github.com/tiangolo/fastapi" target="_blank">https://github.com/tiangolo/fastapi</a>

---

## 什么是 FastAPI？

FastAPI 是一个现代、快速（高性能）的 Web 框架，用于基于标准 Python 类型提示构建 API。

### 主要特性

* **快速**：性能极高，与 **NodeJS** 和 **Go** 相当（感谢 Starlette 和 Pydantic）。[是最快的 Python 框架之一](#性能对比)。

* **快速编码**：将开发功能的速度提高约 200% 至 300%。*

* **更少的 bug**：减少约 40% 的人为（开发者）错误。*

* **直观**：出色的编辑器支持。到处都有<abbr title="也称为自动完成、智能感知">自动补全</abbr>。调试时间更少。

* **简单**：设计易于使用和学习。阅读文档时间更少。

* **简短**：最小化代码重复。每个参数声明都有多个功能。更少的 bug。

* **健壮**：获取生产就绪的代码。具有自动交互式文档。

* **基于标准**：基于（并完全兼容）API 的开放标准：<a href="https://github.com/OAI/OpenAPI-Specification" target="_blank">OpenAPI</a>（以前称为 Swagger）和 <a href="https://json-schema.org/" target="_blank">JSON Schema</a>。

<small>* 基于对内部开发团队构建生产应用程序的测试估算。</small>

## 安装

<div class="termy">

```console
$ pip install fastapi

---> 100%
```

</div>

你还需要一个 ASGI 服务器用于生产环境，例如 <a href="https://www.uvicorn.org" target="_blank">Uvicorn</a> 或 <a href="https://github.com/pgjones/hypercorn" target="_blank">Hypercorn</a>。

<div class="termy">

```console
$ pip install "uvicorn[standard]"

---> 100%
```

</div>

## 示例

### 创建应用

* 创建一个文件 `main.py`，包含以下内容：

```Python
from typing import Union

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}
```

<details markdown="1">
<summary>或者使用 <code>async def</code>...</summary>

如果你的代码使用了 `async` / `await`，请使用 `async def`：

```Python hl_lines="9  14"
from typing import Union

from fastapi import FastAPI

app = FastAPI()


@app.get("/")
async def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
async def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}
```

**注意**：

如果你不了解，可以查看文档中的 <a href="https://fastapi.tiangolo.com/async/#in-a-hurry" target="_blank">"急着吗？"</a> 章节，了解关于 `async` 和 `await` 的更多信息。

</details>

### 运行服务器

使用以下命令运行服务器：

<div class="termy">

```console
$ uvicorn main:app --reload

INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [28720]
INFO:     Started server process [28722]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

</div>

<details markdown="1">
<summary>关于命令 <code>uvicorn main:app --reload</code>...</summary>

命令 `uvicorn main:app` 的含义：

* `main`：文件 `main.py`（即 Python "模块"）。
* `app`：在 `main.py` 文件中使用 `app = FastAPI()` 创建的对象。
* `--reload`：在代码更改后重新启动服务器。仅在开发时使用。

</details>

### 检查效果

在浏览器中打开 <a href="http://127.0.0.1:8000/items/5?q=somequery" target="_blank">http://127.0.0.1:8000/items/5?q=somequery</a>。

你将看到 JSON 响应：

```JSON
{"item_id": 5, "q": "somequery"}
```

你已经创建了一个具有以下功能的 API：

* 在 _路径_ `/` 和 `/items/{item_id}` 接收 HTTP 请求。
* 两个 _路径_ 都接受 `GET` <em>操作</em>（也称为 HTTP _方法_）。
* _路径_ `/items/{item_id}` 有一个 _路径参数_ `item_id`，应该是一个 `int`。
* _路径_ `/items/{item_id}` 有一个可选的 `str` _查询参数_ `q`。

### 交互式 API 文档

现在访问 <a href="http://127.0.0.1:8000/docs" target="_blank">http://127.0.0.1:8000/docs</a>。

你将看到自动生成的交互式 API 文档（由 <a href="https://github.com/swagger-api/swagger-ui" target="_blank">Swagger UI</a> 提供）：

![Swagger UI](https://fastapi.tiangolo.com/img/index/index-01-swagger-ui-simple.png)

### 备选 API 文档

现在访问 <a href="http://127.0.0.1:8000/redoc" target="_blank">http://127.0.0.1:8000/redoc</a>。

你将看到另一个自动生成的文档（由 <a href="https://github.com/Rebilly/ReDoc" target="_blank">ReDoc</a> 提供）：

![ReDoc](https://fastapi.tiangolo.com/img/index/index-02-redoc-simple.png)

## 示例升级

现在修改文件 `main.py` 以接收来自 `PUT` 请求的请求体。

使用标准 Python 类型声明请求体，得益于 Pydantic。

```Python hl_lines="4  9-12  25-27"
from typing import Union

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Item(BaseModel):
    name: str
    price: float
    is_offer: Union[bool, None] = None


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}


@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    return {"item_name": item.name, "item_id": item_id}
```

服务器应该会自动重新加载（因为你在上面的 `uvicorn` 命令中添加了 `--reload`）。

### 交互式 API 文档升级

现在访问 <a href="http://127.0.0.1:8000/docs" target="_blank">http://127.0.0.1:8000/docs</a>。

* 交互式 API 文档将自动更新，包括新的请求体：

![Swagger UI](https://fastapi.tiangolo.com/img/index/index-03-swagger-02.png)

* 点击按钮 "Try it out"，它允许你填写参数并直接与 API 交互：

![Swagger UI interaction](https://fastapi.tiangolo.com/img/index/index-04-swagger-03.png)

* 然后点击 "Execute" 按钮，用户界面将与你的 API 通信，发送参数，获取结果并在屏幕上显示它们：

![Swagger UI interaction](https://fastapi.tiangolo.com/img/index/index-05-swagger-04.png)

### 备选 API 文档升级

现在访问 <a href="http://127.0.0.1:8000/redoc" target="_blank">http://127.0.0.1:8000/redoc</a>。

* 备选文档也会反映新的查询参数和请求体：

![ReDoc](https://fastapi.tiangolo.com/img/index/index-06-redoc-02.png)

### 总结

总而言之，你只需**声明一次**参数、请求体等的类型，作为函数参数。

你使用标准的现代 Python 类型来做到这一点。

你不必学习新的语法、特定库的方法或类，等等。

只是标准的 **Python 3.8+**。

例如，对于一个 `int`：

```Python
item_id: int
```

或者一个更复杂的 `Item` 模型：

```Python
item: Item
```

...通过这一次声明，你就获得了：

* 编辑器支持，包括：
    * 自动补全。
    * 类型检查。
* 数据验证：
    * 当数据无效时自动清晰的错误。
    * 甚至对深度嵌套的 JSON 对象进行验证。
* <abbr title="也称为：序列化、解析、编组">转换</abbr> 输入数据：从网络转换为 Python 数据和类型。读取自：
    * JSON。
    * 路径参数。
    * 查询参数。
    * Cookies。
    * Headers。
    * Forms。
    * Files。
* <abbr title="也称为：序列化、解析、编组">转换</abbr> 输出数据：从 Python 数据和类型转换为网络数据（如 JSON）：
    * 转换 Python 类型（`str`、`int`、`float`、`bool`、`list` 等）。
    * `datetime` 对象。
    * `UUID` 对象。
    * 数据库模型。
    * ...还有更多。
* 自动交互式 API 文档，包括 2 个备选用户界面：
    * Swagger UI。
    * ReDoc。

---

回到之前的代码示例，**FastAPI** 将：

* 验证 `GET` 和 `PUT` 请求的路径中是否有 `item_id`。
* 验证 `GET` 和 `PUT` 请求的 `item_id` 是否为 `int` 类型。
    * 如果不是，客户端将看到有用的清晰错误。
* 检查 `GET` 请求中是否有名为 `q` 的可选查询参数（如 `http://127.0.0.1:8000/items/foo?q=somequery`）。
    * 由于 `q` 参数使用 `= None` 声明，因此它是可选的。
    * 如果没有 `None`，它将是必需的（与 `PUT` 情况下的请求体一样）。
* 对于 `PUT` 请求到 `/items/{item_id}`，将请求体读取为 JSON：
    * 检查它是否有必需的属性 `name`，应该是 `str`。
    * 检查它是否有必需的属性 `price`，必须是 `float`。
    * 检查它是否有可选属性 `is_offer`，如果存在，应该是 `bool`。
    * 所有这些对于深度嵌套的 JSON 对象也同样适用。
* 自动从 JSON 转换和转换为 JSON。
* 使用 OpenAPI 记录所有内容，可用于：
    * 交互式文档系统。
    * 多种语言的自动客户端代码生成系统。
* 直接提供 2 个交互式文档 Web 界面。

---

我们只是触及了表面，但你已经了解了它的工作原理。

尝试更改以下行：

```Python
    return {"item_name": item.name, "item_id": item_id}
```

...从：

```Python
        ... "item_name": item.name ...
```

...到：

```Python
        ... "item_price": item.price ...
```

...并查看你的编辑器如何自动补全属性并了解它们的类型：

![editor support](https://fastapi.tiangolo.com/img/vscode-completion.png)

有关更多功能的更完整示例，包括更多功能，请参阅<a href="https://fastapi.tiangolo.com/tutorial/">教程 - 用户指南</a>。

**剧透警告**：教程 - 用户指南包括：

* 从不同位置声明**参数**：**headers**、**cookies**、**form 字段**和**文件**。
* 如何设置**验证约束**，如 `maximum_length` 或 `regex`。
* 一个非常强大且易于使用的**<abbr title="也称为组件、资源、提供者、服务、可注入对象">依赖注入</abbr>**系统。
* 安全性和身份验证，包括对 **OAuth2** 的支持，使用 **JWT 令牌**和 **HTTP Basic** 身份验证。
* 更高级（但同样简单）的技术来声明**深度嵌套的 JSON 模型**（感谢 Pydantic）。
* **GraphQL** 与 <a href="https://strawberry.rocks" target="_blank">Strawberry</a> 和其他库的集成。
* 许多额外功能（感谢 Starlette），如：
    * **WebSockets**
    * 基于 HTTPX 和 `pytest` 的极其简单的测试
    * **CORS**
    * **Cookie Sessions**
    * ...还有更多。

## 性能对比

独立的 TechEmpower 基准测试显示，运行在 Uvicorn 下的 **FastAPI** 应用程序是<a href="https://www.techempower.com/benchmarks/#section=test&runid=7464e520-0dc2-473d-bd34-dbdfd7e85911&hw=ph&test=query&l=zijzen-7" target="_blank">最快的 Python 框架之一</a>，仅次于 Starlette 和 Uvicorn 本身（FastAPI 内部使用它们）。(*)

要了解更多信息，请参阅<a href="https://fastapi.tiangolo.com/benchmarks/" target="_blank">基准测试</a>部分。

## 可选依赖

Pydantic 使用的：

* <a href="https://github.com/JoshData/python-email-validator" target="_blank"><code>email_validator</code></a> - 用于电子邮件验证。

Starlette 使用的：

* <a href="https://www.python-httpx.org" target="_blank"><code>httpx</code></a> - 如果你想使用 `TestClient`，则需要。
* <a href="https://jinja.palletsprojects.com" target="_blank"><code>jinja2</code></a> - 如果你想使用默认模板配置，则需要。
* <a href="https://github.com/Kludex/python-multipart" target="_blank"><code>python-multipart</code></a> - 如果你想使用 `request.form()` 支持<abbr title="将来自 HTTP 请求的字符串转换为 Python 数据">"解析"</abbr>，则需要。
* <a href="https://pythonhosted.org/itsdangerous/" target="_blank"><code>itsdangerous</code></a> - 用于 `SessionMiddleware` 支持。
* <a href="https://pyyaml.org/wiki/PyYAMLDocumentation" target="_blank"><code>pyyaml</code></a> - 用于 Starlette 的 `SchemaGenerator` 支持（你可能不需要 FastAPI）。

FastAPI / Starlette 使用的：

* <a href="https://www.uvicorn.org" target="_blank"><code>uvicorn</code></a> - 用于加载和提供你的应用程序的服务器。
* <a href="https://github.com/ijl/orjson" target="_blank"><code>orjson</code></a> - 如果你想使用 `ORJSONResponse`，则需要。

你可以使用 `pip install "fastapi[all]"` 安装所有这些。

## 许可证

该项目根据 MIT 许可证的条款获得许可。
