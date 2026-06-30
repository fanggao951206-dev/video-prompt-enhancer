"""
简单示例：单模型提示词增强
"""

import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.pipeline import VideoPromptEnhancer


def main():
    enhancer = VideoPromptEnhancer()

    # 示例 1: 基础增强
    print("=" * 60)
    print("示例 1: 基础增强 — '一只猫在跑' → 可灵")
    print("=" * 60)
    result = enhancer.enhance(
        user_input="一只猫在跑",
        target_model="kling",
        style_packs=["cinematic"],
    )
    print(f"\n模型: {result['metadata']['target_model']}")
    print(f"增强提示词:\n{result['enhanced_prompt']}")
    print(f"\n补全维度: {result['metadata']['dimensions_filled']}")
    print(f"验证状态: {result['metadata']['validation']}")

    # 示例 2: Seedance 适配
    print("\n" + "=" * 60)
    print("示例 2: Seedance 适配 — '一只猫在跑' → Seedance")
    print("=" * 60)
    result = enhancer.enhance(
        user_input="一只猫在跑",
        target_model="seedance",
        style_packs=["cinematic"],
    )
    print(f"\n模型: {result['metadata']['target_model']}")
    print(f"增强提示词:\n{result['enhanced_prompt']}")

    # 示例 3: Veo 适配
    print("\n" + "=" * 60)
    print("示例 3: Veo 适配 — '一只猫在跑' → Veo")
    print("=" * 60)
    result = enhancer.enhance(
        user_input="一只猫在跑",
        target_model="veo",
        style_packs=["cinematic"],
    )
    print(f"\n模型: {result['metadata']['target_model']}")
    print(f"增强提示词:\n{result['enhanced_prompt']}")


if __name__ == "__main__":
    main()
