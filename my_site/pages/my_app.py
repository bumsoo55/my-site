
import streamlit as st
from datetime import date, time, timedelta
from urllib.parse import quote

# ==========================================
# 1. 기본 설정
# ==========================================

st.set_page_config(
    page_title="여행 계획 일정표",
    page_icon="✈️",
    layout="wide"
)

# ==========================================
# 2. 세션 상태 초기화
# ==========================================

if "trip" not in st.session_state:
    st.session_state["trip"] = {
        "name": "나의 여행",
        "destination": "",
        "start_date": date.today(),
        "nights": 2,
        "budget": 1000000,
        "people": 1
    }

if "schedules" not in st.session_state:
    st.session_state["schedules"] = {}

if "expenses" not in st.session_state:
    st.session_state["expenses"] = []

# items 대신 packing_items 사용
if "packing_items" not in st.session_state:
    st.session_state["packing_items"] = []

if "selected_date" not in st.session_state:
    st.session_state["selected_date"] = date.today()

if "menu" not in st.session_state:
    st.session_state["menu"] = "여행 달력"


# ==========================================
# 3. 공통 함수
# ==========================================

trip = st.session_state["trip"]

start_date = trip["start_date"]
end_date = start_date + timedelta(days=trip["nights"])

travel_dates = [
    start_date + timedelta(days=i)
    for i in range(trip["nights"] + 1)
]


def money(value):
    return f"{value:,.0f}원"


def get_schedules(day):
    return st.session_state["schedules"].get(
        str(day), []
    )


def total_expense():
    return sum(
        item["cost"]
        for item in st.session_state["expenses"]
    )


def total_item_cost():
    return sum(
        item["cost"]
        for item in st.session_state["packing_items"]
    )


def day_number(day):
    return (day - start_date).days + 1


# ==========================================
# 4. 사이드바
# ==========================================

with st.sidebar:

    st.title("✈️ 여행 계획 일정표")

    st.caption("나만의 여행을 계획하고 관리하세요.")

    st.divider()

    st.markdown("### 📁 여행 관리")

    menus = [
        "여행 달력",
        "여행 기본정보",
        "날짜별 일정",
        "여행 경비",
        "준비물 관리",
        "여행지 검색"
    ]

    for menu in menus:

        if st.button(
            menu,
            key=f"menu_{menu}",
            use_container_width=True,
            type=(
                "primary"
                if st.session_state["menu"] == menu
                else "secondary"
            )
        ):

            st.session_state["menu"] = menu
            st.rerun()

    st.divider()

    st.markdown("### 📌 현재 여행")

    st.write(f"**{trip['name']}**")

    st.write(
        f"📍 {trip['destination'] or '여행지 미설정'}"
    )

    st.write(
        f"📅 {trip['nights']}박 {trip['nights'] + 1}일"
    )

    st.divider()

    st.markdown("### 💰 예산 현황")

    current_total = total_expense() + total_item_cost()

    st.metric(
        "현재 기록된 지출",
        money(current_total)
    )

    st.metric(
        "설정 예산",
        money(trip["budget"])
    )

    remaining = trip["budget"] - current_total

    if remaining >= 0:
        st.success(f"남은 예산: {money(remaining)}")
    else:
        st.error(f"예산 초과: {money(abs(remaining))}")


# ==========================================
# 5. 상단 제목
# ==========================================

st.title("✈️ 여행 계획 일정표")

st.caption(
    "여행 일정부터 경비, 준비물까지 한 번에 관리하는 나만의 여행 플래너"
)

st.divider()


# ==========================================
# 6. 여행 기본정보
# ==========================================

if st.session_state["menu"] == "여행 기본정보":

    st.header("📋 여행 기본정보")

    with st.form("trip_form"):

        name = st.text_input(
            "여행 이름",
            value=trip["name"]
        )

        destination = st.text_input(
            "여행 목적지",
            value=trip["destination"],
            placeholder="예: 제주도, 부산, 일본 도쿄"
        )

        col1, col2 = st.columns(2)

        with col1:
            start = st.date_input(
                "여행 출발 날짜",
                value=trip["start_date"]
            )

        with col2:
            nights = st.number_input(
                "여행 기간 (숙박 일수)",
                min_value=0,
                max_value=365,
                value=trip["nights"]
            )

        col3, col4 = st.columns(2)

        with col3:
            people = st.number_input(
                "여행 인원",
                min_value=1,
                value=trip["people"]
            )

        with col4:
            budget = st.number_input(
                "전체 여행 예산 (원)",
                min_value=0,
                value=trip["budget"],
                step=10000
            )

        submitted = st.form_submit_button(
            "여행 정보 저장",
            use_container_width=True
        )

        if submitted:

            trip.update({
                "name": name,
                "destination": destination,
                "start_date": start,
                "nights": int(nights),
                "people": people,
                "budget": budget
            })

            st.session_state["selected_date"] = start

            st.success("여행 정보가 저장되었습니다!")

            st.rerun()

    st.divider()

    st.subheader("🗓️ 여행 기간 미리보기")

    st.write(
        f"**{trip['start_date']} ~ "
        f"{trip['start_date'] + timedelta(days=trip['nights'])}**"
    )

    st.info(
        f"총 {trip['nights']}박 {trip['nights'] + 1}일 / "
        f"{trip['people']}명 여행"
    )


