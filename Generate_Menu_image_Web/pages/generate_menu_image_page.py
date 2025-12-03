import streamlit as st

# 페이지 설정
st.set_page_config(page_title="AdGenie", page_icon="🧞‍♂️", layout="wide")

# CSS 스타일 정의 (어두운 계열 + 그라데이션/패턴 + 섹션 간격 제거)
st.markdown("""
<style>
body {
    margin: 0;
    padding: 0;
    background-color: #1F2937;
}

/* 섹션 기본 스타일 */
.section {
    padding: 80px 40px;
    margin: 0;
    border-radius: 0;
    color: #F9FAFB;
}

/* Hero */
.hero-section {
    background: linear-gradient(135deg, #0F172A, #1E293B);
    text-align: center;
}

/* Features */
.features-section {
    background: #111827;
    background-image: radial-gradient(circle at top left, #1E40AF, #111827);
}

/* User Experience */
.user-section {
    background: #1F2937;
    background-image: linear-gradient(120deg, #1F2937 0%, #111827 100%);
}

/* Subscription */
.subscription-section {
    background: #111827;
    background-image: repeating-linear-gradient(45deg, #111827, #111827 10px, #1F2937 10px, #1F2937 20px);
}

/* CTA */
.cta-section {
    background: linear-gradient(135deg, #0F172A, #1E293B);
    text-align: center;
}

/* 카드 */
.feature-card {
    background-color: rgba(255, 255, 255, 0.1);
    color: #F9FAFB;
    padding: 25px;
    border-radius: 12px;
    text-align: center;
    margin: 10px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.5);
    border: 1px solid rgba(255,255,255,0.1);
}

/* 버튼 */
.cta-button {
    background-color: #4F46E5;
    color: #F9FAFB;
    padding: 18px 50px;
    border-radius: 12px;
    text-decoration: none;
    font-weight: bold;
    font-size: 20px;
    box-shadow: 0 4px 15px rgba(0,0,0,0.4);
}

</style>
""", unsafe_allow_html=True)

# Hero Section
st.markdown("""
<div class="section hero-section">
<h1 style="font-size:48px;">AI가 만들어주는 당신만의 광고 요정, AdGenie</h1>
<p style="font-size:20px;">광고 문구와 이미지를 AI가 자동 생성, 선택만 하면 바로 게시</p>
<a href="#" class="cta-button">무료 체험 시작</a>
</div>
""", unsafe_allow_html=True)

# Features Section
st.markdown('<div class="section features-section"><h2 style="text-align:center;">주요 기능</h2></div>', unsafe_allow_html=True)
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown('<div class="feature-card">🧞‍♂️ AI 광고 자동 생성</div>', unsafe_allow_html=True)
with col2:
    st.markdown('<div class="feature-card">✅ 선택만으로 게시 가능</div>', unsafe_allow_html=True)
with col3:
    st.markdown('<div class="feature-card">📍 지도 노출 & 핫딜 추천</div>', unsafe_allow_html=True)
with col4:
    st.markdown('<div class="feature-card">📊 광고 성과 리포트 & 만족도 평가</div>', unsafe_allow_html=True)

# User Experience Section
st.markdown('<div class="section user-section"><h2 style="text-align:center;">사용자 경험</h2>'
            '<p style="text-align:center;">일반 사용자: 주변 핫딜 탐색 → 방문 → 체크인/리뷰</p>'
            '<p style="text-align:center;">소상공인: 텍스트 입력 → AI 광고 생성 → 선택 → 게시 → 성과 리포트</p>'
            '</div>', unsafe_allow_html=True)

