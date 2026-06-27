"""学生能力分析模块 - 分析学生反馈数据，生成能力评估和上课建议"""
from typing import Dict, List, Optional, Tuple
from datetime import datetime


class StudentAnalyzer:
    """学生能力分析器"""

    # 能力维度中文名称映射
    ABILITY_NAMES = {
        "calculation": "计算能力",
        "concept_understanding": "概念理解",
        "application": "应用能力",
        "logic": "逻辑推理",
        "problem_solving": "问题解决"
    }

    # 能力维度英文名称映射
    ABILITY_NAMES_EN = {
        "calculation": "Calculation",
        "concept_understanding": "Concept Understanding",
        "application": "Application",
        "logic": "Logical Reasoning",
        "problem_solving": "Problem Solving"
    }

    @staticmethod
    def calculate_trends(history: List[Dict]) -> Dict[str, List[float]]:
        """计算能力历史趋势"""
        trends = {
            "calculation": [],
            "concept_understanding": [],
            "application": [],
            "logic": [],
            "problem_solving": [],
            "dates": []
        }

        for record in history:
            trends["calculation"].append(record.get("calculation", 50))
            trends["concept_understanding"].append(record.get("concept_understanding", 50))
            trends["application"].append(record.get("application", 50))
            trends["logic"].append(record.get("logic", 50))
            trends["problem_solving"].append(record.get("problem_solving", 50))
            trends["dates"].append(record.get("analysis_date", ""))

        return trends

    @staticmethod
    def get_weakest_abilities(scores: Dict[str, float], threshold: float = 60) -> List[Tuple[str, float]]:
        """获取最需要加强的能力维度"""
        abilities = [
            ("calculation", scores.get("calculation", 50)),
            ("concept_understanding", scores.get("concept_understanding", 50)),
            ("application", scores.get("application", 50)),
            ("logic", scores.get("logic", 50)),
            ("problem_solving", scores.get("problem_solving", 50))
        ]
        # 按分数升序排列
        abilities.sort(key=lambda x: x[1])
        # 只返回低于阈值的
        return [(name, score) for name, score in abilities if score < threshold]

    @staticmethod
    def get_strongest_abilities(scores: Dict[str, float], threshold: float = 75) -> List[Tuple[str, float]]:
        """获取最强的能力维度"""
        abilities = [
            ("calculation", scores.get("calculation", 50)),
            ("concept_understanding", scores.get("concept_understanding", 50)),
            ("application", scores.get("application", 50)),
            ("logic", scores.get("logic", 50)),
            ("problem_solving", scores.get("problem_solving", 50))
        ]
        # 按分数降序排列
        abilities.sort(key=lambda x: x[1], reverse=True)
        # 只返回高于阈值的
        return [(name, score) for name, score in abilities if score >= threshold]

    @staticmethod
    def calculate_average(scores: Dict[str, float]) -> float:
        """计算能力平均分"""
        values = [
            scores.get("calculation", 50),
            scores.get("concept_understanding", 50),
            scores.get("application", 50),
            scores.get("logic", 50),
            scores.get("problem_solving", 50)
        ]
        return sum(values) / len(values)

    @staticmethod
    def get_ability_level(average: float) -> Tuple[str, str]:
        """根据平均分判断能力等级"""
        if average >= 85:
            return "excellent", "优秀"
        elif average >= 75:
            return "good", "良好"
        elif average >= 60:
            return "average", "中等"
        else:
            return "needs_improvement", "需加强"

    @staticmethod
    def format_ability_report(scores: Dict[str, float], language: str = "zh-CN") -> str:
        """格式化能力报告"""
        if language == "zh-CN" or language == "zh-TW":
            return StudentAnalyzer._format_report_zh(scores)
        else:
            return StudentAnalyzer._format_report_en(scores)

    @staticmethod
    def _format_report_zh(scores: Dict[str, float]) -> str:
        """中文格式报告"""
        avg = StudentAnalyzer.calculate_average(scores)
        level, level_text = StudentAnalyzer.get_ability_level(avg)
        weakest = StudentAnalyzer.get_weakest_abilities(scores)
        strongest = StudentAnalyzer.get_strongest_abilities(scores)

        lines = [
            f"综合能力评级：{level_text}（{avg:.1f}分）",
            "",
            "各维度评分：",
            f"  - 计算能力：{scores.get('calculation', 50):.0f}分",
            f"  - 概念理解：{scores.get('concept_understanding', 50):.0f}分",
            f"  - 应用能力：{scores.get('application', 50):.0f}分",
            f"  - 逻辑推理：{scores.get('logic', 50):.0f}分",
            f"  - 解决问题：{scores.get('problem_solving', 50):.0f}分",
            "",
        ]

        if strongest:
            names = [StudentAnalyzer.ABILITY_NAMES.get(s[0], s[0]) for s in strongest]
            lines.append(f"优势领域：{', '.join(names)}")

        if weakest:
            names = [StudentAnalyzer.ABILITY_NAMES.get(w[0], w[0]) for w in weakest]
            lines.append(f"需加强：{', '.join(names)}")

        return "\n".join(lines)

    @staticmethod
    def _format_report_en(scores: Dict[str, float]) -> str:
        """英文格式报告"""
        avg = StudentAnalyzer.calculate_average(scores)
        level, level_text = StudentAnalyzer.get_ability_level(avg)
        weakest = StudentAnalyzer.get_weakest_abilities(scores)
        strongest = StudentAnalyzer.get_strongest_abilities(scores)

        lines = [
            f"Overall Rating: {level_text} ({avg:.1f}/100)",
            "",
            "Dimension Scores:",
            f"  - Calculation: {scores.get('calculation', 50):.0f}",
            f"  - Concept Understanding: {scores.get('concept_understanding', 50):.0f}",
            f"  - Application: {scores.get('application', 50):.0f}",
            f"  - Logical Reasoning: {scores.get('logic', 50):.0f}",
            f"  - Problem Solving: {scores.get('problem_solving', 50):.0f}",
            "",
        ]

        if strongest:
            names = [StudentAnalyzer.ABILITY_NAMES_EN.get(s[0], s[0]) for s in strongest]
            lines.append(f"Strengths: {', '.join(names)}")

        if weakest:
            names = [StudentAnalyzer.ABILITY_NAMES_EN.get(w[0], w[0]) for w in weakest]
            lines.append(f"Areas to Improve: {', '.join(names)}")

        return "\n".join(lines)