# ==========================================
# 7. 여행 달력
# ==========================================

elif st.session_state["menu"] == "여행 달력":

    st.header("🗓️ 나의 여행 달력")

    st.write(
        f"**{trip['destination'] or '여행지 미설정'}** "
        "여행 일정을 확인하세요."
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "여행 기간",
        f"{trip['nights']}박 {trip['nights'] + 1}일"
    )

    c2.metric(
        "여행 시작",
        str(start_date)
    )

    c3.metric(
        "여행 종료",
        str(end_date)
    )

    st.divider()

    st.subheader("📅 여행 날짜 선택")

    cols = st.columns(7)

    weekdays = ["월", "화", "수", "목", "금", "토", "일"]

    for i, weekday in enumerate(weekdays):

        cols[i].markdown(
            f"<div style='text-align:center; font-weight:bold;'>"
            f"{weekday}</div>",
            unsafe_allow_html=True
        )

    first_weekday = start_date.weekday()

    calendar_cells = [None] * first_weekday + travel_dates

    rows = (len(calendar_cells) + 6) // 7

    for r in range(rows):

        cols = st.columns(7)

        for c in range(7):

            idx = r * 7 + c

            if idx >= len(calendar_cells):
                continue

            current = calendar_cells[idx]

            if current is None:
                continue

            schedules = get_schedules(current)

            is_selected = (
                current == st.session_state["selected_date"]
            )

            label = (
                f"📍 {current.day}일"
                if schedules
                else f"{current.day}일"
            )

            if cols[c].button(
                label,
                key=f"calendar_{current}",
                use_container_width=True,
                type=(
                    "primary"
                    if is_selected
                    else "secondary"
                )
            ):

                st.session_state["selected_date"] = current

                st.rerun()

    st.divider()

    selected = st.session_state["selected_date"]

    if selected not in travel_dates:

        selected = start_date

        st.session_state["selected_date"] = selected

    st.subheader(
        f"📌 {day_number(selected)}일 차 "
        f"({selected.strftime('%Y년 %m월 %d일')})"
    )

    schedules = sorted(
        get_schedules(selected),
        key=lambda x: x["start"]
    )

    if schedules:

        for item in schedules:

            with st.container(border=True):

                st.markdown(
                    f"**⏰ {item['start']} ~ {item['end']}**"
                )

                st.markdown(f"### {item['place']}")

                st.write(item["content"])

                st.caption(
                    f"예상 비용: {money(item['cost'])}"
                )

    else:

        st.info("아직 등록된 일정이 없습니다.")

    if st.button("📝 이 날짜의 상세 일정 작성"):

        st.session_state["menu"] = "날짜별 일정"

        st.rerun()


# ==========================================
# 8. 날짜별 일정
# ==========================================

