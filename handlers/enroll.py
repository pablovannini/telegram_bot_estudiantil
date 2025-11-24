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
3 - Prueba para estudiantes del 28 de octubre
0 - 🔙 Volver al menú principal

Solo escribe el número (1, 2, 3, 0)"""
    
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["ENROLL_MENU"])

def show_enroll_process_menu(message):
    """Muestra el submenú del proceso de inscripción"""
    menu_text = """📄 **Proceso de Inscripción - Detalles**
    
Elige qué paso quieres conocer:
1 - 📝 Llenar formulario en línea
2 - 📑 Presentar documentación
3 - 👥 Entrevista (si aplica)
4 - ✉️ Esperar confirmación
0 - 🔙 Volver al menú de inscripción

Solo escribe el número (1, 2, 3, 4, 5, 0)"""
    
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["ENROLL_PROCESS_MENU"])

def handle_enroll_process_option(message):
    """Maneja las opciones del submenú de proceso de inscripción"""
    option = message.text.strip()
    
    responses = {
        "1": """📝 **Llenar formulario en línea:**
        
• Accede a nuestro portal estudiantil
• Completa todos los campos obligatorios
• Verifica que la información sea correcta
• Guarda tu número de solicitud

*Tiempo estimado: 15-20 minutos*
*Disponible 24/7*""",
        
        "2": """📑 **Presentar documentación:**
        
Documentos requeridos:
• Formulario de solicitud impreso
• DNI o documento de identidad (original y copia)
• Foto carnet 3x4 (2 unidades)
• Certificado de notas anteriores
• Comprobante de domicilio

*Entrega en ventanilla de admisión*
*Horario: Lunes a Viernes 8:00-15:00*""",
        
        "3": """👥 **Entrevista:**
        
• Solo para ciertos programas académicos
• Duración aproximada: 20-30 minutos
• Traer DNI original
• Puntualidad requerida

*Te notificaremos por email si requieres entrevista*
*Prepara tus preguntas*""",
        
        "4": """✉️ **Esperar confirmación:**
        
• Revisión de documentos: 3-5 días hábiles
• Notificación vía email y SMS
• Carta de aceptación incluida
• Plazo máximo: 10 días hábiles

*Verifica tu carpeta de spam*
*Contactarnos si no recibes respuesta*""",
        
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        # Mostrar nuevamente el menú después de la respuesta
        show_enroll_process_menu(message)
    elif option == "0":
        # Volver al menú de inscripción principal
        show_enroll_menu(message)
    else:
        bot.send_message(message.chat.id, 
                        "⚠️ Opción no válida. Elige un número del 1 al 5, o 0 para volver")
        show_enroll_process_menu(message)

def handle_enroll_option(message):
    """Maneja las opciones del menú de inscripción principal"""
    option = message.text.strip()
    
    responses = {
        "2": """📝 **Requisitos de inscripción:**
        
- **DNI** o documento de identidad (original y copia)
- **Foto carnet** 3x4 reciente (2 unidades)
- **Certificado de notas** anteriores
- **Formulario** completado y firmado
- **Comprobante** de domicilio actualizado

*Todos los documentos deben ser legibles y actualizados*
*Fotocopias nítidas y tamaño carta*"""
    }
    
    if option == "1":
        show_enroll_process_menu(message)
    elif option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_enroll_menu(message)
    elif option == "3":
        bot.send_message(message.chat.id, 
                        "📅 **Prueba para estudiantes - 28 de octubre**\n\n"
                        "• Lugar: Campus Central\n"
                        "• Hora: 9:00 AM\n"
                        "• Duración: 2 horas\n"
                        "• Traer: DNI y calculadora básica\n\n"
                        "*Llegar 30 minutos antes*", 
                        parse_mode="Markdown")
        show_enroll_menu(message)
    elif option == "0":
        reset_user_state(message.chat.id)
        send_welcome(message)
    else:
        bot.send_message(message.chat.id, 
                        "⚠️ Opción no válida. Elige:\n1 - Proceso\n2 - Requisitos\n3 - Prueba\n0 - Volver")
        show_enroll_menu(message)