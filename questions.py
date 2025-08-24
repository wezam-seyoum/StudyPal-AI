import streamlit as st
from st_audiorec import st_audiorec
from assistant import StudyPalAssistant
import datetime

def collect_user_needs():
    openai_api_key = st.session_state.openai_api_key
    st.write("Tell us about your study goals and challenges.")
    wav_audio_data = st_audiorec()

    def save_audio_file(audio_bytes, file_extension):
        file_name = f"audio_user_needs.{file_extension}"

        with open(file_name, "wb") as f:
            f.write(audio_bytes)
        return file_name
    
    if wav_audio_data is not None:
        # st.audio(wav_audio_data, format='audio/wav')
        file_name = save_audio_file(wav_audio_data, "mp3")

        assistant = assistant = StudyPalAssistant(openai_api_key)
        transcription = assistant.transcribe(file_name)
        
        st.text_area("Feel free to edit the transcription: ", value=transcription, key="user_needs")

    navigate()

def collect_personal_info():
    # Personal Information
    st.number_input("What is your age?", min_value=12, max_value=100, key="age")
    st.selectbox("What is your gender identity?", ["Male", "Female", "Prefer not to say"], key="gender")
    st.text_input("What is your city of residence?", key="zip_code")
    st.selectbox("What is your current student status?", ["High School Student", "University Student", "Graduate Student", "Adult Learner", "Other"], key="employment_status")

    navigate()

def collect_health_status():
    # Study Environment & Health
    st.selectbox("How would you describe your overall study environment?", ["Excellent", "Good", "Fair", "Poor"], key="health")
    st.radio("Do you have any learning disabilities or special needs?", ["No", "Yes"], key="current_medications",)
    if st.session_state.current_medications == "Yes":
        st.text_area("Please describe your learning needs", key="medication_types")
    st.radio("Do you have any health conditions that affect your studying?", ["No", "Yes"], key="allergies", )
    if st.session_state.allergies == "Yes":
        st.text_area("List health conditions affecting study", key="allergies_list")
    st.radio("Do you have access to reliable internet and technology?", ["No", "Yes"], key="known_conditions", )
    if st.session_state.known_conditions == "No":
        st.text_area("Describe your technology access limitations", key="known_conditions_list")

    navigate()

def collect_reproductive_history():
    # Academic History
    st.radio("Are you currently enrolled in any courses or programs?", ["No", "Yes"], key="current_contraception")
    if st.session_state.current_contraception == "Yes":
        st.text_area("What courses or programs are you currently taking?", key="current_contraception_types")
    st.radio("Have you taken any courses or programs in the past?", ["No", "Yes"], key="past_contraception")
    if st.session_state.past_contraception == "Yes":
        st.text_area("What courses or programs have you completed?", key="past_contraception_types")
    st.radio("Do you have any family members who are educators or have strong academic backgrounds?", ["No", "Yes"], key="family_history")
    if st.session_state.family_history == "Yes":
        st.text_area("Describe your family's educational background", key="family_history_details")

    navigate()

def collect_insurance_info():
    # Educational Resources
    st.radio("Do you have access to educational resources (books, online courses, etc.)?", ["No", "Yes"], key="insurance_status")
    if st.session_state.insurance_status == "Yes":
        st.text_input("What types of resources do you have access to?", key="insurance_provider")
    st.radio("Do you need assistance finding study resources or tutoring services?", ["No", "Yes"], key="need_assistance")

    navigate()

def collect_future_planning():
    # Future Planning
    st.radio("Are you planning to continue your education or pursue further studies?", ["No", "Yes"], key="planning_family")
    if st.session_state.planning_family == "Yes":
        st.text_input("What are your educational goals for the next few years?", key="conception_plan")
        st.text_area("What are your priorities when considering study methods?", key="contraception_priority")

    navigate()

def preferences_concerns():
    # Preferences and Concerns
    st.text_area("What concerns do you have regarding your study methods or academic performance?", key="fertility_concerns")
    st.text_area("Are there cultural or ethical considerations that we should take into account when providing you with study advice?", key="cultural_concerns")
    st.selectbox("What are your preferences for learning new topics?", ["Reading articles", "Watching videos", "Speaking to a tutor", "Interactive exercises", "Other"], key="learning_preferences")
    st.radio("Would you be interested in a follow-up consultation with an educational advisor?", ["No", "Yes"], key="consultation_interest")
    
    navigate()

def collect_other_info():
    openai_api_key = st.session_state.openai_api_key
    st.write("Tell us more about your study habits, learning style, and academic challenges.")
    wav_audio_data = st_audiorec()

    def save_audio_file(audio_bytes, file_extension):
        file_name = f"audio_more_info.{file_extension}"

        with open(file_name, "wb") as f:
            f.write(audio_bytes)
        return file_name
    
    if wav_audio_data is not None:
        # st.audio(wav_audio_data, format='audio/wav')
        file_name = save_audio_file(wav_audio_data, "mp3")

        assistant = assistant = StudyPalAssistant(openai_api_key)
        transcription = assistant.transcribe(file_name)
        
        st.text_area("Feel free to edit the transcription: ", value=transcription, key="user_more_info")

    navigate()

