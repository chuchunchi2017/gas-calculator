import streamlit as st
import math
import pandas as pd

# 設定網頁的標題與圖示
st.set_page_config(page_title="加油黃金公升數計算機", page_icon="⛽")

st.title("⛽ 台灣加油黃金公升數計算機")
st.markdown("利用「四捨五入」機制，找出讓你省最多的**黃金公升數**！")

# 建立左右兩個輸入欄位
col1, col2 = st.columns(2)
with col1:
    original_price = st.number_input("⛽ 原價 (元/公升)", value=32.4, step=0.1)
with col2:
    discount_price = st.number_input("💳 折扣後價格 (元/公升)", value=31.6, step=0.1)

max_liters = st.number_input("📏 計算最大公升數 (如機車填5，汽車填40)", value=3.0, step=1.0)

# 當按下按鈕時，執行計算
if st.button("計算黃金公升數", type="primary"):
    results = []
    
    # 迴圈計算 0.01 到 max_liters
    for i in range(1, int(max_liters * 100) + 1):
        L = i / 100.0
        
        orig_total = original_price * L
        disc_total = discount_price * L
        
        # 模擬台灣實際結帳的四捨五入
        actual_orig = math.floor(orig_total + 0.5)
        actual_disc = math.floor(disc_total + 0.5)
        
        theoretical_diff = orig_total - disc_total
        actual_diff = actual_orig - actual_disc
        
        # 計算多賺的折扣
        extra_savings = actual_diff - theoretical_diff
        
        results.append({
            '公升數 (L)': f"{L:.2f}",
            '原價實付': actual_orig,
            '折扣實付': actual_disc,
            '實際省下': actual_diff,
            '多賺折扣 (+元)': round(extra_savings, 3)
        })
    
    # 轉換成表格並排序
    df = pd.DataFrame(results)
    df['公升數數值'] = df['公升數 (L)'].astype(float)
    # 依照多賺的錢由大到小排；若一樣多，公升數越小CP值越高
    df = df.sort_values(by=['多賺折扣 (+元)', '公升數數值'], ascending=[False, True])
    df = df.drop(columns=['公升數數值'])
    
    st.success("計算完成！請直接向加油員說：我要加以下公升數 👇")
    st.subheader(f"🏆 最佳加油公升數 Top 15")
    
    # 在畫面上顯示漂亮的表格
    st.dataframe(df.head(15), use_container_width=True, hide_index=True)