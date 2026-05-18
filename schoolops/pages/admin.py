import streamlit as st

# 관리자 전용 제한
if st.session_state.get("role") != "admin":
    st.error("접근 권한이 없습니다.")
    st.stop()

st.title("🛠 관리자 페이지")

st.subheader("시스템 현황")

# 데이터 없을 때 대비
if "penalties" not in st.session_state:
    st.session_state.penalties = []

if "attendance" not in st.session_state:
    st.session_state.attendance = []

if "schedules" not in st.session_state:
    st.session_state.schedules = []

# 벌점 개수 계산
penalty_count = 0

# 상점 개수 계산
reward_count = 0

for item in st.session_state.penalties:

    if item["종류"] == "벌점":
        penalty_count += 1

    elif item["종류"] == "상점":
        reward_count += 1

# 통계 표시
st.metric(
    "🚨 벌점 기록 수",
    penalty_count
)

st.metric(
    "⭐ 상점 기록 수",
    reward_count
)

st.metric(
    "📷 출석 인증 수",
    len(st.session_state.attendance)
)

st.metric(
    "📅 등록된 일정 수",
    len(st.session_state.schedules)
)

st.divider()

st.subheader("빠른 이동")

st.page_link(
    "pages/sche.py",
    label="📅 일정 관리"
)

st.page_link(
    "pages/penal.py",
    label="🚨 벌점 관리"
)

st.page_link(
    "pages/attend.py",
    label="📷 출석 관리"
)

st.page_link(
    "pages/inq.py",
    label="📋 벌점 조회"
)

st.divider()

st.subheader("⚠ 데이터 관리")

# 벌점 초기화
if st.button(
    "벌점 기록 전체 삭제",
    use_container_width=True
):

    st.session_state.penalties = []

    st.success("벌점 기록이 삭제되었습니다.")

# 출석 초기화
if st.button(
    "출석 기록 전체 삭제",
    use_container_width=True
):

    st.session_state.attendance = []

    st.success("출석 기록이 삭제되었습니다.")