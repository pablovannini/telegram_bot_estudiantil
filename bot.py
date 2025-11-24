import telebot
from config.telebot_instance import bot
from handlers import main_menu, estudiantes, becas, calendario, carreras, apruebo, deportes, contactos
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
    elif current_state == STATES["STUDENT_MENU"]:
        estudiantes.handle_student_option(message)
    elif current_state == STATES["CERTIFICATES_MENU"]:
    	estudiantes.handle_certificates_menu_option(message)    
    elif current_state == STATES["BECAS_MENU"]:
        becas.handle_becas_option(message)
    elif current_state == STATES["BECAS_PROCESO_MENU"]:
        becas.handle_becas_proceso_option(message)
    elif current_state == STATES["APRUEBO_MENU"]:
        apruebo.handle_apruebo_option(message)
    elif current_state == STATES["SPORTS_MENU"]:
        deportes.handle_sports_option(message)
    elif current_state == STATES["CONTACT_MENU"]:
        contactos.handle_contact_option(message)

  
    # ESTADOS DEL CALENDARIO (AGREGAR ESTOS)
    elif current_state == STATES["CALENDAR_MENU"]:
        calendario.handle_calendar_option(message)
    elif current_state == STATES["CALENDAR_FECHAS_CLAVE"]:
        calendario.handle_calendar_fechas_clave(message)
    elif current_state == STATES["CALENDAR_MESES"]:
        calendario.handle_calendar_meses(message)
    elif current_state == STATES["CALENDAR_PERIODOS"]:
        calendario.handle_calendar_periodos(message)
    elif current_state == STATES["CALENDAR_MESAS"]:
        calendario.handle_calendar_mesas(message)
    elif current_state == STATES["CALENDAR_INCRIPCIÓN_TRÁMITES"]:
        calendario.handle_calendar_inscripción_trámites(message)
    elif current_state == STATES["CALENDAR_FERIADOS"]:
        calendario.handle_calendar_feriados(message)
      
    # ESTADOS DE CARRERAS
    elif current_state == STATES["CARRERAS_MENU"]:
        carreras.handle_carreras_option(message)
    elif current_state == STATES["CARRERAS_PROCESS_MENU"]:
        from handlers.carreras import handle_carreras_process_option
        handle_carreras_process_option(message)
    elif current_state == STATES["TECH_DEPARTMENT_MENU"]:
        from handlers.carreras import handle_tech_department_option
        handle_tech_department_option(message)
    elif current_state == STATES["ADMIN_MENU"]:
        from handlers.carreras import handle_admin_option
        handle_admin_option(message)
    else:
        # Estado no reconocido, volver al menú principal
        main_menu.send_welcome(message)
if __name__ == "__main__":
    print("🟢 Bot arrancado. Esperando mensajes...")
    bot.infinity_polling()
    
    
    
    
    
