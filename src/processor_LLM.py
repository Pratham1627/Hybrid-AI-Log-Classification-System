from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# new
import os
load_dotenv()
groq = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def classify_with_LLM(log_message):
    try:
        prompt = f'''Classify the log message into one of these categories:
        (1) Workflow Error, (2)Deprecation Warning.
        If you can't figure out a category, return "Unclassified".
        Only return the category name. No preamble.
        Log message: {log_message}'''
        chat_completion = groq.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ]
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return "Unclassified"


if __name__ == "__main__":
    print(classify_with_LLM(
        "Case escalation for ticket ID 7324 failed because the assigned support agent is no longer active."))
    print(classify_with_LLM(
        "The 'ReportGenerator' module will be retired in version 4.0. Please migrate to the 'AdvancedAnalyticsSuite' by Dec 2025"))
    print(classify_with_LLM("System reboot initiated by user 12345."))