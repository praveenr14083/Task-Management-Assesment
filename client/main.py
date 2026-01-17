import streamlit as st
import requests
import json
from datetime import datetime
from typing import Optional

# Configure Streamlit page
st.set_page_config(
    page_title="Task Management App", layout="wide", initial_sidebar_state="expanded"
)

# API configuration
API_BASE_URL = "http://localhost:8000"

# Initialize session state
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
    st.session_state.token = None
    st.session_state.user_id = None
    st.session_state.user_name = None
    st.session_state.user_email = None

# Custom CSS for better styling
st.markdown(
    """
<style>
    .main {
        padding: 2rem;
    }
    .stTabs [data-baseweb="tab-list"] button {
        font-size: 1.2em;
    }
</style>
""",
    unsafe_allow_html=True,
)


def login(email: str, password: str) -> bool:
    """Authenticate user with email and password"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/auth/signin",
            json={"email": email, "password": password},
        )

        if response.status_code == 200:
            data = response.json()
            if data.get("data"):
                st.session_state.authenticated = True
                st.session_state.token = data["data"]["token"]
                st.session_state.user_id = data["data"]["user_id"]
                st.session_state.user_name = data["data"]["name"]
                st.session_state.user_email = data["data"]["email"]
                st.success(f"Welcome back, {data['data']['name']}!")
                return True

        st.error("Invalid email or password")
        return False
    except Exception as e:
        st.error(f"Connection error: {str(e)}")
        return False


def signup(name: str, email: str, password: str) -> bool:
    """Register a new user"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/auth/signup",
            json={"name": name, "email": email, "password": password},
        )

        if response.status_code == 200:
            data = response.json()
            if data.get("data"):
                st.success("User registered successfully! Please login.")
                return True

        st.error("Registration failed. Email might already exist.")
        return False
    except Exception as e:
        st.error(f"Connection error: {str(e)}")
        return False


def logout():
    """Logout current user"""
    st.session_state.authenticated = False
    st.session_state.token = None
    st.session_state.user_id = None
    st.session_state.user_name = None
    st.session_state.user_email = None
    st.success("Logged out successfully!")


def get_headers() -> dict:
    """Get request headers with authentication token"""
    return {
        "Authorization": f"Bearer {st.session_state.token}",
        "Content-Type": "application/json",
    }


def create_task(title: str, description: str, priority: str, due_date: str) -> bool:
    """Create a new task"""
    try:
        response = requests.post(
            f"{API_BASE_URL}/tasks/",
            headers=get_headers(),
            json={
                "user_id": st.session_state.user_id,
                "title": title,
                "description": description,
                "priority": priority,
                "due_date": due_date,
            },
        )

        if response.status_code == 200:
            data = response.json()
            if data.get("data"):
                st.success("Task created successfully!")
                return True

        st.error("Failed to create task")
        return False
    except Exception as e:
        st.error(f"Error: {str(e)}")
        return False


def get_tasks() -> list:
    """Fetch all tasks for current user"""
    try:
        response = requests.get(
            f"{API_BASE_URL}/tasks/",
            headers=get_headers(),
            params={"user_id": st.session_state.user_id},
        )

        if response.status_code == 200:
            data = response.json()
            return data.get("data", [])

        return []
    except Exception as e:
        st.error(f"Error fetching tasks: {str(e)}")
        return []


def update_task(
    task_id: int, title: str, description: str, priority: str, due_date: str
) -> bool:
    """Update an existing task"""
    try:
        response = requests.put(
            f"{API_BASE_URL}/tasks/{task_id}",
            headers=get_headers(),
            json={
                "title": title,
                "description": description,
                "priority": priority,
                "due_date": due_date,
            },
        )

        if response.status_code == 200:
            data = response.json()
            if data.get("data"):
                st.success("Task updated successfully!")
                return True

        st.error("Failed to update task")
        return False
    except Exception as e:
        st.error(f"Error: {str(e)}")
        return False


def delete_task(task_id: int) -> bool:
    """Delete a task"""
    try:
        response = requests.delete(
            f"{API_BASE_URL}/tasks/{task_id}",
            headers=get_headers(),
        )

        if response.status_code == 200:
            st.success("Task deleted successfully!")
            return True

        st.error("Failed to delete task")
        return False
    except Exception as e:
        st.error(f"Error: {str(e)}")
        return False


