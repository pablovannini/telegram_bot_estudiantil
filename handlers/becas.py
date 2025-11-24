import telebot
from config.telebot_instance import bot
from config import texts
from .state_manager import set_user_state, STATES, reset_user_state
from .main_menu import send_welcome

def show_becas_menu(message):
    """Muestra el menú de becas como texto"""
    menu_text = """🎓 **Becas UNPAZ**

Elige una opción:
1 - 📝 Proceso de inscripción a becas
2 - 📘 Información general del Departamento de Becas
3 - 🏫 Becas internas UNPAZ
4 - 🌐 Becas externas (Manuel Belgrano / Progresar)
5 - 💼 Pasantías educativas
6 - 📍 Contacto y horarios
0 - 🔙 Volver al menú principal

Solo escribe el número (1, 2, 3, 4, 5, 6, 0)."""
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["BECAS_MENU"])

def show_becas_proceso_menu(message):
    """Muestra el submenú del proceso de inscripción a becas"""
    menu_text = """📝 **Proceso de inscripción a becas**

Elige un paso:
1 - 🧾 Ingreso al SIU Guaraní
2 - 📝 Completar formulario / encuesta
3 - 💾 Finalizar y descargar comprobante
4 - 📅 Fechas de inscripción
0 - 🔙 Volver al menú de becas

 Solo escribe el número (1, 2, 3, 4, 0)."""
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["BECAS_PROCESO_MENU"])

def handle_becas_proceso_option(message):
    option = message.text.strip()

    responses = {
        "1": """🧾 **Ingreso al SIU Guaraní**

• Ingresá con tu usuario y contraseña.  
• Entrá a: **Reportes > Encuestas pendientes**.  
• Verificá que no falte ninguna información.

Este es el primer paso obligatorio para solicitar becas UNPAZ.""",

        "2": """📝 **Completar formulario / encuesta**

• Cargá tus datos personales, académicos y socioeconómicos.  
• Revisá con atención cada campo.  
• No cierres el navegador antes de guardar.

Este paso puede tomar entre 10 y 20 minutos.""",

        "3": """💾 **Finalizar y descargar comprobante**

• Hacé clic en **Terminar encuesta**.  
• Descargá el comprobante de inscripción.  
• Guardalo por si lo solicitan más adelante.

La inscripción NO se registra si no finalizás este paso.""",

        "4": """📅 **Fechas de inscripción**

📌 Convocatoria de Becas Internas UNPAZ 2026:  
**Del 17 al 24 de noviembre**, por SIU Guaraní.

Las fechas de becas externas dependen del Ministerio de Educación."""
    }

    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_becas_proceso_menu(message)
    elif option == "0":
        show_becas_menu(message)
    else:
        bot.send_message(message.chat.id, "⚠️ Opción no válida. Solo escribe el número (1, 2, 3, 4, 0).")
        show_becas_proceso_menu(message)

def handle_becas_option(message):
    option = message.text.strip()

    responses = {
        "2": """📘 **Información general del Departamento de Becas**

El Departamento de Becas y Pasantías gestiona:
• Becas internas UNPAZ  
• Asesoramiento para Becas Nacionales  
• Seguimiento de estudiantes becados  
• Articulación con el Ministerio de Educación  
• Pasantías educativas según la Ley 26.427""",

        "3": """🏫 **Becas internas UNPAZ**

Destinadas a estudiantes de pregrado y grado.  
Acompañan el acceso, la permanencia y el egreso académico.

📌 **Inscripción 2026:** del 17 al 24 de noviembre por SIU Guaraní.

Pasos:
1) Ingresá a SIU > Reportes / Encuestas pendientes  
2) Completá el formulario  
3) Finalizá y descargá comprobante

Podés consultar el reglamento en la web oficial.""",

        "4": """🌐 **Becas externas disponibles**

📌 **Beca Manuel Belgrano**  
• Para áreas estratégicas como informática, biotecnología y videojuegos.  
• Edades: 18–30 ingresantes / hasta 35 cursantes.  
• Ingreso familiar menor a 3 SMVM.  
• Inscripción desde la web nacional.  
• Resultados: abril (renovantes) y junio (ingresantes).

📌 **Beca Progresar 2025**  
• Acompañamiento económico para estudiantes.  
• Requiere usuario en *Mi Argentina*.  
• Carga de datos personales, académicos y CBU/CVU.  
• Edades: 17–25 ingresantes / hasta 30 avanzados.  
• Cumplir requisitos académicos, vacunación y certificaciones anuales.""",

        "5": """💼 **Pasantías educativas UNPAZ**

Gestionadas bajo la Ley 26.427.  
Dirigidas exclusivamente a estudiantes de la UNPAZ.

Incluyen:
• Convocatorias internas con perfiles específicos  
• Pasantías dentro de la Universidad o en empresas  
• Tareas formativas supervisadas  
• Acompañamiento del Departamento de Becas""",

        "6": """📍 **Contacto y horarios**

📧 Correo: becas@unpaz.edu.ar  
📍 Oficina: Bienestar Universitario – PB, oficina 14  
📅 Lunes a viernes  
🕒 10:00 a 17:00 hs

Podés acercarte sin turno."""
    }

    if option == "1":
        show_becas_proceso_menu(message)
    elif option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_becas_menu(message)
    elif option == "0":
        reset_user_state(message.chat.id)
        send_welcome(message)
    else:
        bot.send_message(message.chat.id, "⚠️ Opción no válida. Solo escribe el número (1, 2, 3, 4, 5, 6, 0).")
        show_becas_menu(message)
