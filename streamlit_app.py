import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from app.models.models import Student, Skill, Analytics

# Page configuration
st.set_page_config(
    page_title="Student Skill Tracking",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# Initialize session state for persistent data
if 'students' not in st.session_state:
    st.session_state.students = []
if 'skills' not in st.session_state:
    st.session_state.skills = []
if 'analytics' not in st.session_state:
    st.session_state.analytics = []
if 'student_id_counter' not in st.session_state:
    st.session_state.student_id_counter = 0
if 'skill_id_counter' not in st.session_state:
    st.session_state.skill_id_counter = 0
if 'analytics_id_counter' not in st.session_state:
    st.session_state.analytics_id_counter = 0

# Helper functions to work with session state
def get_next_student_id():
    st.session_state.student_id_counter += 1
    return st.session_state.student_id_counter

def get_next_skill_id():
    st.session_state.skill_id_counter += 1
    return st.session_state.skill_id_counter

def get_next_analytics_id():
    st.session_state.analytics_id_counter += 1
    return st.session_state.analytics_id_counter

# Service functions using session state
def create_student(name: str, email: str, age: int) -> Student:
    student = Student(
        id=get_next_student_id(),
        name=name,
        email=email,
        age=age
    )
    st.session_state.students.append(student)
    return student

def get_all_students():
    return st.session_state.students

def get_student_by_id(student_id: int):
    return next((s for s in st.session_state.students if s.id == student_id), None)

def update_student(student: Student, name: str | None, email: str | None, age: int | None) -> Student:
    if name is not None:
        student.name = name
    if email is not None:
        student.email = email
    if age is not None:
        student.age = age
    st.session_state.students = [s for s in st.session_state.students if s.id != student.id] + [student]
    return student

def delete_student(student: Student) -> None:
    st.session_state.students = [s for s in st.session_state.students if s.id != student.id]

def create_skill(name: str) -> Skill:
    skill = Skill(
        id=get_next_skill_id(),
        name=name
    )
    st.session_state.skills.append(skill)
    return skill

def get_all_skills():
    return st.session_state.skills

def get_skill_by_id(skill_id: int):
    return next((s for s in st.session_state.skills if s.id == skill_id), None)

def update_skill(skill: Skill, name: str | None) -> Skill:
    if name is not None:
        skill.name = name
    st.session_state.skills = [s for s in st.session_state.skills if s.id != skill.id] + [skill]
    return skill

def delete_skill(skill: Skill) -> None:
    st.session_state.skills = [s for s in st.session_state.skills if s.id != skill.id]

def create_analytics(student_id: int, skill_id: int, proficiency: int, assesment_score: int) -> Analytics:
    analytics_entry = Analytics(
        id=get_next_analytics_id(),
        student_id=student_id,
        skill_id=skill_id,
        proficiency=proficiency,
        assesment_score=assesment_score
    )
    st.session_state.analytics.append(analytics_entry)
    return analytics_entry

def get_all_analytics():
    return st.session_state.analytics

def get_analytics_by_id(analytics_id: int):
    return next((a for a in st.session_state.analytics if a.id == analytics_id), None)

def update_analytics(analytics_entry: Analytics, proficiency: int | None, assesment_score: int | None) -> Analytics:
    if proficiency is not None:
        analytics_entry.proficiency = proficiency
    if assesment_score is not None:
        analytics_entry.assesment_score = assesment_score
    st.session_state.analytics = [a for a in st.session_state.analytics if a.id != analytics_entry.id] + [analytics_entry]
    return analytics_entry

def delete_analytics(analytics_entry: Analytics) -> None:
    st.session_state.analytics = [a for a in st.session_state.analytics if a.id != analytics_entry.id]

def get_average_proficiency_per_student(student_id: int) -> float:
    student_analytics = [a for a in st.session_state.analytics if a.student_id == student_id]
    if not student_analytics:
        return 0.0
    total_proficiency = sum(a.proficiency for a in student_analytics)
    return total_proficiency / len(student_analytics)

def get_top_3_students_by_assesment_score():
    sorted_analytics = sorted(st.session_state.analytics, key=lambda a: a.assesment_score, reverse=True)
    return sorted_analytics[:3]

def get_most_popular_skill():
    if not st.session_state.analytics:
        return None
    skill_counts = {}
    for a in st.session_state.analytics:
        skill_counts[a.skill_id] = skill_counts.get(a.skill_id, 0) + 1
    most_popular_skill_id = max(skill_counts, key=skill_counts.get)
    return most_popular_skill_id

# Aliases for convenience
students = st.session_state.students
skills = st.session_state.skills
analytics = st.session_state.analytics

# Main title
st.title("📊 Student Skill Tracking System")
st.markdown("---")

# Sidebar navigation
with st.sidebar:
    st.title("Navigation")
    page = st.radio(
        "Select a page:",
        ["Dashboard", "Students", "Skills", "Analytics", "Statistics"]
    )

# ==================== DASHBOARD ====================
if page == "Dashboard":
    st.header("Dashboard Overview")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Students", len(get_all_students()))
    
    with col2:
        st.metric("Total Skills", len(get_all_skills()))
    
    with col3:
        st.metric("Total Records", len(get_all_analytics()))
    
    with col4:
        avg_proficiency = get_average_proficiency_per_student(0) if get_all_students() else 0
        st.metric("Avg System Proficiency", f"{avg_proficiency:.1f}%")
    
    st.markdown("---")
    
    # Quick stats
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Recent Students")
        if get_all_students():
            recent_df = pd.DataFrame([
                {
                    "ID": s.id,
                    "Name": s.name,
                    "Email": s.email,
                    "Age": s.age
                } for s in get_all_students()[-5:]
            ])
            st.dataframe(recent_df, use_container_width=True)
        else:
            st.info("No students added yet.")
    
    with col2:
        st.subheader("Recent Skills")
        if get_all_skills():
            recent_skills_df = pd.DataFrame([
                {
                    "ID": s.id,
                    "Name": s.name
                } for s in get_all_skills()[-5:]
            ])
            st.dataframe(recent_skills_df, use_container_width=True)
        else:
            st.info("No skills added yet.")

# ==================== STUDENTS PAGE ====================
elif page == "Students":
    st.header("Students Management")
    
    tab1, tab2, tab3, tab4 = st.tabs(["View All", "Add New", "Update", "Delete"])
    
    # VIEW ALL STUDENTS
    with tab1:
        st.subheader("All Students")
        if get_all_students():
            students_df = pd.DataFrame([
                {
                    "ID": s.id,
                    "Name": s.name,
                    "Email": s.email,
                    "Age": s.age
                } for s in get_all_students()
            ])
            st.dataframe(students_df, use_container_width=True)
            
            # Show student details
            st.markdown("---")
            st.subheader("Student Details")
            selected_id = st.selectbox(
                "Select a student to view details:",
                [s.id for s in get_all_students()],
                format_func=lambda x: next(s.name for s in get_all_students() if s.id == x)
            )
            
            student = get_student_by_id(selected_id)
            if student:
                col1, col2, col3, col4 = st.columns(4)
                col1.metric("ID", student.id)
                col2.metric("Name", student.name)
                col3.metric("Email", student.email)
                col4.metric("Age", student.age)
                
                # Show student's skills
                student_analytics = [a for a in get_all_analytics() if a.student_id == student.id]
                if student_analytics:
                    st.subheader("Skills Progress")
                    skills_data = []
                    for a in student_analytics:
                        skill = get_skill_by_id(a.skill_id)
                        if skill:
                            skills_data.append({
                                "Skill": skill.name,
                                "Proficiency": a.proficiency,
                                "Assessment Score": a.assesment_score
                            })
                    
                    if skills_data:
                        skills_progress_df = pd.DataFrame(skills_data)
                        st.dataframe(skills_progress_df, use_container_width=True)
        else:
            st.info("No students found. Add a student first!")
    
    # ADD NEW STUDENT
    with tab2:
        st.subheader("Add New Student")
        with st.form("add_student_form"):
            name = st.text_input("Student Name *")
            email = st.text_input("Email *")
            age = st.number_input("Age *", min_value=5, max_value=100, step=1)
            
            if st.form_submit_button("➕ Add Student"):
                if name and email and age:
                    new_student = create_student(name, email, age)
                    st.success(f"✅ Student '{new_student.name}' added successfully! (ID: {new_student.id})")
                    st.rerun()
                else:
                    st.error("Please fill all required fields.")
    
    # UPDATE STUDENT
    with tab3:
        st.subheader("Update Student")
        if get_all_students():
            selected_id = st.selectbox(
                "Select a student to update:",
                [s.id for s in get_all_students()],
                format_func=lambda x: next(s.name for s in get_all_students() if s.id == x),
                key="update_student"
            )
            
            student = get_student_by_id(selected_id)
            if student:
                with st.form("update_student_form"):
                    new_name = st.text_input("Student Name", value=student.name)
                    new_email = st.text_input("Email", value=student.email)
                    new_age = st.number_input("Age", value=student.age, min_value=5, max_value=100)
                    
                    if st.form_submit_button("✏️ Update Student"):
                        updated = update_student(student, new_name, new_email, new_age)
                        st.success(f"✅ Student updated successfully!")
                        st.rerun()
        else:
            st.info("No students to update.")
    
    # DELETE STUDENT
    with tab4:
        st.subheader("Delete Student")
        if get_all_students():
            selected_id = st.selectbox(
                "Select a student to delete:",
                [s.id for s in get_all_students()],
                format_func=lambda x: next(s.name for s in get_all_students() if s.id == x),
                key="delete_student"
            )
            
            student = get_student_by_id(selected_id)
            if student:
                st.warning(f"⚠️ You are about to delete: **{student.name}**")
                if st.button("🗑️ Delete Student", type="secondary"):
                    delete_student(student)
                    st.success("✅ Student deleted successfully!")
                    st.rerun()
        else:
            st.info("No students to delete.")

# ==================== SKILLS PAGE ====================
elif page == "Skills":
    st.header("Skills Management")
    
    tab1, tab2, tab3, tab4 = st.tabs(["View All", "Add New", "Update", "Delete"])
    
    # VIEW ALL SKILLS
    with tab1:
        st.subheader("All Skills")
        if get_all_skills():
            skills_df = pd.DataFrame([
                {
                    "ID": s.id,
                    "Name": s.name,
                    "Times Assigned": len([a for a in get_all_analytics() if a.skill_id == s.id])
                } for s in get_all_skills()
            ])
            st.dataframe(skills_df, use_container_width=True)
        else:
            st.info("No skills found. Add a skill first!")
    
    # ADD NEW SKILL
    with tab2:
        st.subheader("Add New Skill")
        with st.form("add_skill_form"):
            skill_name = st.text_input("Skill Name *")
            
            if st.form_submit_button("➕ Add Skill"):
                if skill_name:
                    new_skill = create_skill(skill_name)
                    st.success(f"✅ Skill '{new_skill.name}' added successfully! (ID: {new_skill.id})")
                    st.rerun()
                else:
                    st.error("Please enter a skill name.")
    
    # UPDATE SKILL
    with tab3:
        st.subheader("Update Skill")
        if get_all_skills():
            selected_id = st.selectbox(
                "Select a skill to update:",
                [s.id for s in get_all_skills()],
                format_func=lambda x: next(s.name for s in get_all_skills() if s.id == x),
                key="update_skill"
            )
            
            skill = get_skill_by_id(selected_id)
            if skill:
                with st.form("update_skill_form"):
                    new_name = st.text_input("Skill Name", value=skill.name)
                    
                    if st.form_submit_button("✏️ Update Skill"):
                        updated = update_skill(skill, new_name)
                        st.success("✅ Skill updated successfully!")
                        st.rerun()
        else:
            st.info("No skills to update.")
    
    # DELETE SKILL
    with tab4:
        st.subheader("Delete Skill")
        if get_all_skills():
            selected_id = st.selectbox(
                "Select a skill to delete:",
                [s.id for s in get_all_skills()],
                format_func=lambda x: next(s.name for s in get_all_skills() if s.id == x),
                key="delete_skill"
            )
            
            skill = get_skill_by_id(selected_id)
            if skill:
                st.warning(f"⚠️ You are about to delete: **{skill.name}**")
                if st.button("🗑️ Delete Skill", type="secondary"):
                    delete_skill(skill)
                    st.success("✅ Skill deleted successfully!")
                    st.rerun()
        else:
            st.info("No skills to delete.")

# ==================== ANALYTICS PAGE ====================
elif page == "Analytics":
    st.header("Analytics Management")
    
    tab1, tab2, tab3, tab4 = st.tabs(["View All", "Assign Skill", "Update", "Delete"])
    
    # VIEW ALL ANALYTICS
    with tab1:
        st.subheader("All Student-Skill Records")
        if get_all_analytics():
            analytics_df = pd.DataFrame([
                {
                    "ID": a.id,
                    "Student": next((s.name for s in get_all_students() if s.id == a.student_id), "Unknown"),
                    "Skill": next((s.name for s in get_all_skills() if s.id == a.skill_id), "Unknown"),
                    "Proficiency": a.proficiency,
                    "Assessment Score": a.assesment_score
                } for a in get_all_analytics()
            ])
            st.dataframe(analytics_df, use_container_width=True)
        else:
            st.info("No analytics records found. Assign a skill to a student first!")
    
    # ASSIGN SKILL
    with tab2:
        st.subheader("Assign Skill to Student")
        if get_all_students() and get_all_skills():
            with st.form("assign_skill_form"):
                student_id = st.selectbox(
                    "Select Student *",
                    [s.id for s in get_all_students()],
                    format_func=lambda x: next(s.name for s in get_all_students() if s.id == x)
                )
                
                skill_id = st.selectbox(
                    "Select Skill *",
                    [s.id for s in get_all_skills()],
                    format_func=lambda x: next(s.name for s in get_all_skills() if s.id == x)
                )
                
                proficiency = st.slider("Proficiency (%)", 0, 5, 1)
                assessment_score = st.slider("Assessment Score", 0, 100, 75)
                
                if st.form_submit_button("➕ Assign Skill"):
                    record = create_analytics(
                        student_id, skill_id, proficiency, assessment_score
                    )
                    st.success(f"✅ Skill assigned successfully! (Record ID: {record.id})")
                    st.rerun()
        else:
            st.warning("Please add students and skills first before assigning!")
    
    # UPDATE ANALYTICS
    with tab3:
        st.subheader("Update Record")
        if get_all_analytics():
            selected_id = st.selectbox(
                "Select a record to update:",
                [a.id for a in get_all_analytics()],
                format_func=lambda x: f"{next((s.name for s in get_all_students() if s.id == next(a.student_id for a in get_all_analytics() if a.id == x)), 'Unknown')} - {next((s.name for s in get_all_skills() if s.id == next(a.skill_id for a in get_all_analytics() if a.id == x)), 'Unknown')}",
                key="update_analytics"
            )
            
            record = get_analytics_by_id(selected_id)
            if record:
                with st.form("update_analytics_form"):
                    new_proficiency = st.slider("Proficiency (%)", 0, 5, record.proficiency)
                    new_assessment = st.slider("Assessment Score", 0, 100, record.assesment_score)
                    
                    if st.form_submit_button("✏️ Update Record"):
                        updated = update_analytics(
                            record, new_proficiency, new_assessment
                        )
                        st.success("✅ Record updated successfully!")
                        st.rerun()
        else:
            st.info("No records to update.")
    
    # DELETE ANALYTICS
    with tab4:
        st.subheader("Delete Record")
        if get_all_analytics():
            selected_id = st.selectbox(
                "Select a record to delete:",
                [a.id for a in get_all_analytics()],
                format_func=lambda x: f"{next((s.name for s in get_all_students() if s.id == next(a.student_id for a in get_all_analytics() if a.id == x)), 'Unknown')} - {next((s.name for s in get_all_skills() if s.id == next(a.skill_id for a in get_all_analytics() if a.id == x)), 'Unknown')}",
                key="delete_analytics"
            )
            
            record = get_analytics_by_id(selected_id)
            if record:
                student_name = next((s.name for s in get_all_students() if s.id == record.student_id), "Unknown")
                skill_name = next((s.name for s in get_all_skills() if s.id == record.skill_id), "Unknown")
                st.warning(f"⚠️ You are about to delete: **{student_name} - {skill_name}**")
                
                if st.button("🗑️ Delete Record", type="secondary"):
                    delete_analytics(record)
                    st.success("✅ Record deleted successfully!")
                    st.rerun()
        else:
            st.info("No records to delete.")

# ==================== STATISTICS PAGE ====================
elif page == "Statistics":
    st.header("Statistics & Insights")
    
    if get_all_analytics() and get_all_students() and get_all_skills():
        col1, col2, col3 = st.columns(3)
        
        # Top 3 students by assessment
        with col1:
            st.subheader("🏆 Top 3 by Assessment")
            top_3 = get_top_3_students_by_assesment_score()
            if top_3:
                top_students_data = []
                for i, record in enumerate(top_3, 1):
                    student = get_student_by_id(record.student_id)
                    if student:
                        top_students_data.append({
                            "Rank": i,
                            "Student": student.name,
                            "Score": record.assesment_score
                        })
                
                if top_students_data:
                    top_df = pd.DataFrame(top_students_data)
                    st.dataframe(top_df, use_container_width=True)
            else:
                st.info("No records yet.")
        
        # Most popular skill
        with col2:
            st.subheader("⭐ Most Popular Skill")
            popular_skill_id = get_most_popular_skill()
            if popular_skill_id:
                skill = get_skill_by_id(popular_skill_id)
                if skill:
                    count = len([a for a in get_all_analytics() if a.skill_id == popular_skill_id])
                    st.metric("Skill", skill.name)
                    st.metric("Assigned To", f"{count} students")
            else:
                st.info("No skills assigned yet.")
        
        # Average stats
        with col3:
            st.subheader("📈 System Averages")
            if get_all_analytics():
                avg_proficiency = sum(a.proficiency for a in get_all_analytics()) / len(get_all_analytics())
                avg_assessment = sum(a.assesment_score for a in get_all_analytics()) / len(get_all_analytics())
                st.metric("Avg Proficiency", f"{avg_proficiency:.1f}%")
                st.metric("Avg Assessment", f"{avg_assessment:.1f}")
        
        st.markdown("---")
        
        # Visualizations
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("💹 Proficiency Distribution")
            proficiency_data = pd.DataFrame([
                {"Student": next((s.name for s in get_all_students() if s.id == a.student_id), "Unknown"), "Proficiency": a.proficiency}
                for a in get_all_analytics()
            ])
            
            if not proficiency_data.empty:
                fig = px.bar(proficiency_data, x="Student", y="Proficiency", title="Student Proficiency Levels")
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No data to visualize")
        
        with col2:
            st.subheader("🎯 Assessment Scores")
            assessment_data = pd.DataFrame([
                {"Student": next((s.name for s in get_all_students() if s.id == a.student_id), "Unknown"), "Score": a.assesment_score}
                for a in get_all_analytics()
            ])
            
            if not assessment_data.empty:
                fig = px.scatter(assessment_data, x="Student", y="Score", title="Assessment Score Distribution", size="Score")
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No data to visualize")
        
        # Skills popularity chart
        skills_popularity_data = []
        for skill in get_all_skills():
            count = len([a for a in get_all_analytics() if a.skill_id == skill.id])
            skills_popularity_data.append({"Skill": skill.name, "Count": count})
        
        if skills_popularity_data:
            st.subheader("🎓 Skills Popularity")
            popularity_df = pd.DataFrame(skills_popularity_data)
            fig = px.pie(popularity_df, names="Skill", values="Count", title="Skills Distribution Among Students")
            st.plotly_chart(fig, use_container_width=True)
    
    else:
        st.info("📊 Add students, skills, and analytics records to see statistics!")

st.markdown("---")
st.markdown("© 2026 Student Skill Tracking System")
