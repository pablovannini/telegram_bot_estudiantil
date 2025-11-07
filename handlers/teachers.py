import telebot
from config.telebot_instance import bot
from config import texts
from .state_manager import set_user_state, STATES, reset_user_state
from .main_menu import send_welcome

def show_teacher_menu(message):
    """Muestra el menú de docentes como texto"""
    menu_text = """👨‍🏫 **Información para docentes**
    
Elige una opción:
1 - 📚 Cursos disponibles
2 - 🛠️ Recursos
0 - 🔙 Volver al menú principal

Solo escribe el número (1, 2, 0)"""
    
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["TEACHER_MENU"])

def handle_teacher_option(message):
    """Maneja las opciones del menú de docentes"""
    option = message.text.strip()
    
    responses = {
        "1": """📚 **Cursos disponibles:**
        
- **Matemáticas Avanzadas** - Lunes y Miércoles 14:00-16:00
- **Programación Python** - Martes y Jueves 10:00-12:00  
- **Inteligencia Artificial** - Viernes 16:00-18:00
- **Base de Datos** - Sábados 09:00-11:00

*Todos los cursos incluyen material digital*""",
        
        "2": """🛠️ **Recursos para docentes:**
        
- **Plataforma virtual** con aulas interactivas
- **Material didáctico** actualizado
- **Capacitaciones** mensuales
- **Soporte técnico** 24/7
- **Biblioteca digital** con acceso ilimitado

¿Necesitas acceso a algún recurso específico?"""
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
    elif option == "0":
        reset_user_state(message.chat.id)
        send_welcome(message)
    else:
        bot.send_message(message.chat.id, 
                        "⚠️ Opción no válida. Elige:\n1 - Cursos\n2 - Recursos\n0 - Volver")