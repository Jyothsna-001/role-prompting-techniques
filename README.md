# Role-Based Prompting: System, User, and Assistant Roles

## Project Overview

This project demonstrates how different roles (System, User, and Assistant) influence the behavior and tone of responses in Large Language Models (LLMs).

The goal is to understand how changing the **system instruction** can significantly alter the **style, tone, and structure** of the assistant’s response, even when the user question remains the same.

---

## Roles Explained

### 1. System Role

The system role defines the behavior, personality, and tone of the assistant.

Examples:

* Strict Teacher → Formal and structured
* Friendly Tutor → Warm and conversational
* Interviewer → Short and direct
* Beginner Explainer → Simple and easy to understand

---

### 2. User Role

The user role represents the input or question given to the model.

Example:
"Is social media good or bad?"

---

### 3. Assistant Role

The assistant role represents the response generated based on the system instruction and user input.

The key idea:
Same question → Different responses depending on the system role

---

## Experiment Design

We used a single question:

"Is social media good or bad?"

This question was passed through different system roles to observe how the response changes.

---

## Role Variations and Tone Differences

### Strict Teacher

* Tone: Formal, structured, disciplined
* Response style: Balanced explanation with clear reasoning

---

### Friendly Tutor

* Tone: Warm, conversational, engaging
* Response style: Simple explanation with friendly language

---

### Interviewer

* Tone: Concise, direct, professional
* Response style: Short and precise answer

---

### Beginner Explainer

* Tone: Simple, clear, easy to understand
* Response style: Basic explanation with minimal complexity

---

## Key Observations

* The system role strongly influences the assistant's behavior
* The same question can produce very different outputs
* Tone, structure, and depth change based on instructions
* Role-based prompting is essential for building AI assistants

---

## Code Explanation

### display() Function

```python
def display(role, tone, system, user, assistant):
```

This function is used to format the output clearly.

* role → Type of role (Teacher, Tutor, etc.)
* tone → Style of communication
* system → Instruction defining behavior
* user → Input question
* assistant → Generated response

It helps in presenting results in a clean and structured format.

---

### Function Structure

Each role is implemented as a separate function:

* strict_teacher()
* friendly_tutor()
* interviewer()
* beginner_explainer()

Each function defines:

* System instruction
* User question
* Assistant response

---

### Main Execution Block

```python
if __name__ == "__main__":
```

This ensures that all role functions are executed when the script is run directly.

---

## Project Structure

```
role-prompting-techniques/
│
├── role_prompting.py
├── README.md
├── .gitignore
```

---

## Key Learning

Role-based prompting allows us to control:

* Tone
* Style
* Depth of response

This is a fundamental concept in building intelligent AI systems and conversational agents.

---

## Author

Jyothsna MSRL
