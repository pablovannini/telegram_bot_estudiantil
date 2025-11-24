import telebot
from config.telebot_instance import bot
from config import texts
from .state_manager import set_user_state, STATES, reset_user_state
from .main_menu import send_welcome

def show_apruebo_menu(message):
    """Muestra el menú de información sobre aprobación de materias"""
    menu_text = """📚 **Información sobre aprobación de materias**
    
Elige una opción:
1 - 📘 Tipos de aprobación de materias
2 - 📝 Condiciones y requisitos
3 - 🧪 Modalidad de exámenes finales
0 - 🔙 Volver al menú principal

Solo escribe el número (1, 2, 3, 0)"""
    
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["APRUEBO_MENU"])

def show_apruebo_process_menu(message):
    """Muestra el submenú de tipos de aprobación de materias"""
    menu_text = """📘 **Tipos de aprobación de materias**
    
Elige qué modalidad quieres conocer:
1 - 🟦 Regularidad
2 - 🟩 Promoción sin examen final
3 - 🟨 Promoción con examen integrador
4 - 🟧 Aprobación por equivalencias
0 - 🔙 Volver al menú anterior

Solo escribe el número (1, 2, 3, 4, 0)"""
    
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["APRUEBO_PROCESS_MENU"])

def handle_apruebo_process_option(message):
    """Maneja las opciones del submenú sobre tipos de aprobación"""
    option = message.text.strip()
    
    responses = {
        "1": """🟦 **Regularidad**
        
La regularidad se obtiene cumpliendo los siguientes criterios:
• Aprobación de parciales con nota mínima requerida por la cátedra.
• Cumplimiento de asistencia si la materia lo exige.
• La regularidad te habilita a rendir el **examen final** en los turnos oficiales.

*La duración de la regularidad depende del reglamento vigente de la UNPAZ.*""",

        "2": """🟩 **Promoción sin examen final**
        
• La materia se aprueba **sin rendir examen final**.  
• Requiere aprobar parciales y actividades con la nota mínima solicitada.  
• Puede incluir trabajos integradores o actividades evaluativas obligatorias.  
• Se considera aprobada al finalizar el cursado.

*No todas las materias ofrecen esta modalidad.*""",

        "3": """🟨 **Promoción con examen integrador**
        
• No requiere rendir final tradicional.  
• Incluye un **examen integrador** que reúne los contenidos principales.  
• El integrador puede ser oral o escrito según la cátedra.  
• Deben estar aprobadas todas las actividades previas.

*Disponible solo para ciertas asignaturas.*""",

        "4": """🟧 **Aprobación por equivalencias**
        
• Permite solicitar la equivalencia si cursaste una materia similar en otra institución.  
• Se analiza el programa, carga horaria y contenidos.  
• Debe presentarse la documentación en Secretaría Académica.  
• Cada caso se evalúa individualmente.

*Consultar plazos y requisitos actualizados en la UNPAZ.*"""
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_apruebo_process_menu(message)

    elif option == "0":
        show_apruebo_menu(message)

    else:
        bot.send_message(
            message.chat.id, 
            "⚠️ Opción no válida. Elige un número del 1 al 4, o 0 para volver"
        )
        show_apruebo_process_menu(message)

def handle_apruebo_option(message):
    """Maneja las opciones del menú principal sobre aprobación de materias"""
    option = message.text.strip()
    
    responses = {
        "2": """📝 **Condiciones y requisitos para aprobar materias**
        
• Aprobar parciales, integradores o actividades obligatorias según cada cátedra.  
• Cumplir con los requisitos de asistencia (si la materia los solicita).  
• Respetar las consignas y fechas del aula virtual.  
• Mantener la regularidad si la modalidad lo requiere.  

*La información puede variar entre materias, siempre consultar el aula virtual.*"""
    }
    
    if option == "1":
        show_apruebo_process_menu(message)

    elif option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_apruebo_menu(message)

    elif option == "3":
        bot.send_message(
            message.chat.id,
            "🧪 **Modalidad de exámenes finales**\n\n"
            "• Se rinden en los turnos oficiales definidos en el calendario académico.\n"
            "• Requiere tener la materia en condición **regular** (excepto si está promocionada).\n"
            "• Inscripción obligatoria mediante SIU Guaraní.\n"
            "• La modalidad (oral o escrita) depende de cada cátedra.\n"
            "• Los contenidos del final se informan en el aula virtual.\n\n"
            "*Presentarse con DNI y llegar con anticipación.*",
            parse_mode="Markdown"
        )
        show_apruebo_menu(message)

    elif option == "0":
        reset_user_state(message.chat.id)
        send_welcome(message)

    else:
        bot.send_message(
            message.chat.id,
            "⚠️ Opción no válida. Elige:\n1 - Tipos de aprobación\n2 - Requisitos\n3 - Exámenes finales\n0 - Volver"
        )
        show_apruebo_menu(message)
