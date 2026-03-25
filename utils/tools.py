"""
工具函数模块，提供常用的工具函数，如加载环境变量、获取文件类型、获取项目根目录等。
"""
import os
import base64
import time
import json
from dotenv import load_dotenv
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

def load_api_key(*args) -> str | dict:
    """
    载入环境变量中的API密钥
    Args:
        *args: 可变参数，表示要获取的环境变量名称，可以是一个或多个
    Returns:
        str | dict: 如果只传入一个环境变量名称，返回该环境变量的值（字符串）。如果传入多个环境变量名称，返回一个字典，键为环境变量名称，值为对应的环境变量值。
    """
    load_dotenv(verbose=True)

    if len(args) == 1:
        return os.getenv(args[0])
    else : # 支持获取多个环境变量
        result = {}
        for key in args:
            result[key] = os.getenv(key)
        return result

def get_file_type(filename):
    """
    获取文件的扩展名作为文件类型
    Args:
        filename (str): 文件名或文件路径
    Returns:
        str: 文件的扩展名（不带点），转换为小写
    """
    return os.path.splitext(filename)[1].lower().replace('.', '', 1)

def get_project_root() -> str:
    """
    获取项目根目录的绝对路径
    Returns:
        str: 项目根目录的绝对路径
    """
    # path_tool.py -> utils/ -> MovieAgent/
    project_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return project_path

def get_abs_path(relative_path: str) -> str:
    """
    将相对路径转换为绝对路径
    Args:
        relative_path (str): 相对于项目根目录的路径
    Returns:
        str: 绝对路径
    """
    return os.path.join(get_project_root(), relative_path)

def base64url_encode(data: bytes) -> str:
    """
    base64url编码：将输入的字节数据进行Base64URL编码，并去掉末尾的等号（=）填充字符，返回一个适合在URL中使用的字符串。
    Args:
        data (bytes): 要编码的字节数据
    Returns:
        str: Base64URL编码后的字符串
    """
    return base64.urlsafe_b64encode(data).rstrip(b'=').decode('ascii')

def jwt_token_generate(secret_key: str, kid: str, sub: str, expire_sec=600) -> str:
    """
    生成Ed25519签名的JWT令牌
    Args:
        secret_key (str): PEM格式的Ed25519私钥字符串
        kid (str): 凭据ID
        sub (str): 项目ID
        expire_sec (int): 有效时长，秒
    Returns:
        str: JWT令牌字符串
    """
    # 1. 生成Header
    header = {
        "alg": "EdDSA",
        "kid": kid
    }
    # 2. 生成Payload
    now = int(time.time())
    payload = {
        "sub": sub,
        "iat": now - 30,       # iat: 当前时间前30秒
        "exp": now + expire_sec
    }
    # 3. Base64URL编码
    header_b64 = base64url_encode(json.dumps(header, separators=(',', ':')).encode())
    payload_b64 = base64url_encode(json.dumps(payload, separators=(',', ':')).encode())
    message = f"{header_b64}.{payload_b64}".encode()
    # 4. 签名 (Ed25519)。
    # 加载PEM格式的私钥
    private_key = Ed25519PrivateKey.from_private_bytes(base64.b64decode(secret_key))
    signature = private_key.sign(message)
    signature_b64 = base64url_encode(signature)
    # 5. 拼接JWT
    token = f"{header_b64}.{payload_b64}.{signature_b64}"
    return token

# DASHSCOPE
DASHSCOPE_API_KEY = load_api_key("DASHSCOPE_API_KEY")
# HEFENG
HEFENG_API_HOST = load_api_key("HEFENG_API_HOST")
HEFENG_SECRET_KEY = load_api_key("HEFENG_SECRET_KEY")
HEFENG_KID = load_api_key("HEFENG_KID")
HEFENG_SUB = load_api_key("HEFENG_SUB")
HEFENG_JWT_TOKEN = jwt_token_generate(HEFENG_SECRET_KEY, kid=HEFENG_KID, sub=HEFENG_SUB)

if __name__ == "__main__":
    # load_api_key("DASHSCOPE_API_KEY")
    print("DASHSCOPE_API_KEY:", DASHSCOPE_API_KEY)
    # get_file_type("example.txt")
    print("文件类型:", get_file_type("example.txt"))
    # get_project_root()
    print("项目根目录:", get_project_root())
    # get_abs_path("config/rag.yaml")
    print("绝对路径示例:", get_abs_path("config/rag.yaml"))
    # jwt_token_generate(HEFENG_SECRET_KEY, kid=HEFENG_KID, sub=HEFENG_SUB)
    print("和风JWT-TOKEN:", HEFENG_JWT_TOKEN)
