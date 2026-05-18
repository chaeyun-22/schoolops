import streamlit as st
from datetime import datetime

# 로그인 확인
if "role" not in st.session_state or st.session_state.role is None:

    st.error("로그인이 필요합니다.")

    st.stop()

st.set_page_config(layout="centered")

st.title("📷 출석 인증")

# 최초 실행 시 출석 리스트 생성
if "attendance" not in st.session_state:

    st.session_state.attendance = []

# 이름 입력
name = st.text_input(
    "이름",
    placeholder="이름 입력"
)

# 위치 선택
location = st.selectbox(
    "인증 위치",
    [
        "본관 1층",
        "급식실 앞",
        "급식실 내부",
        "운동장",
        "후관 입구"
    ]
)

# 사진 업로드
photo = st.file_uploader(
    "사진 업로드",
    type=["jpg", "jpeg", "png"]
)

# 출석 버튼
if st.button("출석 인증", use_container_width=True):

    if name == "":
        st.error("이름을 입력하세요.")

    elif photo is None:
        st.error("사진을 업로드하세요.")

    else:

        now = datetime.now().strftime("%Y-%m-%d %p %I:%M")

        new_attendance = {
            "이름": name,
            "위치": location,
            "시간": now,
            "사진": photo
        }

        st.session_state.attendance.append(new_attendance)

        st.success("출석 인증 완료")

        st.rerun()

st.divider()

st.subheader("📋 출석 기록")

# 기록 없을 때
if len(st.session_state.attendance) == 0:

    st.info("출석 기록이 없습니다.")

# 기록 출력
for idx, attend in enumerate(st.session_state.attendance):

    with st.container(border=True):

        st.write(f"👤 이름: {attend['이름']}")
        st.write(f"📍 위치: {attend['위치']}")
        st.write(f"🕒 시간: {attend['시간']}")
        st.image(
            attend["사진"],
            caption="업로드 사진",
            use_container_width=True
        )

        # 삭제 버튼
        if st.button(
            "삭제",
            key=f"attendance_delete_{idx}",
            use_container_width=True
        ):

            st.session_state.attendance.pop(idx)

            st.rerun()