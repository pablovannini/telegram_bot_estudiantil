import telebot
from config.telebot_instance import bot
from config import texts
from .state_manager import set_user_state, STATES, reset_user_state
from .main_menu import send_welcome

def show_scholarship_menu(message):
    """Muestra el menú de becas como texto"""
    menu_text = """🎓 **Becas disponibles**
    
Elige una opción:
1 - 💰 Becas Estudiantes
2 - 🔬 Becas Investigación
0 - 🔙 Volver al menú principal

Solo escribe el número (1, 2, 0)"""
    
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["SCHOLARSHIP_MENU"])

def handle_scholarship_option(message):
    """Maneja las opciones del menú de becas"""
    option = message.text.strip()
    
    responses = {
        "1": """💰 **Becas Estudiantes:**
        
- **Excelencia académica** - Para promedios superiores a 8.5
- **Situación económica** - Con estudio socioeconómico
- **Deportivas** - Para atletas destacados
- **Culturales** - Para artistas y músicos

*Postulaciones abiertas hasta el 30 de noviembre*""",
        
        "2": """🔬 **Becas Investigación:**
        
- **Proyectos de investigación** - Hasta $50,000 MXN
- **Maestría** - 100% colegiatura + manutención
- **Doctorado** - Beca completa + recursos
- **Pasantías** - En empresas asociadas

*Requisito: Título profesional*"""
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
    elif option == "0":
        reset_user_state(message.chat.id)
        send_welcome(message)
    else:
        bot.send_message(message.chat.id, 
                        "⚠️ Opción no válida. Elige:\n1 - Estudiantes\n2 - Investigación\n0 - Volver")