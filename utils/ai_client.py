"""AI客户端 - 使用OpenAI API生成反馈和分析"""
import os
import json
import re
from typing import Optional, Dict
from openai import OpenAI


class AIClient:
    """OpenAI API 客户端"""

    def __init__(self, api_key: str = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "")
        self.client = OpenAI(api_key=self.api_key) if self.api_key else None

    def is_configured(self) -> bool:
        return bool(self.api_key and self.client)

    def generate_feedback(self, raw_input: str, course_topic: str, language: str = "zh-CN") -> Optional[str]:
        """生成课后反馈内容"""
        if not self.is_configured():
            return None

        system_prompts = {
            "zh-CN": "你是一位专业的数学教培老师，负责生成课后反馈。请根据老师提供的信息，生成一份结构清晰、专业温暖的课后反馈。反馈应该包含：1.课程主题 2.学习内容摘要 3.学生表现评价 4.需要加强的知识点 5.课后练习建议。语言温暖、专业，突出学生优点，建设性指出改进处，给出具体可操作的建议。",
            "zh-TW": "你是一位專業的數學補教老師，負責生成課後反饋。請根據老師提供的資訊，生成一份結構清晰、專業溫暖的課後反饋。包含：1.課程主題 2.學習內容摘要 3.學生表現評價 4.需要加強的知識點 5.課後練習建議。語言溫暖、專業，突出學生優點，建設性指出改進處，給出具體可操作的建議。",
            "en": "You are a professional math tutoring teacher. Generate well-structured after-class feedback based on teacher input. Include: 1.Course Topic 2.Learning Summary 3.Student Performance 4.Areas to Improve 5.Practice Suggestions. Be warm, professional, highlight strengths, and provide actionable suggestions."
        }

        language_suffix = {"zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English"}
        system_prompt = system_prompts.get(language, system_prompts["zh-CN"])
        user_prompt = f"课程主题: {course_topic}\n\n老师描述:\n{raw_input}\n\n请用{language_suffix.get(language, '简体中文')}生成反馈。"

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"生成失败: {str(e)}"

    def translate_text(self, text: str, target_language: str) -> Optional[str]:
        """翻译文本"""
        if not self.is_configured():
            return None

        language_names = {"zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English"}
        user_prompt = f"请将以下文本翻译成{language_names.get(target_language, target_language)}。\n\n原文:\n{text}"

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": user_prompt}],
                temperature=0.3,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"翻译失败: {str(e)}"

    def analyze_abilities(self, feedbacks: list, language: str = "zh-CN") -> Optional[Dict]:
        """分析学生能力"""
        if not self.is_configured() or not feedbacks:
            return None

        combined_content = "\n\n".join([
            f"反馈{i+1}: {fb.get('final_content', fb.get('generated_content', ''))}"
            for i, fb in enumerate(feedbacks)
        ])

        system_prompts = {
            "zh-CN": "你是数学教育分析师。根据反馈评估五维能力(0-100分)：1.计算能力 2.概念理解 3.应用能力 4.逻辑推理 5.问题解决。",
            "zh-TW": "你是數學教育分析師。根據反饋評估五維能力(0-100分)：1.計算能力 2.概念理解 3.應用能力 4.邏輯推理 5.問題解決。",
            "en": "You are a math education analyst. Evaluate five abilities (0-100): 1.Calculation 2.Concept Understanding 3.Application 4.Logic 5.Problem Solving."
        }

        language_suffix = {"zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English"}
        user_prompt = f"分析以下反馈，给出各维度评分(0-100)，用{language_suffix.get(language, '简体中文')}简要说明。\n\n{combined_content}\n\nJSON格式返回: {{\"calculation\":85,\"concept_understanding\":78,\"application\":72,\"logic\":80,\"problem_solving\":75,\"summary\":\"分析说明\"}}"

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompts.get(language, system_prompts["zh-CN"])},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.3,
                max_tokens=500
            )
            content = response.choices[0].message.content
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                data = json.loads(json_match.group())
                return {
                    "calculation": data.get("calculation", 50),
                    "concept_understanding": data.get("concept_understanding", 50),
                    "application": data.get("application", 50),
                    "logic": data.get("logic", 50),
                    "problem_solving": data.get("problem_solving", 50),
                    "summary": data.get("summary", "")
                }
            return None
        except:
            return None

    def generate_suggestions(self, abilities: Dict, language: str = "zh-CN") -> Optional[str]:
        """根据能力评估生成上课建议"""
        if not self.is_configured():
            return None

        system_prompts = {
            "zh-CN": "你是数学教培顾问。基于能力评估，为老师提供针对性上课建议。",
            "zh-TW": "你是數學補教顧問。基於能力評估，為老師提供針對性上課建議。",
            "en": "You are a math tutoring consultant. Provide targeted teaching suggestions based on ability assessment."
        }

        language_suffix = {"zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English"}
        user_prompt = f"能力评估: 计算{abilities.get('calculation',50)} 概念理解{abilities.get('concept_understanding',50)} 应用{abilities.get('application',50)} 逻辑{abilities.get('logic',50)} 解决问题{abilities.get('problem_solving',50)}。请用{language_suffix.get(language,'简体中文')}给出：1.最需加强的维度 2.具体上课建议 3.适合的教学策略。"

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompts.get(language, system_prompts["zh-CN"])},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=800
            )
            return response.choices[0].message.content
        except:
            return None
"""AI客户端 - 支持 OpenAI 和 DeepSeek API"""
import os
import json
import re
from typing import Optional, Dict


