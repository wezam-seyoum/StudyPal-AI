import streamlit as st
from questions import questionnaire
from response import display_response
from figma import figma_welcome, figma_profile
from clinics import clinics
from streamlit_card import card

app_mode = "Welcome"



def main():
    # Set page config for wide mode
    st.set_page_config(
        page_title="StudyPal AI",
        page_icon="📚",
        menu_items={
            "About": "Welcome to StudyPal AI, a revolutionary AI-assisted study resource center designed to empower students with personalized, comprehensive learning guidance that respects and responds to your unique educational needs.",
            "Get help": None,
            "Report a Bug": None
        },
        layout="wide"
    )

    def local_css(file_name):
        with open(file_name) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    local_css("style.css")

    # st.sidebar.title("Navigation")
    # app_mode = st.sidebar.selectbox("Choose the section", ["Welcome", "Fill Questionnaire", "Chat", "Figma"])
    # Sidebar navigation
    with st.sidebar:
        st.markdown("## 📚 StudyPal AI")
        st.markdown("### Navigation")
        st.button("Home", on_click=lambda: setattr(st.session_state, 'current_page', 'welcome'))
        st.button("Student Profile", on_click=lambda: setattr(st.session_state, 'current_page', 'questions'))
        st.button("Personalized Study Advice", on_click=lambda: setattr(st.session_state, 'current_page', 'chat'))
        st.button("Study Resources", on_click=lambda: setattr(st.session_state, 'current_page', 'clinics'))
        st.button("Help", on_click=lambda: setattr(st.session_state, 'current_page', 'help'))

        openai_api_key = st.text_input("OpenAI API Key", key="chatbot_api_key", type="password")
        st.markdown("[Get an OpenAI API key](https://platform.openai.com/account/api-keys)")

    # if app_mode == "Welcome":
    #     st.session_state.current_page = 'welcome'
    # elif app_mode == "Fill Questionnaire":
    #     st.session_state.current_page = 'questions'
    # elif app_mode == "Chat":
    #     st.session_state.current_page = 'chat'
    # elif app_mode == "Figma":
    #     st.session_state.current_page = 'figma'
    
    # set openai key
    st.session_state.openai_api_key = openai_api_key


    if 'current_page' not in st.session_state:
        st.session_state['current_page'] = 'welcome'  # Default page

    if st.session_state['current_page'] == 'welcome':
        welcome_page()
    elif st.session_state['current_page'] == 'questions':
        questionnaire()
    elif st.session_state['current_page'] == 'chat':
        display_response(openai_api_key=openai_api_key)
    elif st.session_state['current_page'] == 'clinics':
        clinics()

def welcome_page():
    # Modern welcome page with gradient background
    st.markdown("""
    <div class="welcome-container">
        <div class="welcome-title">📚 StudyPal AI</div>
        <div class="welcome-subtitle">Your AI-Driven Personalized Study Advisor</div>
        <div class="welcome-description">Tailored for students from Ethiopia & Cameroon</div>
    </div>
    """, unsafe_allow_html=True)

    def create_card(title, text, is_active=False):
        return card(
            title=title,
            text=text,
            image=None,
            styles={ "card": {
                    "width": "100%",
                    "filter": "drop-shadow(0px 8px 30px rgba(0,0,0,0.12))",
                    "border-radius":"20px",
                    "margin": "10px",
                    "padding":"2rem",
                    "display":"flex",
                    "flex-direction":"column",
                    "background": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)" if is_active else "white",
                    "border": "2px solid #667eea" if is_active else "1px solid #e5e7eb",
                    "transition": "all 0.3s ease",
                    "box-shadow": "0 15px 40px rgba(102, 126, 234, 0.2)" if is_active else "0 8px 30px rgba(0,0,0,0.08)"
                    },
                    "text": {
                        "color": "white",
                        "font-size": "1rem",
                        "line-height": "1.6"
                    },
                    "title": {
                        "color": "white" if is_active else "#1f2937",
                        "font-size": "1.4em",
                        "font-weight": "600",
                        "margin-bottom": "1rem"
                    }
            }
        )


    # st.header("Greetings")
    # st.write("Welcome to StudyPal AI! We're excited to guide you through your personalized study journey. Our platform is designed to offer you tailored advice, clear information, and support that respects your unique needs and privacy. Get started today and take the first step towards informed and empowered learning decisions. Thank you for trusting StudyPal AI—where your education and privacy come first.")

    # st.header("Privacy")
    # st.info("At StudyPal AI, your privacy is our top priority. To protect your personal information, our system only uses state-of-the-art security measures and adheres to the strictest data protection standards. We employ advanced encryption technologies to secure all data transmissions and store information in compliance with leading privacy laws, including HIPAA. Our platform is designed to ensure that your personal details are accessed only by authorized personnel and only for the purpose of enhancing your experience and providing the services you need.", icon="🔒")

    # st.header("Get Started")
    # st.success("Ready to explore your personalized study options? Click 'Get Started' to begin a journey tailored just for you. You'll answer some simple questions to help us understand your needs and preferences. From there, we'll provide you with customized advice and resources to make informed decisions about your education. Let's take this step together—your empowered path starts now.", icon="🏃")

    col1, col2, col3 = st.columns(3)

    with col1:
        create_card("🎓 Smart Study Guidance", "Get personalized study strategies and learning techniques tailored to your unique learning style and academic goals")

    with col2:
        create_card("🌍 Local Context", "Access study resources and advice specifically designed for students in Ethiopia and Cameroon")

    with col3:
        create_card("🤖 AI-Powered Insights", "Receive intelligent recommendations for study materials, exercises, and feedback based on your profile")
    
    # Modern call-to-action button
    st.markdown("""
    <div style="text-align: center; margin-top: 2rem;">
        <button class="btn-primary" onclick="document.querySelector('[data-testid=stButton] button').click()">
            🚀 Start Your Learning Journey
        </button>
    </div>
    """, unsafe_allow_html=True)
    
    st.button("Get Started", on_click=lambda: setattr(st.session_state, 'current_page', 'questions'), key="get_started_btn")
        

if __name__ == "__main__":
    main()

