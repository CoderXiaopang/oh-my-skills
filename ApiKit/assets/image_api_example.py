"""
图片处理 API 调用示例
展示如何使用多种格式（base64、URL、文件上传）调用图片处理接口
"""

import requests
import base64
import json
from pathlib import Path
from typing import Optional


class ImageAPIClient:
    """图片处理 API 客户端"""
    
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()
    
    def _make_request(self, endpoint: str, method: str = "POST", **kwargs):
        """统一的请求处理"""
        url = f"{self.base_url}{endpoint}"
        response = self.session.request(method, url, **kwargs)
        
        # 打印请求ID和响应
        request_id = response.headers.get('X-Request-ID', 'N/A')
        print(f"Request ID: {request_id}")
        
        result = response.json()
        
        if result.get("success"):
            print(f"✓ Success: {result.get('message')}")
            return result.get('data')
        else:
            print(f"✗ Error: {result.get('message')}")
            return None
    
    # ==================== 方式 1: JSON 传参 ====================
    
    def process_image_from_base64(self, base64_string: str):
        """
        使用 base64 编码字符串调用接口
        
        Args:
            base64_string: 图片的 base64 编码（可带或不带 data:image 前缀）
        """
        print("\n[方式1] 使用 base64 字符串...")
        return self._make_request(
            "/api/v1/process-image",
            json={"image_base64": base64_string}
        )
    
    def process_image_from_url(self, image_url: str):
        """
        使用 URL 调用接口
        
        Args:
            image_url: 图片的 HTTP/HTTPS URL
        """
        print("\n[方式1] 使用图片 URL...")
        return self._make_request(
            "/api/v1/process-image",
            json={"image_url": image_url}
        )
    
    def process_image_from_path(self, local_path: str):
        """
        使用服务器本地路径调用接口（仅适用于服务器可访问的路径）
        
        Args:
            local_path: 服务器端的本地文件路径
        """
        print("\n[方式1] 使用服务器本地路径...")
        return self._make_request(
            "/api/v1/process-image",
            json={"image_path": local_path}
        )
    
    # ==================== 方式 2: 文件上传 ====================
    
    def upload_image_file(self, file_path: str):
        """
        使用文件上传方式调用接口
        
        Args:
            file_path: 本地图片文件路径
        """
        print("\n[方式2] 上传本地文件...")
        
        if not Path(file_path).exists():
            print(f"✗ 文件不存在: {file_path}")
            return None
        
        with open(file_path, 'rb') as f:
            files = {'file': (Path(file_path).name, f, 'image/png')}
            return self._make_request("/api/v1/upload-image", files=files)
    
    # ==================== 方式 3: 混合模式（推荐）====================
    
    def flexible_request(
        self,
        image_base64: Optional[str] = None,
        image_url: Optional[str] = None,
        file_path: Optional[str] = None
    ):
        """
        最灵活的调用方式，支持同时传递多种格式
        
        Args:
            image_base64: base64 编码的图片
            image_url: 图片 URL
            file_path: 本地文件路径（用于上传）
        """
        print("\n[方式3-混合] 灵活传参...")
        
        # 准备表单数据
        data = {}
        files = {}
        
        if image_base64:
            data['image_base64'] = image_base64
        if image_url:
            data['image_url'] = image_url
        if file_path and Path(file_path).exists():
            with open(file_path, 'rb') as f:
                files['file'] = (Path(file_path).name, f.read(), 'image/png')
        
        return self._make_request(
            "/api/v1/flexible-image",
            data=data if data else None,
            files=files if files else None
        )


# ==================== 工具函数 ====================

