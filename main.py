import requests
import random
import html
education_category_id = 9
api_url = f'https://opentdb.com/api.php?amount=10&category=9&type=multiple'
def get_education_questions():
    response = requests.get(api_url)
    if response.status_code == 200:
        data = response.json()
        if data ['response_code'] == 0 and data ['results']:
            return data ['results']
    return None
def run_quiz():
    questions = get_education_questions()
    if not questions:
        print('Failed to fetch questions. ')
        return 
    score = 0
    print('Welcome to Education Quiz')
    for i, q in enumerate(questions, 1):
        question = html.unescape(q['question'])
        correct = html.unescape(q['correct_answer'])
        incorrects = [html.unescape(a) for a in q['incorrect_answers']]
        options = incorrects + [correct]
        random.shuffle(options)
        print(f'Question {i}: {question}')
        for idx, option in enumerate(options, 1):
            print(f'{idx}.{option}')
        while True:
            try: 
                choice = int(input('Your answer (1 - 4)'))
                if 1 <= choice <= 4:
                    break
            except ValueError:
                pass
            print('Invalid Input.')
        if options[choice - 1] == correct:
            print('Correct.')
            score += 1
        else:
            print('Wrong Answer. Correct answer is', correct)
    print('Final Score', score / len(questions))
    print('Percentage', score / len(questions) * 100)
run_quiz()