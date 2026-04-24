import datetime
import time

name=input("Hello ,Enter Your Name:")
presentHour=datetime.datetime.now().hour

if 5 <= presentHour <= 11:
    print("Good Morning,",name)
elif 11 <= presentHour <= 17:
    print("Good Afternoon,",name)
elif 17 <= presentHour <= 20:
    print("Good Evening,",name)
else:
    print("Good Night,",name)


print("Hello,Welcome to the Chotu ChatBot")
print("You can ask me Questions For Conversation and type bye for exit from conversation!")

#Dictionary for Responses

responses ={
     "hello": "Hy, How can I help you?",
    "hi": "Hello!",
    "hey": "Hi there!",
    
    "how are you": "I am fine, Thank You!",
    
    "who are you": "I am an AI Chatbot",
    "who is radha": "Radha is jaadaay",
    
    "who build you": "I was built by Mr. Nanesh Dhangar who is a Python Developer",
    "who built you": "I was built by Mr. Nanesh Dhangar who is a Python Developer",
    
    "what is your name": "My name is Chotu Chatbot",
    "your name": "My name is Chotu Chatbot",
    
    "what is python": "Python is a high-level programming language",
    "python": "Python is a high-level programming language"
}

def userresponse(userquestion):
    userquestion = userquestion.lower().strip()

    for key in responses:
        if key in userquestion:
            return responses[key]

    return "I am unable to give answer, I am in learning mode"

while True:
    userinput=input("Ask your Questions :")
    reply= userresponse(userinput)
    print("Bot responses : ",reply)

    if "bye" in userinput.lower():
        break
