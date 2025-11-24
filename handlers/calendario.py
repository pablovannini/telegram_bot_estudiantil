import telebot
from config.telebot_instance import bot
from config import texts
from .state_manager import set_user_state, STATES, reset_user_state
from .main_menu import send_welcome

def show_calendar_menu(message):
    """Muestra el menú del calendario académico"""
    menu_text = """📅 **Calendario Académico**
    
Elegí una opción:
1 - 📆 Fechas Clave del Año Académico
2 - 🗓️ Calendario por Mes
3 - 🏫 Períodos Académicos
4 - 📚 Mesas de Exámenes
5 - 📑 Inscripción y Trámites
6 - 📅 Feriados y Jornadas Institucionales
0 - 🔙 Volver al menú principal

Solo escribe el número (1, 2, 3, 4, 5, 6, 0)"""
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["CALENDAR_MENU"])

def show_calendar_submenu_fechas_clave(message):
    """Muestra el submenú de las 📆 Fechas Clave del Año Académico"""
    menu_text = """📆 **Fechas Clave del Año Académico - Detalles**
    
Elige qué paso quieres conocer:
1 - 📁 Receso Administrativo
2 - 📚 Primer Semestre
3 - ❄️ Receso de Invierno
4 - 🏫 Segundo Semestre
5 - 🌞 Materias de Verano 2026
0 - 🔙 Volver al menú de Fechas Clave del Año Académico

Solo escribe el número (1, 2, 3, 4, 5, 0)"""
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["CALENDAR_FECHAS_CLAVE"])

def show_calendar_submenu_meses(message):
    """Muestra el submenú del 🗓️ Calendario por Mes"""
    menu_text = """🗓️ **Calendario por Mes - Detalles**
    
Elige qué paso quieres conocer:
1 - 📅 Enero
2 - 📅 Febrero
3 - 📅 Marzo
4 - 📅 Abril
5 - 📅 Mayo
6 - 📅 Junio
7 - 📅 Julio
8 - 📅 Agosto
9 - 📅 Septiembre
10 - 📅 Octubre
11 - 📅 Noviembre
12 - 📅 Diciembre
0 - 🔙 Volver al menú de Calendario por Mes

Solo escribe el número (1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 0)"""
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["CALENDAR_MESES"])

def show_calendar_submenu_periodos(message):
    """Muestra el submenú de 🏫 Períodos Académicos"""
    menu_text = """🏫 **Períodos Académicos - Detalles**
    
Elige qué paso quieres conocer:
1 - 🎓 Curso de Ingreso Universitario (CIU)
2 - 👥 Curso para Mayores de 25 años
0 - 🔙 Volver al menú de Períodos Académicos

Solo escribe el número (1, 2, 0)"""
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["CALENDAR_PERIODOS"])

def show_calendar_submenu_mesas(message):
    """Muestra el submenú de 📚 Mesas de Exámenes"""
    menu_text = """📚 **Mesas de Exámenes - Detalles**
    
Elige qué paso quieres conocer:
1 - 📥 Inscripción a mesas examinadoras
2 - 📆 Llamado de mesas examinadoras
3 - 🔁 Examen integrador (Junio/Julio)
4 - 🔁 Examen integrador (Noviembre/Diciembre)
0 - 🔙 Volver al menú de Mesas de Exámenes

Solo escribí el número (1, 2, 3, 4, 0)"""
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["CALENDAR_MESAS"])

def show_calendar_submenu_insripción_trámites(message):
    """Muestra el submenú de 📑 Inscripción y Trámites"""
    menu_text = """📑 **Inscripción y Trámites - Detalles**
    
Elige qué paso quieres conocer:
1 - 📝 Inscripción a materias  
2 - ❌ Baja de materias  
3 - 🔄 Cambios de comisión  
4 - 📄 Equivalencias  
5 - 🔀 Cambio o simultaneidad de carrera  
6 - 📜 Solicitud de títulos  
7 - 👥 Renuncia de regularidad de materias  
0 - 🔙 Volver al menú de Inscripción y Trámites

Solo escribe el número (1, 2, 3, 4, 5, 6, 7, 0)"""
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["CALENDAR_INCRIPCIÓN_TRÁMITES"])

def show_calendar_submenu_feriados(message):
    """Muestra el submenú de 📅 Feriados y Jornadas Institucionales"""
    menu_text = """📅 **Feriados y Jornadas Institucionales - Detalles**
    
Elige qué paso quieres conocer:
1 - 🇦🇷 Feriados nacionales
2 - 🕊️ Días no laborables / conmemorativos
3 - 🏫 Jornadas institucionales UNPAZ
0 - 🔙 Volver al menú de Feriados y Jornadas Institucionales

Solo escribe el número (1, 2, 3, 0)"""
    bot.send_message(message.chat.id, menu_text, parse_mode="Markdown")
    set_user_state(message.chat.id, STATES["CALENDAR_FERIADOS"])

