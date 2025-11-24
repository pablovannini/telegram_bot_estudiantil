import telebot
from config.telebot_instance import bot
from config import texts
from .state_manager import set_user_state, STATES, reset_user_state
from .main_menu import send_welcome

# ----------------------------------------------------------
# MENÚ PRINCIPAL DE CARRERAS
# ----------------------------------------------------------
def show_carreras_menu(message):
    """Muestra el menú de Carreras como texto."""
    menu_text = """📚 **Carreras**

Elige una opción:
1 - Departamento de Ciencias Jurídicas y Sociales
2 - Departamento de Ciencias de la Salud y el Deporte  
3 - Departamento de Economía, Producción e Innovación Tecnológica
0 - 🔙 Volver al menú principal
Consultas: estudiaenunpaz@unpaz.edu.ar

Solo escribe el número (1, 2, 3, 0)"""

    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["CARRERAS_MENU"])

# ----------------------------------------------------------
# SUBMENÚ DE CARRERAS - CIENCIAS JURÍDICAS Y SOCIALES
# ----------------------------------------------------------
def show_carreras_process_menu(message):
    """Muestra el submenú de los departamentos de carreras."""
    menu_text = """🏛️ **Departamento de Ciencias Jurídicas y Sociales**

Elige qué carrera quieres conocer:
1 - ⚖️ Abogacía
2 - ✒️ Lic. en Gestión Gubernamental  
3 - 👥 Lic. en Trabajo Social
0 - 🔙 Volver al menú de Carreras

Solo escribe el número (1, 2, 3, 0)"""

    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["CARRERAS_PROCESS_MENU"])

def handle_carreras_process_option(message):
    """Maneja las opciones del submenú de carreras."""
    option = message.text.strip()

    responses = {
        "1": """⚖️ **Abogacía**

• Descripción breve de la carrera.
• Plan de estudios, requisitos y salidas laborales.""",
        "2": """✒️ **Lic. en Gestión Gubernamental**

• Descripción breve de la carrera.
• Plan de estudios, requisitos y salidas laborales.""",
        "3": """👥 **Lic. en Trabajo Social**

• Descripción breve de la carrera.
• Plan de estudios, requisitos y salidas laborales."""
    }

    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        # Mostrar nuevamente el submenú después de la respuesta
        show_carreras_process_menu(message)
    elif option == "0":
        # Volver al menú de Carreras
        show_carreras_menu(message)
    else:
        bot.send_message(
            message.chat.id,
            "⚠️ Opción no válida. Elige un número del 1 al 3, o 0 para volver",
        )
        show_carreras_process_menu(message)

# ----------------------------------------------------------
# SUBMENÚ - DEPARTAMENTO DE ECONOMÍA, PRODUCCIÓN E INNOVACIÓN TECNOLÓGICA
# ----------------------------------------------------------
def show_tech_department_menu(message):
    """Muestra el submenú del Departamento de Economía, Producción e Innovación Tecnológica."""
    menu_text = """💼 **Departamento de Economía, Producción e Innovación Tecnológica**

Elige qué carrera quieres conocer:
1 - 📊 Lic. en Administración
2 - 🧬 Lic. en Biotecnología
3 - 🖥️ Lic. en Gestión de Tecnologías de la Información
4 - 🎬 Lic. en Producción y Gestión Audiovisual
5 - 🎮 Lic. en Producción y Desarrollo de Videojuegos
6 - 🏭 Tec. Universitaria en Tecnologías Industriales
7 - 🛒 Tec. Universitaria en Comercio Electrónico
8 - 🧠 Ingeniería en Informática
0 - 🔙 Volver al menú de Carreras

Solo escribe el número (1 al 8, o 0)"""

    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["TECH_DEPARTMENT_MENU"])

