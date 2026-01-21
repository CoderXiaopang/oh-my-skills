# 日志系统参考

本文档提供基于请求 ID 的日志系统实现参考。

## 核心组件

### 1. 请求 ID 上下文管理

使用 Python 的 `contextvars` 模块实现请求 ID 的跨函数追踪：

```python
from contextvars import ContextVar
import uuid

# 创建上下文变量
request_id_var: ContextVar[str] = ContextVar('request_id', default='NO_REQUEST')

def generate_request_id() -> str:
    """生成8位短UUID"""
    return str(uuid.uuid4())[:8]

def set_request_id(request_id: str = None) -> str:
    """设置当前请求ID"""
    if request_id is None:
        request_id = generate_request_id()
    request_id_var.set(request_id)
    return request_id

def get_request_id() -> str:
    """获取当前请求ID"""
    return request_id_var.get()
```

### 2. 日志过滤器

创建自定义过滤器，在每条日志中注入请求 ID：

```python
import logging

class RequestIdFilter(logging.Filter):
    """在日志记录中注入请求ID"""
    
    def filter(self, record):
        record.request_id = request_id_var.get()
        return True
```

### 3. 日志格式配置

```python
log_format = (
    "[%(asctime)s] "
    "[%(levelname)s] "
    "[%(name)s:%(funcName)s:%(lineno)d] "
    "[%(request_id)s] "
    "%(message)s"
)
```

## FastAPI 集成方式

### 方法1：使用中间件

```python
from fastapi import FastAPI, Request
from core.logger import set_request_id, get_request_id, get_logger
import time

app = FastAPI()
logger = get_logger(__name__)

@app.middleware("http")
async def request_id_middleware(request: Request, call_next):
    # 从请求头获取或生成新的 request_id
    request_id = request.headers.get("X-Request-ID")
    set_request_id(request_id)
    
    logger.info(f"收到请求: {request.method} {request.url.path}")
    start_time = time.time()
    
    try:
        response = await call_next(request)
        process_time = time.time() - start_time
        logger.info(f"请求完成: 状态码={response.status_code}, 耗时={process_time:.3f}s")
        
        # 在响应头中返回 request_id
        response.headers["X-Request-ID"] = get_request_id()
        return response
    except Exception as e:
        logger.error(f"请求处理异常: {str(e)}", exc_info=True)
        raise
```

### 方法2：使用依赖注入

```python
from fastapi import Header, Depends

async def inject_request_id(x_request_id: str = Header(None, alias="X-Request-ID")):
    """依赖项：注入请求ID"""
    request_id = set_request_id(x_request_id)
    return request_id

@router.post("/endpoint")
async def endpoint(
    data: RequestModel,
    request_id: str = Depends(inject_request_id)
):
    logger.info(f"处理请求: {data}")
    # 业务逻辑
    return {"request_id": request_id}
```

## 完整示例

```python
# core/logger.py
import logging
import os
import sys
from contextvars import ContextVar
from logging.handlers import RotatingFileHandler
import uuid

request_id_var: ContextVar[str] = ContextVar('request_id', default='NO_REQUEST')
LOG_DIR = 'logs'

class RequestIdFilter(logging.Filter):
    def filter(self, record):
        record.request_id = request_id_var.get()
        return True

def setup_logging(log_level: str = "INFO"):
    os.makedirs(LOG_DIR, exist_ok=True)
    
    log_format = (
        "[%(asctime)s] [%(levelname)s] "
        "[%(name)s:%(funcName)s:%(lineno)d] "
        "[%(request_id)s] %(message)s"
    )
    
    formatter = logging.Formatter(log_format, datefmt="%Y-%m-%d %H:%M:%S")
    request_id_filter = RequestIdFilter()
    
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))
    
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
    return logging.getLogger(name)

def set_request_id(request_id: str = None) -> str:
    if request_id is None:
        request_id = str(uuid.uuid4())[:8]
    request_id_var.set(request_id)
    return request_id

def get_request_id() -> str:
    return request_id_var.get()
```

## 日志使用示例

```python
from core.logger import get_logger, set_request_id

logger = get_logger(__name__)

def business_function():
    logger.debug("调试信息")
    logger.info("正常信息")
    logger.warning("警告信息")
    logger.error("错误信息")
    
    try:
        # 业务逻辑
        pass
    except Exception as e:
        logger.error(f"处理异常: {str(e)}", exc_info=True)
```

## 日志输出示例

```
[2026-01-21 10:30:45] [INFO] [api.routes:process_request:45] [a1b2c3d4] 收到请求: POST /api/v1/process
[2026-01-21 10:30:45] [INFO] [services.business:execute:23] [a1b2c3d4] 开始处理数据
[2026-01-21 10:30:46] [INFO] [services.business:execute:45] [a1b2c3d4] 处理完成
[2026-01-21 10:30:46] [INFO] [api.routes:process_request:67] [a1b2c3d4] 请求完成: 200, 耗时: 1.234s
```

## 最佳实践

1. **在应用启动时初始化日志系统**
   ```python
   setup_logging(log_level=os.getenv("LOG_LEVEL", "INFO"))
   ```

2. **在中间件最早时机设置 request_id**
   确保后续所有日志都能包含该 ID

3. **在响应中返回 request_id**
   方便客户端追踪和调试

4. **异常时记录完整堆栈**
   ```python
   logger.error("错误信息", exc_info=True)
   ```

5. **使用不同日志级别**
   - DEBUG: 详细调试信息
   - INFO: 关键操作节点
   - WARNING: 可能的问题
   - ERROR: 需要关注的错误

6. **避免记录敏感信息**
   不要在日志中记录密码、token 等敏感数据