elif st.session_state["menu"] == "날짜별 일정":

    st.header("📝 날짜별 상세 일정")

    selected = st.selectbox(
        "일정을 작성할 날짜",

        travel_dates,

        index=(
            travel_dates.index(
                st.session_state["selected_date"]
            )
            if st.session_state["selected_date"] in travel_dates
            else 0
        ),

        format_func=lambda d:
            f"{day_number(d)}일 차 - {d.strftime('%Y년 %m월 %d일')}"
    )

    st.session_state["selected_date"] = selected

    st.divider()

    st.subheader("➕ 일정 추가")

    with st.form("schedule_form", clear_on_submit=True):

        place = st.text_input(
            "방문 장소",
            placeholder="예: 해운대 해수욕장"
        )

        content = st.text_area(
            "상세 활동 내용",
            placeholder="예: 바다 구경, 사진 촬영, 산책"
        )

        col1, col2 = st.columns(2)

        with col1:

            start_time = st.time_input(
                "시작 시간",
                value=time(9, 0),
                step=300
            )

        with col2:

            end_time = st.time_input(
                "종료 시간",
                value=time(10, 0),
                step=300
            )

        cost = st.number_input(
            "예상 비용 (원)",
            min_value=0,
            step=1000
        )

        add = st.form_submit_button(
            "일정 추가",
            use_container_width=True
        )

        if add:

            if not place.strip():

                st.error("방문 장소를 입력해주세요.")

            elif not content.strip():

                st.error("활동 내용을 입력해주세요.")

            elif end_time <= start_time:

                st.error(
                    "종료 시간은 시작 시간보다 늦어야 합니다."
                )

            else:

                key = str(selected)

                if key not in st.session_state["schedules"]:

                    st.session_state["schedules"][key] = []

                st.session_state["schedules"][key].append({

                    "place": place,

                    "content": content,

                    "start": start_time.strftime("%H:%M"),

                    "end": end_time.strftime("%H:%M"),

                    "cost": cost

                })

                st.success("일정이 추가되었습니다!")

                st.rerun()

    st.divider()

    st.subheader("📋 등록된 일정")

    schedules = st.session_state["schedules"].get(
        str(selected), []
    )

    if schedules:

        ordered = sorted(
            schedules,
            key=lambda x: x["start"]
        )

        for i, item in enumerate(ordered):

            with st.container(border=True):

                col1, col2 = st.columns([5, 1])

                with col1:

                    st.markdown(
                        f"### {item['place']}"
                    )

                    st.write(
                        f"⏰ {item['start']} ~ {item['end']}"
                    )

                    st.write(item["content"])

                    start_t = time.fromisoformat(item["start"])

                    end_t = time.fromisoformat(item["end"])

                    minutes = (
                        end_t.hour * 60 + end_t.minute
                        - start_t.hour * 60 - start_t.minute
                    )

                    st.caption(
                        f"소요 시간: {minutes // 60}시간 "
                        f"{minutes % 60}분 | "
                        f"비용: {money(item['cost'])}"
                    )

                with col2:

                    if st.button(
                        "삭제",
                        key=f"delete_schedule_{selected}_{i}"
                    ):

                        original = st.session_state["schedules"][
                            str(selected)
                        ]

                        target = ordered[i]

                        original.remove(target)

                        st.rerun()

        st.divider()

        daily_cost = sum(
            item["cost"] for item in schedules
        )

        st.metric(
            "오늘의 예상 일정 비용",
            money(daily_cost)
        )

    else:

        st.info(
            "등록된 일정이 없습니다. 위에서 일정을 추가해보세요."
        )


# ==========================================
# 9. 여행 경비
# ==========================================

elif st.session_state["menu"] == "여행 경비":

    st.header("💰 여행 경비 관리")

    categories = [
        "교통비",
        "숙박비",
        "식비",
        "관광비",
        "쇼핑",
        "기타"
    ]

    st.subheader("➕ 경비 추가")

    with st.form("expense_form", clear_on_submit=True):

        expense_name = st.text_input(
            "지출 내용",
            placeholder="예: 호텔 숙박비"
        )

        category = st.selectbox(
            "지출 항목",
            categories
        )

        expense_date = st.selectbox(
            "지출 날짜",
            travel_dates,
            format_func=lambda d: d.strftime("%m월 %d일")
        )

        expense_cost = st.number_input(
            "금액 (원)",
            min_value=0,
            step=1000
        )

        submitted = st.form_submit_button(
            "경비 추가",
            use_container_width=True
        )

        if submitted:

            if not expense_name.strip():

                st.error("지출 내용을 입력해주세요.")

            else:

                st.session_state["expenses"].append({

                    "name": expense_name,

                    "category": category,

                    "date": expense_date,

                    "cost": expense_cost

                })

                st.success("경비가 추가되었습니다.")

                st.rerun()

    st.divider()

    st.subheader("📊 여행 경비 현황")

    expenses = st.session_state["expenses"]

    total = total_expense()

    items_total = total_item_cost()

    combined = total + items_total

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "여행 예산",
        money(trip["budget"])
    )

    c2.metric(
        "등록된 경비",
        money(total)
    )

    c3.metric(
        "준비물 비용 포함",
        money(combined)
    )

    if trip["budget"] > 0:

        st.progress(
            min(combined / trip["budget"], 1.0)
        )

        st.caption(
            f"예산 사용률: "
            f"{combined / trip['budget'] * 100:.1f}%"
        )

    else:

        st.caption("예산을 설정해주세요.")

    st.divider()

    st.subheader("항목별 지출")

    category_totals = {

        cat: sum(
            e["cost"]
            for e in expenses
            if e["category"] == cat
        )

        for cat in categories

    }

    for cat, amount in category_totals.items():

        if amount > 0:

            st.write(f"**{cat}**")

            st.progress(
                amount / max(total, 1)
            )

            st.caption(money(amount))

    st.divider()

    st.subheader("📋 지출 내역")

    if expenses:

        for i, item in enumerate(expenses):

            with st.container(border=True):

                col1, col2 = st.columns([5, 1])

                with col1:

                    st.markdown(
                        f"**{item['name']}**"
                    )

                    st.caption(
                        f"{item['date']} | {item['category']}"
                    )

                    st.write(
                        money(item["cost"])
                    )

                with col2:

                    if st.button(
                        "삭제",
                        key=f"delete_expense_{i}"
                    ):

                        st.session_state["expenses"].pop(i)

                        st.rerun()

    else:

        st.info("아직 등록된 지출 내역이 없습니다.")