# Subscription Section
st.markdown('<div class="section subscription-section"><h2 style="text-align:center;">구독 모델</h2></div>', unsafe_allow_html=True)
st.markdown("""
<div style="display:flex; justify-content:space-around; flex-wrap: wrap;">
<div class="feature-card"><h3>Free</h3><p>월 3개 광고<br>기본 템플릿</p></div>
<div class="feature-card"><h3>Core</h3><p>광고 무제한<br>SNS 멀티사이즈<br>기본 리포트</p></div>
<div class="feature-card"><h3>Growth</h3><p>브랜드 키트<br>자동 광고 제안<br>고품질 이미지</p></div>
<div class="feature-card"><h3>Pro</h3><p>맞춤 템플릿<br>AI 세그먼트 광고<br>우선 처리</p></div>
</div>
""", unsafe_allow_html=True)

# CTA Section
st.markdown('<div class="section cta-section">'
            '<a href="#" class="cta-button">앱 다운로드</a></div>', unsafe_allow_html=True)

# AI Preview Section
st.markdown('<div class="section features-section"><h2 style="text-align:center;">AI 광고 미리보기 & 지도</h2>'
            '<p style="text-align:center;">여기서는 실제 이미지/지도 대신 블록으로 시각화</p>'
            '<div style="display:flex; justify-content:space-around; margin-top:30px;">'
            '<div style="width:150px;height:150px;background:linear-gradient(135deg,#4F46E5,#8B5CF6);border-radius:12px;"></div>'
            '<div style="width:150px;height:150px;background:linear-gradient(135deg,#FBBF24,#FCD34D);border-radius:12px;"></div>'
            '<div style="width:150px;height:150px;background:linear-gradient(135deg,#10B981,#34D399);border-radius:12px;"></div>'
            '</div></div>', unsafe_allow_html=True)

# import streamlit as st

# # 페이지 설정
# st.set_page_config(page_title="AdGenie", page_icon="🧞‍♂️", layout="wide")

# # CSS 스타일
# st.markdown("""
# <style>
# body {
#     margin: 0;
#     padding: 0;
#     background: linear-gradient(135deg, #0F172A, #1E293B);
#     font-family: 'Arial', sans-serif;
#     color: #F9FAFB;
# }

# /* 섹션 기본 */
# .section {
#     padding: 60px 40px;
#     margin-bottom: 20px;
#     border-radius: 20px;
#     background-color: rgba(30,41,59,0.9);
#     box-shadow: 0 8px 25px rgba(0,0,0,0.6);
# }

# /* 섹션 제목 */
# .section h2 {
#     text-align: center;
#     margin-bottom: 40px;
#     font-size: 36px;
# }

# /* 섹션 텍스트/리스트 */
# .section p, .section ul {
#     font-size: 18px;
#     line-height: 1.6;
#     text-align: center;
#     margin-bottom: 25px;
# }
# .section ul {
#     list-style: none;
#     padding: 0;
# }
# .section ul li::before {
#     content: "• ";
#     color: #4F46E5;
#     font-weight: bold;
# }

# /* 버튼 */
# .cta-button {
#     display: inline-block;
#     margin-top: 25px;
#     background: linear-gradient(135deg,#FBBF24,#F59E0B);
#     color: #111827;
#     padding: 18px 50px;
#     border-radius: 14px;
#     text-decoration: none;
#     font-weight: bold;
#     font-size: 20px;
#     box-shadow: 0 6px 20px rgba(0,0,0,0.5);
#     transition: transform 0.2s;
# }
# .cta-button:hover {
#     transform: scale(1.05);
# }

# /* 기능 카드 */
# .feature-card {
#     background-color: rgba(255,255,255,0.1);
#     padding: 25px;
#     border-radius: 14px;
#     text-align: center;
#     margin: 10px;
#     box-shadow: 0 4px 15px rgba(0,0,0,0.5);
#     flex: 1;
# }

# /* AI Preview 블록 */
# .preview-block {
#     width: 180px;
#     height: 180px;
#     border-radius: 16px;
#     box-shadow: 0 6px 20px rgba(0,0,0,0.6);
#     margin: 0 15px;
# }

