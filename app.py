# First Streamlit app (save as app.py)
import streamlit as st

st.set_page_config(
    page_title="Colorful Streamlit Demo",
    layout="centered",
)

# --- Colorful custom CSS ---
st.markdown(
    """
    <style>
    /* Animated rainbow gradient background */
    .stApp {
        background: linear-gradient(-45deg, #ff9a9e, #fad0c4, #fbc2eb, #a6c1ee, #84fab0, #8fd3f4);
        background-size: 400% 400%;
        animation: gradientShift 18s ease infinite;
    }
    @keyframes gradientShift {
        0%   { background-position: 0% 50%; }
        50%  { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Rainbow gradient titles */
    h1 {
        background: linear-gradient(90deg, #ff006e, #fb5607, #ffbe0b, #8338ec, #3a86ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 800 !important;
        text-shadow: 0 2px 6px rgba(0,0,0,0.05);
    }
    h2, h3 { color: #6a0dad !important; }

    /* Card-style containers for widgets */
    div[data-testid="stVerticalBlock"] > div:has(> .stTextInput),
    div[data-testid="stVerticalBlock"] > div:has(> .stNumberInput),
    div[data-testid="stVerticalBlock"] > div:has(> .stSlider),
    div[data-testid="stVerticalBlock"] > div:has(> .stRadio),
    div[data-testid="stVerticalBlock"] > div:has(> .stSelectbox),
    div[data-testid="stVerticalBlock"] > div:has(> .stCheckbox),
    div[data-testid="stVerticalBlock"] > div:has(> .stFileUploader),
    div[data-testid="stVerticalBlock"] > div:has(> .stDataFrame),
    div[data-testid="stVerticalBlock"] > div:has(> .stTable) {
        background: rgba(255,255,255,0.75);
        padding: 0.75rem 1rem;
        border-radius: 14px;
        box-shadow: 0 4px 18px rgba(131, 56, 236, 0.12);
        backdrop-filter: blur(6px);
    }

    /* Buttons */
    .stButton > button, .stFormSubmitButton > button {
        background: linear-gradient(90deg, #ff006e, #8338ec);
        color: white !important;
        border: none;
        border-radius: 999px;
        padding: 0.55rem 1.4rem;
        font-weight: 700;
        box-shadow: 0 4px 14px rgba(255, 0, 110, 0.35);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    .stButton > button:hover, .stFormSubmitButton > button:hover {
        transform: translateY(-2px) scale(1.03);
        box-shadow: 0 6px 20px rgba(131, 56, 236, 0.45);
    }

    /* Inputs */
    .stTextInput input, .stNumberInput input, .stTextArea textarea {
        border-radius: 10px !important;
        border: 2px solid #ffbe0b !important;
        background: #fffdf5 !important;
    }
    .stTextInput input:focus, .stNumberInput input:focus, .stTextArea textarea:focus {
        border-color: #ff006e !important;
        box-shadow: 0 0 0 3px rgba(255,0,110,0.15) !important;
    }

    /* Slider track */
    .stSlider [data-baseweb="slider"] > div > div {
        background: linear-gradient(90deg, #ff006e, #ffbe0b, #3a86ff) !important;
    }

    /* Dataframe / table */
    .stDataFrame, .stTable {
        border-radius: 12px;
        overflow: hidden;
    }

    /* Success / info boxes pop */
    .stAlert {
        border-radius: 12px;
        border-left: 6px solid #ff006e;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.title("My First Streamlit App")
name = st.text_input("What's your name?")
if name:
    st.write(f"Hello, {name}!")



# Basic text input
st.title("Text Input Example")
name = st.text_input("What's your name?", "Type here...")
if name != "Type here...":
    
    st.write(f"Hello {name}!")

# Password input
password = st.text_input("Enter password", type="password")    

# Number input example
st.title("Number Input Example")
age = st.number_input("Enter your age", min_value=0, max_value=120, value=25)
st.write(f"You are {age} years old")
# Button example
st.title("Button Example")
if st.button("Click me!"):
    st.write("Button was clicked!")
else:
    st.write("Button hasn't been clicked yet")

# Slider examples
st.title("Slider Examples")

# Numeric slider
number = st.slider("Pick a number", 0, 100, 50)
st.write(f"You picked: {number}")

# Time slider
from datetime import time
appointment = st.slider(
    "Schedule your appointment:",
    value=(time(11, 30), time(12, 45))
)
st.write("Your appointment:", appointment)

# Checkbox example
st.title("Checkbox Example")
if st.checkbox("Show/Hide"):
    st.write("You can see this text!")


# Radio buttons
st.title("Selection Examples")
favorite_color = st.radio(
    "What's your favorite color?",
    ["Red", "Green", "Blue"]
)
st.write(f"Your favorite color is {favorite_color}")

# Select box
activity = st.selectbox(
    "What are you doing?",
    ["Eating", "Sleeping", "Coding"]
)
st.write(f"You are {activity}")    














# Text display examples
st.title("Text Display Examples")

# Using st.write()
st.write("Normal text with st.write()")
st.write("You can write", "multiple", "arguments")

# Using st.markdown()
st.markdown("# This is a heading")
st.markdown("**Bold text** and *italic text*")
st.markdown("- Bullet point 1\n- Bullet point 2")








# Data structure examples
st.title("Data Structure Examples")

# List example
my_list = ["apple", "banana", "orange"]
st.write("List:", my_list)

# Dictionary example
my_dict = {
    "name": "John",
    "age": 30,
    "city": "New York"
}
st.write("Dictionary:", my_dict)

# Table example
import pandas as pd
df = pd.DataFrame({
    'Name': ['John', 'Anna', 'Peter'],
    'Age': [25, 30, 35],
    'City': ['New York', 'Paris', 'London']
})

st.write("Simple table:")
st.table(df)

st.write("Interactive dataframe:")
st.dataframe(df)


# File uploader example
st.title("File Uploader Example")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")
if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Data from your CSV file:")
    st.dataframe(df)




# Session state example
st.title("Counter Example with Session State")

if 'count' not in st.session_state:
    st.session_state.count = 0

if st.button('Increment'):
    st.session_state.count += 1

st.write('Count = ', st.session_state.count)



# Form example
st.title("Contact Form Example")

with st.form("contact_form"):
    name = st.text_input("Name")
    email = st.text_input("Email")
    message = st.text_area("Message")
    
    submitted = st.form_submit_button("Submit")
    if submitted:
        st.success("Thank you for your message!")
        st.write(f"We'll contact {name} at {email}")