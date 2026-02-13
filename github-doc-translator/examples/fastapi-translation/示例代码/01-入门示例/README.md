# 入门示例：Hello World

## 📝 学习目标

完成本示例后，你将学会：
- ✅ 创建 FastAPI 应用实例
- ✅ 定义基本的路径操作
- ✅ 使用路径参数
- ✅ 返回 JSON 数据
- ✅ 使用自动生成的文档

## 🚀 快速开始

### 1. 确保已安装依赖

```bash
pip install fastapi uvicorn
```

### 2. 运行应用

```bash
# 方法 1：使用 uvicorn 命令
uvicorn hello_world:app --reload

# 方法 2：直接运行 Python 文件
python hello_world.py
```

### 3. 测试 API

**在浏览器中访问**：
- 主页：http://127.0.0.1:8000/
- 个性化问候：http://127.0.0.1:8000/hello/你的名字
- 应用信息：http://127.0.0.1:8000/info

**查看自动文档**：
- Swagger UI：http://127.0.0.1:8000/docs
- ReDoc：http://127.0.0.1:8000/redoc

**使用 curl 测试**：
```bash
# 测试根路径
curl http://127.0.0.1:8000/

# 测试个性化问候
curl http://127.0.0.1:8000/hello/张三

# 测试应用信息
curl http://127.0.0.1:8000/info
```

## 📖 代码讲解

### 核心结构

```python
from fastapi import FastAPI

# 1. 创建应用实例
app = FastAPI()

# 2. 定义路径操作
@app.get("/")
def read_root():
    return {"message": "Hello"}

# 3. 运行应用
# uvicorn hello_world:app --reload
```

### 关键概念

#### 1. FastAPI 应用实例

```python
app = FastAPI(
    title="应用标题",          # 显示在文档中
    description="应用描述",    # 显示在文档中
    version="1.0.0"           # API 版本号
)
```

#### 2. 路径操作装饰器

```python
@app.get("/")      # GET 请求
@app.post("/")     # POST 请求
@app.put("/")      # PUT 请求
@app.delete("/")   # DELETE 请求
```

#### 3. 路径参数

```python
@app.get("/hello/{name}")  # name 是路径参数
def say_hello(name: str):   # 必须在函数参数中声明
    return {"message": f"Hello, {name}"}
```

## ✏️ 动手练习

### 练习 1：添加新端点（难度：🟢）

**任务**：在 `hello_world.py` 中添加一个新的端点 `/goodbye/{name}`，返回告别消息。

**要求**：
- 使用 GET 方法
- 接收一个路径参数 `name`
- 返回格式：`{"message": "再见, {name}！", "see_you": true}`

<details>
<summary>点击查看答案</summary>

```python
@app.get("/goodbye/{name}")
def say_goodbye(name: str):
    """
    告别消息
    
    Args:
        name (str): 用户名
    
    Returns:
        dict: 告别消息
    """
    return {
        "message": f"再见, {name}！",
        "see_you": True
    }
```

**测试**：
```bash
curl http://127.0.0.1:8000/goodbye/张三
# 预期输出：{"message":"再见, 张三！","see_you":true}
```

</details>

---

### 练习 2：个人名片 API（难度：🟢）

**任务**：创建一个个人名片 API

**要求**：
1. 创建端点 `/card/{username}`
2. 返回用户的名片信息，包括：
   - username（用户名）
   - title（职位，固定为 "Python 开发者"）
   - skills（技能列表，固定为 ["Python", "FastAPI", "Web 开发"]）
   - experience（经验年限，固定为 3）

<details>
<summary>点击查看答案</summary>

```python
@app.get("/card/{username}")
def get_business_card(username: str):
    """
    获取用户名片
    
    Args:
        username (str): 用户名
    
    Returns:
        dict: 用户名片信息
    """
    return {
        "username": username,
        "title": "Python 开发者",
        "skills": ["Python", "FastAPI", "Web 开发"],
        "experience": 3,
        "contact": f"{username}@example.com"
    }
```

