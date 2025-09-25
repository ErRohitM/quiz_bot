
from .constants import BOT_WELCOME_MESSAGE, PYTHON_QUESTION_LIST

def generate_bot_responses(message, session):
    bot_responses = []
    current_question_id = session.get("current_question_id")
    if not current_question_id:
        bot_responses.append(BOT_WELCOME_MESSAGE)

    record_current_answer(message, current_question_id, session)

    next_question, next_question_id = get_next_question(current_question_id)

    if next_question:
        next_question = {'question_text': next_question.get('question_text'), 'options': next_question.get('options')}
        bot_responses.append(next_question)
    else:
        final_response = generate_final_response(session)
        bot_responses.append(final_response)

    session["current_question_id"] = next_question_id
    session.save()

    return bot_responses

def record_current_answer(answer, current_question_id, session):
    """
    Validates and stores the answer for the current question to Django session.
    """
    try:
        answer = int(answer)
    except (ValueError, TypeError):
        return "", False

    if current_question_id is None or answer < 1 or answer > 4:
        return False, ""
    current_question_id -=1
    if current_question_id < len(PYTHON_QUESTION_LIST):
        question_dict_ele = PYTHON_QUESTION_LIST[current_question_id]

        # if 'user_response' not in session:
        #     session['user_response'] = []
        # session['user_response'].append({current_question_id+1: answer})

        if 'user_score' not in session:
            session['user_score'] = 0

        if question_dict_ele['answer'] == question_dict_ele['options'][answer - 1]:

            session['user_score'] = session.get('user_score') + 1
            session.save()
        return True, ""


def get_next_question(current_question_id):
    '''
    Fetches the next question from the PYTHON_QUESTION_LIST based on the current_question_id.
    '''
    # check next question exist

    if current_question_id is None:
        current_question_id = 0
        return PYTHON_QUESTION_LIST[current_question_id], current_question_id + 1

    # check for questions boundary
    if current_question_id < len(PYTHON_QUESTION_LIST):
        if isinstance(current_question_id, int):
            next_question = current_question_id + 1
            return PYTHON_QUESTION_LIST[current_question_id], next_question
    else:
        return None, None

def generate_final_response(session):
    '''
    Creates a final result message including a user score
    stored in session
    '''
    # get user response form session
    try:
        user_score = session.get('user_score')
        calculate_score = user_score
        # session['user_response'] = []
        session['user_score'] = 0
        session.save()
        return f"Your Total Score is: {calculate_score}"
    except Exception:
        return


