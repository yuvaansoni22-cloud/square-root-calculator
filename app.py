
import streamlit as st
import math
import time

st.set_page_config(
    page_title="Square Root Calculator",
    page_icon="√",
    layout="centered"
)

# HTML and CSS styling
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #141e30, #243b55);
}

.title {
    color: white;
    text-align: center;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    color: #cbd5e1;
    text-align: center;
    font-size: 17px;
}

/* Blue calculate button */
div.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px;
    font-weight: bold;
    transition: 0.3s;
}

div.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}

/* White result box */
.result {
    background: white;
    color: #141e30;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    font-size: 24px;
    font-weight: bold;
    margin-top: 20px;
}

/* Footer */
.footer {
    color: #cbd5e1;
    text-align: center;
    margin-top: 40px;
    padding: 15px;
    font-size: 15px;
}

.creator {
    color: white;
    font-weight: bold;
    font-size: 16px;
}

/* Radio button styling */
div[role="radiogroup"] label {
    color: white !important;
}

div[role="radiogroup"] label div[data-testid="stMarkdownContainer"] p {
    color: white !important;
}

/* Selected radio circle */
div[role="radiogroup"] label div[data-testid="stRadio"] {
    color: #2563eb !important;
}

</style>

<div class="title">√ Square Root Calculator</div>

<div class="subtitle">
Find the square root of integers and floating-point numbers!
</div>
""", unsafe_allow_html=True)

st.write("")

# Select number type
choice = st.radio(
    "What type of number do you want to use?",
    ["Float", "Integer"],
    horizontal=True
)

# Number input
if choice == "Float":
    number = st.number_input(
        "Enter a floating-point number:",
        value=25.0,
        step=0.1,
        format="%.4f"
    )
else:
    number = st.number_input(
        "Enter an integer:",
        value=25,
        step=1
    )

# Accuracy check option
accuracy = st.radio(
    "Do you want to check the computer's accuracy?",
    ["Yes", "No"],
    horizontal=True
)

# Calculate button
if st.button("Calculate Square Root", use_container_width=True):

    if number < 0:
        st.error(
            "Invalid input! Negative numbers do not have real square roots."
        )

    else:
        ans = math.sqrt(number)

        st.markdown(
            f"""
            <div class="result">
                √{number} = {ans:.8f}
            </div>
            """,
            unsafe_allow_html=True
        )

        if accuracy == "Yes":

            st.subheader("Accuracy Check")

            u = ans * ans

            st.write("**Entered number:**", number)
            st.write("**Computer's answer:**", ans)
            st.write("**Answer multiplied by itself:**", u)

            if math.isclose(u, number):
                st.success("Computer was correct!")
                st.balloons()
            else:
                st.error("The computer's answer was inaccurate.")

        else:
            st.info("Accuracy check skipped.")

# Footer
st.markdown("""
<div class="footer">
    Made with ❤️ using Python and Streamlit
    <p class="creator">Created by Yuvaan Soni © 2026</p>
</div>
""", unsafe_allow_html=True)
