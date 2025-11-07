import telebot
from config.telebot_instance import bot
from handlers import main_menu, enroll, scholarships, teachers
from handlers.state_manager import get_user_state, STATES

# Manejador principal
@bot.message_handler(commands=['start', 'menu'])
def start_command(message):
    main_menu.send_welcome(message)

@bot.message_handler(func=lambda message: True)
def handle_all_messages(message):
    user_id = message.chat.id
    current_state = get_user_state(user_id)
    
    # Routing basado en estados
    if current_state == STATES["MAIN_MENU"]:
        main_menu.handle_main_menu(message)
    elif current_state == STATES["ENROLL_MENU"]:
        enroll.handle_enroll_option(message)
    elif current_state == STATES["SCHOLARSHIP_MENU"]:
        scholarships.handle_scholarship_option(message)
    elif current_state == STATES["TEACHER_MENU"]:
        teachers.handle_teacher_option(message)
    else:
        # Estado no reconocido, volver al menú principal
        main_menu.send_welcome(message)

if __name__ == "__main__":
    print("🟢 Bot arrancado. Esperando mensajes...")
    bot.infinity_polling()