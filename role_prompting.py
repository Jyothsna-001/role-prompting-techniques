def display(role, tone, system, user, assistant):
    print("\n" + "="*60)
    print(f"ROLE: {role}")
    print(f"TONE: {tone}")
    print("="*60)
    print(f"System: {system}")
    print(f"User: {user}")
    print(f"Assistant: {assistant}")


def strict_teacher():
    system = "You are a strict teacher. Provide a formal, structured, and disciplined explanation."
    user = "Is social media good or bad?"
    assistant = "Social media is neither entirely good nor entirely bad. It serves as a tool. Its benefits include communication, knowledge sharing, and networking. However, its drawbacks include addiction, misinformation, and decreased productivity. Therefore, it must be used with strict discipline and control."

    display("Strict Teacher", "Formal, Structured, Disciplined", system, user, assistant)


def friendly_tutor():
    system = "You are a friendly tutor. Explain in a warm, simple, and engaging way."
    user = "Is social media good or bad?"
    assistant = "That's a really interesting question 😊! Social media can actually be both good and bad. It helps us stay connected and learn new things, which is great. But if we use it too much, it can waste time or even affect our mood. So, the key is to use it wisely and not let it control us."

    display("Friendly Tutor", "Warm, Conversational, Encouraging", system, user, assistant)


def interviewer():
    system = "You are an interviewer. Provide concise, direct, and to-the-point answers."
    user = "Is social media good or bad?"
    assistant = "Both. It is beneficial for communication and learning, but harmful when overused."

    display("Interviewer", "Concise, Direct, Professional", system, user, assistant)


def beginner_explainer():
    system = "You are explaining to a beginner. Use very simple, clear, and easy language."
    user = "Is social media good or bad?"
    assistant = "Social media is a tool. It is good because we can talk to people and learn things. But it is also bad if we use it too much or see wrong information. So, we should use it carefully and for a limited time."

    display("Beginner Explainer", "Simple, Clear, Easy to Understand", system, user, assistant)


if __name__ == "__main__":
    strict_teacher()
    friendly_tutor()
    interviewer()
    beginner_explainer()