def image_to_base64(image_path: str, include_prefix: bool = True) -> str:
    """
    将本地图片转换为 base64 字符串
    
    Args:
        image_path: 图片文件路径
        include_prefix: 是否包含 data:image/xxx;base64, 前缀
    
    Returns:
        base64 编码的字符串
    """
    with open(image_path, 'rb') as f:
        encoded = base64.b64encode(f.read()).decode('utf-8')
    
    if include_prefix:
        # 根据文件扩展名确定 MIME 类型
        suffix = Path(image_path).suffix.lower()
        mime_map = {
            '.png': 'image/png',
            '.jpg': 'image/jpeg',
            '.jpeg': 'image/jpeg',
            '.gif': 'image/gif',
            '.webp': 'image/webp'
        }
        mime_type = mime_map.get(suffix, 'image/png')
        return f"data:{mime_type};base64,{encoded}"
    
    return encoded


# ==================== 使用示例 ====================

def main():
    """演示各种调用方式"""
    
    # 初始化客户端
    client = ImageAPIClient(base_url="http://localhost:8000")
    
    # 示例 1: 使用 base64
    print("\n" + "="*50)
    print("示例 1: 使用 base64 编码")
    print("="*50)
    
    # 方法 A: 从本地文件生成 base64
    local_image = "./test_image.png"
    if Path(local_image).exists():
        base64_str = image_to_base64(local_image)
        result = client.process_image_from_base64(base64_str)
        print(f"处理结果: {result}")
    
    # 方法 B: 直接使用已有的 base64 字符串
    # base64_data = "data:image/png;base64,iVBORw0KGgoAAAANS..."
    # result = client.process_image_from_base64(base64_data)
    
    # 示例 2: 使用 URL
    print("\n" + "="*50)
    print("示例 2: 使用图片 URL")
    print("="*50)
    
    image_url = "https://example.com/sample.jpg"
    result = client.process_image_from_url(image_url)
    print(f"处理结果: {result}")
    
    # 示例 3: 文件上传
    print("\n" + "="*50)
    print("示例 3: 文件上传")
    print("="*50)
    
    if Path(local_image).exists():
        result = client.upload_image_file(local_image)
        print(f"处理结果: {result}")
    
    # 示例 4: 混合模式（最灵活）
    print("\n" + "="*50)
    print("示例 4: 混合模式")
    print("="*50)
    
    # 可以同时提供多种格式，接口会按优先级选择
    result = client.flexible_request(
        # image_base64=base64_str,  # 优先级 2
        image_url=image_url,       # 优先级 3
        # file_path=local_image    # 优先级 1（最高）
    )
    print(f"处理结果: {result}")
    
    # 示例 5: 使用自定义 Request ID
    print("\n" + "="*50)
    print("示例 5: 使用自定义 Request ID 追踪请求")
    print("="*50)
    
    custom_request_id = "my-custom-request-12345"
    response = requests.post(
        "http://localhost:8000/api/v1/process-image",
        json={"image_url": image_url},
        headers={"X-Request-ID": custom_request_id}
    )
    print(f"自定义 Request ID: {custom_request_id}")
    print(f"响应 Request ID: {response.headers.get('X-Request-ID')}")
    print(f"结果: {response.json()}")


# ==================== 错误处理示例 ====================

def error_handling_examples():
    """演示各种错误场景的处理"""
    
    client = ImageAPIClient()
    
    print("\n" + "="*50)
    print("错误处理示例")
    print("="*50)
    
    # 1. 未提供任何图片输入
    print("\n[错误1] 未提供图片输入:")
    client._make_request("/api/v1/process-image", json={})
    
    # 2. 无效的 base64 字符串
    print("\n[错误2] 无效的 base64:")
    client.process_image_from_base64("invalid_base64_string!!!")
    
    # 3. 无法访问的 URL
    print("\n[错误3] 无法访问的 URL:")
    client.process_image_from_url("https://invalid-url-12345.com/image.png")
    
    # 4. 不存在的本地文件
    print("\n[错误4] 不存在的文件:")
    client.upload_image_file("./nonexistent_file.png")


if __name__ == "__main__":
    # 运行主要示例
    main()
    
    # 运行错误处理示例（可选）
    # error_handling_examples()