**测试**：
```bash
curl http://127.0.0.1:8000/card/alice
```

**预期输出**：
```json
{
  "username": "alice",
  "title": "Python 开发者",
  "skills": ["Python", "FastAPI", "Web 开发"],
  "experience": 3,
  "contact": "alice@example.com"
}
```

</details>

---

### 练习 3：多个路径参数（难度：🟡）

**任务**：创建一个简单的博客文章 URL 端点

**要求**：
1. 创建端点 `/blog/{year}/{month}/{day}/{slug}`
2. 所有参数都从 URL 中获取
3. 返回包含这些信息的字典

**示例**：
- URL: `/blog/2024/02/15/fastapi-tutorial`
- 返回：
  ```json
  {
    "year": 2024,
    "month": 2,
    "day": 15,
    "slug": "fastapi-tutorial",
    "url": "/blog/2024/02/15/fastapi-tutorial"
  }
  ```

<details>
<summary>点击查看答案</summary>

```python
@app.get("/blog/{year}/{month}/{day}/{slug}")
def get_blog_post(year: int, month: int, day: int, slug: str):
    """
    获取博客文章
    
    Args:
        year (int): 年份
        month (int): 月份
        day (int): 日期
        slug (str): 文章标识符
    
    Returns:
        dict: 博客文章信息
    """
    return {
        "year": year,
        "month": month,
        "day": day,
        "slug": slug,
        "url": f"/blog/{year}/{month}/{day}/{slug}",
        "title": slug.replace("-", " ").title(),
        "date": f"{year}-{month:02d}-{day:02d}"
    }
```

**测试**：
```bash
curl http://127.0.0.1:8000/blog/2024/2/15/fastapi-tutorial
```

**预期输出**：
```json
{
  "year": 2024,
  "month": 2,
  "day": 15,
  "slug": "fastapi-tutorial",
  "url": "/blog/2024/2/15/fastapi-tutorial",
  "title": "Fastapi Tutorial",
  "date": "2024-02-15"
}
```

</details>

---

## 🎯 知识检查

完成练习后，检查你是否理解了以下内容：

- [ ] 我知道如何创建 FastAPI 应用实例
- [ ] 我知道如何定义 GET 端点
- [ ] 我理解路径参数的概念和用法
- [ ] 我知道如何在函数参数中声明路径参数
- [ ] 我知道如何给路径参数添加类型提示
- [ ] 我知道如何返回 JSON 数据
- [ ] 我知道如何使用自动生成的文档
- [ ] 我完成了至少 2 个练习

## 🐛 常见问题

### Q1: 修改代码后没有生效？
**A**: 确保使用了 `--reload` 参数：
```bash
uvicorn hello_world:app --reload
```

### Q2: 端口被占用怎么办？
**A**: 使用不同的端口：
```bash
uvicorn hello_world:app --reload --port 8001
```

### Q3: 如何停止服务器？
**A**: 在终端中按 `Ctrl+C`

### Q4: 路径参数的顺序重要吗？
**A**: 非常重要！路径参数的顺序必须与 URL 路径中的顺序一致。

### Q5: 可以在一个路径中使用多个参数吗？
**A**: 可以！如练习 3 所示，你可以使用多个路径参数。

## 📚 延伸阅读

- [FastAPI 路径操作](https://fastapi.tiangolo.com/tutorial/first-steps/)
- [路径参数](https://fastapi.tiangolo.com/tutorial/path-params/)
- [Pydantic 模型](https://docs.pydantic.dev/)

## 🎉 完成！

恭喜你完成了第一个 FastAPI 示例！

**下一步**：
- 继续学习 [02-路径参数和查询参数](../02-路径参数和查询参数/)
- 或者尝试创建你自己的 API 端点

---

**需要帮助？**
- 查看 [官方文档](https://fastapi.tiangolo.com/)
- 在 [GitHub Discussions](https://github.com/tiangolo/fastapi/discussions) 提问
