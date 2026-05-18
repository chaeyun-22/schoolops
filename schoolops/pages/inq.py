import streamlit as st

if st.session_state.get("role") not in ["teacher", "admin"]:

    st.error("접근 권한이 없습니다.")

    st.stop()

st.set_page_config(layout="centered")

st.title("📋 벌점 조회")

# 데이터 없을 때
if "penalties" not in st.session_state:
    st.session_state.penalties = []

# 검색창
search = st.text_input(
    "학생 검색",
    placeholder="학번 또는 이름 입력"
)

st.divider()

# 기록 없을 때
if len(st.session_state.penalties) == 0:

    st.info("벌점 기록이 없습니다.")

# 기록 출력
for idx, penalty in enumerate(st.session_state.penalties):

    # 검색 필터
    if search:

        if (
            search not in penalty["학번"]
            and search not in penalty["이름"]
        ):
            continue

    with st.container(border=True):

        st.write(f"🆔 학번: {penalty['학번']}")
        st.write(f"👤 이름: {penalty['이름']}")
        st.write(f"🚨 사유: {penalty['사유']}")
        st.write(f"🕒 시간: {penalty['시간']}")

        # 메모 있을 때만
        if penalty["메모"] != "":
            st.write(f"📝 메모: {penalty['메모']}")