class AIClient:
    """AI API 客户端"""

    def __init__(self, api_key: str = None, provider: str = "deepseek"):
        """
        初始化AI客户端
        provider: "openai" 或 "deepseek"
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "") or os.getenv("DEEPSEEK_API_KEY", "")
        self.provider = provider
        self.client = None

        if self.api_key:
            if provider == "deepseek":
                from openai import OpenAI
                self.client = OpenAI(
                    api_key=self.api_key,
                    base_url="https://api.deepseek.com"
                )
                self.model = "deepseek-chat"
            else:
                from openai import OpenAI
                self.client = OpenAI(api_key=self.api_key)
                self.model = "gpt-4o-mini"

    def is_configured(self) -> bool:
        return bool(self.api_key and self.client)

    def generate_feedback(self, raw_input: str, course_topic: str, language: str = "zh-CN") -> Optional[str]:
        """生成课后反馈内容"""
        if not self.is_configured():
            return None

        system_prompts = {
            "zh-CN": "你是一位专业的数学教培老师，负责生成课后反馈。请根据老师提供的信息，生成一份结构清晰、专业温暖的课后反馈。反馈应该包含：1.课程主题 2.学习内容摘要 3.学生表现评价 4.需要加强的知识点 5.课后练习建议。语言温暖、专业，突出学生优点，建设性指出改进处，给出具体可操作的建议。",
            "zh-TW": "你是一位專業的數學補教老師，負責生成課後反饋。請根據老師提供的資訊，生成一份結構清晰、專業溫暖的課後反饋。包含：1.課程主題 2.學習內容摘要 3.學生表現評價 4.需要加強的知識點 5.課後練習建議。語言溫暖、專業，突出學生優點，建設性指出改進處，給出具體可操作的建議。",
            "en": "You are a professional math tutoring teacher. Generate well-structured after-class feedback based on teacher input. Include: 1.Course Topic 2.Learning Summary 3.Student Performance 4.Areas to Improve 5.Practice Suggestions. Be warm, professional, highlight strengths, and provide actionable suggestions."
        }

        language_suffix = {"zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English"}
        system_prompt = system_prompts.get(language, system_prompts["zh-CN"])
        user_prompt = f"课程主题: {course_topic}\n\n老师描述:\n{raw_input}\n\n请用{language_suffix.get(language, '简体中文')}生成反馈。"

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"生成失败: {str(e)}"

    def translate_text(self, text: str, target_language: str) -> Optional[str]:
        """翻译文本"""
        if not self.is_configured():
            return None

        language_names = {"zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English"}
        user_prompt = f"请将以下文本翻译成{language_names.get(target_language, target_language)}。\n\n原文:\n{text}"

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": user_prompt}],
                temperature=0.3,
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"翻译失败: {str(e)}"

    def analyze_abilities(self, feedbacks: list, language: str = "zh-CN") -> Optional[Dict]:
        """分析学生能力"""
        if not self.is_configured() or not feedbacks:
            return None

        combined_content = "\n\n".join([
            f"反馈{i+1}: {fb.get('final_content', fb.get('generated_content', ''))}"
            for i, fb in enumerate(feedbacks)
        ])

        system_prompts = {
            "zh-CN": "你是数学教育分析师。根据反馈评估五维能力(0-100分)：1.计算能力 2.概念理解 3.应用能力 4.逻辑推理 5.问题解决。",
            "zh-TW": "你是數學教育分析師。根據反饋評估五維能力(0-100分)：1.計算能力 2.概念理解 3.應用能力 4.邏輯推理 5.問題解決。",
            "en": "You are a math education analyst. Evaluate five abilities (0-100): 1.Calculation 2.Concept Understanding 3.Application 4.Logic 5.Problem Solving."
        }

        language_suffix = {"zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English"}
        user_prompt = f"分析以下反馈，给出各维度评分(0-100)，用{language_suffix.get(language, '简体中文')}简要说明。\n\n{combined_content}\n\nJSON格式返回: {{\"calculation\":85,\"concept_understanding\":78,\"application\":72,\"logic\":80,\"problem_solving\":75,\"summary\":\"分析说明\"}}"

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompts.get(language, system_prompts["zh-CN"])},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.3,
                max_tokens=500
            )
            content = response.choices[0].message.content
            json_match = re.search(r'\{.*\}', content, re.DOTALL)
            if json_match:
                data = json.loads(json_match.group())
                return {
                    "calculation": data.get("calculation", 50),
                    "concept_understanding": data.get("concept_understanding", 50),
                    "application": data.get("application", 50),
                    "logic": data.get("logic", 50),
                    "problem_solving": data.get("problem_solving", 50),
                    "summary": data.get("summary", "")
                }
            return None
        except:
            return None

    def generate_suggestions(self, abilities: Dict, language: str = "zh-CN") -> Optional[str]:
        """根据能力评估生成上课建议"""
        if not self.is_configured():
            return None

        system_prompts = {
            "zh-CN": "你是数学教培顾问。基于能力评估，为老师提供针对性上课建议。",
            "zh-TW": "你是數學補教顧問。基於能力評估，為老師提供針對性上課建議。",
            "en": "You are a math tutoring consultant. Provide targeted teaching suggestions based on ability assessment."
        }

        language_suffix = {"zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English"}
        user_prompt = f"能力评估: 计算{abilities.get('calculation',50)} 概念理解{abilities.get('concept_understanding',50)} 应用{abilities.get('application',50)} 逻辑{abilities.get('logic',50)} 解决问题{abilities.get('problem_solving',50)}。请用{language_suffix.get(language,'简体中文')}给出：1.最需加强的维度 2.具体上课建议 3.适合的教学策略。"

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompts.get(language, system_prompts["zh-CN"])},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7,
                max_tokens=800
            )
            return response.choices[0].message.content
        except:
            return None