# ==========================================
# 10. 준비물 관리
# ==========================================

elif st.session_state["menu"] == "준비물 관리":

    st.header("🧳 여행 준비물 관리")

    st.write(
        "여행에 필요한 물품을 등록하고 준비 여부를 체크하세요."
    )

    st.subheader("➕ 준비물 추가")

    with st.form("item_form", clear_on_submit=True):

        item_name = st.text_input(
            "물품 이름",
            placeholder="예: 충전기, 여권, 옷"
        )

        item_cost = st.number_input(
            "예상 구매 비용 (원)",
            min_value=0,
            step=1000
        )

        item_category = st.selectbox(
            "물품 분류",
            [
                "필수품",
                "의류",
                "전자기기",
                "세면도구",
                "기타"
            ]
        )

        submitted = st.form_submit_button(
            "준비물 추가",
            use_container_width=True
        )

        if submitted:

            if not item_name.strip():

                st.error("물품 이름을 입력해주세요.")

            else:

                st.session_state["packing_items"].append({

                    "name": item_name,

                    "cost": item_cost,

                    "category": item_category,

                    "done": False

                })

                st.success("준비물이 추가되었습니다.")

                st.rerun()

    st.divider()

    items = st.session_state["packing_items"]

    done_count = sum(
        1 for item in items if item["done"]
    )

    total_count = len(items)

    st.subheader("📊 준비 현황")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "전체 준비물",
        f"{total_count}개"
    )

    c2.metric(
        "준비 완료",
        f"{done_count}개"
    )

    c3.metric(
        "예상 구매 비용",
        money(total_item_cost())
    )

    if total_count > 0:

        st.progress(
            done_count / total_count
        )

        st.caption(
            f"준비 완료율: "
            f"{done_count / total_count * 100:.0f}%"
        )

    st.divider()

    st.subheader("📋 준비물 목록")

    if items:

        for i, item in enumerate(items):

            with st.container(border=True):

                col1, col2, col3 = st.columns([4, 2, 1])

                with col1:

                    checked = st.checkbox(
                        f"{item['name']} ({item['category']})",

                        value=item["done"],

                        key=f"item_check_{i}"
                    )

                    if checked != item["done"]:

                        item["done"] = checked

                        st.rerun()

                with col2:

                    st.write(
                        money(item["cost"])
                    )

                with col3:

                    if st.button(
                        "삭제",
                        key=f"delete_item_{i}"
                    ):

                        st.session_state["packing_items"].pop(i)

                        st.rerun()

    else:

        st.info(
            "아직 등록된 준비물이 없습니다."
        )


# ==========================================
# 11. 여행지 검색
# ==========================================

elif st.session_state["menu"] == "여행지 검색":

    st.header("📍 여행지 검색")

    st.write(
        "여행 지역이나 방문하고 싶은 장소를 검색하고 "
        "네이버 지도로 확인하세요."
    )

    destination = st.text_input(
        "여행 지역",

        value=trip["destination"],

        placeholder="예: 부산, 제주도, 경주"
    )

    if st.button("🔎 네이버 지도에서 검색"):

        if destination.strip():

            url = (
                "https://map.naver.com/p/search/"
                + quote(destination)
            )

            st.link_button(
                "네이버 지도 열기",
                url,
                use_container_width=True
            )

        else:

            st.warning(
                "검색할 지역을 입력해주세요."
            )

    st.divider()

    st.subheader("⭐ 추천 여행지 검색")

    search_place = st.text_input(
        "찾고 싶은 관광지 종류",

        placeholder="예: 부산 야경 명소, 제주도 카페"
    )

    if st.button("관광지 검색"):

        if search_place.strip():

            url = (
                "https://map.naver.com/p/search/"
                + quote(search_place)
            )

            st.link_button(
                "검색 결과 지도에서 보기",
                url,
                use_container_width=True
            )

        else:

            st.warning(
                "검색어를 입력해주세요."
            )

    st.info(
        "네이버 지도에서 관광지, 식당, 카페 등을 검색하고 "
        "마음에 드는 장소를 날짜별 일정에 등록해보세요."
    )


# ==========================================
# 12. 하단 안내
# ==========================================

st.divider()

st.caption(
    "✈️ 여행 계획 일정표 | "
    "나만의 여행을 더 편리하게 관리하세요."
)
