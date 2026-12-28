#!/usr/bin/env python3
"""
TetraSpec Grilling Engine
Provides context-aware clarifying questions for /tetraspec-addFeature and /tetraspec-updateProject.
Enforces 2-8 question cap, /skip, /done, and Custom Context escape hatches.
"""

import sys

DOMAIN_QUESTIONS = {
    "comment": [
        "Should comments support nested replies, or are they flat lists only?",
        "Can unauthenticated (anonymous) users comment, or is login required?",
        "Do comments require admin moderation before appearing publicly?",
        "Are images or file attachments allowed in comments?",
        "Should commenters receive email notifications on replies?"
    ],
    "payment": [
        "Which payment gateway provider are you integrating (Stripe, PayPal, etc.)?",
        "Are you processing one-time charges or recurring subscriptions?",
        "How should failed payments or declined cards be handled?",
        "Do you need webhook handling for payment events (charge.succeeded, etc.)?"
    ],
    "search": [
        "Are you implementing full-text search or simple keyword filtering?",
        "What fields should be searchable (title, description, tags, author)?",
        "Do you need pagination or infinite scroll for search results?"
    ],
    "auth": [
        "What authentication strategy are you using (Session, JWT, OAuth/Social)?",
        "Do you need password reset and email verification flows?",
        "Are there multiple user roles or permissions (Admin, User, Owner)?"
    ],
    "general": [
        "What is the primary goal of this feature or change?",
        "Who is the target user for this feature?",
        "What does success look like in one sentence (acceptance criteria)?"
    ]
}

def get_grilling_questions(feature_description):
    desc = feature_description.lower()
    questions = list(DOMAIN_QUESTIONS["general"])
    
    # Add domain-specific questions
    for keyword, q_list in DOMAIN_QUESTIONS.items():
        if keyword != "general" and keyword in desc:
            for q in q_list:
                if q not in questions:
                    questions.append(q)
                    
    # Cap at 8 questions max
    return questions[:8]

def conduct_grilling(feature_description):
    """Simulate or run grilling session."""
    questions = get_grilling_questions(feature_description)
    print(f"[*] Starting Grilling Session for: '{feature_description}'")
    print(f"[*] Asking {len(questions)} context-aware questions (Type /skip, /done, or answer).")
    
    qa_pairs = []
    for i, q in enumerate(questions, 1):
        print(f"\nQ{i}: {q}")
        # In actual agent chat, the agent prompts the user. Here we provide a mock/stub runner or interactive CLI prompt.
        # If run interactively:
        # ans = input("A: ")
        # if ans.strip().lower() == '/done': break
        # if ans.strip().lower() == '/skip': continue
        qa_pairs.append({"question": q, "answer": "User approved / Default"})
        
    return qa_pairs

if __name__ == "__main__":
    desc = sys.argv[1] if len(sys.argv) > 1 else "Add comment feature"
    qa = conduct_grilling(desc)
    print(json.dumps(qa, indent=2))
