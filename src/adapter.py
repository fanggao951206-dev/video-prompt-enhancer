"""
阶段 4: 模型适配器

针对 Seedance / Kling / Veo 三大模型，将补全后的数据适配为各模型专属格式。
"""

import json
from dataclasses import dataclass
from typing import Optional


@dataclass
class ModelAdapter:
    """模型适配器基类"""
    name: str
    display_name: str
    max_length: int
    language: str  # "en" / "zh" / "both"
    structure: str  # "sacs" / "formula" / "json_schema"
    supports_negative: bool

    def adapt(self, completed: dict) -> str:
        raise NotImplementedError


class SeedanceAdapter(ModelAdapter):
    """Seedance 2.0 适配器"""

    def __init__(self):
        super().__init__(
            name="seedance",
            display_name="Seedance 2.0",
            max_length=120,
            language="en",
            structure="sacs",
            supports_negative=False,
        )

    def adapt(self, completed: dict) -> str:
        subject = completed.get("subject", {}).get("en", "a subject")
        action = completed.get("action", {}).get("en", "in motion")
        camera_shot = "medium shot"
        camera_move = "smooth tracking shot"
        lighting = "golden hour lighting"
        color = "warm tones"
        mood = "serene"
        quality = completed.get("quality", "4K cinematic quality")

        if "camera" in completed:
            cam = completed["camera"]
            shot_lib = {"close_up": "close-up", "medium": "medium", "wide": "wide", "long": "long", "low_angle": "low angle"}
            move_lib = {"dolly_in": "slow dolly in", "tracking": "smooth tracking", "orbit": "gentle orbit", "crane_up": "crane up", "steady_tracking": "smooth steadicam tracking"}
            camera_shot = shot_lib.get(cam.get("shot_type", "medium"), "medium") + " shot"
            camera_move = move_lib.get(cam.get("movement", "tracking"), "smooth tracking")

        if "lighting" in completed:
            lighting = completed["lighting"].get("en", "golden hour lighting")

        if "color_grade" in completed:
            color = completed["color_grade"].get("en", "warm tones")

        if completed.get("mood"):
            mood = completed["mood"]

        style_kw = " ".join(completed.get("style_keywords_en", []))
        style_str = f", {style_kw}" if style_kw else ""

        prompt = (
            f"{camera_shot} of {subject} slowly {action}, "
            f"{camera_move}, natural environment. "
            f"{lighting}, {color}{style_str}, {mood} atmosphere. "
            f"{quality}, realistic physics, natural motion."
        )

        return self._truncate(prompt)

    def _truncate(self, prompt: str) -> str:
        words = prompt.split()
        if len(words) > self.max_length:
            return " ".join(words[: self.max_length])
        return prompt


class KlingAdapter(ModelAdapter):
    """可灵 Kling 适配器"""

    def __init__(self):
        super().__init__(
            name="kling",
            display_name="可灵 Kling",
            max_length=200,
            language="zh",
            structure="formula",
            supports_negative=True,
        )

    def adapt(self, completed: dict) -> str:
        subject = completed.get("subject", {}).get("zh", "一个主体")
        action = completed.get("action", {}).get("zh", "运动中")

        camera_shot = "中景镜头"
        camera_move = "跟拍镜头"
        if "camera" in completed:
            cam = completed["camera"]
            shot_lib = {"close_up": "特写镜头", "medium": "中景镜头", "wide": "全景镜头", "long": "远景镜头", "low_angle": "低角度镜头"}
            move_lib = {"dolly_in": "推镜头", "tracking": "跟拍镜头", "orbit": "环绕镜头", "crane_up": "升降镜头", "steady_tracking": "稳定器跟拍"}
            camera_shot = shot_lib.get(cam.get("shot_type", "medium"), "中景镜头")
            camera_move = move_lib.get(cam.get("movement", "tracking"), "跟拍镜头")

        lighting = "黄金时刻光影"
        if "lighting" in completed:
            lighting = completed["lighting"].get("zh", "黄金时刻光影")

        color = "暖色调"
        if "color_grade" in completed:
            color = completed["color_grade"].get("zh", "暖色调")

        mood = "宁静平和"
        if completed.get("mood"):
            mood_map = {
                "serene": "宁静平和", "joyful": "欢乐自由", "tense": "紧张戏剧",
                "mysterious": "神秘氛围", "epic": "宏大壮阔", "romantic": "浪漫温暖",
                "melancholic": "忧郁沉思", "nostalgic": "怀旧亲密",
            }
            mood = mood_map.get(completed["mood"], "宁静平和")

        quality = "4K电影画质"
        if "quality" in completed:
            quality = completed["quality"]

        style_kw = "，".join(completed.get("style_keywords_zh", []))
        style_str = f"，{style_kw}" if style_kw else ""

        prompt = (
            f"{camera_shot}，{lighting}。"
            f"{subject}，{action}，"
            f"{camera_move}，自然场景。"
            f"{color}调色{style_str}，{mood}的氛围，{quality}。避免变形、模糊、穿模。"
        )

        return self._truncate(prompt)

    def _truncate(self, prompt: str) -> str:
        if len(prompt) > self.max_length:
            return prompt[: self.max_length]
        return prompt


