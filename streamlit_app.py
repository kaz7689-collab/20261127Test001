
import streamlit as st
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

# 画面の基本設定
st.set_page_config(
    page_title="出勤申請",
    page_icon="📅",
    layout="centered"
)

# 3か国語の表示内容
translations = {
    "ja": {
        "title": "出勤申請",
        "employee": "従業員番号",
        "description": "翌日から7日間の出勤予定を選択してください。",
        "options": ["未選択", "出勤", "休日", "有給休暇"],
        "weekdays": ["月", "火", "水", "木", "金", "土", "日"],
        "submit": "申請する",
        "success": "申請を受け付けました。",
        "error": "従業員番号とすべての出勤予定を入力してください。"
    },
    "vi": {
        "title": "Đăng ký lịch làm việc",
        "employee": "Mã nhân viên",
        "description": "Vui lòng chọn lịch làm việc trong 7 ngày tới.",
        "options": [
            "Chưa chọn",
            "Đi làm",
            "Ngày nghỉ",
            "Nghỉ phép có lương"
        ],
        "weekdays": ["T2", "T3", "T4", "T5", "T6", "T7", "CN"],
        "submit": "Gửi đăng ký",
        "success": "Đăng ký đã được tiếp nhận.",
        "error": "Vui lòng nhập đầy đủ thông tin."
    },
    "ne": {
        "title": "काममा उपस्थितिको आवेदन",
        "employee": "कर्मचारी नम्बर",
        "description": "भोलिदेखि ७ दिनको कार्यतालिका छान्नुहोस्।",
        "options": [
            "छानिएको छैन",
            "काममा उपस्थित",
            "बिदा",
            "तलबसहितको बिदा"
        ],
        "weekdays": [
            "सोम", "मंगल", "बुध", "बिही",
            "शुक्र", "शनि", "आइत"
        ],
        "submit": "आवेदन पठाउनुहोस्",
        "success": "आवेदन प्राप्त भयो।",
        "error": "कृपया सबै विवरण भर्नुहोस्।"
    }
}

# 初期表示言語は日本語
if "language" not in st.session_state:
    st.session_state.language = "ja"

# 言語選択ボタン
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("日本語", use_container_width=True):
        st.session_state.language = "ja"

with col2:
    if st.button("Tiếng Việt", use_container_width=True):
        st.session_state.language = "vi"

with col3:
    if st.button("नेपाली", use_container_width=True):
        st.session_state.language = "ne"

# 選択した言語の表示内容を取得
t = translations[st.session_state.language]

# タイトル
st.title(t["title"])

# 従業員番号
employee_id = st.text_input(
    t["employee"],
    key="employee_id"
)

st.write(t["description"])

# 日本時間で本日の日付を取得
today = datetime.now(ZoneInfo("Asia/Tokyo")).date()

# 出勤区分の内部管理コード
status_codes = [
    "UNSELECTED",
    "WORK",
    "OFF",
    "PAID_LEAVE"
]

# 申請内容を格納するリスト
applications = []

# 翌日から7日間の選択ボタンを生成
for i in range(1, 8):

    target_date = today + timedelta(days=i)

    weekday = t["weekdays"][target_date.weekday()]

    date_label = (
        f"{target_date.strftime('%Y/%m/%d')}"
        f" ({weekday})"
    )

    # 日付と選択欄を横並びに配置
    col_date, col_status = st.columns([2, 3])

    with col_date:
        if target_date.weekday() == 5:
            st.markdown(f":blue[**{date_label}**]")
        elif target_date.weekday() == 6:
            st.markdown(f":red[**{date_label}**]")
        else:
            st.markdown(f"**{date_label}**")

    with col_status:
        status = st.selectbox(
            date_label,
            options=status_codes,
            format_func=lambda code: t["options"][
                status_codes.index(code)
            ],
            key=f"status_{target_date.isoformat()}",
            label_visibility="collapsed"
        )

    # 日付ごとの申請内容
    applications.append({
        "employee_id": employee_id,
        "date": target_date.isoformat(),
        "status": status
    })

st.divider()

# 申請ボタン
if st.button(
    t["submit"],
    type="primary",
    use_container_width=True
):

    # 入力チェック
    if not employee_id.strip() or any(
        item["status"] == "UNSELECTED"
        for item in applications
    ):
        st.error(t["error"])

    else:
        # 申請内容をセッション内に保持
        st.session_state.applications = applications

        st.success(t["success"])

        # 申請内容を確認表示
        st.dataframe(
            applications,
            use_container_width=True,
            hide_index=True
        )
