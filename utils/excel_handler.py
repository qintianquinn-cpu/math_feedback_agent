"""Excel处理模块 - 导入/导出学生数据"""
import pandas as pd
from typing import List, Dict, Tuple, Optional
from pathlib import Path


class ExcelHandler:
    """Excel处理类"""

    REQUIRED_COLUMNS = ["姓名", "姓名", "name", "Name"]  # 支持不同表头
    GRADE_COLUMNS = ["年级", "年級", "grade", "Grade", "Class"]
    CONTACT_COLUMNS = ["联系方式", "聯繫方式", "contact", "Contact", "Phone", "电话"]
    NOTES_COLUMNS = ["备注", "備註", "notes", "Notes", "备注信息"]

    @staticmethod
    def find_column(df: pd.DataFrame, candidates: List[str]) -> Optional[str]:
        """在DataFrame中查找匹配的列"""
        for col in candidates:
            if col in df.columns:
                return col
        return None

    @classmethod
    def import_students(cls, file_path: str) -> Tuple[List[Dict], List[str]]:
        """
        从Excel文件导入学生数据
        返回: (成功导入的学生列表, 错误信息列表)
        """
        errors = []
        students = []

        try:
            # 读取Excel文件
            if file_path.endswith('.csv'):
                df = pd.read_csv(file_path)
            else:
                df = pd.read_excel(file_path)

            # 查找必要列
            name_col = cls.find_column(df, cls.REQUIRED_COLUMNS)
            if not name_col:
                errors.append("无法找到'姓名'列")
                return [], errors

            # 查找可选列
            grade_col = cls.find_column(df, cls.GRADE_COLUMNS)
            contact_col = cls.find_column(df, cls.CONTACT_COLUMNS)
            notes_col = cls.find_column(df, cls.NOTES_COLUMNS)

            # 处理每一行
            for idx, row in df.iterrows():
                name = str(row[name_col]).strip() if pd.notna(row[name_col]) else ""
                if not name:
                    errors.append(f"第{idx+2}行：姓名为空")
                    continue

                student = {
                    "name": name,
                    "grade": str(row[grade_col]).strip() if grade_col and pd.notna(row.get(grade_col)) else None,
                    "contact": str(row[contact_col]).strip() if contact_col and pd.notna(row.get(contact_col)) else None,
                    "notes": str(row[notes_col]).strip() if notes_col and pd.notna(row.get(notes_col)) else None,
                }
                students.append(student)

            return students, errors

        except Exception as e:
            errors.append(f"读取文件失败: {str(e)}")
            return [], errors

    @staticmethod
    def export_students(students: List[Dict], output_path: str) -> bool:
        """导出学生数据到Excel"""
        try:
            df = pd.DataFrame(students)
            df.columns = ["姓名", "年级", "联系方式", "备注"]
            df.to_excel(output_path, index=False)
            return True
        except Exception:
            return False

    @staticmethod
    def get_template_path() -> str:
        """获取Excel模板文件路径"""
        return "./data/student_template.xlsx"

    @staticmethod
    def create_template(output_path: str = None) -> str:
        """创建导入模板文件"""
        output_path = output_path or "./data/student_template.xlsx"
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)

        template_df = pd.DataFrame({
            "姓名": ["张三", "李四"],
            "年级": ["初二", "初三"],
            "联系方式": ["13800138000", "13900139000"],
            "备注": ["", ""]
        })
        template_df.to_excel(output_path, index=False)
        return output_path