def handle_calendar_fechas_clave(message):
    """Maneja las opciones del submenú de 📆 Fechas Clave del Año Académico"""
    option = message.text.strip()
    
    responses = {
        "1": """📘 **Inicio del Ciclo Lectivo 2025**
        
• Inicio de clases del Ciclo Lectivo 2025: **17 de marzo**""",

        "2": """📝 **Inicio y Cierre de Cursadas**
        
• **Inicio de Primer Cuatrimestre:** 17 de marzo  
• **Fin de Primer Cuatrimestre:** 14 de junio  

• **Inicio de Segundo Cuatrimestre:** 11 de agosto  
• **Fin de Segundo Cuatrimestre:** 8 de noviembre""",

        "3": """📚 **Mesas de Exámenes (turnos)**
        
• **Turno Febrero–Marzo:** 17/02 al 01/03  
• **Turno Julio:** 14/07 al 26/07  
• **Turno Noviembre–Diciembre:** 17/11 al 06/12""",

        "4": """🗃️ **Cierres Administrativos Importantes**
        
• **Receso Administrativo:** 26/12/2024 al 31/01/2025  
• **Cierre de Actas Primer Cuatrimestre:** 21 de junio  
• **Cierre de Actas Segundo Cuatrimestre:** 15 de noviembre  
• **Cierre Final del Ciclo:** 13 de diciembre""",
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_calendar_submenu_fechas_clave(message)
    elif option == "0":
        show_calendar_menu(message)
    else:
        bot.send_message(message.chat.id, "⚠️ Opción no válida.", parse_mode="Markdown")
        show_calendar_submenu_fechas_clave(message)

def handle_calendar_meses(message):
    """Maneja las opciones del submenú de 🗓️ Calendario por Mes"""
    option = message.text.strip()

    responses = {
        "1": """🗓️ **Enero 2025**
        
• 01/01 – Año Nuevo (feriado)  
• 26/12/2024 al 31/01/2025 – Receso Administrativo""",

        "2": """🗓️ **Febrero 2025**
        
• 17/02 al 01/03 – Turno de Exámenes Febrero–Marzo  
• 17/02 – Inicio atención administrativa post-receso  
• 24/02 – Día del Trabajador Universitario (no laborable)""",

        "3": """🗓️ **Marzo 2025**
        
• 01/03 – Fin del Turno de Exámenes Febrero–Marzo  
• 17/03 – Inicio de clases (Primer Cuatrimestre)  
• 24/03 – Día Nacional de la Memoria (feriado)""",

        "4": """🗓️ **Abril 2025**
        
• 02/04 – Día del Veterano y Caídos en Malvinas (feriado)  
• 17/04 al 20/04 – Semana Santa (no lectivo)""",

        "5": """🗓️ **Mayo 2025**
        
• 01/05 – Día del Trabajador (feriado)  
• 25/05 – Revolución de Mayo (feriado)""",

        "6": """🗓️ **Junio 2025**
        
• 14/06 – Fin del Primer Cuatrimestre  
• 20/06 – Paso a la Inmortalidad de Belgrano (feriado)  
• 21/06 – Cierre de actas del Primer Cuatrimestre""",

        "7": """🗓️ **Julio 2025**
        
• 14/07 al 26/07 – Turno de Exámenes Julio  
• 20/07 al 26/07 – Receso de Invierno (sin clases)""",

        "8": """🗓️ **Agosto 2025**
        
• 11/08 – Inicio del Segundo Cuatrimestre  
• 17/08 – Paso a la Inmortalidad de San Martín (feriado)""",

        "9": """🗓️ **Septiembre 2025**
        
• (No hay eventos específicos en calendario oficial)""",

        "10": """🗓️ **Octubre 2025**
        
• 12/10 – Día del Respeto a la Diversidad Cultural (feriado)""",

        "11": """🗓️ **Noviembre 2025**
        
• 08/11 – Fin del Segundo Cuatrimestre  
• 15/11 – Cierre de actas del Segundo Cuatrimestre  
• 17/11 al 06/12 – Turno de Exámenes Noviembre–Diciembre""",

        "12": """🗓️ **Diciembre 2025**
        
• 06/12 – Fin del Turno de Exámenes Nov–Dic  
• 08/12 – Inmaculada Concepción (feriado)  
• 13/12 – Cierre final del ciclo académico  
• 25/12 – Navidad (feriado)  
• 26/12 – Inicio del Receso Administrativo""",
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_calendar_submenu_meses(message)
    elif option == "0":
        show_calendar_menu(message)
    else:
        bot.send_message(message.chat.id, "⚠️ Elegí un número válido.", parse_mode="Markdown")
        show_calendar_submenu_meses(message)

def handle_calendar_periodos(message):
    """Maneja las opciones del submenú de 🏫 Períodos Académicos"""
    option = message.text.strip()

    responses = {
        "1": """🎓 **Curso de Ingreso Universitario (CIU)**

• Desarrollo del CIU: **03 de febrero al 01 de marzo de 2025**  
• Esta instancia permite que aspirantes se familiaricen con la vida universitaria antes de iniciar la carrera regular.""",

        "2": """👥 **Curso para Mayores de 25 años**

• Preinscripción: **06 de mayo al 02 de junio de 2025**  
• Evaluación de solicitudes: **10 de junio al 07 de julio de 2025** 
• Inscripción: **12 al 30 de agosto de 2025** 
• Desarrollo del curso: **01 de septiembre al 06 de diciembre de 2025**""",
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_calendar_submenu_periodos(message)
    elif option == "0":
        show_calendar_menu(message)
    else:
        bot.send_message(message.chat.id, "⚠️ Opción no válida.", parse_mode="Markdown")
        show_calendar_submenu_periodos(message)

def handle_calendar_mesas(message):
    """Maneja las opciones del submenú de 📚 Mesas de Exámenes"""
    option = message.text.strip()

    responses = {
        "1": """📝 **Inscripción a Mesas de Examen**

**Turno Julio 2025**
• Inscripción: **8 y 9 de julio 2025**

**Turno Diciembre 2025**
• Inscripción: **10 y 11 de diciembre 2025**

**Turno Febrero 2026**
• Inscripción: **3 y 4 de febrero 2026**

Recordá:
• La inscripción es obligatoria  
• Podés consultar materias habilitadas en SIU Guaraní""",

        "2": """📚 **Llamado a Exámenes**

**Turno Julio 2025**
• Del **14 al 19 de julio 2025**

**Turno Diciembre 2025**
• Del **15 al 20 de diciembre 2025**

**Turno Febrero 2026**
• Del **9 al 14 de febrero 2026**

Recomendación:
• Revisá tu aula y fecha exacta en el SIU antes del examen""",

        "3": """🧾 **Examen Integrador**

**Integrador Junio / Julio 2025**
• Del **30 de junio al 5 de julio 2025**

**Integrador Noviembre / Diciembre 2025**
• Del **1 al 6 de diciembre 2025**

**Integrador Marzo 2026**
• Del **2 al 7 de marzo 2026**

Importante:
• Verificá requisitos de regularidad antes de presentarte""",

        "4": """🚫 **Renuncia de Regularidad**

Fechas habilitadas:

**Para mesas de Julio 2025**
• **8 y 9 de julio**  
• **22 y 23 de julio**

**Para mesas Febrero 2026**
• **22 y 23 de diciembre 2025**  
• **13 y 14 de febrero 2026**

Nota:
• La renuncia es voluntaria e irreversible  
• Se gestiona a través del SIU Guaraní""",
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_calendar_submenu_mesas(message)
    elif option == "0":
        show_calendar_menu(message)
    else:
        bot.send_message(message.chat.id, "⚠️ Opción no válida.", parse_mode="Markdown")
        show_calendar_submenu_mesas(message)

def handle_calendar_inscripción_trámites(message):
    """Maneja las opciones del submenú de 📑 Inscripción y Trámites"""
    option = message.text.strip()

    responses = {
        "1": """📝 **Inscripción a Materias**

**1º Cuatrimestre 2025**
• Estudiantes: **11 al 13 de febrero 2025**
• Ingresantes: **5 y 6 de marzo 2025**
• 2da inscripción (todos): **12 y 13 de marzo 2025**

**2º Cuatrimestre 2025**
• 1ra inscripción: **22 al 24 de julio 2025**
• 2da inscripción: **5 y 6 de agosto 2025**

**Materias de verano 2026**
• Inscripción: **19 al 22 de diciembre 2025**

Recordá:
• La inscripción se hace por SIU Guaraní""",

        "2": """❌ **Baja de Materias**

**1º Cuatrimestre 2025**
• **17 y 18 de marzo 2025**

**2º Cuatrimestre 2025**
• **11 y 12 de agosto 2025**

La baja se gestiona por SIU Guaraní y es irreversible.""",

        "3": """🔄 **Cambios de Comisión (por razones laborales)**

**1º Cuatrimestre 2025**
• **17 y 18 de marzo 2025**

**2º Cuatrimestre 2025**
• **11 y 12 de agosto 2025**

Requisitos:
• Documentación laboral respaldatoria  
• Solicitud mediante formulario y SIU Guaraní""",

        "4": """📄 **Solicitud de Equivalencias**

**Fechas habilitadas 2025**
• **7 al 18 de abril 2025**
• **6 al 31 de octubre 2025**

Recordá:
• Presentar programas legalizados  
• La respuesta puede demorar varias semanas""",

        "5": """🔀 **Cambio o Simultaneidad de Carrera**

**Fechas:**
• **29 de abril al 2 de mayo 2025**
• **22 y 23 de diciembre 2025**

Importante:
• No habilitado para: **Inglés** y **Medicina**  
• Profesorado de Inglés: evaluación diagnóstica en **febrero 2026**""",

        "6": """📜 **Solicitud de Títulos**

**Entrega de documentación**
• **25 de febrero al 7 de marzo 2025**
• **4 al 29 de agosto 2025**
• **1 al 19 de diciembre 2025**
• **24 de febrero al 13 de marzo 2026**

Recordá:
• Presentar DNI, formulario SIU y constancia de libre deuda""",

        "7": """🚫 **Renuncia de Regularidad**

**Para estudiantes inscriptos a mesas de Julio 2025**
• **8 y 9 de julio 2025**
• **22 y 23 de julio 2025**

**Para estudiantes inscriptos a mesas Febrero 2026**
• **22 y 23 de diciembre 2025**
• **13 y 14 de febrero 2026**

Nota:
• Tramite voluntario e irreversible  
• Gestión vía SIU Guaraní""",
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_calendar_submenu_insripción_trámites(message)
    elif option == "0":
        show_calendar_menu(message)
    else:
        bot.send_message(message.chat.id, "⚠️ Opción inválida.", parse_mode="Markdown")
        show_calendar_submenu_insripción_trámites(message)

def handle_calendar_feriados(message):
    """Maneja las opciones del submenú de 📅 Feriados y Jornadas Institucionales"""
    option = message.text.strip()

    responses = {
        "1": """🇦🇷 **Feriados Inamovibles**

• 01/01 – Año Nuevo  
• Carnaval: lunes y martes (según cronograma)  
• 24/03 – Día Nacional de la Memoria  
• 02/04, Jueves y Viernes Santo  
• 01/05 – Día del Trabajador  
• 25/05 – Revolución de Mayo  
• 20/06 – Paso a la Inmortalidad de Belgrano  
• 09/07 – Día de la Independencia  
• 08/12 – Inmaculada Concepción  
• 25/12 – Navidad""",

        "2": """📅 **Feriados Trasladables**

• 17/06 – Feriado trasladable  
• 17/08 – Feriado trasladable  
• 12/10 – Feriado trasladable  
• 20/11 – Feriado trasladable""",

        "3": """✈️ **Feriados con Fines Turísticos**

• 02/05  
• 15/08  
• 21/11""",

        "4": """🎓 **Feriados Académicos**

• 21/09 – Día del Estudiante""",

        "5": """🏛️ **Feriados Locales / Asuetos Gremiales**

• 20/10 – Día del Municipio José C. Paz  
• 27/06 – Día del Trabajador del Estado  
• 26/11 – Día del Trabajador No Docente Universitario""",
    }
    
    if option in responses:
        bot.send_message(message.chat.id, responses[option], parse_mode="Markdown")
        show_calendar_submenu_feriados(message)
    elif option == "0":
        show_calendar_menu(message)
    else:
        bot.send_message(message.chat.id, "⚠️ Opción inválida.", parse_mode="Markdown")
        show_calendar_submenu_feriados(message)

def handle_calendar_option(message):
    """Maneja las opciones del menú principal del calendario"""
    option = message.text.strip()
    
    if option == "1":
        show_calendar_submenu_fechas_clave(message)
    elif option == "2":
        show_calendar_submenu_meses(message)
    elif option == "3":
        show_calendar_submenu_periodos(message)
    elif option == "4":
        show_calendar_submenu_mesas(message)
    elif option == "5":
        show_calendar_submenu_insripción_trámites(message)
    elif option == "6":
        show_calendar_submenu_feriados(message)
    elif option == "0":
        reset_user_state(message.chat.id)
        send_welcome(message)
    else:
        bot.send_message(message.chat.id, 
                        "⚠️ Opción no válida. Elige un número del 1 al 6, o 0 para volver")
        show_calendar_menu(message)