#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
API 调用示例代码模板

此模板展示如何优雅地调用 FastAPI 接口，包括：
- 完整的错误处理
- 请求重试机制
- 日志记录
- 超时控制
- 批量调用
"""

import requests
import json
import time
from typing import Dict, Any, Optional, List
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# ============================================================================
# 配置部分
# ============================================================================

class APIConfig:
    """API 配置"""
    BASE_URL = "http://localhost:8000"
    API_VERSION = "v1"
    TIMEOUT = 30  # 超时时间（秒）
    MAX_RETRIES = 3  # 最大重试次数
    
    # 可选：认证信息
    API_KEY = None  # 如果需要认证，在这里设置
    
    @classmethod
    def get_base_url(cls) -> str:
        """获取基础 URL"""
        return f"{cls.BASE_URL}/api/{cls.API_VERSION}"


# ============================================================================
# API 客户端类
# ============================================================================

class APIClient:
    """API 客户端封装"""
    
    def __init__(self, config: APIConfig = None):
        """
        初始化 API 客户端
        
        Args:
            config: API 配置对象
        """
        self.config = config or APIConfig()
        self.session = self._create_session()
    
    def _create_session(self) -> requests.Session:
        """创建带重试机制的 Session"""
        session = requests.Session()
        
        # 配置重试策略
        retry_strategy = Retry(
            total=self.config.MAX_RETRIES,
            backoff_factor=1,  # 重试间隔：1s, 2s, 4s...
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=["HEAD", "GET", "PUT", "DELETE", "OPTIONS", "TRACE", "POST"]
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount("http://", adapter)
        session.mount("https://", adapter)
        
        return session
    
    def _get_headers(self, custom_headers: Dict[str, str] = None) -> Dict[str, str]:
        """
        构建请求头
        
        Args:
            custom_headers: 自定义请求头
            
        Returns:
            完整的请求头字典
        """
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        
        # 添加认证信息
        if self.config.API_KEY:
            headers["Authorization"] = f"Bearer {self.config.API_KEY}"
        
        # 合并自定义请求头
        if custom_headers:
            headers.update(custom_headers)
        
        return headers
    
    def _handle_response(self, response: requests.Response) -> Dict[str, Any]:
        """
        处理响应
        
        Args:
            response: requests 响应对象
            
        Returns:
            解析后的响应数据
            
        Raises:
            Exception: 请求失败时抛出异常
        """
        try:
            response.raise_for_status()
            result = response.json()
            
            # 检查业务状态
            if not result.get("success"):
                raise Exception(f"业务错误: {result.get('message', '未知错误')}")
            
            return result
            
        except requests.exceptions.HTTPError as e:
            error_msg = f"HTTP 错误 {response.status_code}"
            try:
                error_detail = response.json()
                error_msg += f": {error_detail.get('message', str(e))}"
            except:
                error_msg += f": {str(e)}"
            raise Exception(error_msg)
        
        except requests.exceptions.Timeout:
            raise Exception("请求超时")
        
        except requests.exceptions.ConnectionError:
            raise Exception("连接失败，请检查网络或服务是否可用")
        
        except json.JSONDecodeError:
            raise Exception("响应格式错误，无法解析 JSON")
    
    def post(self, endpoint: str, data: Dict[str, Any], 
             headers: Dict[str, str] = None) -> Dict[str, Any]:
        """
        发送 POST 请求
        
        Args:
            endpoint: API 端点（不含基础URL）
            data: 请求数据
            headers: 自定义请求头
            
        Returns:
            响应数据
        """
        url = f"{self.config.get_base_url()}{endpoint}"
        
        response = self.session.post(
            url,
            json=data,
            headers=self._get_headers(headers),
            timeout=self.config.TIMEOUT
        )
        
        return self._handle_response(response)
    
    def get(self, endpoint: str, params: Dict[str, Any] = None,
            headers: Dict[str, str] = None) -> Dict[str, Any]:
        """
        发送 GET 请求
        
        Args:
            endpoint: API 端点
            params: 查询参数
            headers: 自定义请求头
            
        Returns:
            响应数据
        """
        url = f"{self.config.get_base_url()}{endpoint}"
        
        response = self.session.get(
            url,
            params=params,
            headers=self._get_headers(headers),
            timeout=self.config.TIMEOUT
        )
        
        return self._handle_response(response)


# ============================================================================
# 具体接口调用函数
# ============================================================================

def call_example_api(client: APIClient, param1: str, param2: int = 0) -> Dict[str, Any]:
    """
    调用示例接口
    
    Args:
        client: API 客户端
        param1: 参数1说明
        param2: 参数2说明
        
    Returns:
        API 响应中的 data 字段
    """
    print(f"\n{'='*60}")
    print(f"调用接口: /example")
    print(f"参数: param1={param1}, param2={param2}")
    print(f"{'='*60}")
    
    try:
        # 发送请求
        result = client.post(
            endpoint="/example",
            data={
                "param1": param1,
                "param2": param2
            },
            headers={
                "X-Request-ID": f"example-{int(time.time())}"
            }
        )
        
        # 输出结果
        print(f"✓ 调用成功")
        print(f"  消息: {result.get('message')}")
        print(f"  Request ID: {result.get('request_id')}")
        print(f"  返回数据:")
        print(f"  {json.dumps(result.get('data'), ensure_ascii=False, indent=2)}")
        
        return result.get("data")
        
    except Exception as e:
        print(f"✗ 调用失败: {str(e)}")
        return None


def batch_call_example(client: APIClient, test_cases: List[tuple]) -> List[Dict[str, Any]]:
    """
    批量调用接口
    
    Args:
        client: API 客户端
        test_cases: 测试用例列表 [(param1, param2), ...]
        
    Returns:
        结果列表
    """
    print(f"\n{'='*60}")
    print(f"批量调用: {len(test_cases)} 个请求")
    print(f"{'='*60}")
    
    results = []
    success_count = 0
    fail_count = 0
    
    for i, (param1, param2) in enumerate(test_cases, 1):
        print(f"\n[{i}/{len(test_cases)}] 处理: {param1}")
        
        try:
            result = client.post(
                endpoint="/example",
                data={"param1": param1, "param2": param2}
            )
            
            results.append(result.get("data"))
            success_count += 1
            print(f"  ✓ 成功")
            
        except Exception as e:
            results.append(None)
            fail_count += 1
            print(f"  ✗ 失败: {str(e)}")
        
        # 避免请求过快，适当延迟
        time.sleep(0.1)
    
    print(f"\n批量调用完成: 成功 {success_count}, 失败 {fail_count}")
    return results


# ============================================================================
# 高级功能示例
# ============================================================================

def retry_on_failure_example(client: APIClient, max_attempts: int = 3):
    """
    失败重试示例
    
    Args:
        client: API 客户端
        max_attempts: 最大尝试次数
    """
    print(f"\n{'='*60}")
    print(f"失败重试示例 (最多 {max_attempts} 次)")
    print(f"{'='*60}")
    
    for attempt in range(1, max_attempts + 1):
        print(f"\n尝试 {attempt}/{max_attempts}...")
        
        try:
            result = call_example_api(client, "retry_test", attempt)
            if result:
                print("✓ 成功，停止重试")
                return result
        except Exception as e:
            print(f"✗ 第 {attempt} 次尝试失败: {str(e)}")
            
            if attempt < max_attempts:
                wait_time = 2 ** attempt  # 指数退避
                print(f"等待 {wait_time} 秒后重试...")
                time.sleep(wait_time)
            else:
                print("✗ 已达到最大重试次数")
                return None


def async_polling_example(client: APIClient, task_id: str, 
                          max_wait: int = 60, interval: int = 5):
    """
    异步任务轮询示例
    
    Args:
        client: API 客户端
        task_id: 任务ID
        max_wait: 最大等待时间（秒）
        interval: 轮询间隔（秒）
    """
    print(f"\n{'='*60}")
    print(f"轮询任务状态: {task_id}")
    print(f"{'='*60}")
    
    start_time = time.time()
    
    while time.time() - start_time < max_wait:
        try:
            result = client.get(
                endpoint=f"/tasks/{task_id}",
            )
            
            status = result.get("data", {}).get("status")
            print(f"任务状态: {status}")
            
            if status == "completed":
                print("✓ 任务完成")
                return result.get("data")
            elif status == "failed":
                print("✗ 任务失败")
                return None
            
            time.sleep(interval)
            
        except Exception as e:
            print(f"✗ 查询失败: {str(e)}")
            time.sleep(interval)
    
    print("✗ 超时：任务未在规定时间内完成")
    return None


# ============================================================================
# 主函数 - 演示各种使用场景
# ============================================================================

def main():
    """主函数"""
    
    print("=" * 60)
    print("FastAPI 调用示例程序")
    print("=" * 60)
    
    # 创建 API 客户端
    client = APIClient()
    
    # 示例1: 基本调用
    print("\n【示例1】基本调用")
    call_example_api(client, "测试数据", 100)
    
    # 示例2: 参数验证错误处理
    print("\n【示例2】参数验证错误")
    call_example_api(client, "", -1)
    
    # 示例3: 批量调用
    print("\n【示例3】批量调用")
    test_cases = [
        ("case1", 10),
        ("case2", 20),
        ("case3", 30),
    ]
    batch_call_example(client, test_cases)
    
    # 示例4: 失败重试
    print("\n【示例4】失败重试")
    retry_on_failure_example(client, max_attempts=3)
    
    # 示例5: 健康检查
    print("\n【示例5】健康检查")
    try:
        response = requests.get(
            f"{APIConfig.BASE_URL}/health",
            timeout=5
        )
        print(f"✓ 服务状态: {response.json()}")
    except Exception as e:
        print(f"✗ 健康检查失败: {str(e)}")
    
    print("\n" + "=" * 60)
    print("示例程序执行完成")
    print("=" * 60)


# ============================================================================
# 便捷函数 - 可直接使用
# ============================================================================

def quick_call(endpoint: str, data: Dict[str, Any] = None, 
               method: str = "POST") -> Optional[Dict[str, Any]]:
    """
    快速调用接口（不需要创建客户端）
    
    Args:
        endpoint: 接口端点
        data: 请求数据
        method: 请求方法
        
    Returns:
        响应数据或 None
    """
    client = APIClient()
    
    try:
        if method.upper() == "POST":
            return client.post(endpoint, data or {})
        elif method.upper() == "GET":
            return client.get(endpoint, data)
        else:
            raise ValueError(f"不支持的方法: {method}")
    except Exception as e:
        print(f"快速调用失败: {str(e)}")
        return None


if __name__ == "__main__":
    main()