class VeoAdapter(ModelAdapter):
    """Google Veo 适配器"""

    def __init__(self):
        super().__init__(
            name="veo",
            display_name="Google Veo",
            max_length=500,
            language="en",
            structure="json_schema",
            supports_negative=True,
        )

    def adapt(self, completed: dict) -> str:
        subject = completed.get("subject", {}).get("en", "a subject")
        action = completed.get("action", {}).get("en", "in motion")

        camera_shot = "medium shot, 35mm lens, shallow depth of field"
        camera_move = "smooth tracking shot"
        if "camera" in completed:
            cam = completed["camera"]
            shot_lib = {
                "close_up": "medium close-up, 85mm lens, shallow depth of field",
                "medium": "medium shot, 50mm lens, balanced depth",
                "wide": "wide shot, 24mm wide angle lens",
                "long": "long shot, 35mm lens, deep focus",
                "low_angle": "low angle shot, 28mm lens, dramatic perspective",
            }
            move_lib = {
                "dolly_in": "slow dolly in",
                "tracking": "smooth tracking shot",
                "orbit": "gentle orbit",
                "crane_up": "crane up reveal",
                "steady_tracking": "smooth steadicam tracking",
            }
            camera_shot = shot_lib.get(cam.get("shot_type", "medium"), camera_shot)
            camera_move = move_lib.get(cam.get("movement", "tracking"), camera_move)

        lighting = "golden hour lighting"
        if "lighting" in completed:
            lighting = completed["lighting"].get("en", "golden hour lighting")

        tone = "warm cinematic tones"
        if "color_grade" in completed:
            tone = completed["color_grade"].get("en", "warm cinematic tones")

        style_kw = completed.get("style_keywords_en", [])
        style_str = f", {', '.join(style_kw)}" if style_kw else ""

        veo_json = {
            "shot": {
                "composition": camera_shot,
                "camera_motion": camera_move,
                "frame_rate": "24fps",
            },
            "subject": {
                "description": subject,
            },
            "scene": {
                "location": "natural environment",
                "time_of_day": "golden hour",
                "environment": "pleasant atmosphere",
            },
            "visual_details": {
                "action": f"slowly {action}",
            },
            "cinematography": {
                "lighting": lighting,
                "tone": f"{tone}{style_str}",
            },
            "visual_rules": {
                "prohibited_elements": ["text overlays", "watermarks"],
            },
        }

        return json.dumps(veo_json, indent=2, ensure_ascii=False)


class ModelAdapterManager:
    """模型适配器管理器"""

    def __init__(self):
        self.adapters = {
            "seedance": SeedanceAdapter(),
            "kling": KlingAdapter(),
            "veo": VeoAdapter(),
        }

    def get_adapter(self, model_name: str) -> ModelAdapter:
        if model_name not in self.adapters:
            raise ValueError(f"不支持的模型: {model_name}")
        return self.adapters[model_name]
