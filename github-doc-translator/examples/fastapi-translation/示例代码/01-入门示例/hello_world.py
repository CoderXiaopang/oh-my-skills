"""
FastAPI 入门示例 - Hello World

这是最简单的 FastAPI 应用示例
学习目标：
1. 理解 FastAPI 应用的基本结构
2. 学会创建路径操作
3. 了解自动文档生成

运行方法：
    uvicorn hello_world:app --reload

访问：
    - API: http://127.0.0.1:8000/
    - 文档: http://127.0.0.1:8000/docs
"""

from fastapi import FastAPI

# 创建 FastAPI 应用实例
# title 和 description 会显示在自动生成的文档中
app = FastAPI(
    title="我的第一个 FastAPI 应用",
    description="这是一个简单的示例应用",
    version="1.0.0"
)


@app.get("/")
def read_root():
    """
    根路径处理函数
    
    这个端点会在用户访问 http://localhost:8000/ 时被调用
    
    Returns:
        dict: 包含问候消息的字典
    """
    return {"message": "你好，FastAPI！", "status": "运行中"}


@app.get("/hello/{name}")
def say_hello(name: str):
    """
    个性化问候
    
    Args:
        name (str): 用户名（从 URL 路径中获取）
    
    Returns:
        dict: 包含个性化问候的字典
    
    示例:
        访问 http://localhost:8000/hello/张三
        返回 {"message": "你好, 张三!"}
    """
    return {"message": f"你好, {name}!"}


@app.get("/info")
def get_info():
    """
    获取应用信息
    
    Returns:
        dict: 应用的基本信息
    """
    return {
        "app_name": "FastAPI 示例应用",
        "version": "1.0.0",
        "framework": "FastAPI",
        "python_version": "3.8+",
        "features": [
            "自动 API 文档",
            "数据验证",
            "高性能",
            "类型提示"
        ]
    }


# 启动说明
if __name__ == "__main__":
    import uvicorn
    print("🚀 启动 FastAPI 应用...")
    print("📖 访问 API 文档: http://127.0.0.1:8000/docs")
    print("🔗 访问 API: http://127.0.0.1:8000/")
    uvicorn.run(app, host="0.0.0.0", port=8000)
