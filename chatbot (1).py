# ==================================================
# SMART PERSONAL ASSISTANT CHATBOT USING PYTHON
# Internship Project for B.Tech Students
# ==================================================

import datetime

# Function for chatbot responses
def chatbot_response(user_input):

    user_input = user_input.lower()

    # Greeting Messages
    if user_input in ["hello", "hi", "hey"]:
        return "Hello! Welcome to SmartBot Assistant."

    # Chatbot Name
    elif "your name" in user_input:
        return "My name is SmartBot. I am your virtual assistant."

    # Wellbeing
    elif "how are you" in user_input:
        return "I am functioning perfectly. Thank you for asking!"

    # Current Time
    elif "time" in user_input:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        return f"The current time is {current_time}"

    # Current Date
    elif "date" in user_input:
        current_date = datetime.datetime.now().strftime("%d-%m-%Y")
        return f"Today's date is {current_date}"

    # Current Day
    elif "day" in user_input:
        current_day = datetime.datetime.now().strftime("%A")
        return f"Today is {current_day}"

    # Temperature Information
    elif "temperature" in user_input:
        return "Normal room temperature is around 25°C."

    # Celsius to Fahrenheit Conversion
    elif "convert temperature" in user_input:
        celsius = float(input("Enter temperature in Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        return f"{celsius}°C is equal to {fahrenheit}°F"

    # Motivation
    elif "motivate me" in user_input:
        return "Success comes from consistency and continuous learning."

    # Study Tips
    elif "study tips" in user_input:
        return "Practice daily, revise concepts regularly, and build projects."

    # Internship Guidance
    elif "internship" in user_input:
        return "Internships help students gain practical industry experience."

    # Python Information
    elif "python" in user_input:
        return "Python is a powerful programming language used in AI, Web Development, and Data Science."

    # Technology Information
    elif "technology" in user_input:
        return "Technology is rapidly evolving and creating new opportunities every day."

    # Weather Information
    elif "weather" in user_input:
        return "Please connect this chatbot with a weather API for live weather updates."

    # Daily Routine Suggestion
    elif "daily routine" in user_input:
        return """
1. Wake up early
2. Exercise regularly
3. Practice coding daily
4. Learn new skills
5. Maintain a healthy lifestyle
"""

    # Help Section
    elif "help" in user_input:
        return """
You can ask questions like:
- Hello
- What is your name
- How are you
- Tell me the time
- Tell me the date
- What day is today
- Temperature
- Convert temperature
- Motivate me
- Study tips
- Internship
- Python
- Technology
- Daily routine
- Bye
"""

    # Exit Commands
    elif user_input in ["bye", "exit", "quit"]:
        return "Goodbye! Have a wonderful day."

    # Default Response
    else:
        return "Sorry, I didn't understand that. Please try another question."


# Main Program
print("========================================")
print(" SMART PERSONAL ASSISTANT CHATBOT ")
print("========================================")

print("Type 'help' to see available commands.")
print("Type 'bye' to exit the chatbot.\n")

# Infinite Loop
while True:

    user_message = input("You: ")

    response = chatbot_response(user_message)

    print("Bot:", response)

    # Exit Condition
    if user_message.lower() in ["bye", "exit", "quit"]:
        break