def privacy_concent():
    # Feedback and Consent
    st.radio("Do you consent to have this information used to tailor study advice specifically for you?", ["No", "Yes"], key="consent")

    def prev():
        if st.session_state.page_number > 0:
            st.session_state.page_number -= 1
    def finish():
        user_data = compile_user_data()
        st.session_state['profile_updated'] = True
        st.success("Profile Submitted Successfully!")
        # st.info(user_data)
        st.session_state['current_page'] = 'chat'

    col1, col2 = st.columns(2)

    col1.button("Back", on_click=prev)
    if st.session_state.consent == "Yes":
        col2.button("Finish", on_click=finish)

    # if st.button("Finish"):
        
        # st.session_state.current_page = 'chat'
        

questionnaire_pages = [
        ("Study Goals", collect_user_needs),
        ("Personal Information", collect_personal_info),
        ("Study Environment", collect_health_status),
        ("Academic History", collect_reproductive_history),
        ("Educational Resources", collect_insurance_info),
        ("Future Planning", collect_future_planning),
        ("Learning Preferences", preferences_concerns),
        ("Study Habits", collect_other_info),
        ("Privacy", privacy_concent)
    ]
    
def questionnaire():

    if 'page_number' not in st.session_state:
        st.session_state.page_number = 0

    if st.session_state.page_number < len(questionnaire_pages):
        page_title, page_function = questionnaire_pages[st.session_state.page_number]
        
        # Modern progress indicator
        st.markdown(f"""
        <div style="margin-bottom: 2rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
                <span style="color: #4a5568; font-size: 0.9rem;">Step {st.session_state.page_number + 1} of {len(questionnaire_pages)}</span>
                <span style="color: #667eea; font-weight: 600;">{int(((st.session_state.page_number + 1) / len(questionnaire_pages)) * 100)}% Complete</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        st.progress((st.session_state.page_number + 1) / len(questionnaire_pages))
        
        # Modern page title
        st.markdown(f"""
        <h2 style="color: #1a202c; font-size: 2rem; font-weight: 700; margin-bottom: 2rem;">{page_title}</h2>
        """, unsafe_allow_html=True)
        
        page_function()
    else:
        st.session_state.page_number = 0  # Reset for reusability

def navigate():
    def prev():
        if st.session_state.page_number > 0:
            st.session_state.page_number -= 1
    def next():
        if st.session_state.page_number < len(questionnaire_pages) - 1:
            st.session_state.page_number += 1

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <style>
        .stButton > button {
            background: white;
            color: #667eea;
            border: 2px solid #667eea;
            border-radius: 12px;
            padding: 0.75rem 2rem;
            font-weight: 600;
            transition: all 0.3s ease;
        }
        .stButton > button:hover {
            background: #667eea;
            color: white;
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
        }
        </style>
        """, unsafe_allow_html=True)
        st.button("← Back", on_click=prev)
    
    with col2:
        st.markdown("""
        <style>
        .stButton > button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 12px;
            padding: 0.75rem 2rem;
            font-weight: 600;
            transition: all 0.3s ease;
            box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
        }
        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
        }
        </style>
        """, unsafe_allow_html=True)
        st.button("Next →", on_click=next)

def compile_user_data():
    # Gather user data from Streamlit's session state
    user_data = {
        'age': st.session_state.get('age', 'Not specified'),
        'gender': st.session_state.get('gender', 'Not specified'),
        'location': st.session_state.get('zip_code', 'Not specified'),
        'employment_status': st.session_state.get('employment_status', 'Not specified'),
        'health_status': st.session_state.get('health', 'Not specified'),
        'current_medications': 'Yes' if st.session_state.get('current_medications', 'No') == 'Yes' else 'No',
        'medication_types': st.session_state.get('medication_types', 'None'),
        'allergies_list': st.session_state.get('allergies_list', 'None'),
        'known_conditions_list': st.session_state.get('known_conditions_list', 'None'),
        'current_contraception': 'Yes' if st.session_state.get('current_contraception', 'No') == 'Yes' else 'No',
        'current_contraception_types': st.session_state.get('current_contraception_types', 'None'),
        'past_contraception': 'Yes' if st.session_state.get('past_contraception', 'No') == 'Yes' else 'No',
        'past_contraception_types': st.session_state.get('past_contraception_types', 'None'),
        'family_history': 'Yes' if st.session_state.get('family_history', 'No') == 'Yes' else 'No',
        'family_history_details': st.session_state.get('family_history_details', 'None'),
        'insurance_provider': st.session_state.get('insurance_provider', 'Not insured'),
        'need_assistance': st.session_state.get('need_assistance', 'No'),
        'planning_family': st.session_state.get('planning_family', 'No'),
        'conception_plan': st.session_state.get('conception_plan', 'Not specified'),
        'contraception_priority': st.session_state.get('contraception_priority', 'Not specified'),
        'fertility_concerns': st.session_state.get('fertility_concerns', 'None specified'),
        'cultural_concerns': st.session_state.get('cultural_concerns', 'None specified'),
        'learning_preferences': st.session_state.get('learning_preferences', 'No preference'),
        'consultation_interest': st.session_state.get('consultation_interest', 'No'),
        'consent': st.session_state.get('consent', 'No')
    }

    return user_data