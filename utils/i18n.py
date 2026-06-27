"""国际化模块 - 支持简体中文、繁体中文、英语"""
from typing import Dict


class I18n:
    """国际化类"""

    TRANSLATIONS: Dict[str, Dict[str, str]] = {
        "zh-CN": {
            # 导航
            "nav_home": "首页",
            "nav_students": "学生管理",
            "nav_feedback": "生成反馈",
            "nav_archive": "学习档案",
            "nav_analysis": "能力分析",
            # 首页
            "welcome": "欢迎使用数学教培智能反馈系统",
            "total_students": "学生总数",
            "total_feedbacks": "反馈总数",
            "quick_actions": "快捷操作",
            "recent_feedbacks": "最近反馈",
            "no_feedbacks": "暂无反馈记录",
            # 学生管理
            "student_list": "学生列表",
            "add_student": "添加学生",
            "import_students": "导入学生",
            "search_placeholder": "搜索学生姓名或年级...",
            "student_name": "姓名",
            "student_grade": "年级",
            "student_contact": "联系方式",
            "student_notes": "备注",
            "edit": "编辑",
            "delete": "删除",
            "save": "保存",
            "cancel": "取消",
            "confirm_delete": "确认删除",
            "delete_confirm_msg": "确定要删除这个学生吗？",
            "no_students": "暂无学生，请添加或导入",
            "import_success": "成功导入 {count} 名学生",
            "import_failed": "导入失败",
            # 生成反馈
            "select_student": "选择学生",
            "course_topic": "课程主题",
            "topic_placeholder": "例如：一元二次方程求解",
            "raw_input": "课程描述",
            "input_placeholder": "请描述今天的课程内容、学生表现等...",
            "generate": "生成反馈",
            "regenerate": "重新生成",
            "edit_feedback": "编辑反馈",
            "copy_feedback": "复制反馈",
            "copied": "已复制到剪贴板",
            "save_feedback": "保存反馈",
            "feedback_saved": "反馈已保存",
            "generating": "正在生成...",
            "no_api_key": "请先在设置中配置OpenAI API密钥",
            "select_student_first": "请先选择学生",
            # 学习档案
            "student_archive": "学习档案",
            "feedback_history": "反馈历史",
            "no_history": "暂无反馈历史",
            "course": "课程",
            "created_at": "创建时间",
            "view_detail": "查看详情",
            # 能力分析
            "ability_analysis": "能力分析",
            "calculation": "计算能力",
            "concept": "概念理解",
            "application": "应用能力",
            "logic": "逻辑推理",
            "problem_solving": "问题解决",
            "teaching_suggestions": "上课建议",
            "analyze": "开始分析",
            "analyzing": "正在分析...",
            "no_data": "暂无足够数据进行分析",
            "trend_chart": "能力趋势图",
            # 设置
            "settings": "设置",
            "language": "语言",
            "api_key": "OpenAI API密钥",
            "api_key_placeholder": "sk-...",
            "api_key_set": "API密钥已设置",
            "api_key_not_set": "API密钥未设置",
            # 通用
            "loading": "加载中...",
            "error": "错误",
            "success": "成功",
            "confirm": "确认",
        },
        "zh-TW": {
            # 導航
            "nav_home": "首頁",
            "nav_students": "學生管理",
            "nav_feedback": "生成反饋",
            "nav_archive": "學習檔案",
            "nav_analysis": "能力分析",
            # 首頁
            "welcome": "歡迎使用數學補教智能反饋系統",
            "total_students": "學生總數",
            "total_feedbacks": "反饋總數",
            "quick_actions": "快捷操作",
            "recent_feedbacks": "最近反饋",
            "no_feedbacks": "暫無反饋記錄",
            # 學生管理
            "student_list": "學生列表",
            "add_student": "添加學生",
            "import_students": "導入學生",
            "search_placeholder": "搜尋學生姓名或年級...",
            "student_name": "姓名",
            "student_grade": "年級",
            "student_contact": "聯繫方式",
            "student_notes": "備註",
            "edit": "編輯",
            "delete": "刪除",
            "save": "儲存",
            "cancel": "取消",
            "confirm_delete": "確認刪除",
            "delete_confirm_msg": "確定要刪除這個學生嗎？",
            "no_students": "暫無學生，請添加或導入",
            "import_success": "成功導入 {count} 名學生",
            "import_failed": "導入失敗",
            # 生成反饋
            "select_student": "選擇學生",
            "course_topic": "課程主題",
            "topic_placeholder": "例如：一元二次方程式求解",
            "raw_input": "課程描述",
            "input_placeholder": "請描述今天的課程內容、學生表現等...",
            "generate": "生成反饋",
            "regenerate": "重新生成",
            "edit_feedback": "編輯反饋",
            "copy_feedback": "複製反饋",
            "copied": "已複製到剪貼簿",
            "save_feedback": "儲存反饋",
            "feedback_saved": "反饋已儲存",
            "generating": "正在生成...",
            "no_api_key": "請先在設定中配置OpenAI API密鑰",
            "select_student_first": "請先選擇學生",
            # 學習檔案
            "student_archive": "學習檔案",
            "feedback_history": "反饋歷史",
            "no_history": "暫無反饋歷史",
            "course": "課程",
            "created_at": "創建時間",
            "view_detail": "查看詳情",
            # 能力分析
            "ability_analysis": "能力分析",
            "calculation": "計算能力",
            "concept": "概念理解",
            "application": "應用能力",
            "logic": "邏輯推理",
            "problem_solving": "問題解決",
            "teaching_suggestions": "上課建議",
            "analyze": "開始分析",
            "analyzing": "正在分析...",
            "no_data": "暫無足夠數據進行分析",
            "trend_chart": "能力趨勢圖",
            # 設定
            "settings": "設定",
            "language": "語言",
            "api_key": "OpenAI API密鑰",
            "api_key_placeholder": "sk-...",
            "api_key_set": "API密鑰已設定",
            "api_key_not_set": "API密鑰未設定",
            # 通用
            "loading": "載入中...",
            "error": "錯誤",
            "success": "成功",
            "confirm": "確認",
        },
        "en": {
            # Navigation
            "nav_home": "Home",
            "nav_students": "Students",
            "nav_feedback": "Generate Feedback",
            "nav_archive": "Archives",
            "nav_analysis": "Analysis",
            # Home
            "welcome": "Welcome to Math Tutor Feedback System",
            "total_students": "Total Students",
            "total_feedbacks": "Total Feedbacks",
            "quick_actions": "Quick Actions",
            "recent_feedbacks": "Recent Feedbacks",
            "no_feedbacks": "No feedback records yet",
            # Student Management
            "student_list": "Student List",
            "add_student": "Add Student",
            "import_students": "Import Students",
            "search_placeholder": "Search by name or grade...",
            "student_name": "Name",
            "student_grade": "Grade",
            "student_contact": "Contact",
            "student_notes": "Notes",
            "edit": "Edit",
            "delete": "Delete",
            "save": "Save",
            "cancel": "Cancel",
            "confirm_delete": "Confirm Delete",
            "delete_confirm_msg": "Are you sure you want to delete this student?",
            "no_students": "No students yet. Add or import students.",
            "import_success": "Successfully imported {count} students",
            "import_failed": "Import failed",
            # Generate Feedback
            "select_student": "Select Student",
            "course_topic": "Course Topic",
            "topic_placeholder": "e.g., Solving Quadratic Equations",
            "raw_input": "Course Description",
            "input_placeholder": "Describe today's lesson content, student performance, etc...",
            "generate": "Generate Feedback",
            "regenerate": "Regenerate",
            "edit_feedback": "Edit Feedback",
            "copy_feedback": "Copy Feedback",
            "copied": "Copied to clipboard",
            "save_feedback": "Save Feedback",
            "feedback_saved": "Feedback saved",
            "generating": "Generating...",
            "no_api_key": "Please configure OpenAI API key in settings first",
            "select_student_first": "Please select a student first",
            # Archives
            "student_archive": "Student Archives",
            "feedback_history": "Feedback History",
            "no_history": "No feedback history",
            "course": "Course",
            "created_at": "Created At",
            "view_detail": "View Detail",
            # Analysis
            "ability_analysis": "Ability Analysis",
            "calculation": "Calculation",
            "concept": "Concept Understanding",
            "application": "Application",
            "logic": "Logic",
            "problem_solving": "Problem Solving",
            "teaching_suggestions": "Teaching Suggestions",
            "analyze": "Analyze",
            "analyzing": "Analyzing...",
            "no_data": "Not enough data for analysis",
            "trend_chart": "Ability Trend Chart",
            # Settings
            "settings": "Settings",
            "language": "Language",
            "api_key": "OpenAI API Key",
            "api_key_placeholder": "sk-...",
            "api_key_set": "API key configured",
            "api_key_not_set": "API key not set",
            # Common
            "loading": "Loading...",
            "error": "Error",
            "success": "Success",
            "confirm": "Confirm",
        }
    }

    def __init__(self, language: str = "zh-CN"):
        self.language = language

    def t(self, key: str, **kwargs) -> str:
        """翻译文本"""
        text = self.TRANSLATIONS.get(self.language, self.TRANSLATIONS["zh-CN"]).get(key, key)
        if kwargs:
            text = text.format(**kwargs)
        return text

    def set_language(self, language: str):
        """设置语言"""
        if language in self.TRANSLATIONS:
            self.language = language

    @property
    def available_languages(self) -> list:
        """获取可用语言列表"""
        return [
            {"value": "zh-CN", "label": "简体中文"},
            {"value": "zh-TW", "label": "繁體中文"},
            {"value": "en", "label": "English"},
        ]
