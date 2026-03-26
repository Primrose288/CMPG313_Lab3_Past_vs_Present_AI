import re
import random

RULES = [
    (r'I feel (.*)', 
     ["Why do you feel %1?", "Does feeling %1 happen often?", "How does feeling %1 affect you?"]),
    
    (r'My name is (.*)', 
     ["Hello %1! How can I help you today?", "Nice to meet you, %1."]),
    
    (r'I am (.*)', 
     ["Why are you %1?", "How long have you been %1?"]),
    
    (r'I need (.*)', 
     ["Why do you need %1?", "Would getting %1 really help you?", "Are you sure you need %1?"]),
    
    (r'Because (.*)', 
     ["Is that the real reason?", "What other reasons might there be?", "Does that explain anything else?"]),

    (r'Hello(.*)', 
     ["Hello! How are you feeling today?", "Hi there! What is on your mind?"]),

    (r'.*stressed.*', 
     ["Why does that make you feel stressed?", "What is the main source of your stress?", "Take a deep breath. What happened?"]),

    (r'.*mother.*', 
     ["Tell me more about your mother.", "How is your relationship with your mother?", "Does your mother often come to mind?"]),

    (r'.*tired.*', 
     ["I'm sorry you're tired. Did you get enough sleep?", "Why are you feeling so tired?", "What would help you feel more rested?"]),

    (r'.*exams.*', 
     ["Exams can be tough. How are you preparing?", "Do you feel ready for your CMPG modules?", "Studying is important, but don't forget to rest."]),

    (r'.*need more (.*)', 
     ["Why do you think you need more %1?", "Would more %1 really solve your problems?", "How would more %1 change things?"]),

    (r'(.*)', 
     ["Please tell me more.", "Let's change the subject.", "Can you elaborate on that?"])
]

def reflect(fragment):
    reflections = {
        "i am": "you are", "i": "you", "my": "your",
        "me": "you", "you": "I", "your": "my", "yours": "mine"
    }
    words = fragment.lower().split()
    return " ".join([reflections.get(w, w) for w in words])

def get_eliza_response(user_input: str) -> str:
    for pattern, responses in RULES:
        match = re.match(pattern, user_input, re.IGNORECASE)
        if match:
            response = random.choice(responses)
            if '%1' in response:
                return response.replace('%1', reflect(match.group(1)))
            return response
    return "I'm not sure I understand."

if __name__ == "__main__":
    print("ELIZA Chatbot")
    print("Type 'quit' to stop.\n")
    while True:
        user = input("You: ")
        if user.lower() == "quit":
            print("ELIZA: Goodbye!")
            break
        response = get_eliza_response(user)
        print("ELIZA:", response)
