"""
阶段 1: 用户输入解析器

将用户简单的自然语言描述解析为结构化 JSON。
"""


class InputParser:
    """解析用户简单输入，提取结构化创作意图"""

    def parse(self, user_input: str) -> dict:
        """
        解析用户输入，提取 4 个核心维度

        Args:
            user_input: 用户原始输入，如 "一只猫在跑"

        Returns:
            dict: {
                "subject": {"zh": str, "en": str, "details": str},
                "action": {"zh": str, "en": str, "motion_type": str},
                "environment": {"zh": str|null, "en": str|null, "time_of_day": str|null},
                "mood": str|null,
                "missing_dimensions": list[str],
            }
        """
        # 简化实现：实际应用中应使用 LLM 进行智能解析
        # 这里提供基于规则的基础解析

        result = {
            "subject": {"zh": user_input, "en": user_input, "details": "auto-parsed"},
            "action": {"zh": None, "en": None, "motion_type": None},
            "environment": {"zh": None, "en": None, "time_of_day": None},
            "mood": None,
            "missing_dimensions": [],
        }

        # 运动类型映射
        motion_map = {
            "跑": "linear_forward",
            "走": "linear_forward",
            "飞": "vertical",
            "转": "rotational",
            "跳": "vertical",
            "游": "linear_forward",
            "跳舞": "rotational",
            "running": "linear_forward",
            "walking": "linear_forward",
            "flying": "vertical",
            "turning": "rotational",
            "swimming": "linear_forward",
            "dancing": "rotational",
        }

        # 情绪映射
        mood_map = {
            "开心": "joyful",
            "悲伤": "melancholic",
            "紧张": "tense",
            "浪漫": "romantic",
            "宏伟": "epic",
            "神秘": "mysterious",
            "宁静": "serene",
            "happy": "joyful",
            "sad": "melancholic",
            "tense": "tense",
            "romantic": "romantic",
            "epic": "epic",
            "mysterious": "mysterious",
            "serene": "serene",
        }

        # 简单提取动作
        for zh_key, motion in motion_map.items():
            if zh_key in user_input:
                result["action"]["zh"] = zh_key
                result["action"]["en"] = zh_key
                result["action"]["motion_type"] = motion
                break

        # 简单提取情绪
        for zh_key, mood in mood_map.items():
            if zh_key in user_input:
                result["mood"] = mood
                break

        # 确定缺失维度
        if result["action"]["zh"] is None:
            result["missing_dimensions"].append("action")
        if result["environment"]["zh"] is None:
            result["missing_dimensions"].append("environment")
        if result["mood"] is None:
            result["missing_dimensions"].append("mood")

        # 始终需要补全的维度
        for dim in ["camera", "style", "lighting", "color_grade", "quality"]:
            if dim not in result["missing_dimensions"]:
                result["missing_dimensions"].append(dim)

        return result
