
import streamlit as st
import math

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Free Square Root Calculator Online",
    page_icon="√",
    layout="centered"
)

# ----------------------------------
# CUSTOM CSS
# ----------------------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #141e30, #243b55);
}

.main .block-container {
    max-width: 850px;
    padding-top: 2rem;
}

.title {
    color: white;
    text-align: center;
    font-size: 40px;
    font-weight: bold;
}

.subtitle {
    color: #cbd5e1;
    text-align: center;
    font-size: 17px;
    margin-bottom: 30px;
}

.result {
    background: white;
    color: #141e30;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    font-size: 25px;
    font-weight: bold;
    margin-top: 20px;
}

.footer {
    color: #cbd5e1;
    text-align: center;
    margin-top: 50px;
    font-size: 14px;
}

h2, h3 {
    color: white !important;
}

p, label {
    color: #e2e8f0;
}

div.stButton > button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 12px;
    font-weight: bold;
}

div.stButton > button:hover {
    background-color: #1d4ed8;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ----------------------------------
# HEADER
# ----------------------------------

st.markdown("""
<div class="title">
    √ Square Root Calculator
</div>

<div class="subtitle">
    Free Online Square Root Calculator
    <br>
    Calculate square roots of integers
    and decimal numbers instantly.
</div>
""", unsafe_allow_html=True)

st.divider()

# ----------------------------------
# INTRODUCTION
# ----------------------------------

st.markdown("""
### Welcome to the Free Square Root Calculator

Use this online calculator to find the square root
of any non-negative number. You can calculate
integers and floating-point numbers quickly and
check the accuracy of your result.
""")

# ----------------------------------
# INPUT SECTION
# ----------------------------------

st.subheader("Calculate a Square Root")

choice = st.radio(
    "Choose your number type:",
    ["Float", "Integer"],
    horizontal=True
)

if choice == "Float":

    number = st.number_input(
        "Enter a decimal number:",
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

accuracy = st.radio(
    "Check computer accuracy?",
    ["Yes", "No"],
    horizontal=True
)

# ----------------------------------
# CALCULATION
# ----------------------------------

if st.button(
    "Calculate Square Root",
    use_container_width=True
):

    if number < 0:

        st.error(
            "Invalid input! Negative numbers "
            "do not have real square roots."
        )

    else:

        answer = math.sqrt(number)

        st.markdown(
            f"""
            <div class="result">
                √{number} = {answer:.8f}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.success("Square root calculated successfully!")

        if accuracy == "Yes":

            st.subheader("Accuracy Check")

            squared_answer = answer * answer

            st.write("**Entered number:**", number)

            st.write(
                "**Calculated square root:**",
                answer
            )

            st.write(
                "**Answer multiplied by itself:**",
                squared_answer
            )

            if math.isclose(
                squared_answer,
                number,
                rel_tol=1e-9,
                abs_tol=1e-12
            ):

                st.success("Computer was correct!")

                st.balloons()

            else:

                st.error(
                    "There was a difference due to "
                    "floating-point precision."
                )

        else:

            st.info("Accuracy check skipped.")

# ----------------------------------
# MATHEMATICAL EXPLANATION
# ----------------------------------

st.divider()

st.subheader("What Is a Square Root?")

st.write("""
A square root is a number that, when multiplied
by itself, produces the original number.

For example:

√25 = 5

Because:

5 × 5 = 25
""")

st.subheader("Square Root Examples")

examples = {
    "Number": [4, 9, 16, 25, 36, 49, 64, 81, 100],
    "Square Root": [2, 3, 4, 5, 6, 7, 8, 9, 10]
}

st.table(examples)

# ----------------------------------
# FAQ SECTION
# ----------------------------------

st.divider()

st.subheader("Frequently Asked Questions")

with st.expander("1. What is a square root?"):
    st.write(
        "A square root is a value that multiplied "
        "by itself gives the original number."
    )

with st.expander("2. Can I calculate decimal numbers?"):
    st.write(
        "Yes! This calculator supports both integers "
        "and decimal numbers."
    )

with st.expander("3. Can I calculate negative numbers?"):
    st.write(
        "Negative numbers do not have real square roots. "
        "This calculator works with non-negative numbers."
    )

with st.expander("4. Is this calculator free?"):
    st.write(
        "Yes! You can use this square root calculator "
        "for free."
    )

# ----------------------------------
# FOOTER
# ----------------------------------

st.markdown("""
<div class="footer">
    Made with ❤️ using Python and Streamlit
    <br>
    Free Online Square Root Calculator
</div>
""", unsafe_allow_html=True)
