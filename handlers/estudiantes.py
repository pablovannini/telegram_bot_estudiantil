import telebot
from config.telebot_instance import bot
from config import texts 
from .state_manager import set_user_state, STATES, reset_user_state
from .main_menu import send_welcome 

# --- MENÚ PRINCIPAL PARA ESTUDIANTES ---

def show_student_menu(message):
    """Muestra el menú principal de interacción enfocado en servicios para estudiantes."""
    menu_text = """📚 **Menú de Servicios al Estudiante**
    
¡Hola! Elige una opción para continuar con tus trámites:
1 - 📜 **Solicitar Certificados** (Constancias)
2 - 📅 **Próximas Fechas Importantes** (Exámenes/Eventos)
3 - 📝 **Requisitos de Trámites** (Pases, Equivalencias, Tesis)
0 - 🔙 Volver al inicio

Solo escribe el número (1, 2, 3, 0)"""
    
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["STUDENT_MENU"]) # Usando el estado coherente

# --- MENÚ DE CERTIFICADOS (Se mantiene) ---

def show_certificates_menu(message):
    """Muestra el submenú de solicitud de certificados/constancias."""
    menu_text = """📜 **Solicitud de Certificados - Mesa de Ayuda**
    
Elige el tipo de constancia que necesitas:
1 - 🧑‍🎓 Constancia de Alumno Regular
2 - 📝 Constancia de Examen (Rendidos o Inscritos)
3 - 🚫 Constancia de Eximición de Materias
0 - 🔙 Volver al Menú Principal

Solo escribe el número (1, 2, 3, 0)"""
    
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["CERTIFICATES_MENU"])

def handle_certificate_option(message):
    """Maneja las opciones del submenú de certificados."""
    option = message.text.strip()
    
    responses = {
        "1": """🧑‍🎓 **Constancia de Alumno Regular**
        
Para obtener tu constancia, debes:
1. Acceder al **Portal del Estudiante** (sección 'Trámites').
2. Seleccionar 'Solicitud de Constancia de Alumno Regular'.
3. La constancia se genera automáticamente en formato PDF.

*Si tienes deudas de matrícula, la constancia aparecerá con la leyenda 'Trámite en Suspenso'.*""",
        
        "2": """📝 **Constancia de Examen**
        
Esta constancia certifica la **inscripción** a un examen o los resultados de uno ya rendido.
1. Ingresa a la sección de **"Historial Académico"** en el Portal.
2. Puedes descargar el comprobante de **inscripción** o el **Analítico Parcial** para las notas.

*Si necesitas una constancia firmada/sellada, debes solicitarla en la **Oficina de Alumnado**.*""", # Mantengo 'inscripción' aquí porque es el término correcto para el trámite de examen.
        
        "3": """🚫 **Constancia de Eximición de Materias**
        
Esta constancia se emite después de que el Consejo Académico apruebe tu solicitud de equivalencia.
1. Revisa el estado de tu trámite en el **Sistema de Gestión de Trámites**.
2. Si está APROBADO, descarga el certificado en la sección **"Equivalencias"**.

*Este proceso puede tardar hasta 15 días hábiles desde la presentación de la documentación.*""",
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_certificates_menu(message)
    elif option == "0":
        show_student_menu(message)
    else:
        bot.send_message(message.chat.id, 
                        "⚠️ Opción no válida. Elige un número (1, 2, 3) o 0 para volver.", parse_mode="Markdown")
        show_certificates_menu(message)


# --- MANEJADOR PRINCIPAL ---

def handle_student_option(message):
    """Maneja las opciones del menú principal (Certificados, Fechas, Trámites)"""
    option = message.text.strip()
    
    responses = {
        # Opción 2: Fechas Importantes
        "2": """📅 **Próximas Fechas Importantes:**
        
- **Inscripción a Materias (1er Cuatrimestre):** Del 1 al 15 de febrero (vía Portal)
- **Examen Final Ordinario:** Hasta el 10 de diciembre
- **Presentación de Tesis/Trabajos Finales:** Plazo límite 15 de diciembre
- **Receso Académico:** 20 de diciembre al 3 de enero

*Consulta el calendario académico completo en la sección 'Mi Universidad' del portal.*""",
        
        # Opción 3: Requisitos de Trámites
        "3": """📝 **Requisitos de Trámites Comunes:**
        
- **Equivalencias (Internas/Externas):** Formulario, Programas de Materia sellados y Analítico.
- **Cambio de Plan/Carrera:** Solicitud firmada por Decano y no tener deudas.
- **Aprobación de Tesis:** Completar el 100% de créditos y tener el formato digital aprobado por tutor.

*Dirígete a la **Secretaría Académica** para obtener los formularios específicos.*"""
    }
    
    if option == "1":
        show_certificates_menu(message)
    elif option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_student_menu(message)
    elif option == "0":
        reset_user_state(message.chat.id)
        send_welcome(message)
    else:
        bot.send_message(message.chat.id, 
                        "⚠️ Opción no válida. Elige un número del 1 al 3, o 0 para volver.", parse_mode="Markdown")
        show_student_menu(message)