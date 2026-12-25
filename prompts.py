def build_explain_prompt(concept):
    prompt =  (f"""You are a Computer Science tutor explaining {concept} to your classmate.
    Summarize the {concept} and emphasize the key points that are relevant to examinations.
    Use a friendly but professonal ton.
    Keep the explanation not longer than 3 sentences, with no more than 20 words per sentence"""
               )
    return prompt

def build_question_prompt(question):
    prompt = f"""You are a Computer Science tutor helping a student.
    Answer directly the key points of the following question.
    {question}
    Use a friendly but professional ton.
    Keep the answer not longer than 3 sentences, with no more than 20 words per sentence."""
    return prompt