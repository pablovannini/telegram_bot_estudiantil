import telebot
from config.telebot_instance import bot
from config import texts
from .state_manager import set_user_state, STATES

def send_welcome(message):
    """Envía el menú principal como texto"""
    bot.send_message(message.chat.id, texts.WELCOME_TEXT)
    set_user_state(message.chat.id, STATES["MAIN_MENU"])

def handle_main_menu(message):
    """Maneja las opciones del menú principal"""
    option = message.text.strip()
    
    if option == "1":
        from .enroll import show_enroll_menu
        show_enroll_menu(message)
    elif option == "2":
        from .scholarships import show_scholarship_menu
        show_scholarship_menu(message)
    elif option == "3":
        from .teachers import show_teacher_menu
        show_teacher_menu(message)
    else:
        bot.send_message(message.chat.id, 
                        "⚠️ Opción no válida. Por favor elige:\n1 - Inscripción\n2 - Becas\n3 - Docentes")