# /* 앱 다운로드 CTA */
# .download-button {
#     background: linear-gradient(135deg,#4F46E5,#8B5CF6);
#     color: #F9FAFB;
#     padding: 20px 60px;
#     border-radius: 16px;
#     font-size: 22px;
#     font-weight: bold;
#     text-decoration: none;
#     box-shadow: 0 6px 25px rgba(0,0,0,0.6);
#     transition: transform 0.2s;
# }
# .download-button:hover {
#     transform: scale(1.05);
# }
# </style>
# """, unsafe_allow_html=True)

# # Hero Section
# st.markdown("""
# <div class="section hero-section" style="text-align:center;">
# <h1 style="font-size:48px;">AI가 만들어주는 당신만의 광고 요정, AdGenie</h1>
# <p style="font-size:20px;">광고 문구와 이미지를 AI가 자동 생성, 선택만 하면 바로 게시</p>
# <a href="#" class="cta-button">무료 체험 시작</a>
# </div>
# """, unsafe_allow_html=True)

# # Features Section
# st.markdown("""
# <div class="section">
# <h2>주요 기능</h2>
# <div style="display:flex; justify-content:space-around; flex-wrap: wrap;">
# <div class="feature-card">🧞‍♂️ AI 광고 자동 생성</div>
# <div class="feature-card">✅ 선택만으로 게시 가능</div>
# <div class="feature-card">📍 지도 노출 & 핫딜 추천</div>
# <div class="feature-card">📊 광고 성과 리포트 & 만족도 평가</div>
# </div>
# <a href="#" class="cta-button">기능 더보기</a>
# </div>
# """, unsafe_allow_html=True)

# # User Experience Section
# st.markdown("""
# <div class="section">
# <h2>사용자 경험</h2>
# <ul>
# <li><strong>일반 사용자:</strong> 주변 핫딜 탐색 → 방문 → 체크인/리뷰</li>
# <li><strong>소상공인:</strong> 텍스트 입력 → AI 광고 생성 → 선택 → 게시 → 성과 리포트</li>
# </ul>
# <a href="#" class="cta-button">사용자 체험 시작</a>
# </div>
# """, unsafe_allow_html=True)

# # Subscription Section
# st.markdown("""
# <div class="section">
# <h2>구독 모델</h2>
# <div style="display:flex; justify-content:space-around; flex-wrap: wrap;">
# <div class="feature-card"><h3>Free</h3><p>월 3개 광고<br>기본 템플릿</p></div>
# <div class="feature-card"><h3>Core</h3><p>광고 무제한<br>SNS 멀티사이즈<br>기본 리포트</p></div>
# <div class="feature-card"><h3>Growth</h3><p>브랜드 키트<br>자동 광고 제안<br>고품질 이미지</p></div>
# <div class="feature-card"><h3>Pro</h3><p>맞춤 템플릿<br>AI 세그먼트 광고<br>우선 처리</p></div>
# </div>
# <a href="#" class="cta-button">구독 시작</a>
# </div>
# """, unsafe_allow_html=True)

# # AI Preview Section
# st.markdown("""
# <div class="section" style="text-align:center;">
# <h2>AI 광고 미리보기 & 지도</h2>
# <p>실제 이미지/지도 대신 블록으로 시각화</p>
# <div style="display:flex; justify-content:center; margin-top:30px;">
# <div class="preview-block" style="background: linear-gradient(135deg,#4F46E5,#8B5CF6);"></div>
# <div class="preview-block" style="background: linear-gradient(135deg,#FBBF24,#FCD34D);"></div>
# <div class="preview-block" style="background: linear-gradient(135deg,#10B981,#34D399);"></div>
# </div>
# <a href="#" class="cta-button">체험해보기</a>
# </div>
# """, unsafe_allow_html=True)

# # App Download CTA Section
# st.markdown("""
# <div class="section" style="text-align:center;">
# <a href="#" class="download-button">앱 다운로드</a>
# </div>
# """, unsafe_allow_html=True)
