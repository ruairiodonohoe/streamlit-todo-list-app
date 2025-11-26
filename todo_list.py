import streamlit as st
from task import Task
from quotes import generate_quote

if "task_list" not in st.session_state:
    st.session_state["task_list"] = []
task_list = st.session_state["task_list"]


def add_task(task_name: str):
    task_list.append(Task(task_name))


def mark_done(task: Task):
    task.is_done = True


def mark_not_done(task: Task):
    task.is_done = False


def delete_tasK(idx: int):
    del task_list[idx]


with st.sidebar:
    task = st.text_input("Enter a task")
    if st.button("Add task", type="primary"):
        add_task(task)


total_tasks = len(task_list)
completed_tasks = sum(1 for task in task_list if task.is_done)
metric_display = f"{completed_tasks}/{total_tasks} done"


if "quote" not in st.session_state:
    api_key = st.secrets["quotes_api"]["api_key"]
    st.session_state.quote = generate_quote(api_key)
st.info(st.session_state.quote)
st.metric("Task completion", metric_display, delta=None)


st.header("Today's to-dos:", divider="gray")
#st.info(f"task_list: {task_list}")

for i, task in enumerate(task_list):
    task_col, delete_col = st.columns([0.8, 0.2])
    label = f"~~{task.name}~~" if task.is_done else task.name
    checked = task_col.checkbox(label, task.is_done, key=f"task_{i}")
    if checked and not task.is_done:
        mark_done(task)
        st.rerun()
    elif not checked and task.is_done:
        mark_not_done(task)
        st.rerun()
    if delete_col.button("Delete", key=f"delete_{i}"):
        delete_tasK(i)
        st.rerun()
