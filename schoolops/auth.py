import streamlit as st

#로그인 함수 정의
def login(email, password):

    #역할 저장
    if email == "teacher@test.com":
        st.session_state["role"] = "teacher"

    elif email == "student@test.com":
        st.session_state["role"] = "student_council"

    elif email == "admin@test.com":
        st.session_state["role"] = "admin"