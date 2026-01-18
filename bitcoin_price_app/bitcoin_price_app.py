import streamlit as st
import requests
import datetime
import time
from typing import Optional, Dict, Any
import json

# 页面配置
st.set_page_config(
    page_title="比特币价格追踪器",
    page_icon="₿",
    layout="centered"
)

# 应用标题和描述
st.title("₿ 比特币价格追踪器")
st.markdown("实时追踪比特币市场价格和24小时变化趋势")

# 初始化session state
if 'btc_data' not in st.session_state:
    st.session_state.btc_data = None
if 'last_update' not in st.session_state:
    st.session_state.last_update = None
if 'error_message' not in st.session_state:
    st.session_state.error_message = None
if 'is_loading' not in st.session_state:
    st.session_state.is_loading = False

class BitcoinPriceFetcher:
    """比特币价格数据获取器"""

    def __init__(self):
        self.base_url = "https://api.coingecko.com/api/v3"
        self.timeout = 10  # 请求超时时间（秒）

    def fetch_bitcoin_price(self) -> Optional[Dict[str, Any]]:
        """
        从CoinGecko API获取比特币价格数据

        Returns:
            dict: 包含比特币价格数据的字典，如果失败则返回None
        """
        try:
            # 构建API请求URL
            url = f"{self.base_url}/simple/price"
            params = {
                'ids': 'bitcoin',
                'vs_currencies': 'usd',
                'include_24hr_change': 'true',
                'include_last_updated_at': 'true'
            }

            # 发送请求
            response = requests.get(url, params=params, timeout=self.timeout)
            response.raise_for_status()  # 如果响应状态码不是200，抛出异常

            # 解析响应
            data = response.json()

            if 'bitcoin' not in data:
                raise ValueError("API响应中未找到比特币数据")

            bitcoin_data = data['bitcoin']

            # 提取所需数据
            result = {
                'current_price': bitcoin_data.get('usd'),
                'price_change_percentage_24h': bitcoin_data.get('usd_24h_change'),
                'last_updated_at': bitcoin_data.get('last_updated_at')
            }

            # 验证数据完整性
            if None in result.values():
                raise ValueError("API返回的数据不完整")

            return result

        except requests.exceptions.Timeout:
            raise Exception("请求超时，请检查网络连接后重试")
        except requests.exceptions.ConnectionError:
            raise Exception("网络连接错误，请检查网络连接")
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429:
                raise Exception("API请求过于频繁，请稍后再试")
            else:
                raise Exception(f"API请求失败: HTTP {e.response.status_code}")
        except json.JSONDecodeError:
            raise Exception("API响应格式错误")
        except Exception as e:
            raise Exception(f"获取数据时发生错误: {str(e)}")

    def calculate_price_change(self, current_price: float, change_percentage: float) -> float:     
        """
        计算24小时价格变化金额

        Args:
            current_price: 当前价格
            change_percentage: 24小时变化百分比

        Returns:
            float: 24小时价格变化金额
        """
        return current_price * (change_percentage / 100)

def format_price(price: float) -> str:
    """格式化价格显示"""
    if price >= 1000:
        return f"${price:,.2f}"
    else:
        return f"${price:.2f}"

def format_change(change: float) -> str:
    """格式化变化百分比显示"""
    return f"{change:+.2f}%"

def format_change_amount(amount: float) -> str:
    """格式化变化金额显示"""
    if amount >= 0:
        return f"+${abs(amount):,.2f}"
    else:
        return f"-${abs(amount):,.2f}"

def format_timestamp(timestamp: int) -> str:
    """格式化时间戳为可读时间"""
    try:
        dt = datetime.datetime.fromtimestamp(timestamp)
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except:
        return "时间格式错误"

def display_price_metrics(data: Dict[str, Any]):
    """显示价格指标"""

    current_price = data['current_price']
    change_percentage = data['price_change_percentage_24h']
    change_amount = fetcher.calculate_price_change(current_price, change_percentage)

    # 使用列布局
    col1, col2, col3 = st.columns(3)

    # 当前价格（主指标）
    with col1:
        st.metric(
            label="当前价格",
            value=format_price(current_price),
            delta=None
        )

    # 24小时变化百分比
    with col2:
        delta_color = "normal"  # Streamlit会自动根据正负值显示颜色
        st.metric(
            label="24小时变化",
            value=format_change(change_percentage),
            delta=format_change_amount(change_amount)
        )

    # 24小时变化金额
    with col3:
        change_text = format_change_amount(change_amount)
        st.metric(
            label="变化金额",
            value=change_text,
            delta=None
        )

