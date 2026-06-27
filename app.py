"""数学教培智能反馈系统 - 主应用"""
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from pathlib import Path

# 导入工具模块
from utils.database import Database
from utils.ai_client import AIClient
from utils.i18n import I18n
from utils.excel_handler import ExcelHandler
from utils.student_analyzer import StudentAnalyzer

# 页面配置
st.set_page_config(
    page_title="数学教培反馈系统",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS
st.markdown("""
<style>
.main-header {
    font-size: 2rem;
    font-weight: 600;
    color: #4A90D9;
    margin-bottom: 1rem;
}
.card {
    background: #f8f9fa;
    border-radius: 8px;
    padding: 1rem;
    margin: 0.5rem 0;
}
.stat-card {
    background: linear-gradient(135deg, #4A90D9 0%, #5CAB7D 100%);
    color: white;
    border-radius: 12px;
    padding: 1.5rem;
    text-align: center;
}
.stat-number {
    font-size: 2.5rem;
    font-weight: 700;
}
.stat-label {
    font-size: 0.9rem;
    opacity: 0.9;
}
.feedback-box {
    background: #fff;
    border: 1px solid #e0e0e0;
    border-radius: 8px;
    padding: 1rem;
    min-height: 200px;
}
</style>
""", unsafe_allow_html=True)


# ==================== 初始化 ====================

def init_session_state():
    """初始化会话状态"""
    if 'db' not in st.session_state:
        st.session_state.db = Database()
    if 'ai' not in st.session_state:
        st.session_state.ai = AIClient(provider="deepseek")
    if 'i18n' not in st.session_state:
        st.session_state.i18n = I18n()
    if 'current_page' not in st.session_state:
        st.session_state.current_page = "home"
    if 'api_key_configured' not in st.session_state:
        st.session_state.api_key_configured = st.session_state.ai.is_configured()


def t(key: str, **kwargs) -> str:
    """翻译辅助函数"""
    return st.session_state.i18n.t(key, **kwargs)


init_session_state()


# ==================== 侧边栏 ====================

def render_sidebar():
    """渲染侧边栏"""
    with st.sidebar:
        st.markdown("### 📐 数学教培反馈")

        # 语言切换
        language = st.selectbox(
            t("language"),
            options=["zh-CN", "zh-TW", "en"],
            format_func=lambda x: {"zh-CN": "简体中文", "zh-TW": "繁體中文", "en": "English"}[x],
            index=["zh-CN", "zh-TW", "en"].index(st.session_state.i18n.language)
        )
        if language != st.session_state.i18n.language:
            st.session_state.i18n.set_language(language)
            st.rerun()

        st.divider()

        # API设置
        with st.expander(t("settings"), expanded=True):
            provider = st.selectbox(
                "API提供商",
                options=["deepseek", "openai"],
                format_func=lambda x: {"deepseek": "DeepSeek", "openai": "OpenAI"}[x],
                index=0
            )
            api_key_input = st.text_input(
                t("api_key"),
                type="password",
                placeholder="sk-...",
                help="DeepSeek: platform.deepseek.com | OpenAI: platform.openai.com"
            )
            if api_key_input:
                st.session_state.ai = AIClient(api_key=api_key_input, provider=provider)
                st.session_state.api_key_configured = st.session_state.ai.is_configured()
                if st.session_state.api_key_configured:
                    st.success(t("api_key_set"))

            st.session_state.api_key_configured = st.session_state.ai.is_configured()
            if not st.session_state.api_key_configured:
                st.warning(t("api_key_not_set"))

        st.divider()

        # 导航菜单
        pages = [
            ("home", "🏠", t("nav_home")),
            ("students", "👥", t("nav_students")),
            ("feedback", "✍️", t("nav_feedback")),
            ("archive", "📁", t("nav_archive")),
            ("analysis", "📈", t("nav_analysis")),
        ]

        for page_id, icon, label in pages:
            if st.button(f"{icon} {label}", use_container_width=True,
                        type="primary" if st.session_state.current_page == page_id else "secondary"):
                st.session_state.current_page = page_id
                st.rerun()


# ==================== 页面：首页 ====================

def render_home_page():
    """渲染首页"""
    stats = st.session_state.db.get_stats()
    recent = st.session_state.db.get_recent_feedbacks(5)

    st.markdown('<p class="main-header">👋 ' + t("welcome") + '</p>')

    # 统计卡片
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="stat-card">
            <div class="stat-number">{stats['student_count']}</div>
            <div class="stat-label">{t("total_students")}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="stat-card" style="background: linear-gradient(135deg, #5CAB7D 0%, #F5A623 100%);">
            <div class="stat-number">{stats['feedback_count']}</div>
            <div class="stat-label">{t("total_feedbacks")}</div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    # 快捷操作
    st.subheader(t("quick_actions"))
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("➕ " + t("add_student"), use_container_width=True):
            st.session_state.current_page = "students"
            st.rerun()
    with col2:
        if st.button("✍️ " + t("nav_feedback"), use_container_width=True):
            st.session_state.current_page = "feedback"
            st.rerun()
    with col3:
        if st.button("📊 " + t("nav_analysis"), use_container_width=True):
            st.session_state.current_page = "analysis"
            st.rerun()

    st.divider()

    # 最近反馈
    st.subheader(t("recent_feedbacks"))
    if recent:
        for fb in recent:
            with st.expander(f"📝 {fb.get('student_name', '')} - {fb.get('course_topic', '')[:30]}...", expanded=False):
                content = fb.get('final_content', fb.get('generated_content', ''))
                st.markdown(content[:500] + "..." if len(content) > 500 else content)
                st.caption(f"{t('created_at')}: {fb.get('created_at', '')[:10]}")
    else:
        st.info(t("no_feedbacks"))


# ==================== 页面：学生管理 ====================

def render_students_page():
    """渲染学生管理页面"""
    st.subheader("👥 " + t("student_list"))

    # 工具栏
    col1, col2, col3 = st.columns([3, 1, 1])
    with col1:
        search = st.text_input("", placeholder=t("search_placeholder"), label_visibility="collapsed")
    with col2:
        if st.button("➕ " + t("add_student"), use_container_width=True):
            st.session_state.show_add_form = True
    with col3:
        uploaded_file = st.file_uploader("", type=["xlsx", "xls", "csv"], label_visibility="collapsed")
        if uploaded_file:
            with st.spinner(t("loading")):
                students, errors = ExcelHandler.import_students(uploaded_file)
                if students:
                    for s in students:
                        st.session_state.db.add_student(s['name'], s.get('grade'), s.get('contact'), s.get('notes'))
                    st.success(t("import_success", count=len(students)))
                elif errors:
                    for err in errors:
                        st.error(err)

    # 添加学生表单
    if st.session_state.get('show_add_form', False):
        with st.form("add_student_form"):
            st.markdown("#### " + t("add_student"))
            name = st.text_input(t("student_name"))
            grade = st.text_input(t("student_grade"))
            contact = st.text_input(t("student_contact"))
            notes = st.text_area(t("student_notes"), height=80)
            col1, col2 = st.columns(2)
            with col1:
                submitted = st.form_submit_button(t("save"), type="primary")
            with col2:
                cancelled = st.form_submit_button(t("cancel"))
            if submitted and name:
                st.session_state.db.add_student(name, grade, contact, notes)
                st.success(t("success"))
                st.session_state.show_add_form = False
                st.rerun()
            if cancelled:
                st.session_state.show_add_form = False
                st.rerun()

    st.divider()

    # 学生列表
    if search:
        students = st.session_state.db.search_students(search)
    else:
        students = st.session_state.db.get_all_students()

    if students:
        for student in students:
            with st.container():
                col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
                with col1:
                    st.markdown(f"**{student['name']}**")
                    st.caption(f"{t('student_grade')}: {student.get('grade', '-') or '-'}")
                with col2:
                    if st.button(t("edit"), key=f"edit_{student['id']}", use_container_width=True):
                        st.session_state.edit_student_id = student['id']
                with col3:
                    if st.button(t("nav_archive"), key=f"archive_{student['id']}", use_container_width=True):
                        st.session_state.selected_student_id = student['id']
                        st.session_state.current_page = "archive"
                        st.rerun()
                with col4:
                    if st.button(t("delete"), key=f"del_{student['id']}", use_container_width=True):
                        st.session_state.db.delete_student(student['id'])
                        st.rerun()
                st.divider()
    else:
        st.info(t("no_students"))

    # 编辑学生弹窗
    if st.session_state.get('edit_student_id'):
        student = st.session_state.db.get_student(st.session_state.edit_student_id)
        if student:
            with st.form("edit_student_form"):
                st.markdown(f"#### {t('edit')}: {student['name']}")
                name = st.text_input(t("student_name"), value=student['name'])
                grade = st.text_input(t("student_grade"), value=student.get('grade', '') or '')
                contact = st.text_input(t("student_contact"), value=student.get('contact', '') or '')
                notes = st.text_area(t("student_notes"), value=student.get('notes', '') or '', height=80)
                col1, col2 = st.columns(2)
                with col1:
                    submitted = st.form_submit_button(t("save"), type="primary")
                with col2:
                    cancelled = st.form_submit_button(t("cancel"))
                if submitted:
                    st.session_state.db.update_student(st.session_state.edit_student_id,
                                                      name=name, grade=grade, contact=contact, notes=notes)
                    st.success(t("success"))
                    st.session_state.edit_student_id = None
                    st.rerun()
                if cancelled:
                    st.session_state.edit_student_id = None
                    st.rerun()


# ==================== 页面：生成反馈 ====================

def render_feedback_page():
    """渲染生成反馈页面"""
    st.subheader("✍️ " + t("nav_feedback"))

    # 检查API配置
    if not st.session_state.api_key_configured:
        st.warning(t("no_api_key"))
        return

    # 学生选择
    students = st.session_state.db.get_all_students()
    student_options = {s['id']: f"{s['name']} ({s.get('grade', '-')})" for s in students}

    if not student_options:
        st.info(t("no_students"))
        return

    selected_student = st.selectbox(t("select_student"), options=list(student_options.keys()),
                                     format_func=lambda x: student_options[x])

    if not selected_student:
        return

    # 课程信息
    course_topic = st.text_input(t("course_topic"), placeholder=t("topic_placeholder"))

    # 课程描述输入区
    raw_input = st.text_area(t("raw_input"), placeholder=t("input_placeholder"), height=150)

    # 生成按钮
    col1, col2 = st.columns([1, 1])
    with col1:
        generate_clicked = st.button("✨ " + t("generate"), type="primary", use_container_width=True)
    with col2:
        save_clicked = st.button("💾 " + t("save_feedback"), use_container_width=True)

    # 生成反馈
    if generate_clicked and course_topic and raw_input:
        with st.spinner(t("generating")):
            feedback = st.session_state.ai.generate_feedback(
                raw_input=raw_input,
                course_topic=course_topic,
                language=st.session_state.i18n.language
            )
            if feedback:
                st.session_state.generated_feedback = feedback
            else:
                st.error(t("error"))

    # 反馈编辑区
    if 'generated_feedback' in st.session_state:
        st.markdown("---")
        st.subheader(t("edit_feedback"))

        # 可编辑的文本框
        edited_feedback = st.text_area(
            "",
            value=st.session_state.generated_feedback,
            height=300,
            label_visibility="collapsed"
        )

        # 操作按钮
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("📋 " + t("copy_feedback"), use_container_width=True):
                st.code(edited_feedback)
                st.success(t("copied"))
        with col2:
            if st.button("🔄 " + t("regenerate"), use_container_width=True):
                if course_topic and raw_input:
                    with st.spinner(t("generating")):
                        feedback = st.session_state.ai.generate_feedback(
                            raw_input=raw_input,
                            course_topic=course_topic,
                            language=st.session_state.i18n.language
                        )
                        if feedback:
                            st.session_state.generated_feedback = feedback
                            st.rerun()
        with col3:
            if st.button("✅ " + t("save"), use_container_width=True):
                st.session_state.db.add_feedback(
                    student_id=selected_student,
                    course_topic=course_topic,
                    raw_input=raw_input,
                    generated_content=st.session_state.generated_feedback,
                    final_content=edited_feedback,
                    language=st.session_state.i18n.language
                )
                st.success(t("feedback_saved"))
                st.balloons()


# ==================== 页面：学习档案 ====================

def render_archive_page():
    """渲染学习档案页面"""
    st.subheader("📁 " + t("student_archive"))

    # 学生选择
    students = st.session_state.db.get_all_students()
    student_options = {s['id']: f"{s['name']} ({s.get('grade', '-')})" for s in students}

    if not student_options:
        st.info(t("no_students"))
        return

    # 如果有预选的学生，优先使用
    default_idx = 0
    if st.session_state.get('selected_student_id') and st.session_state.selected_student_id in student_options:
        default_idx = list(student_options.keys()).index(st.session_state.selected_student_id)

    selected_student = st.selectbox(t("select_student"), options=list(student_options.keys()),
                                     format_func=lambda x: student_options[x], index=default_idx)

    if not selected_student:
        return

    # 获取学生信息和反馈历史
    student = st.session_state.db.get_student(selected_student)
    feedbacks = st.session_state.db.get_student_feedbacks(selected_student)

    # 学生概览
    if student:
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(t("student_name"), student['name'])
        with col2:
            st.metric(t("student_grade"), student.get('grade', '-') or '-')
        with col3:
            st.metric("反馈总数", len(feedbacks))

    st.divider()

    # 反馈历史时间线
    st.subheader(t("feedback_history"))

    if feedbacks:
        for fb in feedbacks:
            with st.expander(f"📝 {fb.get('course_topic', '课程')} - {fb.get('created_at', '')[:10]}", expanded=False):
                content = fb.get('final_content', fb.get('generated_content', ''))
                st.markdown(content)
    else:
        st.info(t("no_history"))


# ==================== 页面：能力分析 ====================

def render_analysis_page():
    """渲染能力分析页面"""
    st.subheader("📈 " + t("ability_analysis"))

    # 检查API配置
    if not st.session_state.api_key_configured:
        st.warning(t("no_api_key"))
        return

    # 学生选择
    students = st.session_state.db.get_all_students()
    student_options = {s['id']: f"{s['name']} ({s.get('grade', '-')})" for s in students}

    if not student_options:
        st.info(t("no_students"))
        return

    selected_student = st.selectbox(t("select_student"), options=list(student_options.keys()),
                                     format_func=lambda x: student_options[x])

    if not selected_student:
        return

    # 获取反馈历史
    feedbacks = st.session_state.db.get_student_feedbacks(selected_student)

    if len(feedbacks) < 2:
        st.info(t("no_data"))
        return

    # 分析按钮
    if st.button("🔍 " + t("analyze"), type="primary"):
        with st.spinner(t("analyzing")):
            # 调用AI分析
            abilities = st.session_state.ai.analyze_abilities(
                feedbacks=feedbacks,
                language=st.session_state.i18n.language
            )

            if abilities:
                # 保存评分
                st.session_state.db.save_ability_scores(selected_student, abilities)
                st.session_state.current_abilities = abilities

                # 生成建议
                suggestions = st.session_state.ai.generate_suggestions(
                    abilities=abilities,
                    language=st.session_state.i18n.language
                )
                st.session_state.current_suggestions = suggestions
            else:
                st.error(t("error"))

    # 显示分析结果
    if 'current_abilities' in st.session_state:
        abilities = st.session_state.current_abilities

        # 雷达图
        st.subheader(t("ability_analysis"))

        categories = [
            t("calculation"),
            t("concept"),
            t("application"),
            t("logic"),
            t("problem_solving")
        ]
        values = [
            abilities.get('calculation', 50),
            abilities.get('concept_understanding', 50),
            abilities.get('application', 50),
            abilities.get('logic', 50),
            abilities.get('problem_solving', 50)
        ]
        values.append(values[0])  # 闭合图形
        categories.append(categories[0])

        fig = go.Figure()
        fig.add_trace(go.Scatterpolar(
            r=values,
            theta=categories,
            fill='toself',
            fillcolor='rgba(74, 144, 217, 0.3)',
            line=dict(color='#4A90D9'),
            marker=dict(color='#4A90D9')
        ))
        fig.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100])),
            showlegend=False,
            height=350
        )
        st.plotly_chart(fig, use_container_width=True)

        # 详细评分
        col1, col2, col3, col4, col5 = st.columns(5)
        with col1:
            st.metric(t("calculation"), f"{abilities.get('calculation', 50):.0f}")
        with col2:
            st.metric(t("concept"), f"{abilities.get('concept_understanding', 50):.0f}")
        with col3:
            st.metric(t("application"), f"{abilities.get('application', 50):.0f}")
        with col4:
            st.metric(t("logic"), f"{abilities.get('logic', 50):.0f}")
        with col5:
            st.metric(t("problem_solving"), f"{abilities.get('problem_solving', 50):.0f}")

        # 上课建议
        if 'current_suggestions' in st.session_state:
            st.divider()
            st.subheader(t("teaching_suggestions"))
            st.markdown(st.session_state.current_suggestions)

    # 趋势图
    history = st.session_state.db.get_ability_history(selected_student)
    if len(history) >= 2:
        st.divider()
        st.subheader(t("trend_chart"))

        df = pd.DataFrame(history)
        fig = px.line(
            df,
            x='analysis_date',
            y=['calculation', 'concept_understanding', 'application', 'logic', 'problem_solving'],
            labels={
                'calculation': t('calculation'),
                'concept_understanding': t('concept'),
                'application': t('application'),
                'logic': t('logic'),
                'problem_solving': t('problem_solving'),
                'analysis_date': t('created_at')
            }
        )
        st.plotly_chart(fig, use_container_width=True)


# ==================== 主程序 ====================

def main():
    """主函数"""
    render_sidebar()

    # 根据当前页面渲染内容
    if st.session_state.current_page == "home":
        render_home_page()
    elif st.session_state.current_page == "students":
        render_students_page()
    elif st.session_state.current_page == "feedback":
        render_feedback_page()
    elif st.session_state.current_page == "archive":
        render_archive_page()
    elif st.session_state.current_page == "analysis":
        render_analysis_page()


if __name__ == "__main__":
    main()
