import streamlit as st
import requests
from datetime import date

API = "http://127.0.0.1:8000"

st.title(" Task Manager")


if "token" not in st.session_state:

    login_tab, signup_tab = st.tabs(["Login", "Signup"])

    with login_tab:
        st.subheader("Login")

        username = st.text_input("Username", key="login_user")
        password = st.text_input("Password", type="password", key="login_pass")

        if st.button("Login"):
            r = requests.post(
                f"{API}/login",
                json={"username": username, "password": password}
            )

            if r.status_code == 200:
                st.session_state.token = r.json()["access_token"]
                st.success("Login successful")
                st.rerun()
            else:
                st.error("Invalid credentials")

    with signup_tab:
        st.subheader("Signup")

        username = st.text_input("Username", key="signup_user")
        password = st.text_input("Password", type="password", key="signup_pass")

        if st.button("Signup"):
            r = requests.post(
                f"{API}/signup",
                json={"username": username, "password": password}
            )

            if r.status_code == 201:
                st.success("User created. Please login.")
            else:
                st.error(r.text)


else:
    headers = {
        "Authorization": f"Bearer {st.session_state.token}"
    }

   
    st.subheader("Create Task")

    title = st.text_input("Title")
    description = st.text_area("Description")
    due_date = st.date_input("Due Date", date.today())
    priority = st.radio("Priority", ["Low", "Medium", "High"])

    if st.button("Add Task"):
        r = requests.post(
            f"{API}/tasks",
            json={
                "title": title,
                "description": description,
                "due_date": str(due_date),
                "priority": priority,
            },
            headers=headers,
        )

        if r.status_code == 201:
            st.success("Task added")
            st.rerun()
        else:
            st.error(r.text)

   
    st.subheader(" Your Tasks")

    r = requests.get(f"{API}/tasks", headers=headers)

    if r.status_code == 200:
        tasks = r.json()
        if tasks:
            st.table(tasks)
        else:
            st.info("No tasks found")
    else:
        st.error(r.text)
        tasks = []

   
    st.subheader(" Update Task")

    if tasks:
        task_map = {f"{t['id']} - {t['title']}": t for t in tasks}

        selected_key = st.selectbox(
            "Select task to update",
            task_map.keys()
        )

        selected_task = task_map[selected_key]

        new_title = st.text_input(
            "Title",
            value=selected_task["title"],
            key="update_title"
        )

        new_description = st.text_area(
            "Description",
            value=selected_task.get("description", ""),
            key="update_desc"
        )

        new_due_date = st.date_input(
            "Due Date",
            date.fromisoformat(selected_task["due_date"]),
            key="update_due"
        )

        new_priority = st.radio(
            "Priority",
            ["Low", "Medium", "High"],
            index=["Low", "Medium", "High"].index(selected_task["priority"]),
            key="update_priority"
        )

        if st.button("Update Task"):
            r = requests.put(
                f"{API}/tasks/{selected_task['id']}",
                json={
                    "title": new_title,
                    "description": new_description,
                    "due_date": str(new_due_date),
                    "priority": new_priority
                },
                headers=headers
            )

            if r.status_code == 200:
                st.success("Task updated successfully")
                st.rerun()
            else:
                st.error(r.text)
    else:
        st.info("No tasks available to update")

   
    st.subheader("Delete Task")

    if tasks:
        delete_map = {f"{t['id']} - {t['title']}": t["id"] for t in tasks}

        delete_choice = st.selectbox(
            "Select task to delete",
            delete_map.keys(),
            key="delete_task"
        )

        if st.button("Delete Task"):
            task_id = delete_map[delete_choice]
            r = requests.delete(
                f"{API}/tasks/{task_id}",
                headers=headers
            )

            if r.status_code in (200, 204):
                st.success("Task deleted")
                st.rerun()
            else:
                st.error(r.text)
    else:
        st.info("No tasks available to delete")

    
    if st.button("Logout"):
        del st.session_state.token
        st.rerun()
