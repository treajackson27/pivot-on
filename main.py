import streamlit as st
import pandas as pd
import time
import random

st.set_page_config(page_title="Pivot-ON | 스타트업 AI 진단", page_icon="🚀", layout="wide")

with st.sidebar:
    st.header("👤 사용자 프로필")
    name = st.text_input("창업자 성함", placeholder="이름을 입력하세요")
    if name:
        st.success(f"{name}님, 환영합니다!")
   
    st.divider()
    st.subheader("⚙️ 분석 설정")
    industry = st.selectbox("산업 분야", ["IT/플랫폼", "제조/하드웨어", "서비스/유통", "바이오/헬스케어", "기타"])
    target_market = st.multiselect("타겟 고객", ["1020세대", "3040세대", "액티브 시니어", "B2B 기업", "정부/공공기관"])

st.title("🚀 Pivot-ON: 스타트업 생존 진단 AI")
st.markdown("""
    **피봇온**은 데이터 기반 알고리즘을 통해 여러분의 비즈니스 모델을 분석하고,
    성공 가능성을 높이기 위한 **피보팅(Pivoting) 전략**을 제안합니다.
    ---
""")

st.subheader("📝 비즈니스 모델 입력")
biz_name = st.text_input("사업 아이템 명칭", placeholder="예: AI 기반 맞춤형 식단 추천 서비스")
bm_description = st.text_area("비즈니스 모델 상세 설명", placeholder="어떤 문제를 해결하고 어떻게 수익을 창출하나요?", height=150)

if st.button("AI 정밀 진단 시작"):
    if not name or not biz_name or not bm_description:
        st.warning("모든 필드를 입력해야 정확한 분석이 가능합니다.")
    else:
        with st.status("AI가 시장 데이터를 분석 중입니다...", expanded=True) as status:
            st.write("유사 기업 데이터베이스 검색 중...")
            time.sleep(1)
            st.write("시장 과포화도 및 경쟁사 분석 중...")
            time.sleep(1)
            st.write("재무 건전성 및 리스크 시뮬레이션 중...")
            time.sleep(1)
            status.update(label="진단 완료!", state="complete", expanded=False)

        st.divider()

        st.subheader(f"📊 '{biz_name}' 진단 리포트")
       
        col1, col2, col3 = st.columns(3)
        survival_score = random.randint(40, 85)
       
        col1.metric("예상 생존 지수 (1년)", f"{survival_score}%", f"{survival_score-50}%")
        col2.metric("시장 매력도", "상", "신규 진입자 급증")
        col3.metric("BM 혁신성", "중", "차별화 전략 필요")

        st.write("#### ⚠️ 핵심 리스크 요인")
        risk_data = pd.DataFrame({
            "항목": ["시장 경쟁", "자금 조달", "규제 위험", "기술 구현", "팀 역량"],
            "위험도": [random.randint(30, 90) for _ in range(5)]
        })
        st.bar_chart(risk_data.set_index("항목"))

        st.success("### 💡 Pivot-ON 솔루션")
        st.markdown(f"""
        **{name}님**의 아이템은 현재 **시장 경쟁** 리스크가 가장 높게 측정되었습니다.
        성공 가능성을 높이기 위해 다음과 같은 **피보팅(Pivoting) 전략**을 제안합니다.
       
        1. **고객 세분화:** 현재 광범위한 타겟에서 '{target_market[0] if target_market else "특정 니즈 그룹"}'으로 니치 마케팅 집중 권장.
        2. **수익 모델 다변화:** 단발성 결제보다는 구독형(SaaS) 모델을 도입하여 현금 흐름의 안정성 확보 필요.
        3. **기술 보완:** 유사 서비스와의 차별화를 위해 데이터 보안 관련 특허 확보 권장.
        """)
       
        st.info("📢 더 자세한 재무 시뮬레이션 리포트는 **Premium 서비스**에서 확인 가능합니다.")

st.markdown("---")
st.caption("© 2026 Pivot-ON. All rights reserved. 본 결과는 AI 시뮬레이션이며 실제 사업 결과와 다를 수 있습니다.")
