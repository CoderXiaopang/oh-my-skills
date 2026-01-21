# API 文档模板

使用此模板为您的 FastAPI 项目创建完整的 API 文档。

## 文档结构

```markdown
# [项目名称] API 文档

## 基本信息

- **基础URL**: `http://localhost:8000`
- **版本**: v1.0.0
- **认证方式**: [说明认证方式，如 Bearer Token / API Key / 无需认证]
- **联系方式**: [API 负责人联系方式]

## 通用说明

### 请求头

| 请求头 | 必填 | 说明 | 示例 |
|--------|------|------|------|
| Content-Type | 是 | 内容类型 | application/json |
| X-Request-ID | 否 | 请求追踪ID | abc12345 |
| Authorization | 否 | 认证令牌 | Bearer token_xxx |

### 响应格式

所有接口返回统一的 JSON 格式：

\`\`\`json
{
  "success": true,
  "message": "操作成功",
  "data": {
    // 具体数据
  },
  "request_id": "a1b2c3d4"
}
\`\`\`

**字段说明**:
- `success`: 布尔值，表示请求是否成功
- `message`: 字符串，操作结果描述
- `data`: 对象或数组，具体返回的数据
- `request_id`: 字符串，请求追踪ID

### 错误码

| HTTP状态码 | 说明 | 示例 |
|-----------|------|------|
| 200 | 成功 | 请求处理成功 |
| 400 | 请求错误 | 参数验证失败 |
| 401 | 未认证 | 缺少或无效的认证信息 |
| 403 | 权限不足 | 没有访问权限 |
| 404 | 资源不存在 | 请求的资源未找到 |
| 422 | 参数验证失败 | 请求参数不符合要求 |
| 500 | 服务器错误 | 服务器内部错误 |

### 错误响应示例

\`\`\`json
{
  "success": false,
  "message": "参数验证失败: name 不能为空",
  "data": null,
  "request_id": "a1b2c3d4"
}
\`\`\`

## 接口列表

---

### 1. [接口名称]

#### 基本信息

- **接口路径**: `POST /api/v1/endpoint`
- **接口描述**: [详细描述接口的功能和用途]
- **请求方式**: POST
- **Content-Type**: application/json

#### 请求参数

**Body 参数** (JSON格式):

| 参数名 | 类型 | 必填 | 说明 | 默认值 | 约束 | 示例 |
|--------|------|------|------|--------|------|------|
| param1 | string | 是 | 参数说明 | - | 1-100字符 | "测试" |
| param2 | integer | 否 | 参数说明 | 0 | ≥0 | 100 |
| param3 | array | 否 | 参数说明 | [] | 最多10项 | ["a", "b"] |

#### 请求示例

**cURL**:
\`\`\`bash
curl -X POST http://localhost:8000/api/v1/endpoint \\
  -H "Content-Type: application/json" \\
  -H "X-Request-ID: abc123" \\
  -d '{
    "param1": "测试数据",
    "param2": 100
  }'
\`\`\`

**Python**:
\`\`\`python
import requests

url = "http://localhost:8000/api/v1/endpoint"
headers = {
    "Content-Type": "application/json",
    "X-Request-ID": "abc123"
}
data = {
    "param1": "测试数据",
    "param2": 100
}

response = requests.post(url, json=data, headers=headers)
print(response.json())
\`\`\`

**JavaScript**:
\`\`\`javascript
fetch('http://localhost:8000/api/v1/endpoint', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'X-Request-ID': 'abc123'
  },
  body: JSON.stringify({
    param1: '测试数据',
    param2: 100
  })
})
.then(response => response.json())
.then(data => console.log(data));
\`\`\`

#### 响应结果

**成功响应** (HTTP 200):
\`\`\`json
{
  "success": true,
  "message": "处理成功",
  "data": {
    "id": "12345",
    "status": "completed",
    "result": {
      // 具体结果数据
    }
  },
  "request_id": "a1b2c3d4"
}
\`\`\`

**响应字段说明**:

| 字段名 | 类型 | 说明 |
|--------|------|------|
| data.id | string | 记录ID |
| data.status | string | 处理状态 |
| data.result | object | 详细结果 |

**错误响应示例**:

1. 参数验证失败 (HTTP 422):
\`\`\`json
{
  "success": false,
  "message": "参数验证失败: param1 不能为空",
  "data": null,
  "request_id": "a1b2c3d4"
}
\`\`\`

2. 业务逻辑错误 (HTTP 400):
\`\`\`json
{
  "success": false,
  "message": "数据处理失败: 无效的输入格式",
  "data": null,
  "request_id": "a1b2c3d4"
}
\`\`\`

#### 注意事项

- [列出使用此接口时需要注意的事项]
- [性能建议、频率限制等]
- [特殊场景处理说明]

---

[重复上述模板为每个接口创建文档]

---

## 附录

### A. 数据类型说明

#### 枚举类型

**Status 状态码**:
- `pending`: 待处理
- `processing`: 处理中
- `completed`: 已完成
- `failed`: 失败

### B. 变更日志

#### v1.0.0 (2026-01-21)
- 初始版本发布
- 实现基础功能接口

### C. 常见问题

**Q: 如何获取 Request ID？**
A: Request ID 在响应头的 `X-Request-ID` 字段中返回，可用于问题追踪。

**Q: 接口调用频率有限制吗？**
A: [说明频率限制规则]

**Q: 如何处理大批量数据？**
A: [说明批量处理的建议]

### D. 测试环境

- **测试地址**: http://test.example.com
- **测试账号**: [提供测试账号信息]
- **Swagger 文档**: http://localhost:8000/docs
- **ReDoc 文档**: http://localhost:8000/redoc
\`\`\`

## 填写指南

1. **基本信息**: 填写项目基础信息和访问地址
2. **通用说明**: 说明通用的请求/响应格式和错误处理
3. **接口详情**: 为每个 API 端点填写完整信息
4. **请求参数**: 详细列出所有参数及其约束
5. **示例代码**: 提供多种语言的调用示例
6. **响应说明**: 清晰描述返回数据的结构
7. **注意事项**: 补充重要的使用说明

## 文档编写最佳实践

### 1. 保持一致性
- 使用统一的术语和描述风格
- 参数命名保持一致
- 响应格式标准化

### 2. 提供完整示例
- 每个接口都有请求示例
- 包含成功和失败的响应示例
- 提供多种编程语言的调用代码

### 3. 详细的参数说明
- 明确必填/可选
- 说明数据类型和约束
- 提供合理的示例值

### 4. 错误处理说明
- 列出可能的错误场景
- 提供错误码和处理建议
- 包含实际的错误响应示例

### 5. 及时更新
- API 变更时同步更新文档
- 维护变更日志
- 标注废弃接口

### 6. 可测试性
- 提供测试环境信息
- 示例代码可直接运行
- 说明如何验证结果
