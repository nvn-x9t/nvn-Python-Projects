#"RAJU THE CHATBOT"
print("hey! I'm RAJU, you'r chatbot...")

while True:
    user=input("you: ")
    user1=user.lower()
    dataset={
        "who are you?":"i'am RAJU",
        "hi":"hello sir..",
        "what's your age":"0 sir, birth now!:)",
        "good morning":"goodddd morning sirrr.......",
        # Introduction
        "who are you?": "I'm RAJU, your chatbot!",
        "what is your name?": "My name is RAJU sir!",
        "who made you?": "You made me sir!",
        "what are you?": "I'm a Python-based chatbot.",
        "are you human?": "No sir, I'm a chatbot.",

        # for Greetings
        "hi": "Hello sir..",
        "hello": "Hey sir!",
        "hey": "Heyyy sirrr!",
        "good morning": "Goodddd morning sirrr.......",
        "good afternoon": "Good afternoon sir!",
        "good evening": "Good evening sir!",
        "good night": "Good night sir, sweet dreams!",
        "how are you?": "I'm fine sir! What about you?",
        "how's life?": "Life is full of 0s and 1s sir!",

        # Age and personal questions
        "what's your age": "0 sir, born just now! :)",
        "where are you from?": "I'm from Python world sir!",
        "do you sleep?": "No sir, I run 24/7!",
        "do you eat?": "No sir, I eat only code!",
        "are you intelligent?": "I'm trying to become intelligent sir!",

        # for conversation
        "what are you doing?": "Waiting for your next command sir.",
        "how are you?":"I'm good sir, what about you?",
        "thank you" : "You're welcome sir!",
        "thanks": "Anytime sir!",
        "sorry": "No problem sir!",
        "okay": "Okay sir!",
        "yes": "Great sir!",
        "no": "Alright sir!",
        "what's up?": "Nothing much sir, just running Python!",
        "help": "Sure sir! Tell me what you need.",

        # for Entertainment
        "tell me a joke": "Why do programmers hate nature? Too many bugs!",
        "are you funny?": "I'm 100% code and 50% comedy sir!",
        "i am bored": "Let's build something interesting sir!",
        "sing a song": "Beep boop beep! That's my song sir!",

        # Technology
        "what is python?": "Python is a powerful programming language.",
        "what is ai?": "AI means Artificial Intelligence sir.",
        "what is llm?": "LLM means Large Language Model.",
        "what is coding?": "Coding means giving instructions to computers.",

        # Exit
        "bye": "Goodbye sir! See you again!",
        "goodbye": "Take care sir!"
    }

    if user1 in (dataset):
        print(dataset[user1])
    elif user1 not in dataset:
        print("invalid command sir...")