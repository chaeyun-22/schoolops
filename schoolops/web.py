import streamlit as st

st.set_page_config(
    page_title="학생부 생활지도 및 학교 안전 관리 시스템",
    layout="centered"
)

# 웹사이트 제목
st.title("학생부 생활지도 및 학교 안전 관리 시스템")

# 웹사이트 소개
st.subheader(
    "선도부원 및 선생님을 위한 학생부 관련 업무 지원 웹사이트입니다."
)

st.divider()

# 로그인 상태 기본값
if "role" not in st.session_state:
    st.session_state.role = None

if "name" not in st.session_state:
    st.session_state.name = None

# 계정 정보
accounts = {

    # 관리자
    "admin@test.com": {
        "password": "1234",
        "role": "admin",
        "name": "관리자"
    },

    # 선생님
    "teacher1@test.com": {
        "password": "1234",
        "role": "teacher",
        "name": "고00"
    },

    "teacher2@test.com": {
        "password": "1234",
        "role": "teacher",
        "name": "정00"
    },

    # 선도부원
    "student1@test.com": {
        "password": "1234",
        "role": "student_council",
        "name": "박채윤"
    },

    "student2@test.com": {
        "password": "1234",
        "role": "student_council",
        "name": "최00"
    }
}

# 로그인 안 된 상태
if st.session_state.role is None:

    st.subheader("🔐 로그인")

    email = st.text_input(
        "이메일",
        placeholder="이메일 입력"
    )

    password = st.text_input(
        "비밀번호",
        type="password",
        placeholder="비밀번호 입력"
    )

    # 로그인 버튼
    if st.button("로그인", use_container_width=True):

        email = email.strip().lower()
        password = password.strip()

        # 이메일 존재 여부 확인
        if email in accounts:

            account = accounts[email]

            # 비밀번호 확인
            if password == account["password"]:

                st.session_state.role = account["role"]
                st.session_state.name = account["name"]

                st.success(
                    f"{account['name']}님 로그인되었습니다."
                )

                st.rerun()

            else:

                st.error("비밀번호가 올바르지 않습니다.")

        else:

            st.error("존재하지 않는 계정입니다.")

# 로그인 된 상태
else:

    role = st.session_state.role
    name = st.session_state.name

    st.success(f"현재 사용자: {name}")

    # 로그아웃 버튼
    if st.button("로그아웃", use_container_width=True):

        st.session_state.role = None
        st.session_state.name = None

        st.rerun()

    st.divider()

    # 관리자 메뉴
    if role == "admin":

        st.subheader("🛠 관리자 메뉴")

        st.page_link(
            "pages/sche.py",
            label="📅 일정 관리"
        )

        st.page_link(
            "pages/penal.py",
            label="🚨 상벌점 관리"
        )

        st.page_link(
            "pages/attend.py",
            label="📷 출석 인증"
        )

        st.page_link(
            "pages/inq.py",
            label="📋 상벌점 조회"
        )

        st.page_link(
            "pages/admin.py",
            label="🛠 관리자 기능"
        )

    # 선생님 메뉴
    elif role == "teacher":

        st.subheader("👨‍🏫 선생님 메뉴")

        st.page_link(
            "pages/sche.py",
            label="📅 오늘 일정"
        )

        st.page_link(
            "pages/penal.py",
            label="🚨 상벌점 입력"
        )

        st.page_link(
            "pages/inq.py",
            label="📋 상벌점 조회"
        )

        st.page_link(
            "pages/attend.py",
            label="📷 출석 인증"
        )

    # 선도부원 메뉴
    elif role == "student_council":

        st.subheader("🧑‍🎓 선도부원 메뉴")

        st.page_link(
            "pages/sche.py",
            label="📅 오늘 일정"
        )

        st.page_link(
            "pages/penal.py",
            label="🚨 벌점 입력"
        )

        st.page_link(
            "pages/attend.py",
            label="📷 출석 인증"
        )