# Manejo simple de estados por usuario
user_states = {}

def set_user_state(user_id, state):
    user_states[user_id] = state

def get_user_state(user_id):
    return user_states.get(user_id, "MAIN_MENU")

def reset_user_state(user_id):
    user_states[user_id] = "MAIN_MENU"

# Estados definidos
STATES = {
    "MAIN_MENU": "main_menu",
    "ENROLL_MENU": "enroll_menu", 
    "SCHOLARSHIP_MENU": "scholarship_menu",
    "TEACHER_MENU": "teacher_menu"
}