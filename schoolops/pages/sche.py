import streamlit as st
from datetime import datetime

# 로그인 확인
if "role" not in st.session_state or st.session_state.role is None:

    st.error("로그인이 필요합니다.")

    st.stop()

#
st.set_page_config(layout="centered")

st.title("일정 페이지")

today = datetime.now().strftime("%Y-%m-%d")

st.subheader(f"오늘 날짜: {today}")

# 최초 실행 시 일정 리스트 생성
if "schedules" not in st.session_state:

    st.session_state.schedules = [
        {
            "time": "아침",
            "location": "본관 1층",
            "task": "선도",
            "person": "김OO"
        }
    ]

for idx, schedule in enumerate(st.session_state.schedules):

    with st.container(border=True):

        st.subheader(f"{schedule['time']}")

        # 업무 종류 색 구분
        if schedule["task"] == "선도":
            st.info("선도")

        elif schedule["task"] == "급식지도":
            st.success("급식지도")

        elif schedule["task"] == "야자감독":
            st.warning("야자감독")

        st.write(f"업무: {schedule['task']}")
        st.write(f"위치: {schedule['location']}")
        st.write(f"담당: {schedule['person']}")

        # 삭제 버튼
        if st.session_state.role in ["admin", "teacher"]:
            if st.button(
                "삭제",
                key=f"delete_{idx}",
                use_container_width=True
            ):

                st.session_state.schedules.pop(idx)

                st.rerun()

#일정 추가 UI
st.subheader("일정 추가")

new_time = st.selectbox(
    "시간",
    ["아침", "점심", "야자"]
)

new_task = st.selectbox(
    "업무",
    ["선도", "급식지도", "야자감독"]
)

new_location = st.selectbox(
    "위치",
    ["본관 1층", "급식실 앞", "급식실 안", "김영만실", "꿈영글실", "1학년 교실"]
)

new_person = st.text_input("담당자")

#일정 추가 버튼
if st.session_state.role in ["admin", "teacher"]:
    if st.button("일정 추가", use_container_width=True):

        if new_person == "":
            st.error("담당자를 입력하세요.")

        else:

            new_schedule = {
                "time": new_time,
                "location": new_location,
                "task": new_task,
                "person": new_person
            }

            st.session_state.schedules.append(new_schedule)

            st.success("일정이 추가되었습니다.")

            st.rerun()