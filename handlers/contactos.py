import telebot
from config.telebot_instance import bot
from .state_manager import set_user_state, STATES, reset_user_state
from .main_menu import send_welcome

def show_contact_menu(message):
    """Muestra el menú principal de Contacto y Asistencia"""
    menu_text = """📞 **Contacto y Asistencia UNPAZ**
    
Elige qué tipo de información necesitas:

1 - 📧 Mails Administrativos
2 - 📧 Mails de Departamentos académicos
3 - 🕒 Horarios de Atención Presencial
0 - 🔙 Volver al menú principal

Solo escribe el número (1, 2, 3, 0)""" # Agregué el 3, ya que es una opción válida
    
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    # Creamos un nuevo estado para este menú
    set_user_state(message.chat.id, STATES["CONTACT_MENU"])

def handle_contact_option(message):
    """Maneja las opciones del menú de Contacto"""
    option = message.text.strip()
    
   
    responses = {
        "1": """📧 **Mails Administrativos:**
        
- **Atención a Estudiantes (Consultas Generales y Reclamos):** consultasestudiantes@unpaz.edu.ar
- **Tesoreria (Aranceles/Pagos):** tesoreria@unpaz.edu.ar
- **Biblioteca Central (Consultas):** bibliotecacentral@unpaz.edu.ar
- **Centro de Idiomas:** idiomas@unpaz.edu.ar
- **Centro de Copiado Universitario:** centrodecopiado@unpaz.edu.ar
""", 
        
        "2": """📧 **Mails de Departamentos académicos:**
        
- **Departamento de economía:** departamentodeeconomia@unpaz.edu.ar
- **Departamento de Cs. Juridicas y Cs. Sociales: ** deptocsjurysoc@unpaz.edu.ar
- **Departamento de Salud y Deporte:** deptosaludydeporte@unpaz.edu.ar
""", 
        
        "3": """🕒 **Horarios de Atención Presencial (Ventanilla de Estudiantes):**
        
Podes acercarte a la Ventanilla de Estudiantes en la sede central de la UNPAZ (Leandro N. Alem 4731, José C. Paz).

- **Lunes a Viernes:** de 8:00 a 20:00 hs.
- **Sábados:** de 8:00 a 12:00 hs.
*Nota: Recordá traer tu DNI.*""",
    } 
    # --------------------------------------------------
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_contact_menu(message)
    elif option == "0":
        reset_user_state(message.chat.id)
        send_welcome(message)
    else:
        
        bot.send_message(message.chat.id, 
                         "⚠️ Opción no válida. Elige:\n1 - Mails Admin\n2 - Mails Departamentos\n3 - Horarios\n0 - Volver")
        show_contact_menu(message)