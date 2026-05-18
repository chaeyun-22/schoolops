import streamlit as st
from datetime import datetime

# 로그인 확인
if "role" not in st.session_state or st.session_state.role is None:

    st.error("로그인이 필요합니다.")

    st.stop()

st.set_page_config(layout="centered")

st.title("상벌점 관리 페이지")

# 역할 확인
role = st.session_state.get("role")

# 최초 실행 시 기록 리스트 생성
if "penalties" not in st.session_state:
    st.session_state.penalties = []

# 점수 종류 선택
score_type = st.radio(
    "점수 종류",
    ["벌점", "상점"],
    horizontal=True
)

# 상점 권한 제한
if score_type == "상점":

    if role not in ["teacher", "admin"]:

        st.error("상점은 선생님 또는 관리자만 입력할 수 있습니다.")

        st.stop()

# 학번 입력
student_id = st.text_input(
    "학번",
    placeholder="학번 입력"
)

# 이름 입력
student_name = st.text_input(
    "이름",
    placeholder="이름 입력"
)

st.subheader("항목 선택")

# 벌점 항목
penalty_options = [
    "명찰",
    "슬리퍼",
    "크록스",
    "혼복",
    "사복",
    "복장"
]

# 상점 항목
reward_options = [
    "교내 봉사",
    "분실물 신고",
    "학교 행사 지원",
    "환경 정리",
    "모범 행동"
]

# 종류에 따라 항목 변경
if score_type == "벌점":

    violation = st.selectbox(
        "벌점 사유",
        penalty_options
    )

else:

    violation = st.selectbox(
        "상점 사유",
        reward_options
    )

# 메모
memo = st.text_area(
    "추가 사항",
    placeholder="필요 시 입력"
)

# 저장 버튼
if st.button("저장", use_container_width=True):

    # 빈칸 검사
    if student_id.strip() == "":
        st.error("학번을 입력하세요.")

    elif student_name.strip() == "":
        st.error("이름을 입력하세요.")

    else:

        # 현재 시간 저장
        now = datetime.now().strftime("%Y-%m-%d %H:%M")

        # 새 기록 데이터
        new_penalty = {
            "종류": score_type,
            "학번": student_id,
            "이름": student_name,
            "사유": violation,
            "메모": memo,
            "시간": now
        }

        # 리스트에 저장
        st.session_state.penalties.append(new_penalty)

        st.success("기록이 저장되었습니다.")

        st.rerun()

st.divider()

st.subheader("📋 생활지도 기록")

# 기록 없을 때
if len(st.session_state.penalties) == 0:

    st.info("저장된 기록이 없습니다.")

# 기록 출력
for idx, penalty in enumerate(st.session_state.penalties):

    with st.container(border=True):

        st.write(f"🆔 학번: {penalty['학번']}")
        st.write(f"👤 이름: {penalty['이름']}")

        # 벌점 / 상점 구분 표시
        if penalty["종류"] == "벌점":

            st.error(f"벌점 | {penalty['사유']}")

        else:

            st.success(f"상점 | {penalty['사유']}")

        st.write(f"🕒 시간: {penalty['시간']}")

        # 메모가 있을 때만 표시
        if penalty["메모"] != "":
            st.write(f"📝 메모: {penalty['메모']}")

        # 삭제 버튼
        if st.button(
            "삭제",
            key=f"delete_{idx}",
            use_container_width=True
        ):

            st.session_state.penalties.pop(idx)

            st.rerun()