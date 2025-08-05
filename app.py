import streamlit as st

st.title("🧮 BMI計算アプリ（性別・年齢対応）")

# 性別選択
gender = st.radio("性別を選んでください", ("男性", "女性"))

# 年齢入力
age = st.number_input("年齢", min_value=0, max_value=120, value=30)

# 身長と体重を入力
height_cm = st.number_input("身長 (cm)", min_value=50.0, max_value=250.0, value=160.0)
weight_kg = st.number_input("体重 (kg)", min_value=10.0, max_value=200.0, value=50.0)

if st.button("BMIを計算する"):
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    bmi_rounded = round(bmi, 2)

    if bmi < 18.5:
        result = "低体重（やせ型）です。しっかり栄養をとりましょう。"
    elif bmi < 25:
        result = "普通体重です。健康的ですね！"
    else:
        result = "肥満傾向です。運動や食事の見直しをしてみましょう。"

    if age < 18:
        age_msg = "まだ成長期なので、食事と睡眠がとても大事です！"
    elif age < 40:
        age_msg = "忙しい世代ですが、体を整える時間を意識してみましょう。"
    elif age < 60:
        age_msg = "体調管理が重要な年代。適度な運動と定期的な健康診断を！"
    else:
        age_msg = "無理をせず、健康的な生活習慣を維持していきましょう。"

    gender_msg = (
        "筋トレやウォーキングがおすすめです。" if gender == "男性"
        else "ストレッチや軽いヨガで代謝UPを目指しましょう。"
    )

    st.success(f"あなたのBMIは **{bmi_rounded}** です。")
    st.info(result)
    st.markdown(f"🧑‍⚕️ **{gender}・{age}歳の方向けアドバイス：**")
    st.markdown(f"- {gender_msg}")
    st.markdown(f"- {age_msg}")
