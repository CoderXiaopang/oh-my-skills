---
name: fastapi-wrapper
description: 将 Python 函数或模块封装为标准化的 FastAPI RESTful API 服务，包含统一响应、日志追踪、文档生成等功能
---

# FastAPI 封装技能

## 使用场景

当用户需要以下任一功能时使用此 skill：

- 将现有 Python 函数/类封装为 HTTP API 接口
- 快速搭建带有日志追踪的 API 服务
- 生成标准化的 API 文档和调用示例
- 统一 API 响应格式和错误处理

## 核心目标

将用户代码转换为包含以下特性的完整 FastAPI 项目：

1. **标准项目结构**：清晰的模块划分
2. **统一响应格式**：`{success, message, data, request_id}`
3. **请求追踪**：基于 `request_id` 的完整日志链路
4. **自动文档**：Swagger UI + API.md + 调用示例
5. **健壮性**：参数验证、异常处理、类型注解

## 项目结构

```
project/
├── main.py              # FastAPI 应用入口
├── api/
│   ├── routes.py       # API 路由
│   └── models.py       # Pydantic 请求/响应模型
├── core/
│   ├── config.py       # 配置管理
│   └── logger.py       # 日志系统
├── services/
│   └── business.py     # 业务逻辑封装
├── utils/
│   └── response.py     # 统一响应工具
├── docs/
│   ├── API.md          # API 文档
│   └── example_call.py # Python 调用示例
├── tests/
│   └── test_api.py     # API 测试
├── requirements.txt
└── README.md
```

## 封装流程

### 1. 分析源代码

- 识别函数签名（参数类型、返回值、默认值）
- 确定异常类型和处理策略
- 检查外部依赖

### 2. 创建数据模型 (`api/models.py`)

```python
from pydantic import BaseModel, Field

class YourRequest(BaseModel):
    param1: str = Field(..., description="参数说明")
    param2: int = Field(default=0, ge=0)
    
    class Config:
        json_schema_extra = {
            "example": {"param1": "value", "param2": 10}
        }
```

### 3. 统一响应格式 (`utils/response.py`)

```python
from typing import Any, Optional
from pydantic import BaseModel

class ResponseModel(BaseModel):
    success: bool
    message: str
    data: Optional[Any] = None
    request_id: str

def success_response(data, message="Success", request_id=""):
    return ResponseModel(success=True, message=message, data=data, request_id=request_id)

def error_response(message, request_id=""):
    return ResponseModel(success=False, message=message, data=None, request_id=request_id)
```

### 4. 日志系统集成 (`core/logger.py`)

**关键要点**:

- 使用 `ContextVar` 存储 `request_id`
- 中间件自动生成/读取 `X-Request-ID` 请求头
- 所有日志包含 `request_id`

参考 `references/logging.md` 查看完整实现。

### 5. 业务逻辑迁移 (`services/business.py`)

将用户原始代码迁移到此处，保持业务逻辑独立。

### 6. API 路由定义 (`api/routes.py`)

```python
from fastapi import APIRouter, Header
from api.models import YourRequest
from services.business import your_function
from utils.response import success_response, error_response
from core.logger import get_logger, get_request_id

router = APIRouter(prefix="/api/v1")
logger = get_logger(__name__)

@router.post("/endpoint")
async def endpoint(request: YourRequest):
    try:
        logger.info(f"Processing request: {request.dict()}")
        result = your_function(request.param1, request.param2)
        return success_response(data=result, request_id=get_request_id())
    except ValueError as e:
        return error_response(f"Invalid input: {e}", get_request_id())
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        return error_response("Internal error", get_request_id())
```

### 7. 主应用配置 (`main.py`)

```python
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router
from core.logger import setup_logging, set_request_id, get_logger

setup_logging()
logger = get_logger(__name__)

app = FastAPI(title="Your API", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"])

@app.middleware("http")
async def log_middleware(request: Request, call_next):
    request_id = request.headers.get("X-Request-ID")
    set_request_id(request_id)
    logger.info(f"{request.method} {request.url.path}")
    response = await call_next(request)
    response.headers["X-Request-ID"] = get_request_id()
    return response

app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}
```

### 8. 生成文档

#### `docs/API.md`

包含以下部分：

- **基本信息**：URL、版本、认证方式
- **通用说明**：请求头、响应格式
- **接口详情**：每个端点的参数表格、请求/响应示例、错误码

参考 `references/api-doc-template.md` 模板。

#### `docs/example_call.py`

提供可执行的 Python 调用示例：

```python
import requests

def call_api(param1, param2=0):
    response = requests.post(
        "http://localhost:8000/api/v1/endpoint",
        json={"param1": param1, "param2": param2},
        headers={"X-Request-ID": "custom-id"}
    )
    result = response.json()
    if result["success"]:
        print(f"✓ Success: {result['data']}")
    else:
        print(f"✗ Error: {result['message']}")
    return result
```

### 9. 测试 (`tests/test_api.py`)

```python
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_endpoint():
    response = client.post("/api/v1/endpoint", json={"param1": "test"})
    assert response.status_code == 200
    assert response.json()["success"] is True
```

### 10. 依赖管理 (`requirements.txt`)

```txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
requests==2.31.0
pytest==7.4.3
```

## 输出检查清单

提交前确保：

- [ ] 所有函数有类型注解和文档字符串
- [ ] 每个接口都有对应的 Pydantic 模型
- [ ] 日志系统集成完毕，request_id 正确传递
- [ ] 统一响应格式应用于所有端点
- [ ] `docs/API.md` 包含完整的接口说明和示例
- [ ] `docs/example_call.py` 可直接运行
- [ ] `README.md` 包含快速启动指南
- [ ] 代码通过基本测试

## 最佳实践

1. **请求验证**：使用 Pydantic 的 `Field`、`validator` 实现完整验证
2. **异步处理**：I/O 密集型操作使用 `async def`
3. **依赖注入**：使用 `Depends` 管理认证、数据库连接等
4. **配置管理**：使用 `pydantic_settings.BaseSettings` + `.env`
5. **日志分级**：DEBUG（调试）、INFO（关键操作）、ERROR（异常）
6. **错误安全**：生产环境不要暴露详细错误堆栈

## 示例参考

查看 `assets/` 目录获取完整示例和自动化脚本：

- `assets/example_call.py` - API 调用示例模板
- `assets/init_project.py` - 自动初始化项目结构的脚本

---

**总结**：遵循此流程可快速将任意 Python 代码封装为生产级别的 FastAPI 服务。
