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
        from .estudiantes import show_student_menu
        show_student_menu(message)
    elif option == "2":
        from .becas import show_becas_menu
        show_becas_menu(message)
    elif option == "3":
        from .calendario import show_calendar_menu
        show_calendar_menu(message)
    elif option == "4":
        from .carreras import show_carreras_menu
        show_carreras_menu(message)
    elif option == "5":
        from .apruebo import show_apruebo_menu
        show_apruebo_menu(message)
    elif option == "6":
        from .deportes import show_sports_menu
        show_sports_menu(message)
    elif option == "7":
        from .contactos import show_contact_menu
        show_contact_menu(message)
    else:
        bot.send_message(message.chat.id, 
                        "⚠️ Opción no válida. Por favor del 1 al 7")