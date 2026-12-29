from llm import ask_llm
from prompts import build_explain_prompt
from prompts import build_question_prompt


def main():
    while True:
        print("AI Study Assistant")
        print("1. Explain a concept\n")
        print("2. Ask a question\n")
        print("3. Exit")

        try:
            choice = int(input("Choose an option: "))
        except ValueError:
            print("The input was not a number")
            continue

        match choice:
            case 1:
                concept = input("Please enter the concept: ")

                try:
                    concept = valid_input(concept)
                    handle_request(concept, build_explain_prompt(concept))

                except ValueError:
                    print("Please enter the question again!")

            case 2:
                question = input("Please enter the question: ")

                try:
                    question = valid_input(question)
                    handle_request(question, build_question_prompt(question))

                except ValueError:
                    print("Please enter the question again!")

            case 3:
                print("Exit")
                break

            case _:
                print("Invalid input")


def valid_input(user_input):
    user_input = user_input.strip()
    if not user_input:
        raise ValueError("Invalid Input")
    return user_input


def handle_request(user_input, prompt_builder):
    user_input = valid_input(user_input)
    prompt = prompt_builder(user_input)
    answer = ask_llm(prompt)
    print(answer)
