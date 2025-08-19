import streamlit as st
import google.generativeai as genai
from apikey import google_gemini_api_key

genai.configure(api_key=google_gemini_api_key)

generation_config = {
    "temperature": 0.9,
    "top_p": 1,
    "top_k": 1,
    "max_output_tokens": 2048
}

safety_settings = [

{

"category": "HARM_CATEGORY_HARASSMENT",

"threshold": "BLOCK_MEDIUM_AND_ABOVE"

},

{

"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_MEDIUM_AND_ABOVE"

},

{ "category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"

},

{ "category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_MEDIUM_AND_ABOVE"

},

]

# setting up our model 

model = genai.GenerativeModel(model_name="gemini-1.5-flash",
                              generation_config=generation_config,
                              safety_settings=safety_settings)

# set app to wide mode
st.set_page_config(layout="wide")


# title of our app
st.title('Blogcraft: AI Blogging Assistant')


# sub title of our app
st.subheader("Now you can create blogs with AI in minutes!")

# sidebar for user input

with st.sidebar:
    st.title("User Input")
    st.subheader("Enter your blog topic")
    
    #blog_title
    blog_title = st.text_input("Blog Title")
    
    keywords = st.text_area("keywords (comma separated)")
    
    num_words = st.slider("Number of words", min_value=250, max_value=1000, step=250)
    
    # num_images = st.number_input("Number of images", min_value=1, max_value=5, step=1)
    
    submit_button = st. button("Generate Blog") 
    
    prompts_parts = [
        f"Generate a comprehensive, engaging blog post relevant to the given title \"{blog_title}\"and keywords \"{keywords}\". The blog should be approximately {num_words} words long."
    ]
    response = model.generate_content(prompts_parts)
    
if submit_button:
    # st.image("https://images.unsplash.com/photo-1506748686214-e9df14d4d9d0?ixlib=rb-1.2.1&ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&auto=format&fit=crop&w=800&q=60", use_column_width=True)
    st.write(response.text)