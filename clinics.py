import streamlit as st
from io import BytesIO
from assistant import StudyPalAssistant
import pandas as pd
import json

import pydeck as pdk

def clinics():
    st.markdown("""
    <div style="text-align: center; margin-bottom: 3rem;">
        <h1 style="background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; font-size: 2.8rem; font-weight: 800;">📚 Study Resources Hub</h1>
        <p style="color: #6b7280; font-size: 1.2rem; margin-top: 0.5rem;">Discover educational resources tailored for students in Ethiopia & Cameroon</p>
    </div>
    """, unsafe_allow_html=True)

    # Create tabs for different resource categories
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["🌐 Online Learning", "📖 Local Libraries", "🎓 Academic Resources", "💻 Technology Tools", "🗺️ Study Locations"])

    with tab1:
        st.markdown("### 🌐 Online Learning Platforms")
        
        # Online Learning Resources
        online_resources = [
            {
                "name": "Khan Academy",
                "description": "Free online courses, lessons, and practice in math, science, computer programming, history, art history, economics, and more.",
                "url": "https://www.khanacademy.org",
                "languages": ["English", "French", "Amharic"],
                "icon": "🎓"
            },
            {
                "name": "Coursera",
                "description": "Access courses from top universities around the world. Many courses are free to audit.",
                "url": "https://www.coursera.org",
                "languages": ["English", "French"],
                "icon": "🎯"
            },
            {
                "name": "edX",
                "description": "Free online courses from the world's best universities and institutions.",
                "url": "https://www.edx.org",
                "languages": ["English", "French"],
                "icon": "📚"
            },
            {
                "name": "Duolingo",
                "description": "Learn languages for free with gamified lessons.",
                "url": "https://www.duolingo.com",
                "languages": ["Multiple Languages"],
                "icon": "🗣️"
            },
            {
                "name": "YouTube Education",
                "description": "Educational videos on various subjects from experts and educators.",
                "url": "https://www.youtube.com/education",
                "languages": ["English", "French", "Amharic"],
                "icon": "📺"
            },
            {
                "name": "MIT OpenCourseWare",
                "description": "Free access to MIT's course materials for educators and learners worldwide.",
                "url": "https://ocw.mit.edu",
                "languages": ["English"],
                "icon": "🔬"
            }
        ]

        for resource in online_resources:
            with st.container():
                st.markdown(f"""
                <div class="resource-card">
                    <div style="display: flex; align-items: center; margin-bottom: 1rem;">
                        <span style="font-size: 2rem; margin-right: 1rem;">{resource['icon']}</span>
                        <h3 class="resource-title">{resource['name']}</h3>
                    </div>
                    <p class="resource-description">{resource['description']}</p>
                    <div style="margin-bottom: 1rem;">
                        <strong>Languages:</strong> {', '.join(resource['languages'])}
                    </div>
                    <a href="{resource['url']}" target="_blank" class="resource-link">Visit Resource →</a>
                </div>
                """, unsafe_allow_html=True)

    with tab2:
        st.markdown("### 📖 Local Libraries & Study Centers")
        
        # Local Libraries
        local_libraries = [
            {
                "name": "Addis Ababa University Library",
                "description": "Main academic library with extensive collections in various subjects.",
                "location": "Addis Ababa, Ethiopia",
                "services": ["Study Rooms", "Internet Access", "Academic Resources", "Research Support"],
                "icon": "🏛️"
            },
            {
                "name": "Ethiopian National Library",
                "description": "National library with historical and contemporary collections.",
                "location": "Addis Ababa, Ethiopia",
                "services": ["Research Materials", "Study Areas", "Educational Programs", "Digital Archives"],
                "icon": "📖"
            },
            {
                "name": "University of Yaoundé Library",
                "description": "Central library of the University of Yaoundé with academic resources.",
                "location": "Yaoundé, Cameroon",
                "services": ["Study Spaces", "Digital Resources", "Tutoring", "Research Support"],
                "icon": "🎓"
            },
            {
                "name": "Cameroon National Library",
                "description": "National library with comprehensive collections and study facilities.",
                "location": "Yaoundé, Cameroon",
                "services": ["Study Rooms", "Internet Access", "Educational Programs", "Cultural Resources"],
                "icon": "🏛️"
            }
        ]

        for library in local_libraries:
            with st.container():
                st.markdown(f"""
                <div class="resource-card">
                    <div style="display: flex; align-items: center; margin-bottom: 1rem;">
                        <span style="font-size: 2rem; margin-right: 1rem;">{library['icon']}</span>
                        <h3 class="resource-title">{library['name']}</h3>
                    </div>
                    <p class="resource-description">{library['description']}</p>
                    <div style="margin-bottom: 0.5rem;">
                        <strong>📍 Location:</strong> {library['location']}
                    </div>
                    <div style="margin-bottom: 1.5rem;">
                        <strong>🛠️ Services:</strong> {', '.join(library['services'])}
                    </div>
                    <button class="btn-secondary" onclick="alert('Contact the library directly for access information')">Get Access Info</button>
                </div>
                """, unsafe_allow_html=True)

    with tab3:
        st.markdown("### 🎓 Academic Resources")
        
        # Academic Resources
        academic_resources = [
            {
                "name": "Google Scholar",
                "description": "Search for scholarly literature across many disciplines and sources.",
                "url": "https://scholar.google.com",
                "icon": "🔍"
            },
            {
                "name": "ResearchGate",
                "description": "Network for researchers to share and access scientific knowledge.",
                "url": "https://www.researchgate.net",
                "icon": "🔬"
            },
            {
                "name": "arXiv",
                "description": "Free distribution service and archive for scholarly articles.",
                "url": "https://arxiv.org",
                "icon": "📄"
            },
            {
                "name": "JSTOR",
                "description": "Digital library for academic journals, books, and primary sources.",
                "url": "https://www.jstor.org",
                "icon": "📚"
            },
            {
                "name": "Project Gutenberg",
                "description": "Free eBooks, especially older works for which copyright has expired.",
                "url": "https://www.gutenberg.org",
                "icon": "📖"
            },
            {
                "name": "Internet Archive",
                "description": "Non-profit library of millions of free books, movies, software, music, and more.",
                "url": "https://archive.org",
                "icon": "🏛️"
            }
        ]

        for resource in academic_resources:
            with st.container():
                st.markdown(f"""
                <div class="resource-card">
                    <div style="display: flex; align-items: center; margin-bottom: 1rem;">
                        <span style="font-size: 2rem; margin-right: 1rem;">{resource['icon']}</span>
                        <h3 class="resource-title">{resource['name']}</h3>
                    </div>
                    <p class="resource-description">{resource['description']}</p>
                    <a href="{resource['url']}" target="_blank" class="resource-link">Access Resource →</a>
                </div>
                """, unsafe_allow_html=True)

    with tab4:
        st.markdown("### 💻 Technology Tools")
        
        # Technology Tools
        tech_tools = [
            {
                "name": "Notion",
                "description": "All-in-one workspace for notes, docs, and project management.",
                "url": "https://www.notion.so",
                "icon": "📝"
            },
            {
                "name": "Anki",
                "description": "Powerful flashcard app for memorization and learning.",
                "url": "https://apps.ankiweb.net",
                "icon": "🗂️"
            },
            {
                "name": "Forest",
                "description": "Stay focused and plant real trees while studying.",
                "url": "https://www.forestapp.cc",
                "icon": "🌳"
            },
            {
                "name": "Grammarly",
                "description": "Writing assistant to improve grammar and style.",
                "url": "https://www.grammarly.com",
                "icon": "✍️"
            },
            {
                "name": "Trello",
                "description": "Organize tasks and projects with visual boards.",
                "url": "https://trello.com",
                "icon": "📋"
            },
            {
                "name": "Evernote",
                "description": "Note-taking app to capture and organize ideas.",
                "url": "https://evernote.com",
                "icon": "📓"
            }
        ]

        for tool in tech_tools:
            with st.container():
                st.markdown(f"""
                <div class="resource-card">
                    <div style="display: flex; align-items: center; margin-bottom: 1rem;">
                        <span style="font-size: 2rem; margin-right: 1rem;">{tool['icon']}</span>
                        <h3 class="resource-title">{tool['name']}</h3>
                    </div>
                    <p class="resource-description">{tool['description']}</p>
                    <a href="{tool['url']}" target="_blank" class="resource-link">Get Tool →</a>
                </div>
                """, unsafe_allow_html=True)

    with tab5:
        st.markdown("### 🗺️ Study Locations Map")
        
        # Study Locations
        study_locations = [
            {
                "name": "Addis Ababa University Library",
                "lat": 9.0054,
                "lon": 38.7636,
                "services": ["Study Rooms", "Internet Access", "Academic Resources"],
                "type": "University Library"
            },
            {
                "name": "Yaoundé Central Library",
                "lat": 3.8480,
                "lon": 11.5021,
                "services": ["Study Spaces", "Digital Resources", "Tutoring"],
                "type": "Public Library"
            },
            {
                "name": "Ethiopian National Library",
                "lat": 9.0320,
                "lon": 38.7489,
                "services": ["Research Materials", "Study Areas", "Educational Programs"],
                "type": "National Library"
            },
            {
                "name": "University of Yaoundé Library",
                "lat": 3.8667,
                "lon": 11.5167,
                "services": ["Academic Resources", "Study Rooms", "Research Support"],
                "type": "University Library"
            }
        ]

        # Convert to DataFrame
        locations_df = pd.DataFrame(study_locations)
        locations_df['services_offered'] = locations_df['services'].apply(lambda x: ', '.join(x))

        if len(study_locations) > 0:
            # Set up PyDeck layer for the map
            layer = pdk.Layer(
                'TextLayer',
                locations_df,
                pickable=True,
                get_position='[lon, lat]',
                get_text='name',
                get_size=16,
                get_color=[102, 126, 234],
                get_angle=0,
                get_text_anchor='"middle"',
                get_alignment_baseline='"center"'
            )

            # Define the initial view for the PyDeck map
            view_state = pdk.ViewState(
                latitude=locations_df['lat'].mean(),
                longitude=locations_df['lon'].mean(),
                zoom=6,
                pitch=0
            )

            # Render PyDeck map in Streamlit
            st.pydeck_chart(pdk.Deck(
                layers=[layer],
                initial_view_state=view_state,
                tooltip={
                    'html': '<b>Name:</b> {name}<br /><b>Type:</b> {type}<br /><b>Services:</b> {services_offered}',
                    'style': {
                        'color': 'white',
                        'background-color': '#667eea',
                        'padding': '10px',
                        'border-radius': '8px'
                    }
                }
            ))

        # Additional study tips
        st.markdown("### 💡 Study Location Tips")
        st.markdown("""
        - **Quiet Environment**: Choose locations with minimal distractions
        - **Good Lighting**: Ensure adequate lighting for comfortable reading
        - **Internet Access**: Check for reliable Wi-Fi if needed
        - **Comfortable Seating**: Look for ergonomic chairs and tables
        - **Operating Hours**: Verify opening and closing times
        - **Study Groups**: Some locations offer group study rooms
        """)

    # Footer with additional information
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%); border-radius: 20px; color: white;">
        <h3>Need Help Finding Resources?</h3>
        <p>Our AI assistant can help you find the perfect study resources based on your specific needs and learning style.</p>
        <button class="btn-primary" onclick="window.location.href='?page=chat'">Get Personalized Recommendations</button>
    </div>
    """, unsafe_allow_html=True)


    