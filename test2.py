# import streamlit as st
# a=int_input(print("Enter a number"))
# b=int_input(print("Enter another number"))
# for selectbox("operation:{+,-,/,*}")
# if selectbox == +
# st.write("result:" (a+b))
# elif selectbox == -
# st.write("result:" (a-b))
# elif selectbox == *
# st.write("result:" (a*b))
# elif selectbox == /
# st.write("result:" (a/b))
# else:
# st.write("ENter the number")
import streamlit as st

a = st.number_input("Enter A")
b = st.number_input("Enter B")

selectbox = st.selectbox("Choose operation", ["+", "-", "*", "/"])

if selectbox == "+":
    st.write("result:", a + b)
elif selectbox == "-":
    st.write("result:", a - b)
elif selectbox == "*":
    st.write("result:", a * b)
elif selectbox == "/":
    st.write("result:", a / b)