def handle_tech_department_option(message):
    """Maneja las opciones del departamento tecnológico."""
    option = message.text.strip()

    if option == "7":
        show_admin_menu(message)
    elif option == "0":
        show_carreras_menu(message)
    else:
        # Respuestas básicas para las otras carreras (puedes expandirlas)
        basic_responses = {
            "1": "📊 **Lic. en Administración**\n\nInformación sobre la carrera de Administración...",
            "2": "🧬 **Lic. en Biotecnología**\n\nInformación sobre la carrera de Biotecnología...",
            "3": "🖥️ **Lic. en Gestión de Tecnologías de la Información**\n\nInformación sobre la carrera...",
            "4": "🎬 **Lic. en Producción y Gestión Audiovisual**\n\nInformación sobre la carrera...",
            "5": "🎮 **Lic. en Producción y Desarrollo de Videojuegos**\n\nInformación sobre la carrera...",
            "6": "🏭 **Tec. Universitaria en Tecnologías Industriales**\n\nInformación sobre la carrera...",
            "8": "🧠 **Ingeniería en Informática**\n\nInformación sobre la carrera..."
        }
        
        if option in basic_responses:
            bot.send_message(message.chat.id, basic_responses[option], parse_mode="Markdown")
            show_tech_department_menu(message)
        else:
            bot.send_message(
                message.chat.id,
                "⚠️ Opción no válida. Elige un número del 1 al 8, o 0 para volver.",
            )
            show_tech_department_menu(message)

def show_admin_menu(message):
    """Muestra el menú de Comercio Electrónico."""
    menu_text = """🛒 **Tec. Universitaria en Comercio Electrónico**

Elige una opción:
1 - 🧭 Perfil profesional
2 - 📚 Plan de estudios
3 - 🏢 Salida laboral
0 - 🔙 Volver al menú anterior

Solo escribe el número (1, 2, 3, 0)"""

    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["ADMIN_MENU"])

def handle_admin_option(message):
    """Maneja las opciones del submenú de administración de carreras."""
    option = message.text.strip()

    responses = {
        "1": """🧭 **Perfil profesional**

La técnica en Comercio Electrónico podrá participar de toda la actividad relacionada con la presencia y la venta en línea en cualquier tipo de organización. Su formación le permitirá interactuar con los equipos de desarrollo, diseño y producción, así como gestionar sus propios proyectos. Podrá montar y administrar una tienda en línea, así como construir productos y servicios para diversos canales de venta.""",
        "2": """📚 **Plan de estudios**

• Primer año: Tecnología y Sociedad, Inglés I, Principios de Economía, etc.
• Segundo año: Investigación de mercado, Marco legal de negocios electrónicos, Gestión del conocimiento, etc.
• Tercer año: Calidad y Servicio al Cliente, Marketing digital, Taller de Práctica Integradora, etc.""",
        "3": """🏢 **Salida laboral**

El/la egresado/a de esta tecnicatura está preparado/a para desempeñarse en diversos entornos digitales, tanto en el sector privado como en emprendimientos propios. Algunas de sus principales salidas laborales incluyen: Gestión de tiendas online, marketing digital, consultoría en e‑commerce, etc."""
    }

    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_admin_menu(message)
    elif option == "0":
        # Volver al menú del departamento tecnológico
        show_tech_department_menu(message)
    else:
        bot.send_message(
            message.chat.id,
            "⚠️ Opción no válida. Elige 1, 2, 3 o 0 para volver.",
        )
        show_admin_menu(message)

# ----------------------------------------------------------
# MANEJADOR PRINCIPAL DE CARRERAS
# ----------------------------------------------------------
def handle_carreras_option(message):
    """Maneja las opciones del menú principal de carreras."""
    option = message.text.strip()
    
    if option == "1":
        show_carreras_process_menu(message)
    elif option == "2":
        # Aquí puedes agregar el menú para Ciencias de la Salud cuando lo implementes
        bot.send_message(message.chat.id, "🏥 **Departamento de Ciencias de la Salud y el Deporte**\n\nPróximamente...", parse_mode="Markdown")
        show_carreras_menu(message)
    elif option == "3":
        show_tech_department_menu(message)
    elif option == "0":
        reset_user_state(message.chat.id)
        send_welcome(message)
    else:
        bot.send_message(
            message.chat.id,
            "⚠️ Opción no válida. Elige 1, 2, 3 o 0 para volver al menú principal.",
        )
        show_carreras_menu(message)