#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
FastAPI 项目结构初始化脚本
快速生成标准的 FastAPI 项目骨架
"""

import os
import sys
from pathlib import Path

def create_directory(path: Path):
    """创建目录"""
    path.mkdir(parents=True, exist_ok=True)
    print(f"✓ 创建目录: {path}")

def create_file(path: Path, content: str):
    """创建文件"""
    path.write_text(content, encoding='utf-8')
    print(f"✓ 创建文件: {path}")

def init_fastapi_project(project_name: str):
    """初始化 FastAPI 项目结构"""
    
    print(f"\n开始初始化项目: {project_name}")
    print("=" * 60)
    
    # 创建项目根目录
    project_root = Path(project_name)
    if project_root.exists():
        print(f"✗ 错误: 目录 {project_name} 已存在")
        sys.exit(1)
    
    # 创建目录结构
    directories = [
        project_root,
        project_root / "api",
        project_root / "core",
        project_root / "services",
        project_root / "utils",
        project_root / "tests",
        project_root / "docs",
        project_root / "logs",
    ]
    
    for directory in directories:
        create_directory(directory)
    
    # 创建 __init__.py 文件
    init_files = [
        project_root / "api" / "__init__.py",
        project_root / "core" / "__init__.py",
        project_root / "services" / "__init__.py",
        project_root / "utils" / "__init__.py",
        project_root / "tests" / "__init__.py",
    ]
    
    for init_file in init_files:
        create_file(init_file, '# -*- coding: utf-8 -*-\n')
    
    # 创建 main.py
    main_content = '''#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
FastAPI 应用主入口
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router
from core.logger import setup_logging, get_logger, set_request_id, get_request_id
import time

# 初始化日志
setup_logging(log_level="INFO")
logger = get_logger(__name__)

# 创建应用
app = FastAPI(
    title="API 服务",
    description="使用 FastAPI 构建的 RESTful API 服务",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# 配置 CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 请求日志中间件
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """记录所有请求的日志"""
    request_id = request.headers.get("X-Request-ID")
    set_request_id(request_id)
    
    logger.info(f"收到请求: {request.method} {request.url.path}")
    start_time = time.time()
    
    try:
        response = await call_next(request)
        process_time = time.time() - start_time
        logger.info(f"请求完成: {response.status_code}, 耗时: {process_time:.3f}s")
        response.headers["X-Request-ID"] = get_request_id()
        return response
    except Exception as e:
        logger.error(f"请求处理异常: {str(e)}", exc_info=True)
        raise

# 注册路由
app.include_router(router)

# 健康检查端点
@app.get("/health", tags=["系统"])
async def health_check():
    """健康检查接口"""
    return {"status": "healthy", "message": "服务运行正常"}

if __name__ == "__main__":
    import uvicorn
    logger.info("启动 FastAPI 服务...")
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
'''
    create_file(project_root / "main.py", main_content)
    
    # 创建 core/logger.py
    logger_content = '''# -*- coding: utf-8 -*-
"""
统一日志配置模块，支持请求ID追踪
"""

import logging
import os
import sys
import uuid
from contextvars import ContextVar
from logging.handlers import RotatingFileHandler

# 请求ID上下文变量
request_id_var: ContextVar[str] = ContextVar('request_id', default='NO_REQUEST')

# 日志目录
LOG_DIR = 'logs'

class RequestIdFilter(logging.Filter):
    """在日志记录中注入请求ID"""
    
    def filter(self, record):
        record.request_id = request_id_var.get()
        return True

def setup_logging(log_level: str = "INFO"):
    """配置全局日志系统"""
    os.makedirs(LOG_DIR, exist_ok=True)
    
    log_format = (
        "[%(asctime)s] "
        "[%(levelname)s] "
        "[%(name)s:%(funcName)s:%(lineno)d] "
        "[%(request_id)s] "
        "%(message)s"
    )
    
    formatter = logging.Formatter(log_format, datefmt="%Y-%m-%d %H:%M:%S")
    request_id_filter = RequestIdFilter()
    
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))
    
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)
    
    # 控制台处理器
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    console_handler.addFilter(request_id_filter)
    root_logger.addHandler(console_handler)
    
    # 文件处理器
    file_handler = RotatingFileHandler(
        os.path.join(LOG_DIR, 'app.log'),
        maxBytes=10*1024*1024,
        backupCount=5,
        encoding='utf-8'
    )
    file_handler.setFormatter(formatter)
    file_handler.addFilter(request_id_filter)
    root_logger.addHandler(file_handler)

def get_logger(name: str) -> logging.Logger:
    """获取指定名称的日志器"""
    return logging.getLogger(name)

def set_request_id(request_id: str = None) -> str:
    """设置当前请求的ID"""
    if request_id is None:
        request_id = str(uuid.uuid4())[:8]
    request_id_var.set(request_id)
    return request_id

def get_request_id() -> str:
    """获取当前请求ID"""
    return request_id_var.get()
'''
    create_file(project_root / "core" / "logger.py", logger_content)
    
    # 创建 utils/response.py
    response_content = '''# -*- coding: utf-8 -*-
"""
统一响应格式工具
"""

from typing import Any, Optional
from pydantic import BaseModel

class ResponseModel(BaseModel):
    """统一API响应格式"""
    success: bool
    message: str
    data: Optional[Any] = None
    request_id: str

def success_response(data: Any = None, message: str = "操作成功", request_id: str = "") -> ResponseModel:
    """成功响应"""
    return ResponseModel(
        success=True,
        message=message,
        data=data,
        request_id=request_id
    )

def error_response(message: str, request_id: str = "", data: Any = None) -> ResponseModel:
    """错误响应"""
    return ResponseModel(
        success=False,
        message=message,
        data=data,
        request_id=request_id
    )
'''
    create_file(project_root / "utils" / "response.py", response_content)
    
    # 创建 api/models.py
    models_content = '''# -*- coding: utf-8 -*-
"""
API 数据模型定义
"""

from pydantic import BaseModel, Field
from typing import Optional

class ExampleRequest(BaseModel):
    """示例请求模型"""
    name: str = Field(..., description="名称", min_length=1, max_length=100)
    value: int = Field(default=0, description="数值", ge=0)
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "测试",
                "value": 100
            }
        }

class ExampleResponse(BaseModel):
    """示例响应模型"""
    result: str
    timestamp: Optional[str] = None
'''
    create_file(project_root / "api" / "models.py", models_content)
    
    # 创建 api/routes.py
    routes_content = '''# -*- coding: utf-8 -*-
"""
API 路由定义
"""

from fastapi import APIRouter, HTTPException
from api.models import ExampleRequest, ExampleResponse
from utils.response import ResponseModel, success_response, error_response
from core.logger import get_logger, get_request_id
from datetime import datetime

router = APIRouter(prefix="/api/v1", tags=["示例接口"])
logger = get_logger(__name__)

@router.post("/example", response_model=ResponseModel)
async def example_endpoint(request: ExampleRequest):
    """
    示例接口
    
    演示如何创建标准的 API 端点
    
    - **name**: 名称参数
    - **value**: 数值参数
    """
    try:
        logger.info(f"处理示例请求: name={request.name}, value={request.value}")
        
        # 业务逻辑处理
        result = f"已处理: {request.name} (值: {request.value})"
        
        response_data = ExampleResponse(
            result=result,
            timestamp=datetime.now().isoformat()
        )
        
        logger.info(f"处理成功: {result}")
        return success_response(
            data=response_data.dict(),
            message="处理成功",
            request_id=get_request_id()
        )
        
    except Exception as e:
        logger.error(f"处理异常: {str(e)}", exc_info=True)
        return error_response(
            message=f"服务器错误: {str(e)}",
            request_id=get_request_id()
        )
'''
    create_file(project_root / "api" / "routes.py", routes_content)
    
    # 创建 services/business.py
    business_content = '''# -*- coding: utf-8 -*-
"""
业务逻辑实现
"""

from core.logger import get_logger

logger = get_logger(__name__)

def example_business_function(name: str, value: int) -> dict:
    """
    示例业务函数
    
    Args:
        name: 名称参数
        value: 数值参数
        
    Returns:
        处理结果
    """
    logger.debug(f"执行业务逻辑: name={name}, value={value}")
    
    # 业务逻辑实现
    result = {
        "processed_name": name.upper(),
        "calculated_value": value * 2
    }
    
    logger.debug(f"业务逻辑执行完成: {result}")
    return result
'''
    create_file(project_root / "services" / "business.py", business_content)
    
    # 创建 requirements.txt
    requirements_content = '''fastapi==0.104.1
uvicorn[standard]==0.24.0
pydantic==2.5.0
python-multipart==0.0.6
requests==2.31.0
pytest==7.4.3
'''
    create_file(project_root / "requirements.txt", requirements_content)
    
    # 创建 README.md
    readme_content = f'''# {project_name}

FastAPI RESTful API 服务

## 项目结构

```
{project_name}/
├── main.py              # 应用主入口
├── api/
│   ├── routes.py       # API 路由定义
│   └── models.py       # 数据模型
├── core/
│   └── logger.py       # 日志系统
├── services/
│   └── business.py     # 业务逻辑
├── utils/
│   └── response.py     # 响应工具
├── tests/
├── docs/
└── logs/
```

## 快速开始

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 运行服务

```bash
python main.py
```

服务将在 http://localhost:8000 启动

### 3. 查看文档

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API 接口

### 健康检查

```bash
curl http://localhost:8000/health
```

### 示例接口

```bash
curl -X POST http://localhost:8000/api/v1/example \\
  -H "Content-Type: application/json" \\
  -d '{{"name": "测试", "value": 100}}'
```

## 开发说明

1. 在 `api/routes.py` 中添加新的路由
2. 在 `api/models.py` 中定义数据模型
3. 在 `services/business.py` 中实现业务逻辑
4. 使用统一的响应格式和日志系统

## 许可证

MIT
'''
    create_file(project_root / "README.md", readme_content)
    
    # 创建 .gitignore
    gitignore_content = '''# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
dist/
*.egg-info/

# IDE
.vscode/
.idea/
*.swp
*.swo

# Logs
logs/
*.log

# Environment
.env
.env.local
'''
    create_file(project_root / ".gitignore", gitignore_content)
    
    print("\n" + "=" * 60)
    print(f"✓ 项目 {project_name} 初始化完成！")
    print("\n下一步:")
    print(f"  cd {project_name}")
    print("  pip install -r requirements.txt")
    print("  python main.py")
    print("\n访问 http://localhost:8000/docs 查看 API 文档")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("使用方法: python init_project.py <项目名称>")
        print("示例: python init_project.py my-api")
        sys.exit(1)
    
    project_name = sys.argv[1]
    init_fastapi_project(project_name)