# Main UI
if not st.session_state.authenticated:
    # Login/Signup page
    st.markdown("# 📋 Task Management App")
    st.markdown("---")

    tab1, tab2 = st.tabs(["Login", "Sign Up"])

    with tab1:
        st.subheader("Login to Your Account")
        col1, col2 = st.columns([1, 1])

        with col1:
            login_email = st.text_input(
                "Email", key="login_email", placeholder="your@email.com"
            )
            login_password = st.text_input(
                "Password",
                type="password",
                key="login_password",
                placeholder="Enter your password",
            )

            if st.button("Login", use_container_width=True, type="primary"):
                if login_email and login_password:
                    login(login_email, login_password)
                    st.rerun()
                else:
                    st.error("Please fill in all fields")

        with col2:
            st.info(
                "👤 **Demo Credentials**\n\nUse any registered email and password to login. Create a new account if you don't have one."
            )

    with tab2:
        st.subheader("Create New Account")
        col1, col2 = st.columns([1, 1])

        with col1:
            signup_name = st.text_input(
                "Full Name", key="signup_name", placeholder="John Doe"
            )
            signup_email = st.text_input(
                "Email", key="signup_email", placeholder="your@email.com"
            )
            signup_password = st.text_input(
                "Password",
                type="password",
                key="signup_password",
                placeholder="Create a password",
            )
            signup_password_confirm = st.text_input(
                "Confirm Password",
                type="password",
                key="signup_password_confirm",
                placeholder="Confirm password",
            )

            if st.button("Sign Up", use_container_width=True, type="primary"):
                if not all(
                    [
                        signup_name,
                        signup_email,
                        signup_password,
                        signup_password_confirm,
                    ]
                ):
                    st.error("Please fill in all fields")
                elif signup_password != signup_password_confirm:
                    st.error("Passwords do not match")
                else:
                    signup(signup_name, signup_email, signup_password)

        with col2:
            st.info(
                "📝 **Note**\n\nCreate a new account to get started with task management."
            )

else:
    # Main app - Dashboard
    st.markdown(f"# 📋 Task Management App")
    st.markdown(f"Welcome, **{st.session_state.user_name}**! 👋")
    st.markdown("---")

    # Sidebar
    with st.sidebar:
        st.markdown(f"### 👤 {st.session_state.user_name}")
        st.markdown(f"**Email:** {st.session_state.user_email}")
        st.markdown("---")

        if st.button("Logout", use_container_width=True, type="secondary"):
            logout()
            st.rerun()

    # Main content with tabs
    tab1, tab2 = st.tabs(["📊 My Tasks", "➕ Create Task"])

    with tab1:
        st.subheader("Your Tasks")

        tasks = get_tasks()

        if not tasks:
            st.info("No tasks yet. Create your first task to get started!")
        else:
            # Display tasks
            for task in tasks:
                with st.container(border=True):
                    col1, col2, col3 = st.columns([3, 1, 1])

                    with col1:
                        st.markdown(f"### {task.get('title', 'N/A')}")
                        st.markdown(
                            f"**Description:** {task.get('description', 'N/A')}"
                        )
                        st.markdown(
                            f"**Due Date:** {task.get('due_date', 'N/A')} | **Priority:** {task.get('priority', 'N/A')}"
                        )

                    with col2:
                        if st.button(
                            "✏️ Edit",
                            key=f"edit_{task['task_id']}",
                            use_container_width=True,
                        ):
                            st.session_state[f"edit_task_{task['task_id']}"] = True

                    with col3:
                        if st.button(
                            "🗑️ Delete",
                            key=f"delete_{task['task_id']}",
                            use_container_width=True,
                        ):
                            if delete_task(task["task_id"]):
                                st.rerun()

                    # Edit form (hidden by default)
                    if st.session_state.get(f"edit_task_{task['task_id']}", False):
                        st.markdown("---")
                        st.subheader("Edit Task")

                        edit_title = st.text_input(
                            "Title",
                            value=task["title"],
                            key=f"edit_title_{task['task_id']}",
                        )
                        edit_desc = st.text_area(
                            "Description",
                            value=task["description"],
                            key=f"edit_desc_{task['task_id']}",
                        )
                        edit_priority = st.selectbox(
                            "Priority",
                            ["Low", "Medium", "High"],
                            index=["Low", "Medium", "High"].index(task["priority"]),
                            key=f"edit_priority_{task['task_id']}",
                        )
                        edit_due_date = st.text_input(
                            "Due Date (DD-MM-YYYY)",
                            value=str(task["due_date"]),
                            key=f"edit_due_date_{task['task_id']}",
                        )

                        col_save, col_cancel = st.columns(2)
                        with col_save:
                            if st.button(
                                "Save Changes",
                                key=f"save_{task['task_id']}",
                                use_container_width=True,
                            ):
                                if update_task(
                                    task["task_id"],
                                    edit_title,
                                    edit_desc,
                                    edit_priority,
                                    edit_due_date,
                                ):
                                    st.session_state[f"edit_task_{task['task_id']}"] = (
                                        False
                                    )
                                    st.rerun()

                        with col_cancel:
                            if st.button(
                                "Cancel",
                                key=f"cancel_{task['task_id']}",
                                use_container_width=True,
                            ):
                                st.session_state[f"edit_task_{task['task_id']}"] = False
                                st.rerun()

    with tab2:
        st.subheader("Create a New Task")

        col1, col2 = st.columns(2)

        with col1:
            task_title = st.text_input(
                "Task Title", placeholder="e.g., Finish project report"
            )
            task_description = st.text_area(
                "Description", placeholder="Add task details here..."
            )
            task_priority = st.selectbox("Priority", ["Low", "Medium", "High"])

        with col2:
            task_due_date = st.text_input(
                "Due Date (DD-MM-YYYY)", placeholder="e.g., 25-01-2026"
            )
            st.info(
                "📅 **Date Format**\n\nPlease use DD-MM-YYYY format for the due date."
            )

        if st.button("Create Task", use_container_width=True, type="primary"):
            if task_title and task_description and task_due_date:
                if create_task(
                    task_title, task_description, task_priority, task_due_date
                ):
                    st.rerun()
            else:
                st.error("Please fill in all fields")
