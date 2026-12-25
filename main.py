from llm import ask_llm
from prompts import build_explain_prompt
from prompts import build_question_prompt
def main():

    while True:
        print("AI Study Assistant")
        print("1. Explain a concept\n")
        print("2. Ask a question\n")
        print("3. Exit")
        choice = int(input("Choose an option: "))

        match choice:
            case 1:
                try:
                    if not question.strip():
                        raise ValueError("Invalid input")
                        concept = input("Please enter the concept: ")
                        prompt = build_explain_prompt(concept)
                        answer_cpt = ask_llm(prompt)
                        print(answer_cpt)

                except ValueError:
                    print("Please enter the question again!")
                
            case 2:
                question = input("Please enter the question ")

                try:
                    if not question.strip():
                        raise ValueError("Invalid input")
                        prompt = build_question_prompt(question)
                        answer_question = ask_llm(prompt)
                        print(answer_question)

                except ValueError:
                    print("Please enter the question again!")

            case 3:
                print("Exit")
                break
            case _:
                print("Invalid input")

main()


