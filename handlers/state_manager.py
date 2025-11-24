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
    "STUDENT_MENU": "student_menu", 
    "CERTIFICATES_MENU": "certificates_menu", 
    "BECAS_MENU": "becas_menu", 
    "BECAS_PROCESO_MENU": "becas_proceso_menu", 
    "APRUEBO_MENU": "apruebo_menu", 
    "SPORTS_MENU": "SPORTS_menu", 
    "CONTACT_MENU": "CONTACT_menu", 

# ESTADOS PARA CALENDARIO (CORREGIDOS)
    "CALENDAR_MENU": "calendar_menu",
    "CALENDAR_FECHAS_CLAVE": "calendar_fechas_clave",
    "CALENDAR_MESES": "calendar_meses",
    "CALENDAR_PERIODOS": "calendar_periodos",
    "CALENDAR_MESAS": "calendar_mesas",
    "CALENDAR_INCRIPCIÓN_TRÁMITES": "calendar_inscripcion_tramites",
    "CALENDAR_FERIADOS": "calendar_feriados",
    
    # ESTADOS PARA CARRERAS
    "CARRERAS_MENU": "carreras_menu",
    "CARRERAS_PROCESS_MENU": "carreras_process_menu",
    "TECH_DEPARTMENT_MENU": "tech_department_menu",
    "ADMIN_MENU": "admin_menu",
 }
