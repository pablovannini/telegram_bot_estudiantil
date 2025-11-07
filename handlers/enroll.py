import telebot
from config.telebot_instance import bot
from config import texts
from .state_manager import set_user_state, STATES, reset_user_state
from .main_menu import send_welcome

def show_enroll_menu(message):
    """Muestra el menú de inscripción como texto"""
    menu_text = """📚 **Inscripción**
    
Elige una opción:
1 - 📄 Proceso de inscripción
2 - 📝 Requisitos
3- Prueba para estaduiantes del 28 de octubre
0 - 🔙 Volver al menú principal

Solo escribe el número (1, 2, 0)"""
    
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["ENROLL_MENU"])

def handle_enroll_option(message):
    """Maneja las opciones del menú de inscripción"""
    option = message.text.strip()
    
    responses = {
        "1": """📄 **Proceso de inscripción:**
        
1. **Llenar formulario** en línea
2. **Presentar documentación** requerida
3. **Entrevista** (si aplica)
4. **Esperar confirmación** por email

¿Necesitas más información sobre algún paso?""",
        
        "2": """📝 **Requisitos de inscripción:**
        
- **DNI** o documento de identidad
- **Foto carnet** reciente
- **Certificado de notas** anteriores
- **Formulario** completado
- **Comprobante** de domicilio

*Todos los documentos deben ser legibles y actualizados*"""
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
    elif option == "0":
        reset_user_state(message.chat.id)
        send_welcome(message)
    else:
        bot.send_message(message.chat.id, 
                        "⚠️ Opción no válida. Elige:\n1 - Proceso\n2 - Requisitos\n0 - Volver")