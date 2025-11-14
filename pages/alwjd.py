import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import pandas as pd
from datetime import datetime

# 한글 폰트 설정
try:
    font_path = '/workspaces/dy251114/fonts'
    font_files = fm.findSystemFonts(fontpaths=[font_path])
    if font_files:
        fm.fontManager.addfont(font_files[0])
        plt.rcParams['font.sans-serif'] = [fm.FontProperties(fname=font_files[0]).get_name()]
    else:
        plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
except:
    plt.rcParams['font.sans-serif'] = ['DejaVu Sans']

plt.rcParams['axes.unicode_minus'] = False

st.set_page_config(page_title="2025년 10월 강수량", layout="wide")

st.title("📊 2025년 10월 강수량 그래프")

# 2025년 10월 강수량 데이터 (mm)
rainfall_data = {
    '날짜': list(range(1, 32)),  # 1일부터 31일까지
    '강수량': [0, 0, 2.5, 0, 0, 5.3, 0, 0, 0, 15.2, 
              3.8, 0, 0, 0, 8.5, 0, 0, 12.1, 0, 0,
              0, 0, 6.7, 0, 0, 0, 0, 19.4, 0, 0, 0]
}

df = pd.DataFrame(rainfall_data)

# 그래프 생성
col1, col2 = st.columns(2)

with col1:
    st.subheader("막대 그래프")
    fig1, ax1 = plt.subplots(figsize=(12, 5))
    ax1.bar(df['날짜'], df['강수량'], color='steelblue', alpha=0.7, edgecolor='navy')
    ax1.set_xlabel('날짜 (일)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('강수량 (mm)', fontsize=12, fontweight='bold')
    ax1.set_title('2025년 10월 일일 강수량', fontsize=14, fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    ax1.set_xticks(range(1, 32, 2))
    st.pyplot(fig1)

with col2:
    st.subheader("꺾은선 그래프")
    fig2, ax2 = plt.subplots(figsize=(12, 5))
    ax2.plot(df['날짜'], df['강수량'], marker='o', linewidth=2, 
            markersize=6, color='darkblue', label='강수량')
    ax2.fill_between(df['날짜'], df['강수량'], alpha=0.3, color='steelblue')
    ax2.set_xlabel('날짜 (일)', fontsize=12, fontweight='bold')
    ax2.set_ylabel('강수량 (mm)', fontsize=12, fontweight='bold')
    ax2.set_title('2025년 10월 일일 강수량 추이', fontsize=14, fontweight='bold')
    ax2.grid(True, alpha=0.3)
    ax2.set_xticks(range(1, 32, 2))
    st.pyplot(fig2)

# 통계 정보
st.subheader("📈 강수량 통계")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("총 강수량", f"{df['강수량'].sum():.1f} mm")

with col2:
    st.metric("평균 강수량", f"{df['강수량'].mean():.1f} mm")

with col3:
    st.metric("최대 강수량", f"{df['강수량'].max():.1f} mm")

with col4:
    st.metric("강수일", f"{(df['강수량'] > 0).sum()}일")

# 상세 데이터 테이블
st.subheader("📋 상세 데이터")
st.dataframe(df.style.highlight_max(subset=['강수량'], color='yellow'),
             use_container_width=True)