def display_trend_indicator(change_percentage: float):
    """显示趋势指示器"""

    st.subheader("📈 市场趋势")

    # 根据涨跌幅显示不同的趋势信息
    if change_percentage > 5:
        trend = "🚀 强劲上涨"
        color = "green"
        emoji = "📈"
    elif change_percentage > 1:
        trend = "📈 温和上涨"
        color = "lightgreen"
        emoji = "↗️"
    elif change_percentage > -1:
        trend = "➡️ 横盘整理"
        color = "gray"
        emoji = "➡️"
    elif change_percentage > -5:
        trend = "📉 温和下跌"
        color = "orange"
        emoji = "↘️"
    else:
        trend = "🔻 大幅下跌"
        color = "red"
        emoji = "📉"

    # 显示趋势信息
    st.markdown(f"""
    <div style="background-color:{color}20; padding:15px; border-radius:10px; border-left:5px solid {color};">
        <h4 style="margin:0; color:{color};">{emoji} {trend}</h4>
        <p style="margin:5px 0 0 0; color:{color};">24小时涨跌幅: {format_change(change_percentage)}</p>
    </div>
    """, unsafe_allow_html=True)

def refresh_data():
    """刷新数据函数"""
    st.session_state.is_loading = True
    st.session_state.error_message = None

    try:
        data = fetcher.fetch_bitcoin_price()
        if data:
            st.session_state.btc_data = data
            st.session_state.last_update = datetime.datetime.now()
        else:
            st.session_state.error_message = "获取数据失败，返回数据为空"
    except Exception as e:
        st.session_state.error_message = str(e)
    finally:
        st.session_state.is_loading = False

# 创建数据获取器实例
fetcher = BitcoinPriceFetcher()

# 侧边栏配置
with st.sidebar:
    st.header("⚙️ 设置")

    # 自动刷新选项
    auto_refresh = st.checkbox("启用自动刷新", value=False)
    if auto_refresh:
        refresh_interval = st.slider("刷新间隔（秒）", 10, 300, 30)
        st.caption(f"每 {refresh_interval} 秒自动刷新数据")

    st.divider()

    # 数据源信息
    st.header("ℹ️ 信息")
    st.markdown("""
    **数据来源**: CoinGecko API
    **更新频率**: 实时
    **货币单位**: 美元 (USD)
    """)

    # 技术支持信息
    st.caption("遇到问题？请检查网络连接或稍后重试")

# 主内容区域
# 刷新按钮和状态显示
col1, col2, col3 = st.columns([2, 3, 2])

with col1:
    refresh_button = st.button("🔄 刷新数据",
                               type="primary",
                               use_container_width=True,
                               disabled=st.session_state.is_loading)

with col2:
    if st.session_state.last_update:
        st.caption(f"最后更新: {st.session_state.last_update.strftime('%H:%M:%S')}")
    else:
        st.caption("点击刷新按钮获取最新数据")

with col3:
    if st.session_state.is_loading:
        st.caption("🔄 加载中...")

# 处理刷新按钮点击
if refresh_button:
    refresh_data()

# 初始加载数据（如果还没有数据）
if st.session_state.btc_data is None and not st.session_state.is_loading:
    refresh_data()

# 显示加载状态
if st.session_state.is_loading:
    with st.spinner("正在获取最新比特币价格数据..."):
        time.sleep(0.5)  # 让加载状态更明显

# 显示错误信息
if st.session_state.error_message:
    st.error(f"❌ 错误: {st.session_state.error_message}")
    st.info("💡 建议：请检查网络连接，或稍后重试")

# 显示数据
if st.session_state.btc_data and not st.session_state.is_loading:
    data = st.session_state.btc_data

    # 显示价格指标
    display_price_metrics(data)

    st.divider()

    # 显示趋势指示器
    display_trend_indicator(data['price_change_percentage_24h'])

    # 显示最后更新时间
    if data.get('last_updated_at'):
        st.caption(f"数据更新时间: {format_timestamp(data['last_updated_at'])} (UTC)")

    # 数据说明
    with st.expander("📊 数据说明"):
        st.markdown("""
        - **当前价格**: 比特币最新的美元市场价格
        - **24小时变化**: 过去24小时内的价格变动百分比
        - **变化金额**: 过去24小时内的实际价格变动金额
        - **市场趋势**: 根据涨跌幅判断的当前市场状态
        """)

# 注意：自动刷新功能已移除，因为time.sleep()会阻塞UI
# 如需自动刷新，建议使用Streamlit的定时器机制或外部调度器

# 页脚
st.divider()
st.caption("""
⚠️ **免责声明**: 本应用显示的价格数据仅供参考，不构成投资建议。
加密货币市场波动较大，投资需谨慎。数据更新可能会有延迟。
""")

# 如果没有任何数据且没有错误，显示初始状态
if (st.session_state.btc_data is None and
    not st.session_state.error_message and
    not st.session_state.is_loading):
    st.info("👈 点击左侧的刷新按钮开始获取比特币价格数据")

# 添加一些样式美化
st.markdown("""
<style>
    div[data-testid="metric-container"] {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #e6e6e6;
    }
    .stButton button {
        width: 100%;
    }
    div[data-testid="stMetricValue"] {
        font-size: 1.8rem;
    }
    div[data-testid="stMetricLabel"] {
        font-size: 1rem;
        color: #666;
    }
</style>
""", unsafe_allow_html=True)
