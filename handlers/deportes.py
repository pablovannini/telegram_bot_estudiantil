import telebot
from config.telebot_instance import bot
from config import texts
from .state_manager import set_user_state, STATES, reset_user_state
from .main_menu import send_welcome

def show_sports_menu(message):
    """Muestra el menú de deportes"""
    menu_text = """🏅 **Deportes - UNPAZ**
    
Elige un deporte para ver detalles:
1 - 🏐 Vóley
2 - 🏊 Natación
3 - 🏃 Running
4 - ⚽ Fútbol
0 - 🔙 Volver al menú principal

Solo escribe el número (1, 2, 3, 4, 0)"""
    
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["SPORTS_MENU"])

def handle_sports_option(message):
    """Maneja las opciones del menú de deportes"""
    option = message.text.strip()
    
    responses = {
        "1": """🏐 **Vóley - UNPAZ**

• Entrenamientos mixtos
• Nivel inicial e intermedio
• Actividad recreativa y competitiva
• Torneos interuniversitarios

📍 Polideportivo UNPAZ
🕒 Martes y Jueves 18:00 - 20:00

*Traer ropa deportiva y botella de agua*
""",

        "2": """🏊 **Natación - UNPAZ**

• Clases guiadas por profes titulados
• Entrenamiento físico + técnica
• Actividad apta para todos los niveles

📍 Club Municipal (Pileta climatizada)
🕒 Lunes y Miércoles 17:00 - 19:00

*Llevar gorro, ojotas y toalla*
""",

        "3": """🏃 **Running - UNPAZ**

• Entrenamientos al aire libre
• Trabajos de resistencia + técnica
• Preparación para carreras universitarias

📍 Parque del Bicentenario
🕒 Viernes 17:30

*Actividad gratuita, no requiere nivel previo*
""",

        "4": """⚽ **Fútbol - UNPAZ**

• Equipos masculinos y femeninos
• Entrenamientos + partidos amistosos
• Torneos interuniversitarios

📍 Predio Deportivo Municipal UNPAZ
🕒 Miércoles 19:00 - 21:00

*Traer botines y canilleras*
"""
    }

    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_sports_menu(message)

    elif option == "0":
        send_welcome(message)

    else:
        bot.send_message(message.chat.id, 
                         "⚠️ Opción no válida. Escribe un número del 1 al 4, o 0 para volver.")
        show_sports_menu(message)
