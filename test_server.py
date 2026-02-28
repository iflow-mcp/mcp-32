#!/usr/bin/env python3
import asyncio
import sys
import os

# 添加 src 到路径
sys.path.insert(0, '/app/auto-mcp-upload/data/12739/src')

from piwik_pro_mcp.server import create_mcp_server

async def test_server():
    # 设置测试环境变量
    os.environ["PIWIK_PRO_HOST"] = "test.piwik.pro"
    os.environ["PIWIK_PRO_CLIENT_ID"] = "test_client_id"
    os.environ["PIWIK_PRO_CLIENT_SECRET"] = "test_secret"
    os.environ["PIWIK_PRO_SAFE_MODE"] = "1"

    # 创建服务器
    mcp = create_mcp_server()

    # 获取工具列表
    tools = mcp._tool_manager.list_tools()

    print(f"Total tools: {len(tools)}")
    for tool in tools:
        print(f"  - {tool.name}: {tool.description}")

    return len(tools) > 0

if __name__ == "__main__":
    result = asyncio.run(test_server())
    if result:
        print("✅ Test passed - server has tools")
        sys.exit(0)
    else:
        print("❌ Test failed - no tools found")
        sys.exit(1)