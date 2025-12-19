import streamlit as st
import random
import urllib.parse # シェアURLを作るための道具

# --- ページの設定 ---
st.set_page_config(page_title="ラッキー診断", page_icon="🔮")

# --- メイン画面 ---
st.title("🔮 究極のラッキー診断")

# 1. 使い方の説明（追加！）
st.info("名前を入力してボタンを押すと、今日の運勢が表示されます！")

name = st.text_input("お名前を教えてください", placeholder="例：ルナ")

if st.button("運勢を占う！"):
    if name:
        colors = {
            "情熱のレッド": "#FF4B4B", "爽快なブルー": "#1C83E1", 
            "希望のイエロー": "#F0F216", "癒しのグリーン": "#21C35D"
        }
        items = ["お気に入りの靴", "温かいココア", "懐かしい写真", "新しいペン"]

        random.seed(name)
        lucky_color_name = random.choice(list(colors.keys()))
        hex_code = colors[lucky_color_name]
        lucky_item = random.choice(items)

        st.balloons()
        st.divider()
        st.success(f"### ✨ {name}さんの診断結果 ✨")
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("**ラッキーカラー**")
            st.markdown(f"<h2 style='color: {hex_code};'>{lucky_color_name}</h2>", unsafe_allow_html=True)
        with col2:
            st.write("**ラッキーアイテム**")
            st.subheader(f" {lucky_item}")

        # --- 2. X（Twitter）シェアボタン（追加！） ---
        st.divider()
        text = f"【{name}さんのラッキー診断】\n今日のカラー：{lucky_color_name}\nアイテム：{lucky_item}\n#ラッキー診断 #Pythonで作ってみた"
        
        # Xの投稿画面を開くURLを作成
        encoded_text = urllib.parse.quote(text)
        share_url = f"https://twitter.com/intent/tweet?text={encoded_text}"
        
        st.link_button("結果をXでシェアする 🚀", share_url)
        
    else:

        st.warning("名前を入力してくださいね！")
