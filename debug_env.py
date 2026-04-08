#!/usr/bin/env python
"""详细测试 MubertClient (MiniMax Music) 的 API 调用"""

import asyncio
import sys
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from clients.mubert_client import MubertClient
from config import config


async def test_mubert_call():
    print("=" * 60)
    print("测试 MubertClient (MiniMax Music) 详细调用")
    print("=" * 60)

    # 检查配置
    if not config.api.minimax_api_key:
        print("❌ MINIMAX_API_KEY 未配置")
        return

    print(f"✅ MINIMAX_API_KEY 已配置 (前8位: {config.api.minimax_api_key[:8]}...)")

    client = MubertClient()
    print("正在调用 generate_stream(genre='ambient', mood='calm', duration=15)...")

    try:
        result = await client.generate_stream(
            genre="ambient",
            mood="calm",
            duration=15
        )
        if result and Path(result).exists():
            print(f"✅ 成功！音频保存至: {result}")
        else:
            print("⚠️ 调用返回 None，未生成音频")
    except Exception as e:
        print(f"❌ 调用抛出异常: {type(e).__name__}: {e}")
        traceback.print_exc()


async def test_with_extra_args():
    print("\n" + "=" * 60)
    print("测试传入额外参数 lyrics 是否兼容")
    print("=" * 60)

    client = MubertClient()
    try:
        result = await client.generate_stream(
            genre="ambient",
            mood="calm",
            duration=10,
            lyrics="test lyrics"  # 额外参数
        )
        if result:
            print(f"✅ 传入额外参数成功，输出: {result}")
        else:
            print("⚠️ 传入额外参数返回 None")
    except TypeError as e:
        print(f"❌ 不兼容额外参数: {e}")
        print("   需要在 generate_stream 中添加 **kwargs")
    except Exception as e:
        print(f"❌ 其他异常: {e}")


if __name__ == "__main__":
    asyncio.run(test_mubert_call())
    asyncio.run(test_with_extra_args())