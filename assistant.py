
from openai import OpenAI
from pathlib import Path


class StudyPalAssistant:

    def __init__(self, api_key) -> None:
        self.api_key = api_key

        self.client = self.get_client()
        # self.assistant, self.thread = self.create_assistant()

    def create_openai_assistant_prompt(self, user_data):

        # Constructing a detailed prompt based on the comprehensive user data collected
        prompt = f"""
        Student Profile:
        - Age: {user_data['age']}
        - Gender: {user_data['gender']}
        - Study Environment: {user_data['health_status']}
        - Location: {user_data['location']}
        - Student Status: {user_data['employment_status']}
        - Educational Resources: {user_data.get('insurance_provider', 'Limited access')}
        
        Student Needs:
        """

        if user_data['current_medications'] == 'Yes' and user_data.get('medication_types'):
            prompt += f"- Learning Disabilities/Special Needs: {user_data['medication_types']}\n"
        else:
            prompt += "- Learning Disabilities/Special Needs: None\n"

        if user_data.get('allergies_list'):
            prompt += f"- Health Conditions Affecting Study: {user_data['allergies_list']}\n"
        else:
            prompt += "- Health Conditions Affecting Study: None\n"

        if user_data.get('known_conditions_list'):
            prompt += f"- Technology Access Limitations: {user_data['known_conditions_list']}\n"
        else:
            prompt += "- Technology Access: Good\n"

        prompt += "\n1. Current Academic Status:\n"
        if user_data['current_contraception'] == 'Yes':
            prompt += f"   - Current Courses/Programs: {user_data.get('current_contraception_types', 'Not specified')}\n"
        else:
            prompt += "   - Current Courses/Programs: None\n"

        if user_data['past_contraception'] == 'Yes':
            prompt += f"   - Past Courses/Programs: {user_data.get('past_contraception_types', 'Not specified')}\n"
        else:
            prompt += "   - Past Courses/Programs: None\n"

        prompt += f"   - Study Method Priorities: {user_data.get('contraception_priority', 'Not specified')}\n"
        prompt += "\n2. Educational Planning:\n"
        prompt += f"   - Planning Further Education: {user_data.get('planning_family', 'No')}\n"
        prompt += f"   - Educational Goals: {user_data.get('conception_plan', 'Not specified')}\n"
        prompt += f"   - Academic Concerns: {user_data.get('fertility_concerns', 'None specified')}\n"

        if user_data['family_history'] == 'Yes':
            prompt += f"   - Family Educational Background: {user_data.get('family_history_details', 'No background reported')}\n"
        else:
            prompt += "   - Family Educational Background: No background reported\n"

        prompt += "\n3. Resource Access and Support:\n"
        prompt += f"   - Needs Study Resources/Tutoring: {user_data.get('need_assistance', 'No')}\n"

        prompt += "\n4. Cultural and Ethical Considerations:\n"
        prompt += f"   - Cultural or Ethical Concerns: {user_data.get('cultural_concerns', 'None specified')}\n"

        prompt += f"\nTask:\n"
        prompt += "- Provide concise, actionable advice on study methods and learning strategies (keep response under 3000 characters).\n"
        prompt += "- Offer practical guidance on educational planning and goal setting.\n"
        prompt += "- Suggest 2-3 key local study resources or libraries.\n"
        prompt += "- Include 1-2 specific learning resources based on the student's preferred learning method: {user_data.get('learning_preferences', 'No preference')}.\n"
        prompt += "- Provide 2-3 practical exercises or study techniques.\n"
        prompt += "- Consider the local context of Ethiopia and Cameroon.\n"
        prompt += "- Keep the response conversational and encouraging.\n"

        prompt += "Restrict your sources to reliable educational sources such as Khan Academy, Coursera, edX, and local educational institutions."

        return prompt


    def get_client(self):
        return OpenAI(api_key=self.api_key)
    
    def create_assistant(self):
        assistant = self.client.beta.assistants.create(
            name="StudyPal AI Agent",
            instructions="You are an expert in educational guidance and personalized study consultation. Your task is to interact with students in a supportive and informative manner to collect detailed personal and academic information. Use this information to provide tailored advice on study methods, learning strategies, and educational planning. ",
            tools=[{"type": "retrieval"}],
            model="gpt-4o-mini",
        )
        thread = self.client.beta.threads.create()
        return assistant, thread


    def generate_response(self, user_data, api_key):

        prompt = self.create_openai_assistant_prompt(user_data)

        response = self.client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "assistant", "content": prompt}])
        
        return response.choices[0].message.content
        
        message = self.client.beta.threads.messages.create(
            thread_id=self.thread.id,
            role="assistant",
            content=prompt
        )
        run = self.client.beta.threads.runs.create_and_poll(
            thread_id=self.thread.id,
            assistant_id=self.assistant.id,
            instructions=prompt
        )

        if run.status == 'completed': 
            messages = self.client.beta.threads.messages.list(
                thread_id=self.thread.id
            )
            
            return messages.data[0].content[0].text.value

            
    
    def chat(self, messages):
        response = self.client.chat.completions.create(model="gpt-4o-mini", messages=messages)
        # message = self.client.beta.threads.messages.create(
        #     thread_id=self.thread.id,
        #     role="user",
        #     content=messages[0]['content'],
        # )

        # run = self.client.beta.threads.runs.create(
        #     thread_id=self.thread.id,
        #     assistant_id=self.assistant.id,
        # )
        # if run.status == 'completed': 
        #     messages = self.client.beta.threads.messages.list(
        #         thread_id=self.thread.id, order="asc", after=message.id
        #     )

        #     return messages.data[0].content[0].text.value
        return response.choices[0].message.content
    
    def get_study_resources(self, location):
        prompt = f"Provide information about local study resources, libraries, and educational centers in {location} in python dictionary format only. Do not provide any other text. No intro text. No description. "
        prompt += '''Here is an example for the format:  
                    { 
                    "study_resources": [
                        {
                            "name": "Public Library",
                            "lat": 37.7749,
                            "lon": -122.4194,
                            "services_offered": ["Study Rooms", "Internet Access", "Tutoring"],
                        }
                    ]}
                 '''
        response = self.client.chat.completions.create(model="gpt-4o-mini", messages=[{"role": "assistant", "content": prompt}])

        return response.choices[0].message.content

    def text_to_speech(self, text, voice):
        speech_file_path = Path("audio.mp3")
        # Truncate text to 4000 characters to stay within TTS API limits
        truncated_text = text[:4000] if len(text) > 4000 else text
        response = self.client.audio.speech.create(
            model="tts-1",
            voice=voice,
            input=truncated_text
        )
        response.stream_to_file(speech_file_path)

    def transcribe(self, audio_path):
        audio_file= open(audio_path, "rb")

        transcription = self.client.audio.transcriptions.create(
            model="whisper-1", 
            file=audio_file
        )

        return transcription.text
