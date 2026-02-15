import streamlit as st

st.title("Конвертер валют 💸")
col1,col2=st.columns(2)
x = col1.number_input("Введіть суму", min_value=0.0, value=1.0, step=10.0)

rates = {"USD": 43.3, "EUR": 50.4, "PLN": 10.5}

currency = col2.selectbox("Оберіть валюту", list(rates.keys()))

result = x * rates[currency]

st.success(f"Результат: {result:,.2f} UAH")