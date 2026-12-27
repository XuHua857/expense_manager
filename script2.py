import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io
from datetime import datetime, date
import qrcode
import socket
import numpy as np

st.set_page_config(page_title="智能消费财务管家", page_icon="💰", layout="wide")

# ===== 登录状态判断（放在页面内容之前） =====
import json, os

USER_FILE = "users.json"

def load_users():
    if os.path.exists(USER_FILE):
        with open(USER_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_users(users):
    with open(USER_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=4)

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.markdown("""
    <div class="yellow-login-bg">
        <div class="yellow-login-title">💰 智能消费财务管家</div>
        <div class="yellow-login-sub">支付宝/微信账单自动解析 · 个人微型财务报告</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1.2, 1])
    with col2:
        tab_login, tab_register = st.tabs(["登录", "注册"])

        with tab_login:
            with st.form("login_form"):
                login_user = st.text_input("用户名", key="login_user")
                login_pwd = st.text_input("密码", type="password", key="login_pwd")
                login_btn = st.form_submit_button("登录")

            if login_btn:
                users = load_users()
                if login_user in users and users[login_user] == login_pwd:
                    st.session_state.logged_in = True
                    st.session_state.username = login_user
                    st.rerun()
                else:
                    st.error("用户名或密码错误，请先注册或重试。")

        with tab_register:
            with st.form("register_form"):
                reg_user = st.text_input("设置新用户名", key="reg_user")
                reg_pwd = st.text_input("设置新密码", type="password", key="reg_pwd")
                reg_btn = st.form_submit_button("注册")

            if reg_btn:
                users = load_users()
                if not reg_user or not reg_pwd:
                    st.warning("用户名和密码不能为空。")
                elif reg_user in users:
                    st.error("该用户名已被注册，请换一个。")
                else:
                    users[reg_user] = reg_pwd
                    save_users(users)
                    st.success("注册成功！请去左侧“登录”页登录。")

    st.stop()



plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False

st.set_page_config(page_title="智能消费财务管家", page_icon="💰", layout="wide")

st.markdown("""
<style>
    .stApp { background: linear-gradient(135deg, #f6f9fc 0%, #eef2f7 100%); }
    .hero-card {
        background: linear-gradient(90deg, #5b6ef5 0%, #7c3aed 100%);
        padding: 28px; border-radius: 20px; color: white; text-align: center;
        margin-bottom: 20px; box-shadow: 0 10px 25px rgba(91,110,245,0.25);
    }
    .hero-card h1 { color: white !important; font-size: 2rem; margin-bottom: 6px; }
    .metric-card {
        background: white; padding: 18px; border-radius: 14px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.04); border-left: 5px solid #5b6ef5;
        margin-bottom: 12px;
    }
    .metric-label { color: #777; font-size: 0.85rem; }
    .metric-value { font-size: 1.5rem; font-weight: bold; color: #222; }
    .score-card {
        background: white; padding: 20px; border-radius: 14px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.04); text-align: center;
    }
    .score-number { font-size: 3rem; font-weight: bold; color: #7c3aed; }
    .info-banner {
        background: #eef2ff; padding: 15px 20px; border-radius: 12px;
        color: #4338ca; border: 1px solid #c7d2fe;
    }
/* 登录卡片 */
.login-box {
    max-width: 420px;
    margin: 80px auto;
    background: white;
    padding: 35px;
    border-radius: 20px;
    box-shadow: 0 10px 30px rgba(91,110,245,0.15);
}
.login-title {
    text-align: center;
    font-size: 1.6rem;
    font-weight: bold;
    color: #4f46e5;
    margin-bottom: 10px;
}
.login-sub {
    text-align: center;
    color: #888;
    margin-bottom: 25px;
}
.login-input input {
    border-radius: 10px !important;
    border: 1px solid #e0e7ff !important;
    padding: 10px 14px !important;
}
.login-btn button {
    width: 100%;
    background: linear-gradient(90deg, #5b6ef5, #7c3aed) !important;
    color: white !important;
    border-radius: 10px !important;
    border: none !important;
    padding: 12px 0 !important;
    font-size: 16px !important;
    font-weight: bold !important;
    margin-top: 10px;
}
.login-btn button:hover {
    opacity: 0.9;
    transform: translateY(-1px);
}
/* 质感卡片式 tab 标签栏 */
div[data-baseweb="tab-list"] {
    gap: 14px;
    background: transparent !important;
    border-bottom: none !important;
    margin-bottom: 20px;
}
button[data-baseweb="tab"] {
    height: 48px;
    padding: 0 20px;
    border-radius: 14px !important;
    background: #ffffff !important;
    color: #4b5563 !important;
    font-weight: 600 !important;
    font-size: 15px !important;
    border: 1.5px solid #dfe5f3 !important;
    box-shadow: 0 4px 10px rgba(91, 110, 245, 0.08) !important;
    transition: all 0.25s ease !important;
}
button[data-baseweb="tab"]:hover {
    background: #f5f7ff !important;
    color: #4f46e5 !important;
    transform: translateY(-3px);
    box-shadow: 0 8px 18px rgba(91, 110, 245, 0.18) !important;
    border-color: #b9c5ff !important;
}
button[data-baseweb="tab"][aria-selected="true"] {
    background: linear-gradient(135deg, #5b6ef5, #7c3aed) !important;
    color: #ffffff !important;
    border: 1.5px solid transparent !important;
    box-shadow: 0 8px 20px rgba(91, 110, 245, 0.35) !important;
    transform: translateY(-2px);
}
div[data-baseweb="tab-highlight"] {
    display: none !important;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-card">
    <h1>💰 智能消费财务管家</h1>
    <p>支付宝/微信账单自动解析 · 冲动消费诊断 · 个人微型财务报告 · 智能消费规划</p >
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div style="display:flex; justify-content:space-around; gap:12px; margin-bottom:20px; flex-wrap:wrap;">
    <div style="background:#fff; padding:12px 18px; border-radius:12px; box-shadow:0 2px 8px rgba(0,0,0,0.06); font-weight:600;">✅ 自动分类与占比</div>
    <div style="background:#fff; padding:12px 18px; border-radius:12px; box-shadow:0 2px 8px rgba(0,0,0,0.06); font-weight:600;">✅ 冲动消费时段诊断</div>
    <div style="background:#fff; padding:12px 18px; border-radius:12px; box-shadow:0 2px 8px rgba(0,0,0,0.06); font-weight:600;">✅ 个人利润表与储蓄率</div>
    <div style="background:#fff; padding:12px 18px; border-radius:12px; box-shadow:0 2px 8px rgba(0,0,0,0.06); font-weight:600;">✅ 财务健康评分</div>
    <div style="background:#fff; padding:12px 18px; border-radius:12px; box-shadow:0 2px 8px rgba(0,0,0,0.06); font-weight:600;">✅ 一键导出账单</div>
</div>
""", unsafe_allow_html=True)

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

# 手动记账数据初始化
if "manual_expenses" not in st.session_state:
    st.session_state.manual_expenses = []

with st.sidebar:
    user_name = st.session_state.get("username", "admin")
    st.markdown("""
    <div style="display:flex; align-items:center; gap:12px; padding:12px 10px; background:#f8faff; border-radius:14px; margin-bottom:15px;">
        <div style="width:42px; height:42px; border-radius:50%; background:linear-gradient(135deg,#5b6ef5,#7c3aed); color:white; display:flex; align-items:center; justify-content:center; font-weight:bold; font-size:18px;">A</div>
        <div>
            <div style="font-weight:bold; color:#333; font-size:15px;">admin</div>
            <div style="font-size:12px; color:#888;">财务管家用户</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    if st.button("🚪 退出登录"):
        st.session_state.logged_in = False
        st.rerun()

    st.markdown("### ✍️ 手动记一笔")
    with st.form("manual_form"):
        m_date = st.date_input("消费日期", value=date.today())
        m_time = st.time_input("消费时间", value=datetime.now().time())
        m_amount = st.number_input("消费金额 (￥)", min_value=0.0, step=1.0)
        m_cat = st.selectbox("消费种类", ["餐饮", "交通", "购物", "学习", "娱乐", "其他"])
        m_note = st.text_input("备注 (如：食堂午饭)")
        submitted = st.form_submit_button("➕ 记录")

        if submitted and m_amount > 0:
            dt = datetime.combine(m_date, m_time)
            st.session_state.manual_expenses.append({
                "时间解析": dt,
                "金额数字": float(m_amount),
                "说明文本": m_note if m_note else m_cat,
                "分类": m_cat
            })
            st.success("已记录！")

    st.markdown("---")
    st.markdown("### 📂 数据接入")
    uploaded_files = st.file_uploader("上传支付宝/微信 CSV、Excel 或 PDF 账单（可多选）",
                                      type=["csv", "xlsx", "xls", "pdf"], accept_multiple_files=True)
    use_demo = st.button("✨ 使用示例数据体验")

    st.markdown("---")
    st.markdown("### 📱 手机扫码访问")
    local_ip = get_local_ip()
    url = f"http://{local_ip}:8501"
    qr = qrcode.make(url)
    buf = io.BytesIO()
    qr.save(buf, format="PNG")
    st.image(buf.getvalue(), caption=f"扫码访问：{url}", width=180)
    st.caption("手机和电脑需在同一 Wi-Fi")

def load_bill(file):
    try:
        filename = file.name.lower()
        if filename.endswith('.pdf'):
            import pdfplumber, re
            texts = []
            with pdfplumber.open(file) as pdf:
                for page in pdf.pages:
                    t = page.extract_text()
                    if t:
                        texts.append(t)

            raw = "\n".join(texts)
            lines = raw.splitlines()
            rows = []

            for idx, line in enumerate(lines):
                line = line.strip()
                if '支出' not in line:
                    continue

                # 找金额：通常在“支出 零钱/零钱通/银行卡 金额”后面
                amount_matches = re.findall(r'([0-9]+\.[0-9]{2})', line)
                if not amount_matches:
                    continue

                # 找日期（可能是2026-11-30）
                date_match = re.search(r'(\d{4}-\d{2}-\d{2})', line)
                time_match = re.search(r'(\d{2}:\d{2}:\d{2})', line)
                if not time_match and idx + 1 < len(lines):
                    time_match = re.search(r'(\d{2}:\d{2}:\d{2})', lines[idx + 1])

                # 找交易对方：在金额后面找中文/字母，去掉长数字
                amount_str = amount_matches[0]
                after_amount = line.split(amount_str, 1)[-1]
                after_amount = re.sub(r'\d{10,}.*', '', after_amount).strip()
                after_amount = re.sub(r'[^\u4e00-\u9fa5A-Za-z]+', '', after_amount)

                desc = after_amount[:12] if after_amount else '微信消费'

                if date_match:
                    date_str = date_match.group(1)
                else:
                    date_str = '2026-11-01'
                if time_match:
                    date_str += ' ' + time_match.group(1)

                rows.append({
                    '时间': date_str,
                    '说明文本': desc,
                    '金额数字': amount_str
                })

            if not rows:
                st.error("PDF中未识别到微信支出记录。")
                return None

            df = pd.DataFrame(rows)
            df['金额数字'] = pd.to_numeric(df['金额数字'], errors='coerce')
            df.dropna(subset=['金额数字'], inplace=True)
            df['时间解析'] = pd.to_datetime(df['时间'], errors='coerce')
            return df

        elif filename.endswith('.xlsx') or filename.endswith('.xls'):
            try:
                df = pd.read_excel(file, skiprows=24)
            except:
                try:
                    df = pd.read_excel(file, skiprows=16)
                except:
                    df = pd.read_excel(file)
        else:
            try:
                df = pd.read_csv(file, encoding='gbk', skiprows=24)
            except:
                try:
                    df = pd.read_csv(file, encoding='utf-8', skiprows=16)
                except:
                    df = pd.read_csv(file, encoding='utf-8')
    except Exception as e:
        st.error(f"读取CSV/Excel/PDF失败：{e}")
        return None

    df.columns = [str(c).strip() for c in df.columns]
    time_col = next((c for c in df.columns if '时间' in c), None)
    amount_col = next((c for c in df.columns if '金额' in c), None)
    desc_col = next((c for c in df.columns if '商品' in c or '交易对方' in c or '说明' in c), None)
    type_col = next((c for c in df.columns if '收/支' in c or '收支' in c), None)

    if not all([time_col, amount_col, desc_col]):
        st.error("未识别到必要列，请检查文件。")
        return None

    if type_col:
        df = df[df[type_col].astype(str).str.contains('支出', na=False)]

    df['金额数字'] = df[amount_col].astype(str).str.replace('￥', '').str.replace(',', '').str.replace('"', '')
    df['金额数字'] = pd.to_numeric(df['金额数字'], errors='coerce')
    df.dropna(subset=['金额数字'], inplace=True)
    df['时间解析'] = pd.to_datetime(df[time_col], errors='coerce')
    df['说明文本'] = df[desc_col].astype(str)
    return df

def make_demo_data():
    np.random.seed(42)
    dates = pd.date_range(start='2026-12-01', periods=30, freq='D')
    data = []
    shops = ['食堂', '美团外卖', '瑞幸咖啡', '地铁', '滴滴出行', '淘宝购物', '书店买课', '电影票', '便利店']
    cats_map = ['餐饮', '餐饮', '餐饮', '交通', '交通', '购物', '学习', '娱乐', '购物']
    for d in dates:
        for _ in range(np.random.randint(1, 4)):
            idx = np.random.randint(0, len(shops))
            hour = np.random.choice([8, 12, 18, 20, 23, 1])
            amount = round(np.random.uniform(8, 80), 2) if hour != 23 else round(np.random.uniform(80, 250), 2)
            data.append({
                '时间解析': d.replace(hour=int(hour)),
                '金额数字': amount,
                '说明文本': shops[idx],
                '分类': cats_map[idx]
            })
    return pd.DataFrame(data)

def categorize(text):
    text = str(text)
    if any(k in text for k in ['饭', '餐', '食堂', '美团', '饿了么', '咖啡', '奶茶', '零食','长沙理工','面','粉','骨汤','牛肉']):
        return '餐饮'
    elif any(k in text for k in ['书', '学', '课', '教育', '考试','培训']):
        return '学习'
    elif any(k in text for k in ['电影', '游戏', '娱乐', 'KTV','充电']):
        return '娱乐'
    elif any(k in text for k in ['地铁', '公交', '滴滴', '打车', '高铁','单车']):
        return '交通'
    elif any(k in text for k in ['淘宝', '京东', '拼多多', '购物', '超市', '便利店','天猫','抖音']):
        return '购物'
    else:
        return '其他'


def consume_nature(row):
    text = str(row['说明文本'])
    amount = row['金额数字']
    hour = row['时间解析'].hour if pd.notna(row['时间解析']) else 12

    # 先判断刚需和自我投资，避免被误判为深夜冲动
    if any(k in text for k in ['书', '学', '课', '培训', '考试']):
        return '自我投资'
    if any(k in text for k in ['饭', '餐', '食堂', '菜', '地铁', '公交', '打车', '滴滴']):
        return '刚需消费'

    # 非刚需且深夜才算是冲动
    if hour >= 23 or hour <= 3:
        return '深夜冲动'
    # 非刚需且大额才算大额冲动
    if amount >= 200:
        return '大额消费'
    return '日常消费'

df = None
if uploaded_files:
    frames = []
    for f in uploaded_files:
        temp = load_bill(f)
        if temp is not None and not temp.empty:
            frames.append(temp)
    if frames:
        df = pd.concat(frames, ignore_index=True)
elif use_demo:
    df = make_demo_data()
    st.toast("已加载示例数据，可体验完整分析功能！")

# 保留示例数据状态，防止切月份时丢失
if use_demo:
    st.session_state.demo_data = make_demo_data()
    df = st.session_state.demo_data
elif 'demo_data' in st.session_state and st.session_state.demo_data is not None:
    df = st.session_state.demo_data.copy()

# 把手动记的数据拼进来
if st.session_state.manual_expenses:
    manual_df = pd.DataFrame(st.session_state.manual_expenses)
    if df is None:
        df = manual_df
    elif not df.empty:
        df = pd.concat([df, manual_df], ignore_index=True)

if df is not None and not df.empty:
    if '分类' not in df.columns:
        df['分类'] = df['说明文本'].apply(categorize)
    df['消费性质'] = df.apply(consume_nature, axis=1)

    # 提取月份供筛选
    df['年月'] = df['时间解析'].dt.strftime('%Y年%m月')
    months = sorted(df['年月'].dropna().unique(), reverse=True)
    selected_month = st.selectbox("📅 选择要分析的月份", months)
    df_all = df.copy()
    df = df[df['年月'] == selected_month]

    total = df['金额数字'].sum()
    if "monthly_income" not in st.session_state:
        st.session_state.monthly_income = {}

    if selected_month not in st.session_state.monthly_income:
        st.session_state.monthly_income[selected_month] = 2000.0

    income = st.number_input(
        f"请输入 {selected_month} 的总收入（如生活费）",
        min_value=0.0,
        value=float(st.session_state.monthly_income[selected_month]),
        step=100.0,
        key=f"income_{selected_month}"
    )
    st.session_state.monthly_income[selected_month] = income

    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 账单总览", "🩺 财务体检", "🧠 冲动诊断", "📅 月度报告与导出", "📈 月度对比"])

    with tab1:
        col1, col2 = st.columns([1.2, 1])
        summary = df.groupby('分类')['金额数字'].sum()
        with col1:
            st.subheader("消费分类占比")
            from streamlit_echarts import st_echarts

            data_list = [
                {"name": str(name), "value": float(val)}
                for name, val in summary.items()
            ]

            option = {
                "color": ["#10b981", "#4f46e5", "#06b6d4", "#7c3aed", "#ec4899", "#f59e0b"],
                "tooltip": {
                    "trigger": "item",
                    "formatter": "{b}<br/>金额：￥{c} ({d}%)"
                },
                "legend": {
                    "orient": "horizontal",
                    "bottom": 0,
                    "textStyle": {"fontSize": 13}
                },
                "series": [{
                    "name": "消费分类",
                    "type": "pie",
                    "radius": ["38%", "68%"],
                    "center": ["50%", "45%"],
                    "avoidLabelOverlap": True,
                    "itemStyle": {
                        "borderRadius": 8,
                        "borderColor": "#fff",
                        "borderWidth": 2
                    },
                    "label": {
                        "show": True,
                        "formatter": "{b}\n{d}%",
                        "fontSize": 13
                    },
                    "emphasis": {
                        "scale": True,
                        "scaleSize": 18,
                        "itemStyle": {
                            "shadowBlur": 25,
                            "shadowColor": "rgba(91, 110, 245, 0.6)"
                        }
                    },
                    "animationType": "scale",
                    "animationEasing": "elasticOut",
                    "data": data_list
                }]
            }

            st_echarts(options=option, height="420px")

        with col2:
            st.subheader("数据卡片")
            net = income - total
            rate = (net / income * 100) if income > 0 else 0
            st.markdown(f"""
            <div class="metric-card"><div class="metric-label">总支出</div><div class="metric-value">￥{total:.2f}</div></div>
            <div class="metric-card"><div class="metric-label">本月结余</div><div class="metric-value">￥{net:.2f}</div></div>
            <div class="metric-card"><div class="metric-label">储蓄率</div><div class="metric-value">{rate:.1f}%</div></div>
            """, unsafe_allow_html=True)

        st.subheader("每日消费趋势")
        trend = df.groupby(df['时间解析'].dt.date)['金额数字'].sum()
        st.line_chart(trend)

        st.dataframe(df[['时间解析','说明文本','分类','金额数字','消费性质']].head(15))

    with tab2:
        st.subheader("个人微型财务报表与评分")
        net = income - total
        rate = (net / income * 100) if income > 0 else 0
        score = 0
        if rate > 30: score += 40
        elif rate > 10: score += 20
        rigid = summary.reindex(['餐饮','交通','学习']).fillna(0).sum() / total if total > 0 else 0
        if 0.4 <= rigid <= 0.8: score += 30
        elif rigid < 0.4: score += 15
        impulse_cnt = len(df[df['消费性质'].isin(['深夜冲动','大额消费'])])
        imp_rate = impulse_cnt / len(df) if len(df) > 0 else 0
        if imp_rate < 0.05: score += 30
        elif imp_rate < 0.15: score += 15

        c1, c2 = st.columns([1, 2])
        with c1:
            st.markdown(f"<div class='score-card'><div class='metric-label'>健康评分</div><div class='score-number'>{score}</div><div>/ 100</div></div>", unsafe_allow_html=True)
        with c2:
            st.progress(score / 100)
            if score >= 80:
                st.success("非常健康！消费结构合理，继续保持。")
            elif score >= 60:
                st.warning("亚健康，部分支出偏高，建议优化。")
            else:
                st.error("预警！冲动或非必要支出过高，建议制定预算。")

        st.markdown("### 消费规划建议")
        rec = []
        if summary.idxmax() == '购物':
            rec.append("🛍 购物占比最高，建议设置购物冷静期（24小时）。")
        if rate < 20:
            rec.append("💸 储蓄率低于20%，建议每月先存钱再消费。")
        if imp_rate > 0.1:
            rec.append("🌙 深夜冲动消费较多，建议夜间关闭购物App。")
        if rigid < 0.4:
            rec.append("🍚 餐饮/学习等刚需占比偏低，注意别为娱乐透支。")
        rec.append("📅 建议将本月预算按每日均额规划，避免月底吃土。")
        for r in rec:
            st.info(r)

    with tab3:
        st.subheader("消费性质结构")
        nature = df.groupby('消费性质')['金额数字'].sum()
        st.bar_chart(nature)

        impulse = df[df['消费性质'] == '深夜冲动']
        if not impulse.empty:
            peak = impulse['时间解析'].dt.hour.mode()[0]
            st.warning(f"⚠️ 深夜冲动消费共 {len(impulse)} 笔，最常发生在 {peak}:00 左右。")
            st.write("深夜冲动明细（前5笔）：")
            st.dataframe(impulse[['时间解析','说明文本','金额数字']].head(5))
        else:
            st.success("本月无明显深夜冲动消费，继续保持！")

    with tab4:
        st.subheader("本月消费分析报告")
        month = datetime.now().strftime('%Y年%m月')
        report = f"""
        【{month} 个人消费分析报告】
        本月共支出 {len(df)} 笔，总金额 ￥{total:.2f}。
        分类占比最高：【{summary.idxmax()}】，金额 ￥{summary.max():.2f}，占比 {summary.max()/total*100:.1f}%。
        夜间冲动消费：{len(impulse)} 笔。
        本月结余 ￥{net:.2f}，储蓄率 {rate:.1f}%。
        综合财务健康评分：{score} 分。
        """
        st.text(report)
        st.download_button("💾 一键导出消费账单", data=df.to_csv(index=False).encode('utf-8-sig'),
                           file_name=f"消费账单_{datetime.now().strftime('%Y%m%d')}.csv", mime="text/csv")
    with tab5:
        st.subheader("📈 本月与上月消费对比")

        # 先获取所有月份（用原始 df 过滤前的数据更稳妥，但这里直接用未过滤月份）
        # 由于前面已经把 df 按 selected_month 过滤了，这里重新读原始月份排序
        df_copy = df_all.copy()
        # 如果没有 年月 列则补上
        if '年月' not in df_copy.columns:
            df_copy['年月'] = df_copy['时间解析'].dt.strftime('%Y年%m月')

        # 获取所有月份用于找上月
        all_months = sorted(df_copy['年月'].dropna().unique())

        if selected_month in all_months:
            idx = all_months.index(selected_month)
        else:
            idx = 0

        if idx > 0:
            prev_month = all_months[idx - 1]
        else:
            prev_month = None

        # 当前月数据（已过滤的 df）
        curr_df = df
        curr_total = curr_df['金额数字'].sum()
        curr_count = len(curr_df)
        curr_impulse = len(curr_df[curr_df['消费性质'].isin(['深夜冲动', '大额消费'])])

        if prev_month:
            prev_df = df_copy[df_copy['年月'] == prev_month]
            prev_total = prev_df['金额数字'].sum()
            prev_count = len(prev_df)
            prev_impulse = len(prev_df[prev_df['消费性质'].isin(['深夜冲动', '大额消费'])])

            # 计算变化
            total_diff = curr_total - prev_total
            total_pct = (total_diff / prev_total * 100) if prev_total > 0 else 0

            st.markdown(f"### 当前对比：**{selected_month}** vs **{prev_month}**")

            c1, c2, c3 = st.columns(3)
            with c1:
                st.metric("本月总支出", f"￥{curr_total:.2f}", f"{total_diff:+.2f} ({total_pct:+.1f}%)")
            with c2:
                st.metric("本月支出笔数", f"{curr_count} 笔", f"{curr_count - prev_count:+d} 笔")
            with c3:
                st.metric("冲动消费笔数", f"{curr_impulse} 笔", f"{curr_impulse - prev_impulse:+d} 笔")

            # 分类对比
            curr_summary = curr_df.groupby('分类')['金额数字'].sum()
            prev_summary = prev_df.groupby('分类')['金额数字'].sum()
            compare_df = pd.DataFrame({
                '本月金额': curr_summary,
                '上月金额': prev_summary
            }).fillna(0)
            compare_df['变化金额'] = compare_df['本月金额'] - compare_df['上月金额']
            compare_df['变化比例'] = compare_df.apply(
                lambda row: (row['变化金额'] / row['上月金额'] * 100) if row['上月金额'] > 0 else 0,
                axis=1
            )
            compare_df = compare_df.sort_values('变化金额', ascending=False)

            st.markdown("#### 分类支出变化明细")
            st.dataframe(compare_df.style.format({
                '本月金额': '￥{:.2f}',
                '上月金额': '￥{:.2f}',
                '变化金额': '￥{:+.2f}',
                '变化比例': '{:+.1f}%'
            }))

            # 自动总结
            st.markdown("#### 🤖 变化总结与建议")
            summary_text = []
            if total_diff > 0:
                summary_text.append(f"本月总支出比上月增加了 ￥{total_diff:.2f}（涨幅 {total_pct:.1f}%），钱包在哭泣。")
            elif total_diff < 0:
                summary_text.append(
                    f"本月总支出比上月减少了 ￥{abs(total_diff):.2f}（降幅 {abs(total_pct):.1f}%），继续保持！")
            else:
                summary_text.append("本月总支出与上月持平，消费节奏稳定。")

            if not compare_df.empty:
                top_grow = compare_df.iloc[0]
                if top_grow['变化金额'] > 0:
                    summary_text.append(
                        f"增长最多的分类是【{top_grow.name}】，多了 ￥{top_grow['变化金额']:.2f}，建议重点管控。")
                top_drop = compare_df.iloc[-1]
                if top_drop['变化金额'] < 0:
                    summary_text.append(
                        f"减少最多的分类是【{top_drop.name}】，省下了 ￥{abs(top_drop['变化金额']):.2f}，值得表扬。")

            if curr_impulse > prev_impulse:
                summary_text.append(f"冲动消费比上月多了 {curr_impulse - prev_impulse} 笔，注意深夜和冲动下单。")
            elif curr_impulse < prev_impulse:
                summary_text.append(f"冲动消费比上月少了 {prev_impulse - curr_impulse} 笔，自控力提升！")
            else:
                summary_text.append("冲动消费笔数与上月一致，保持稳定。")

            for s in summary_text:
                st.info(s)
        else:
            st.info("当前月份之前没有更早的账单月份，无法进行环比对比。请确保导入的数据覆盖多个自然月。")
else:
    st.markdown("""
    <div class="info-banner">
        💡 请在左侧手动记一笔，或上传支付宝/微信导出的账单，也可以点击“✨ 使用示例数据体验”立即预览完整分析效果！
    </div>
    """, unsafe_allow_html=True)