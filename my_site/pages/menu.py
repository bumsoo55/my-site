
import streamlit as st
import random
from urllib.parse import quote

# 1. 페이지 기본 설정
st.set_page_config(
    page_title="오늘 뭐 먹지?",
    page_icon="🍚",
    layout="centered"
)

# 2. 앱 제목과 소개
st.title("🍚 오늘 뭐 먹지?")
st.write("점심 메뉴를 고민하는 대학생을 위한 메뉴 추천 앱!")
st.write("내 예산에 맞는 점심 메뉴를 추천받아 보세요.")

st.divider()

# 3. 음식 종류별 메뉴와 가격 설정
menu_dict = {
    "한식": {
        "제육볶음": 10000,
        "김치찌개": 9000,
        "된장찌개": 8500,
        "불고기": 12000,
        "비빔밥": 9500,
        "국밥": 10000,
        "순두부찌개": 9000,
        "닭갈비": 12000,
        "삼겹살": 15000,
        "갈비탕": 14000
    },

    "중식": {
        "짜장면": 8000,
        "짬뽕": 10000,
        "탕수육": 15000,
        "마라탕": 12000,
        "마라샹궈": 16000,
        "볶음밥": 9000,
        "양장피": 18000,
        "깐풍기": 17000,
        "유린기": 16000,
        "울면": 9500
    },

    "일식": {
        "돈카츠": 11000,
        "초밥": 15000,
        "라멘": 10000,
        "우동": 8500,
        "규동": 10000,
        "오므라이스": 10000,
        "가츠동": 11000,
        "소바": 9000,
        "연어덮밥": 14000,
        "텐동": 13000
    },

    "분식": {
        "떡볶이": 5000,
        "김밥": 3500,
        "라볶이": 6500,
        "순대": 5000,
        "튀김": 4500,
        "쫄면": 7000,
        "라면": 4500,
        "잔치국수": 7000,
        "비빔국수": 7500,
        "어묵탕": 6000
    }
}

# 4. 세션 상태 초기화
if "previous_menu" not in st.session_state:
    st.session_state.previous_menu = None

if "selected_menu" not in st.session_state:
    st.session_state.selected_menu = None

if "selected_category" not in st.session_state:
    st.session_state.selected_category = None

if "selected_price" not in st.session_state:
    st.session_state.selected_price = None

# 5. 예산 입력
st.subheader("💰 나의 점심 예산")

budget = st.number_input(
    "점심으로 얼마까지 사용할 수 있나요?",
    min_value=1000,
    max_value=100000,
    value=10000,
    step=1000,
    format="%d"
)

st.write(f"현재 예산: **{budget:,}원**")

st.divider()

# 6. 음식 종류 선택
st.subheader("🥢 음식 종류 선택")

category = st.radio(
    "먹고 싶은 음식 종류를 선택하세요.",
    ["전체", "한식", "중식", "일식", "분식"],
    horizontal=True,
    label_visibility="collapsed"
)

st.divider()

# 7. 메뉴 뽑기 버튼
st.subheader("🎲 오늘의 점심 메뉴")

if st.button(
    "메뉴 뽑기!",
    type="primary",
    use_container_width=True
):

    # 선택한 종류에 맞는 메뉴 가져오기
    if category == "전체":
        menu_list = {}

        for menus in menu_dict.values():
            menu_list.update(menus)

    else:
        menu_list = menu_dict[category]

    # 예산 이하의 메뉴만 필터링
    affordable_menu = {
        menu: price
        for menu, price in menu_list.items()
        if price <= budget
    }

    # 예산에 맞는 메뉴가 없는 경우
    if not affordable_menu:

        st.session_state.selected_menu = None
        st.session_state.selected_category = None
        st.session_state.selected_price = None

        st.session_state.error_message = (
            f"현재 예산 {budget:,}원으로는 "
            "선택한 종류의 메뉴를 찾을 수 없습니다. "
            "예산을 높이거나 다른 음식 종류를 선택해 보세요."
        )

    else:
        # 직전에 나온 메뉴 제외
        available_menu = {
            menu: price
            for menu, price in affordable_menu.items()
            if menu != st.session_state.previous_menu
        }

        # 선택 가능한 메뉴가 하나도 없다면 원래 목록 사용
        if not available_menu:
            available_menu = affordable_menu

        # 무작위 메뉴 선택
        selected_menu = random.choice(
            list(available_menu.keys())
        )

        selected_price = available_menu[selected_menu]

        # 선택 결과 저장
        st.session_state.previous_menu = selected_menu
        st.session_state.selected_menu = selected_menu
        st.session_state.selected_category = category
        st.session_state.selected_price = selected_price
        st.session_state.error_message = None

# 8. 추천 결과 출력
if st.session_state.get("error_message"):

    st.warning(st.session_state.error_message)

elif st.session_state.selected_menu is not None:

    selected_menu = st.session_state.selected_menu
    selected_price = st.session_state.selected_price

    st.success("오늘의 점심 메뉴가 결정되었습니다!")

    st.markdown(
        f"""
        <div style="
            background-color: #FFF3D6;
            padding: 30px;
            border-radius: 15px;
            text-align: center;
            margin-top: 15px;
            margin-bottom: 15px;
        ">
            <p style="font-size: 20px; color: #805500;">
                오늘의 추천 메뉴
            </p>
            <h1 style="font-size: 42px; color: #D2691E;">
                🍴 {selected_menu}
            </h1>
            <h2 style="color: #805500;">
                {selected_price:,}원
            </h2>
            <p style="font-size: 16px; color: #805500;">
                선택한 종류: {st.session_state.selected_category}
            </p>
            <p style="font-size: 16px; color: #805500;">
                남은 예산: {budget - selected_price:,}원
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # 9. 네이버 지도 검색 버튼
    encoded_menu = quote(selected_menu)

    naver_map_url = (
        "https://map.naver.com/p/search/" + encoded_menu
    )

    st.link_button(
        "📍 네이버 지도에서 찾기",
        naver_map_url,
        use_container_width=True
    )

else:
    st.info("예산과 음식 종류를 선택한 후 메뉴를 뽑아보세요!")

# 10. 메뉴 목록과 가격 안내
st.divider()

st.subheader("📋 전체 메뉴 및 가격")

for category_name, menus in menu_dict.items():

    with st.expander(f"🍽️ {category_name} ({len(menus)}가지)"):

        for menu, price in menus.items():
            st.write(f"- {menu} : **{price:,}원**")

# 11. 앱 하단 안내
st.divider()

st.caption(
    "오늘 뭐 먹지? | 대학생 점심 메뉴 추천 서비스"
)
st.caption("※ 메뉴 가격은 예시이며 실제 판매 가격과 다를 수 있습니다.")
