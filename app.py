import streamlit as st
from pathlib import Path

# 페이지 기본 설정
st.set_page_config(
    page_title="Bitcoin Market Analysis",
    page_icon="₿",
    layout="wide"
)

# 그래프 파일 경로
project_dir = Path(__file__).resolve().parent
figures_dir = project_dir / "figures"

# 사이드바 메뉴
st.sidebar.title("Bitcoin Analysis")

menu = st.sidebar.radio(
    "분석 주제",
    [
        "시장 개요",
        "반감기 사이클",
        "제도권 편입",
        "온체인 분석",
        "주요 시장 사건"
    ]
)

# 메인 화면
st.title("Bitcoin Market Analysis")

st.caption(
    "비트코인 시장 구조 및 장기 변화 분석 | 2011.04 ~ 2026.12"
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("분석 기간", "15년")
col2.metric("수집 데이터셋", "12개")
col3.metric("원본 데이터", "84,070행")
col4.metric("주요 시장 사건", "37건")

st.divider()

# 시장 개요
if menu == "시장 개요":

    st.header("시장 개요")

    st.image(str(figures_dir / "01_bitcoin_price_history.png"))
    st.caption("Source: Coin Metrics")

    st.image(str(figures_dir / "02_bitcoin_price_fluctuation.png"))
    st.caption("Source: Coin Metrics")

    st.image(str(figures_dir / "03_bitcoin_drawdown.png"))
    st.caption("Source: Coin Metrics")

    st.markdown("""
    #### 주요 분석 결과
    - 비트코인은 장기적으로 가격이 상승해 왔지만 지속적인 급등락을 경험했습니다.
    - 시장이 성장하면서 가격 변동 폭과 최대 낙폭이 감소하는 경향이 관찰되었습니다.
    """)


# 반감기 사이클
elif menu == "반감기 사이클":

    st.header("반감기 사이클")

    st.image(str(figures_dir / "04_halving_price_comparison.png"))
    st.caption("Source: Coin Metrics, mempool.space")

    st.image(str(figures_dir / "05_halving_return_drawdown.png"))
    st.caption("Source: Coin Metrics, mempool.space")

    st.image(str(figures_dir / "06_halving_fear_greed.png"))
    st.caption("Source: Alternative.me, Coin Metrics")

    st.markdown("""
    #### 주요 분석 결과
    - 동일 경과일 기준으로 비교했을 때 반감기가 반복될수록 최대 상승률이 감소했습니다.
    - 최대 낙폭도 감소하는 경향이 관찰되었습니다.
    - 관측된 반감기 횟수가 제한적이므로 주기성에 대한 추가 검증이 필요합니다.
    """)


# 제도권 편입
elif menu == "제도권 편입":

    st.header("제도권 편입")

    st.image(str(figures_dir / "07_institutional_holdings.png"))
    st.caption("Source: Secret Satoshis, Satoshi Gazette, BitcoinTreasuries.net 및 기타 공개 자료")

    st.image(str(figures_dir / "08_etf_price_fluctuation.png"))
    st.caption("Source: Coin Metrics")

    st.image(str(figures_dir / "09_government_holdings_by_country.png"))
    st.caption("Source: BitcoinHub, BitcoinTreasuries.net")

    st.markdown("""
    #### 주요 분석 결과
    - ETF와 상장기업의 비트코인 보유 비중이 장기적으로 증가했습니다.
    - ETF 출시 이전 365일의 평균 절대 수익률은 1.59%, 이후는 2.00%였습니다.
    - 초기 가설과 달리 해당 비교 기간의 가격 변동 폭은 증가했습니다.
    """)


# 온체인 분석
elif menu == "온체인 분석":

    st.header("온체인 분석")

    st.image(str(figures_dir / "10_bitcoin_address_distribution.png"))
    st.caption("Source: algoros.ai, Coin Metrics")

    st.image(str(figures_dir / "11_price_transaction_activity.png"))
    st.caption("Source: Coin Metrics")

    st.image(str(figures_dir / "12_bitcoin_mining_hashrate.png"))
    st.caption("Source: Coin Metrics")

    st.markdown("""
    #### 주요 분석 결과
    - 잔액을 보유한 비트코인 주소 수가 장기적으로 증가했습니다.
    - 가격 변동과 온체인 거래 활동의 변화가 관찰되었습니다.
    - 주소 수는 실제 투자자 수 또는 개인 지갑 수와 동일하지 않습니다.
    """)


# 주요 시장 사건
elif menu == "주요 시장 사건":

    st.header("주요 시장 사건")

    st.image(str(figures_dir / "13_major_event_price_impact.png"))
    st.image(str(figures_dir / "14_event_category_comparison.png"))
    st.image(str(figures_dir / "15_event_cumulative_return.png"))

    st.caption("가격 및 사건별 세부 출처는 데이터 출처 문서 참고")

    st.markdown("""
    #### 주요 분석 결과
    - 시장 위기, 규제 및 제도권 편입 사건별로 서로 다른 가격 변화가 관찰되었습니다.
    - 사건 유형만으로 이후 가격 변화를 일관되게 설명하기는 어렵습니다.
    - 사건과 가격 변화 사이의 인과관계는 추가적인 통계 분석이 필요합니다.
    """)

# 프로젝트 문서
st.sidebar.divider()

st.sidebar.subheader("프로젝트 문서")

github_url = "https://github.com/han02-git/bitcoin_market_analysis"

st.sidebar.markdown(f"""
- [GitHub Repository]({github_url})
- [분석 보고서]({github_url}/blob/main/docs/analysis_report.md)
- [데이터 출처]({github_url}/blob/main/docs/data_sources.md)
- [데이터 정의서]({github_url}/blob/main/docs/data_dictionary.md)
""")