"""数据库模块 - 使用SQLite存储学生和反馈数据"""
import sqlite3
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Any
import uuid


class Database:
    """数据库管理类"""

    def __init__(self, db_path: str = "./data/math_tutor.db"):
        """初始化数据库连接"""
        self.db_path = db_path
        # 确保数据目录存在
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _get_connection(self) -> sqlite3.Connection:
        """获取数据库连接"""
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _init_db(self):
        """初始化数据库表结构"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            # 学生表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS students (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL,
                    grade TEXT,
                    contact TEXT,
                    notes TEXT,
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    is_deleted INTEGER DEFAULT 0
                )
            """)
            # 反馈表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS feedbacks (
                    id TEXT PRIMARY KEY,
                    student_id TEXT NOT NULL,
                    course_topic TEXT,
                    raw_input TEXT,
                    generated_content TEXT,
                    final_content TEXT,
                    language TEXT DEFAULT 'zh-CN',
                    created_at TEXT NOT NULL,
                    updated_at TEXT NOT NULL,
                    FOREIGN KEY (student_id) REFERENCES students(id)
                )
            """)
            # 能力评分表
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS ability_scores (
                    id TEXT PRIMARY KEY,
                    student_id TEXT NOT NULL,
                    calculation REAL DEFAULT 50,
                    concept_understanding REAL DEFAULT 50,
                    application REAL DEFAULT 50,
                    logic REAL DEFAULT 50,
                    problem_solving REAL DEFAULT 50,
                    analysis_date TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    FOREIGN KEY (student_id) REFERENCES students(id)
                )
            """)
            conn.commit()

    # ============ 学生相关操作 ============

    def add_student(self, name: str, grade: str = None, contact: str = None, notes: str = None) -> str:
        """添加学生"""
        student_id = str(uuid.uuid4())
        now = datetime.now().isoformat()
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO students (id, name, grade, contact, notes, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (student_id, name, grade, contact, notes, now, now))
            conn.commit()
        return student_id

    def get_student(self, student_id: str) -> Optional[Dict[str, Any]]:
        """获取单个学生信息"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM students WHERE id = ? AND is_deleted = 0", (student_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_all_students(self, include_deleted: bool = False) -> List[Dict[str, Any]]:
        """获取所有学生"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            if include_deleted:
                cursor.execute("SELECT * FROM students ORDER BY name")
            else:
                cursor.execute("SELECT * FROM students WHERE is_deleted = 0 ORDER BY name")
            return [dict(row) for row in cursor.fetchall()]

    def update_student(self, student_id: str, **kwargs) -> bool:
        """更新学生信息"""
        allowed_fields = ['name', 'grade', 'contact', 'notes']
        updates = {k: v for k, v in kwargs.items() if k in allowed_fields}
        if not updates:
            return False
        updates['updated_at'] = datetime.now().isoformat()
        set_clause = ", ".join([f"{k} = ?" for k in updates.keys()])
        values = list(updates.values()) + [student_id]
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"UPDATE students SET {set_clause} WHERE id = ?", values)
            conn.commit()
            return cursor.rowcount > 0

    def delete_student(self, student_id: str, soft: bool = True) -> bool:
        """删除学生"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            if soft:
                cursor.execute("UPDATE students SET is_deleted = 1, updated_at = ? WHERE id = ?",
                             (datetime.now().isoformat(), student_id))
            else:
                cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))
            conn.commit()
            return cursor.rowcount > 0

    def search_students(self, keyword: str) -> List[Dict[str, Any]]:
        """搜索学生"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM students
                WHERE is_deleted = 0 AND (name LIKE ? OR grade LIKE ?)
                ORDER BY name
            """, (f"%{keyword}%", f"%{keyword}%"))
            return [dict(row) for row in cursor.fetchall()]

    # ============ 反馈相关操作 ============

    def add_feedback(self, student_id: str, course_topic: str = None,
                     raw_input: str = None, generated_content: str = None,
                     final_content: str = None, language: str = "zh-CN") -> str:
        """添加反馈"""
        feedback_id = str(uuid.uuid4())
        now = datetime.now().isoformat()
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO feedbacks
                (id, student_id, course_topic, raw_input, generated_content, final_content, language, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (feedback_id, student_id, course_topic, raw_input, generated_content,
                  final_content or generated_content, language, now, now))
            conn.commit()
        return feedback_id

    def get_feedback(self, feedback_id: str) -> Optional[Dict[str, Any]]:
        """获取单条反馈"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM feedbacks WHERE id = ?", (feedback_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_student_feedbacks(self, student_id: str) -> List[Dict[str, Any]]:
        """获取学生的所有反馈"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM feedbacks
                WHERE student_id = ?
                ORDER BY created_at DESC
            """, (student_id,))
            return [dict(row) for row in cursor.fetchall()]

    def update_feedback(self, feedback_id: str, **kwargs) -> bool:
        """更新反馈"""
        allowed_fields = ['course_topic', 'raw_input', 'generated_content', 'final_content', 'language']
        updates = {k: v for k, v in kwargs.items() if k in allowed_fields}
        if not updates:
            return False
        updates['updated_at'] = datetime.now().isoformat()
        set_clause = ", ".join([f"{k} = ?" for k in updates.keys()])
        values = list(updates.values()) + [feedback_id]
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(f"UPDATE feedbacks SET {set_clause} WHERE id = ?", values)
            conn.commit()
            return cursor.rowcount > 0

    def delete_feedback(self, feedback_id: str) -> bool:
        """删除反馈"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM feedbacks WHERE id = ?", (feedback_id,))
            conn.commit()
            return cursor.rowcount > 0

    def get_recent_feedbacks(self, limit: int = 10) -> List[Dict[str, Any]]:
        """获取最近的反馈"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT f.*, s.name as student_name
                FROM feedbacks f
                JOIN students s ON f.student_id = s.id
                WHERE s.is_deleted = 0
                ORDER BY f.created_at DESC
                LIMIT ?
            """, (limit,))
            return [dict(row) for row in cursor.fetchall()]

    # ============ 能力评分相关操作 ============

    def save_ability_scores(self, student_id: str, scores: Dict[str, float], analysis_date: str = None) -> str:
        """保存能力评分"""
        score_id = str(uuid.uuid4())
        now = datetime.now().isoformat()
        date = analysis_date or datetime.now().strftime("%Y-%m-%d")
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO ability_scores
                (id, student_id, calculation, concept_understanding, application, logic, problem_solving, analysis_date, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (score_id, student_id, scores.get('calculation', 50),
                  scores.get('concept_understanding', 50), scores.get('application', 50),
                  scores.get('logic', 50), scores.get('problem_solving', 50), date, now))
            conn.commit()
        return score_id

    def get_latest_ability_scores(self, student_id: str) -> Optional[Dict[str, Any]]:
        """获取最新的能力评分"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM ability_scores
                WHERE student_id = ?
                ORDER BY analysis_date DESC
                LIMIT 1
            """, (student_id,))
            row = cursor.fetchone()
            return dict(row) if row else None

    def get_ability_history(self, student_id: str) -> List[Dict[str, Any]]:
        """获取能力评分历史"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM ability_scores
                WHERE student_id = ?
                ORDER BY analysis_date ASC
            """, (student_id,))
            return [dict(row) for row in cursor.fetchall()]

    # ============ 统计相关 ============

    def get_stats(self) -> Dict[str, int]:
        """获取统计数据"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) as count FROM students WHERE is_deleted = 0")
            student_count = cursor.fetchone()['count']
            cursor.execute("SELECT COUNT(*) as count FROM feedbacks")
            feedback_count = cursor.fetchone()['count']
            return {
                'student_count': student_count,
                'feedback_count': feedback_count
            }
