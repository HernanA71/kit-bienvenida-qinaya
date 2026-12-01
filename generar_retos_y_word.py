# -*- coding: utf-8 -*-
"""
Fuente única de verdad para el Módulo de Computación en la Nube — Qinaya.
Genera:
  1. retos_data.js  -> Datos estructurados para la página interactiva ficha_reto.html
  2. retos_word/*.docx -> 12 documentos Word individuales (Guía Docente + Ficha Estudiante por reto)
  3. Modulo_de_Computacion_en_la_Nube_Qinaya.docx -> Documento Word Maestro completo
"""

import os
import json
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

# ==============================================================================
# 1. CATÁLOGO MAESTRO DE LOS 12 RETOS (3 SESIONES + CIERRE)
# ==============================================================================

RETOS = [
    # --------------------------------------------------------------------------
    # SESIÓN 1
    # --------------------------------------------------------------------------
    {
        "id": "s1-r1",
        "sesion_num": 1,
        "sesion_id": "b1",
        "sesion_titulo": "Sesión 1: ¿Dónde vive hoy la computación?",
        "reto_num": "Reto 1",
        "titulo": "Detectives de la nube",
        "duracion": "25 min",
        "color_hex": "0284C7",
        "color_bg": "E0F2FE",
        "icono": "fa-magnifying-glass",
        "archivo_word": "retos_word/S1_Reto1_Detectives_de_la_Nube.docx",
        "resumen": "En grupos, los estudiantes listan las 10 aplicaciones que más usan en su vida diaria, apuestan cuáles funcionan sin internet y luego comprueban la realidad apagando el WiFi y los datos.",
        "pregunta_guia": "¿Cuántas de las aplicaciones que usas todos los días realmente viven dentro de tu celular?",
        "oficio_conectado": "Ingeniería de Nube y Soporte de Aplicaciones SaaS: entender qué corre en el dispositivo del usuario y qué depende de servidores remotos.",
        "diagrama_visual": {
            "titulo": "Ruta Didáctica del Reto: Experimento Offline vs. Online",
            "pasos": [
                {"num": "1", "icono": "fa-list-check", "titulo": "Listar 10 Apps", "detalle": "Redes, juegos, música, IA y mapas favoritos"},
                {"num": "2", "icono": "fa-dice", "titulo": "Hacer Apuestas", "detalle": "Predecir antes de probar: ¿vive sin WiFi?"},
                {"num": "3", "icono": "fa-plane-up", "titulo": "Modo Avión", "detalle": "Apagar WiFi y datos; probar una por una"},
                {"num": "4", "icono": "fa-trophy", "titulo": "Contar Aciertos", "detalle": "Descubrir cuántas dependen de la nube"}
            ]
        },
        "docente": {
            "proposito": "Que el estudiante descubra por experiencia propia —y no por una definición teórica— que casi toda la tecnología cotidiana funciona en servidores remotos y que el celular es solo una ventana.",
            "materiales": [
                "1 Ficha impresa 'Detectives de la nube' por grupo (o vista digital en pantalla).",
                "1 o 2 celulares por grupo con las aplicaciones habituales de los estudiantes (o tablero con 10 apps comunes si no se usan celulares).",
                "Esferos o lápices y un cronómetro visible para todo el salón."
            ],
            "preparacion": "Organiza el salón en grupos de 3 a 4 estudiantes. Escribe en el tablero el marcador de apuestas de los grupos para dar ambiente de competencia sana.",
            "paso_a_paso": [
                {"tiempo": "0 - 5 min", "momento": "Lanzamiento y reto", "accion_docente": "Pregunta: '¿Cuántos computadores usaste ayer?'. Explica que harán un experimento científico con las 10 apps que más usan.", "accion_estudiante": "Conforman grupos y eligen a un secretario para llenar la ficha."},
                {"tiempo": "5 - 12 min", "momento": "Lista y apuestas", "accion_docente": "Da la regla de oro: NO pueden probar todavía. Primero llenan las 10 apps y marcan su apuesta (Sí / No / Parcial) con tinta.", "accion_estudiante": "Debaten en grupo y predicen qué apps sobrevivirán sin conexión."},
                {"tiempo": "12 - 20 min", "momento": "Prueba en Modo Avión", "accion_docente": "Da la señal: '¡Todos en Modo Avión ahora!'. Recorre los grupos verificando que realmente apagaron WiFi y datos móviles.", "accion_estudiante": "Abren cada app una por una, anotan qué pasó realmente y marcan sus aciertos."},
                {"tiempo": "20 - 25 min", "momento": "Premiación y cierre", "accion_docente": "Pregunta qué grupo tuvo más aciertos y cuál app los sorprendió más (ej. Spotify, juegos, IA, Google Maps).", "accion_estudiante": "Comparten hallazgos y completan las preguntas de análisis de la ficha."}
            ],
            "plan_b": "Si en el colegio no está permitido sacar celulares, hazlo de forma colectiva en el tablero: el curso dicta sus 10 apps favoritas, cada grupo apuesta en la ficha y el docente hace la prueba en vivo con su propio celular proyectado o desconectando la red del PC docente.",
            "preguntas_cierre": [
                "¿Cuál aplicación pensaron que funcionaba sin internet y resultó depender de la nube?",
                "¿Qué pasa con el contenido guardado (descargas offline) frente a lo que necesita conexión en vivo?",
                "Si la mayoría de apps no corren en tu celular, ¿entonces dónde está realmente el 'cerebro'?"
            ],
            "que_evaluar": "Participación activa en la predicción, registro honesto de los resultados en la tabla y capacidad de explicar con sus palabras qué vive en local y qué vive en la nube."
        },
        "estudiante": {
            "mision": "¡Bienvenidos, detectives! Hoy vamos a desenmascarar un secreto: ¿tus aplicaciones favoritas realmente viven dentro de tu celular, o solo se asoman a una ventana hacia la nube? Sigue las reglas y descubre qué grupo conoce mejor su tecnología.",
            "reglas": [
                "Regla 1: Escriban las 10 aplicaciones que más usan ANTES de apagar el internet.",
                "Regla 2: Hagan su apuesta en grupo (Sí / No / Parcial) sin hacer trampa.",
                "Regla 3: Activen el MODO AVIÓN (sin WiFi ni datos) y prueben una por una.",
                "Regla 4: Sumen 1 punto por cada apuesta acertada. ¡Gana el grupo con mayor puntaje!"
            ],
            "bloques": [
                {
                    "tipo": "tabla",
                    "titulo": "1. Tabla de Investigación: Apuestas vs. Realidad (Modo Avión)",
                    "columnas": ["#", "Aplicación que usamos", "Nuestra apuesta sin internet (Sí / No / Parcial)", "Resultado real en Modo Avión (¿Qué pasó?)", "¿Acertamos? (✓ / ✗)"],
                    "filas": [
                        ["1", "Ej: TikTok / YouTube", "No", "Solo mostró pantalla de carga sin videos", "✓"],
                        ["2", "", "", "", ""],
                        ["3", "", "", "", ""],
                        ["4", "", "", "", ""],
                        ["5", "", "", "", ""],
                        ["6", "", "", "", ""],
                        ["7", "", "", "", ""],
                        ["8", "", "", "", ""],
                        ["9", "", "", "", ""],
                        ["10", "", "", "", ""]
                    ]
                },
                {
                    "tipo": "marcador",
                    "titulo": "2. Resultado Final del Equipo",
                    "campos": ["Total de apps que SÍ funcionaron sin internet: ___ / 10", "Total de apps que dependieron de la NUBE: ___ / 10", "Puntaje de apuestas acertadas del grupo: ___ / 10"]
                },
                {
                    "tipo": "preguntas",
                    "titulo": "3. Conclusiones de los Detectives",
                    "items": [
                        "¿Cuál aplicación nos sorprendió más al probarla en Modo Avión y por qué?",
                        "Si casi ninguna de estas apps funciona sola en el celular, ¿dónde está realmente el computador que hace el trabajo?",
                        "Escribe 2 ejemplos de tareas escolares que SÍ podemos hacer sin internet (en local) y 2 que necesitan la nube:"
                    ]
                }
            ]
        }
    },
    {
        "id": "s1-r2",
        "sesion_num": 1,
        "sesion_id": "b1",
        "sesion_titulo": "Sesión 1: ¿Dónde vive hoy la computación?",
        "reto_num": "Reto 2",
        "titulo": "El viaje de un clic",
        "duracion": "25 min",
        "color_hex": "0284C7",
        "color_bg": "E0F2FE",
        "icono": "fa-route",
        "archivo_word": "retos_word/S1_Reto2_El_Viaje_de_un_Clic.docx",
        "resumen": "Juego de roles en el salón: un estudiante es el celular, otro el router, otros la red y uno al fondo el centro de datos. Demuestra vivencialmente por qué el equipo local no necesita ser costoso.",
        "pregunta_guia": "¿Qué ocurre en milisegundos cada vez que presionas Enter o tocas la pantalla?",
        "oficio_conectado": "Administración de Redes y Centros de Datos: comprender arquitectura Cliente–Servidor, ancho de banda y latencia.",
        "diagrama_visual": {
            "titulo": "Cadena Humana de la Computación en la Nube",
            "pasos": [
                {"num": "1", "icono": "fa-mobile-screen", "titulo": "Usuario / PC Local", "detalle": "Envía la solicitud sin hacer el cálculo"},
                {"num": "2", "icono": "fa-wifi", "titulo": "Router del Colegio", "detalle": "Recibe el paquete y lo dirige hacia afuera"},
                {"num": "3", "icono": "fa-network-wired", "titulo": "La Red (Internet)", "detalle": "Transporta el mensaje de ida y vuelta"},
                {"num": "4", "icono": "fa-server", "titulo": "Centro de Datos", "detalle": "Resuelve la tarea pesada y devuelve respuesta"}
            ]
        },
        "docente": {
            "proposito": "Materializar de forma física y divertida la arquitectura Cliente–Servidor para que los estudiantes entiendan por qué un equipo sencillo (cliente ligero) puede ejecutar tareas pesadas si delega el cómputo al servidor.",
            "materiales": [
                "Tarjetas de papel con los roles escritos en grande: CELULAR/PC LOCAL, ROUTER, RED (3-4 estudiantes), CENTRO DE DATOS.",
                "Hojas en blanco o notas adhesivas para enviar las solicitudes ('paquetes de datos').",
                "Una calculadora o enciclopedia/hoja de respuestas SOLO en manos del estudiante 'Centro de Datos'.",
                "Cronómetro para medir la latencia humana de cada ronda."
            ],
            "preparacion": "Despeja un pasillo en el salón. Entrega al 'Centro de Datos' una hoja con respuestas rápidas y una calculadora; al 'PC Local' NO le des calculadora ni libro (solo lápiz y papel).",
            "paso_a_paso": [
                {"tiempo": "0 - 5 min", "momento": "Asignación de roles", "accion_docente": "Ubica la fila humana de extremo a extremo del salón: PC Local -> Router -> Red -> Centro de Datos. Explica que los mensajes solo pueden viajar mano a mano.", "accion_estudiante": "Asumen sus puestos con los letreros visibles y registran roles en su ficha."},
                {"tiempo": "5 - 12 min", "momento": "Ronda 1: Búsqueda rápida", "accion_docente": "Entrega al PC Local la pregunta: '¿Cuál es la capital de Mongolia?' (Respuesta para el Centro de Datos: Ulán Bator). Cronometra el viaje de ida y vuelta.", "accion_estudiante": "Pasan el papel en cadena hasta el Centro de Datos y reciben la respuesta."},
                {"tiempo": "12 - 19 min", "momento": "Ronda 2: Tarea pesada + Latencia", "accion_docente": "Pide resolver: '(4.872 × 395) + 18.450'. El PC Local NO tiene calculadora, así que delega la operación. Luego simula 'internet lento' haciendo que la Red camine en cámara lenta.", "accion_estudiante": "Observan que el PC Local no sudó ni necesitó potencia; pero si la Red falla o va lenta, todo el sistema se retrasa."},
                {"tiempo": "19 - 25 min", "momento": "Registro y reflexión", "accion_docente": "Pide a los grupos llenar la bitácora y dibujar el mapa de viaje en su ficha.", "accion_estudiante": "Completan la bitácora comparando Ronda 1, Ronda 2 y el efecto de la latencia."}
            ],
            "plan_b": "Si el salón es muy grande (35+ estudiantes), haz dos cadenas humanas compitiendo en paralelo (Red A con fibra óptica rápida vs. Red B con conexión congestionada) para visualizar el concepto de ancho de banda y latencia.",
            "preguntas_cierre": [
                "¿Necesitó el 'PC Local' tener la calculadora para obtener la respuesta correcta?",
                "¿Qué pasó cuando simulamos una red lenta o cortada? ¿De quién fue la culpa: del computador o de la conexión?",
                "¿Cómo se parece esto a un computador viejo con Qinaya Linux conectado al Computador Virtual?"
            ],
            "que_evaluar": "Comprensión clara de la diferencia entre el rol del cliente (enviar/mostrar) y el rol del servidor (procesar), y reconocimiento del papel de la conectividad."
        },
        "estudiante": {
            "mision": "Vamos a convertir el salón en Internet a escala humana. Cada vez que haces clic, tu petición viaja por varios equipos antes de volver a tu pantalla. Observa las dos rondas y registra lo que descubres como ingeniero de redes.",
            "reglas": [
                "El mensaje (papel) solo puede avanzar de mano en mano en el orden exacto de la red.",
                "El PC Local tiene prohibido hacer cálculos pesados: solo envía la solicitud y muestra el resultado.",
                "El Centro de Datos es el único que tiene el poder de cómputo (calculadora y datos)."
            ],
            "bloques": [
                {
                    "tipo": "tabla",
                    "titulo": "1. Mapa de Roles de Nuestra Red Humana",
                    "columnas": ["Rol en la cadena", "Nombre del estudiante", "¿Qué función cumplió en el viaje?"],
                    "filas": [
                        ["Usuario / PC Local", "", ""],
                        ["Router del Colegio", "", ""],
                        ["La Red (Internet)", "", ""],
                        ["Centro de Datos (Nube)", "", ""]
                    ]
                },
                {
                    "tipo": "tabla",
                    "titulo": "2. Bitácora de Rondas (Tiempos y Comportamiento)",
                    "columnas": ["Prueba", "Solicitud enviada", "Tiempo ida y vuelta", "¿Quién hizo el esfuerzo pesado?", "¿Qué pasó si la red se volvió lenta?"],
                    "filas": [
                        ["Ronda 1 (Consulta)", "¿Capital de Mongolia?", "____ seg", "", ""],
                        ["Ronda 2 (Cálculo pesado)", "(4.872 × 395) + 18.450", "____ seg", "", ""],
                        ["Ronda 3 (Red lenta)", "Simulación de latencia", "____ seg", "", ""]
                    ]
                },
                {
                    "tipo": "dibujo",
                    "titulo": "3. Esquema Gráfico: El Viaje de mi Clic",
                    "instruccion": "Dibuja con flechas el recorrido completo de una solicitud desde el computador del salón hasta el centro de datos y de regreso. Señala dónde ocurre la 'latencia'."
                },
                {
                    "tipo": "preguntas",
                    "titulo": "4. Resolución del Reto",
                    "items": [
                        "¿Por qué el 'PC Local' pudo entregar una respuesta compleja sin tener calculadora ni mucha potencia?",
                        "En la vida real, si el Computador Virtual se siente lento, ¿qué deberías revisar primero: la edad del PC o la red del colegio? Explica por qué:"
                    ]
                }
            ]
        }
    },
    {
        "id": "s1-r3",
        "sesion_num": 1,
        "sesion_id": "b1",
        "sesion_titulo": "Sesión 1: ¿Dónde vive hoy la computación?",
        "reto_num": "Reto 3",
        "titulo": "La carrera del abuelo",
        "duracion": "40 min",
        "color_hex": "0284C7",
        "color_bg": "E0F2FE",
        "icono": "fa-flag-checkered",
        "archivo_word": "retos_word/S1_Reto3_La_Carrera_del_Abuelo.docx",
        "resumen": "Competencia cronometrada lado a lado entre el computador más viejo revitalizado con Qinaya y el más nuevo del colegio. Los estudiantes apuestan, miden tiempos y arman la Tarjeta de Récords.",
        "pregunta_guia": "¿Un computador de hace 10 años puede empatarle o ganarle al más nuevo del colegio?",
        "oficio_conectado": "Benchmarking y Optimización de Sistemas: medir rendimiento real con datos en lugar de juzgar un equipo solo por su año de fabricación.",
        "diagrama_visual": {
            "titulo": "Pista de Pruebas: El Abuelo (Qinaya) vs. El PC Nuevo",
            "pasos": [
                {"num": "1", "icono": "fa-ticket", "titulo": "Apuesta Previa", "detalle": "Cada estudiante vota antes de encenderlos"},
                {"num": "2", "icono": "fa-power-off", "titulo": "Prueba 1: Arranque", "detalle": "Cronómetro desde el botón hasta el escritorio"},
                {"num": "3", "icono": "fa-globe", "titulo": "Prueba 2: Navegador", "detalle": "Velocidad de apertura de la capa local"},
                {"num": "4", "icono": "fa-cloud-bolt", "titulo": "Prueba 3: App Pesada", "detalle": "Suite ofimática o diseño en la nube"}
            ]
        },
        "docente": {
            "proposito": "Derribar con evidencia cronometrada el prejuicio de que 'equipo viejo = equipo inservible'. Mostrar las dos capas de Qinaya en acción: ligereza local + potencia virtual en la nube.",
            "materiales": [
                "1 Computador antiguo de la sala ya revitalizado con Qinaya Linux ('El Abuelo') con acceso al Computador Virtual.",
                "1 Computador moderno del colegio (o portátil del docente con Windows tradicional).",
                "2 Cronómetros (pueden ser en celulares de estudiantes designados como 'Jueces de Tiempo').",
                "Fichas impresas de la Tarjeta de Récords y cinta adhesiva para pegarla en la sala."
            ],
            "preparacion": "Ubica ambos equipos en la mesa frontal, completamente apagados y conectados a la misma red del colegio. Verifica previamente que las credenciales del Computador Virtual estén listas.",
            "paso_a_paso": [
                {"tiempo": "0 - 8 min", "momento": "Presentación de competidores y apuestas", "accion_docente": "Presenta las fichas técnicas de ambos equipos (año, RAM, procesador). Pide a cada estudiante escribir su apuesta secreta en la ficha antes de iniciar.", "accion_estudiante": "Anotan las características y justifican por qué creen que ganará uno u otro."},
                {"tiempo": "8 - 16 min", "momento": "Prueba 1: Arranque en frío", "accion_docente": "Cuenta '3, 2, 1, ¡ya!'. Dos voluntarios presionan el botón de encendido al mismo tiempo; otros dos cronometran hasta que el escritorio esté listo para usar.", "accion_estudiante": "Registran los segundos exactos en la tabla de récords."},
                {"tiempo": "16 - 24 min", "momento": "Prueba 2: Capa local (Navegador)", "accion_docente": "Cronometran cuánto tarda cada máquina en abrir el navegador y cargar una página educativa o contenido offline.", "accion_estudiante": "Anotan tiempos y observan si el equipo viejo se congela o responde ágil."},
                {"tiempo": "24 - 34 min", "momento": "Prueba 3: App pesada en la nube", "accion_docente": "En 'El Abuelo' abren el Launcher de Qinaya -> Computador Virtual y lanzan un documento complejo o app de diseño (LibreOffice / Canva / Tinkercad). Comparan fluidez.", "accion_estudiante": "Comprenden que en local gana por ser liviano, y en la nube rinde porque el cálculo pesado lo hace el servidor."},
                {"tiempo": "34 - 40 min", "momento": "Tarjeta de Récords y frase de cierre", "accion_docente": "Pide diligenciar la Tarjeta de Récords oficial (evidencia del portafolio) y completar la frase: 'La computación en la nube es como...'.", "accion_estudiante": "Completan la tarjeta y la pegan en el mural o junto al equipo."}
            ],
            "plan_b": "Si en la Sesión 1 todavía no tienes un equipo con Qinaya Linux instalado en el colegio, puedes usar una memoria USB en modo 'Live' con Qinaya Linux en un PC viejo de la sala, o mostrar los tiempos medidos en el Colegio Santa Librada mientras los estudiantes miden el PC actual de la sala.",
            "preguntas_cierre": [
                "¿Cuántos acertaron su apuesta inicial? ¿Por qué les sorprendió el resultado?",
                "¿Qué computador hizo realmente el trabajo pesado en la Prueba 3?",
                "¿Qué pasa si se cae el internet? (Reforzar la capa local: navegador, contenido offline, audífonos y robótica Arduino/Micro:bit siguen funcionando)."
            ],
            "que_evaluar": "Registro preciso de tiempos, comprensión de las dos capas (local vs. nube) y creatividad en la metáfora de cierre (evidencia obligatoria del portafolio)."
        },
        "estudiante": {
            "mision": "¡Bienvenidos a la pista de velocidad! Hoy enfrentaremos al computador más veterano de la sala ('El Abuelo' revitalizado con Qinaya) contra el equipo más moderno del colegio. Haz tu apuesta, mide los tiempos con rigor y arma la Tarjeta Oficial de Récords.",
            "reglas": [
                "Ambos computadores arrancan completamente apagados y en la misma red.",
                "No se vale cambiar la apuesta después de encender los equipos.",
                "Al terminar, recorta o guarda tu Tarjeta de Récords: ¡es la primera evidencia de tu Portafolio Técnico!"
            ],
            "bloques": [
                {
                    "tipo": "marcador",
                    "titulo": "1. Mi Apuesta Antes de la Carrera",
                    "campos": [
                        "Especificaciones del Abuelo (Año / RAM): ______________________",
                        "Especificaciones del PC Nuevo (Año / RAM): ___________________",
                        "Yo apuesto que gana:  [  ] El Abuelo con Qinaya    [  ] El PC Nuevo    [  ] Empate"
                    ]
                },
                {
                    "tipo": "tabla",
                    "titulo": "2. Tarjeta Oficial de Récords (Cronometraje)",
                    "columnas": ["Prueba cronometrada", "Tiempo: El Abuelo (Qinaya)", "Tiempo: PC Nuevo", "Ganador de la prueba", "Observaciones"],
                    "filas": [
                        ["1. Arranque hasta escritorio", "______ seg", "______ seg", "", ""],
                        ["2. Abrir navegador y cargar web", "______ seg", "______ seg", "", ""],
                        ["3. Abrir app pesada / PC Virtual", "______ seg", "______ seg", "", ""]
                    ]
                },
                {
                    "tipo": "preguntas",
                    "titulo": "3. Análisis del Resultado y Evidencia de Portafolio",
                    "items": [
                        "¿Por qué 'El Abuelo' logró ganar o empatar frente a un computador mucho más reciente?",
                        "Si mañana se cae el internet en el colegio, ¿qué actividades podríamos seguir haciendo en la capa local de Qinaya Linux?",
                        "EVIDENCIA DE PORTAFOLIO — Completa con tus propias palabras: 'La computación en la nube es como...'"
                    ]
                }
            ]
        }
    },

    # --------------------------------------------------------------------------
    # SESIÓN 2
    # --------------------------------------------------------------------------
    {
        "id": "s2-r1",
        "sesion_num": 2,
        "sesion_id": "b2",
        "sesion_titulo": "Sesión 2: Misión rescate",
        "reto_num": "Reto 1",
        "titulo": "Urgencias de computadores (Triage)",
        "duracion": "45 min",
        "color_hex": "EA580C",
        "color_bg": "FFF7ED",
        "icono": "fa-kit-medical",
        "archivo_word": "retos_word/S2_Reto1_Urgencias_de_Computadores_Triage.docx",
        "resumen": "La sala se convierte en urgencias médicas de hardware. Cada equipo examina tres 'pacientes' y aplica pensamiento crítico para clasificarlos en Verde, Amarillo o Rojo.",
        "pregunta_guia": "¿Cómo decide un técnico si un computador merece una segunda vida o si no es viable?",
        "oficio_conectado": "Soporte Técnico Nivel 1 y Reacondicionamiento: diagnosticar antes de actuar (la nube no rescata hardware dañado).",
        "diagrama_visual": {
            "titulo": "Semáforo de Triage Técnico (Regla del Piloto SED)",
            "pasos": [
                {"num": "1", "icono": "fa-stethoscope", "titulo": "Revisar Síntomas", "detalle": "Encendido, BIOS, CPU, RAM, disco y periféricos"},
                {"num": "V", "icono": "fa-circle-check", "titulo": "VERDE (Rescate)", "detalle": "2 núcleos, ≥1 GB RAM, ≥10 GB disco sano"},
                {"num": "A", "icono": "fa-screwdriver-wrench", "titulo": "AMARILLO (Club)", "detalle": "Falla reparable (RAM floja, cable, limpieza)"},
                {"num": "R", "icono": "fa-recycle", "titulo": "ROJO (Reciclaje)", "detalle": "Hardware muerto: donante de partes / e-waste"}
            ]
        },
        "docente": {
            "proposito": "Desarrollar pensamiento crítico técnico articulado con los Clubes Técnicos Escolares. Enseñar el aprendizaje honesto del piloto con la SED de Bogotá: la nube NO salva un computador con hardware roto.",
            "materiales": [
                "3 computadores 'pacientes' por grupo (o 3 estaciones rotativas en el salón): uno sano pero lento (Verde), uno con falla menor reparable como cable suelto o RAM mal encajada (Amarillo), y uno con daño grave de placa/pantalla/fuente (Rojo).",
                "Fichas impresas de Historias Clínicas (3 por grupo).",
                "Etiquetas o papeles de colores Verde, Amarillo y Rojo para marcar cada equipo."
            ],
            "preparacion": "Prepara los 3 escenarios antes de la clase (asegurando que ningún cable eléctrico represente riesgo). Si no tienes suficientes equipos dañados, prepara 3 tarjetas de 'Caso Clínico Real' basadas en el inventario de la bodega del colegio.",
            "paso_a_paso": [
                {"tiempo": "0 - 8 min", "momento": "Apertura del hospital", "accion_docente": "Explica las 3 categorías del triage técnico y los requisitos mínimos unificados de Qinaya (2 núcleos, 1 GB RAM, 10 GB disco, periféricos sanos).", "accion_estudiante": "Reciben sus 3 historias clínicas en blanco y forman brigadas de 2 o 3 técnicos."},
                {"tiempo": "8 - 30 min", "momento": "Inspección y diagnóstico", "accion_docente": "Supervisa que enciendan de forma segura, entren al BIOS/UEFI para leer especificaciones y prueben teclado, mouse, pantalla, audio y puerto de red.", "accion_estudiante": "Examinan los 3 pacientes, anotan síntomas y deciden su color de triage."},
                {"tiempo": "30 - 40 min", "momento": "Defensa clínica (1 min por grupo)", "accion_docente": "Cada brigada defiende su veredicto ante el salón en 60 segundos. Si dos grupos discrepan sobre un mismo equipo, modera el debate técnico.", "accion_estudiante": "Argumentan con datos (ej. 'Es Amarillo porque la RAM no hacía contacto, no porque la placa esté quemada')."},
                {"tiempo": "40 - 45 min", "momento": "Etiquetado final", "accion_docente": "Pegan la etiqueta Verde/Amarillo/Rojo en cada PC. Los Verdes pasan al Reto 3 (Pit Stop).", "accion_estudiante": "Organizan el censo de equipos rescatables para presentarlo al rector en la feria."}
            ],
            "plan_b": "Si solo cuentas con equipos funcionales en la sala, desconecta previamente (sin dañar) un cable de video o un teclado en una máquina para simular un caso Amarillo, y usa fichas de casos reales de la bodega para simular un caso Rojo.",
            "preguntas_cierre": [
                "¿Qué pasa si intentamos instalar la nube en un equipo que debería estar en Rojo?",
                "¿Por qué el trabajo del Club Técnico (hardware) y el de Qinaya (software + nube) se necesitan mutuamente?",
                "¿Qué hacemos con las piezas útiles de un equipo Rojo para practicar economía circular?"
            ],
            "que_evaluar": "Uso correcto de los criterios mínimos (2 núcleos / 1 GB RAM / 10 GB disco), argumentación técnica en el debate y registro completo de las 3 historias clínicas."
        },
        "estudiante": {
            "mision": "¡Turno en Urgencias de Computadores! La nube es poderosa, pero NO hace milagros con hardware dañado. Tu equipo médico-técnico debe examinar 3 'pacientes', llenar su historia clínica y defender su diagnóstico frente al salón.",
            "reglas": [
                "VERDE: Cumple mínimos (2 núcleos, ≥1 GB RAM, ≥10 GB disco sano y periféricos OK). ¡Apto para segunda vida con Qinaya!",
                "AMARILLO: Tiene una falla física reparable (cable suelto, RAM floja, polvo, ventilador). ¡Va al Club Técnico antes de instalar!",
                "ROJO: Daño grave o no cumple mínimos. ¡Donante de repuestos útiles y reciclaje responsable de e-waste!"
            ],
            "bloques": [
                {
                    "tipo": "tabla",
                    "titulo": "1. Historias Clínicas de los 3 Pacientes",
                    "columnas": ["Dato de evaluación", "Paciente #1", "Paciente #2", "Paciente #3"],
                    "filas": [
                        ["Marca / N.º Inventario", "", "", ""],
                        ["¿Enciende y da video?", "[ ] Sí   [ ] No", "[ ] Sí   [ ] No", "[ ] Sí   [ ] No"],
                        ["Procesador (¿2+ núcleos?)", "", "", ""],
                        ["Memoria RAM (¿≥1 GB?)", "", "", ""],
                        ["Disco (¿≥10 GB sin ruidos?)", "", "", ""],
                        ["Periféricos (Tecl/Mouse/Red)", "", "", ""],
                        ["Síntomas observados", "", "", ""],
                        ["VEREDICTO TRIAGE", "[ ] V  [ ] A  [ ] R", "[ ] V  [ ] A  [ ] R", "[ ] V  [ ] A  [ ] R"]
                    ]
                },
                {
                    "tipo": "preguntas",
                    "titulo": "2. Defensa del Diagnóstico (Guion de 1 Minuto)",
                    "items": [
                        "Paciente Verde elegido: ¿por qué garantizan que sí aguantará una segunda vida de hasta 2 años más?",
                        "Paciente Amarillo o Rojo: ¿qué reparación necesita o qué piezas útiles podríamos rescatar antes de reciclarlo?",
                        "¿Por qué diagnosticar mal un equipo hace perder tiempo en un trabajo real de soporte técnico?"
                    ]
                }
            ]
        }
    },
    {
        "id": "s2-r2",
        "sesion_num": 2,
        "sesion_id": "b2",
        "sesion_titulo": "Sesión 2: Misión rescate",
        "reto_num": "Reto 2",
        "titulo": "Lo que el disco recuerda",
        "duracion": "15 min",
        "color_hex": "EA580C",
        "color_bg": "FFF7ED",
        "icono": "fa-user-shield",
        "archivo_word": "retos_word/S2_Reto2_Lo_que_el_Disco_Recuerda.docx",
        "resumen": "Antes de formatear e instalar, los estudiantes reflexionan sobre los datos personales que quedan en un disco usado y por qué una instalación limpia es un acto de ética y protección de privacidad.",
        "pregunta_guia": "Si recibes un computador usado que perteneció a otra persona, ¿qué responsabilidad tienes con lo que quedó en su disco?",
        "oficio_conectado": "Ética Profesional en Soporte TI y Protección de Datos (Habeas Data): manejo responsable de información antes de reacondicionar un equipo.",
        "diagrama_visual": {
            "titulo": "Protocolo Ético Antes de Formatear",
            "pasos": [
                {"num": "1", "icono": "fa-hard-drive", "titulo": "Disco Heredado", "detalle": "Puede contener fotos, tareas o sesiones previas"},
                {"num": "2", "icono": "fa-eye-slash", "titulo": "No Curiosear", "detalle": "Respetar la privacidad del usuario anterior"},
                {"num": "3", "icono": "fa-eraser", "titulo": "Borrado Limpio", "detalle": "La instalación limpia protege los datos previos"},
                {"num": "4", "icono": "fa-handshake", "titulo": "Ética Técnica", "detalle": "Compromiso profesional del técnico escolar"}
            ]
        },
        "docente": {
            "proposito": "Introducir la primera conversación sobre protección de datos personales y ética técnica justo antes de formatear los discos en el Reto 3. Enseñar que borrar un disco de forma limpia no es 'destruir', sino proteger a quienes lo usaron antes.",
            "materiales": [
                "1 Ficha impresa 'Lo que el disco recuerda' por estudiante o pareja.",
                "Tablero y marcadores para lluvia de ideas rápida."
            ],
            "preparacion": "Asegúrate de confirmar con la coordinación del colegio que los equipos clasificados en Verde NO contienen información institucional pendiente de respaldo antes de pasar al Pit Stop.",
            "paso_a_paso": [
                {"tiempo": "0 - 4 min", "momento": "Pregunta detonadora", "accion_docente": "Sostén un disco duro (o señala un equipo) y pregunta: 'Este computador perteneció a otros estudiantes o docentes durante años. ¿Qué podría quedar guardado allá adentro?'", "accion_estudiante": "Hacen lluvia de ideas: fotos, claves en el navegador, tareas, archivos personales, historial."},
                {"tiempo": "4 - 10 min", "momento": "Dilemas del técnico", "accion_docente": "Pide a las parejas resolver los 3 dilemas éticos de la ficha (ej. encontrar una sesión de correo abierta o fotos familiares en un PC donado).", "accion_estudiante": "Discuten y marcan la conducta profesional correcta en cada caso."},
                {"tiempo": "10 - 15 min", "momento": "Compromiso de borrado seguro", "accion_docente": "Explica por qué la opción 'Borrar disco e instalar Qinaya Linux' protege la privacidad y entrega un equipo limpio. Firman el pacto ético.", "accion_estudiante": "Firman su Compromiso Ético de Técnico Escolar antes de tocar las USBs de instalación."}
            ],
            "plan_b": "Si el tiempo de la sesión está ajustado, realiza el debate de los 3 dilemas de forma oral con todo el curso en 8 minutos y cierra firmando el compromiso en la misma hoja.",
            "preguntas_cierre": [
                "¿Qué sentirías si donas tu celular o computador viejo y un desconocido revisa tus fotos o chats?",
                "¿Qué debe preguntar siempre un técnico al dueño de un equipo ANTES de formatear?"
            ],
            "que_evaluar": "Identificación de riesgos de privacidad en dispositivos reutilizados y postura ética frente al manejo de datos ajenos."
        },
        "estudiante": {
            "mision": "Antes de encender las herramientas del Pit Stop, todo buen técnico sigue un código ético. Un disco duro usado guarda recuerdos e información de otras personas. Resuelve estos dilemas y firma tu compromiso profesional.",
            "reglas": [
                "Piensa como un técnico profesional contratado por una empresa o colegio.",
                "Recuerda: el respeto por los datos personales de los demás es la base de la confianza en tecnología."
            ],
            "bloques": [
                {
                    "tipo": "preguntas",
                    "titulo": "1. Lluvia de Ideas: ¿Qué puede haber quedado en un disco usado?",
                    "items": [
                        "Escribe 4 tipos de información privada que suelen quedar olvidados en un computador viejo:"
                    ]
                },
                {
                    "tipo": "tabla",
                    "titulo": "2. Dilemas del Técnico Responsable",
                    "columnas": ["Situación en un equipo recibido para rescate", "¿Qué haría alguien sin ética?", "¿Qué hace un técnico profesional?"],
                    "filas": [
                        ["Al encender el PC, el navegador tiene abierto el correo o red social de un exalumno.", "", ""],
                        ["Hay una carpeta llamada 'Documentos importantes de Secretaría' en el escritorio.", "", ""],
                        ["Un compañero te pide copiar unas fotos personales que encontró antes de formatear.", "", ""]
                    ]
                },
                {
                    "tipo": "checklist",
                    "titulo": "3. Compromiso Ético Antes de la Instalación Limpia",
                    "items": [
                        "Verifiqué con el docente que no haya información institucional pendiente de respaldo en este equipo.",
                        "Me comprometo a NO revisar, copiar ni difundir archivos personales de usuarios anteriores.",
                        "Entiendo que una instalación limpia de Qinaya Linux protege la privacidad de quien usó la máquina antes.",
                        "Firma del Técnico Estudiante: ___________________________"
                    ]
                }
            ]
        }
    },
    {
        "id": "s2-r3",
        "sesion_num": 2,
        "sesion_id": "b2",
        "sesion_titulo": "Sesión 2: Misión rescate",
        "reto_num": "Reto 3",
        "titulo": "Pit stop (Instalación limpia)",
        "duracion": "60 min",
        "color_hex": "EA580C",
        "color_bg": "FFF7ED",
        "icono": "fa-wrench",
        "archivo_word": "retos_word/S2_Reto3_Pit_Stop_Instalacion.docx",
        "resumen": "Los equipos en Verde entran a 'boxes'. En parejas, usan la guía técnica como manual de mecánico para crear la USB con Rufus, ajustar BIOS e instalar Qinaya Linux. Solo cuenta si arranca bien, suena y conecta a red.",
        "pregunta_guia": "¿Puedes llevar un computador descartado desde la memoria USB hasta un sistema operativo funcionando en menos de una hora?",
        "oficio_conectado": "Técnico de Despliegue y Aprovisionamiento de Equipos: instalar sistemas operativos desde medios booteables y validar calidad antes de entregar (cultura CPE).",
        "diagrama_visual": {
            "titulo": "Los 4 Boxes del Pit Stop Qinaya",
            "pasos": [
                {"num": "1", "icono": "fa-plug", "titulo": "Box 1: Rufus USB", "detalle": "USB 8 GB+, ISO Qinaya, MBR o GPT"},
                {"num": "2", "icono": "fa-keyboard", "titulo": "Box 2: Boot / BIOS", "detalle": "F9/F12/Esc + Secure Boot desactivado"},
                {"num": "3", "icono": "fa-compact-disc", "titulo": "Box 3: Instalar", "detalle": "Español LatAm + Borrar disco e instalar"},
                {"num": "4", "icono": "fa-flag-checkered", "titulo": "Box 4: Control CPE", "detalle": "Arranque <40s + Audio + Red + Launcher"}
            ]
        },
        "docente": {
            "proposito": "Que el estudiante domine el procedimiento completo de instalación de un sistema operativo desde una memoria USB, siguiendo un estándar de calidad estricto ('rápido y bien', no a las carreras).",
            "materiales": [
                "Equipos clasificados en VERDE del Reto 1 (1 por pareja).",
                "Memorias USB de al menos 8 GB (1 por pareja, o 1 por cada 2 parejas rotando en el Box 1).",
                "Archivo oficial .ISO de Qinaya Linux y programa portable Rufus (descargados previamente en 1 o 2 equipos maestros).",
                "Audífonos de prueba, cable de red Ethernet o clave WiFi, y Tablero de Tiempos del Pit Stop.",
                "Ficha 'Manual de Boxes' (esta ficha) + Anexo A con teclas de arranque por marca."
            ],
            "preparacion": "Descarga y prueba la ISO de Qinaya Linux y Rufus el día anterior. Ten listas al menos 2 memorias USB ya flasheadas de respaldo por si alguna memoria de los estudiantes falla.",
            "paso_a_paso": [
                {"tiempo": "0 - 10 min", "momento": "Reglas del Pit Stop", "accion_docente": "Explica los 4 Boxes y la regla de oro de calidad: 'Una instalación NO cuenta hasta que el equipo arranca sin la USB, tiene sonido, conecta a internet y abre el Launcher'.", "accion_estudiante": "Revisan su Manual de Boxes y confirman la marca de su computador."},
                {"tiempo": "10 - 25 min", "momento": "Box 1 y Box 2 (USB + BIOS)", "accion_docente": "Guía la grabación con Rufus (MBR para BIOS clásico / GPT para UEFI) y apoya a las parejas que necesiten desactivar Secure Boot.", "accion_estudiante": "Crean la USB de arranque, identifican la tecla de Boot Menu y arrancan el instalador."},
                {"tiempo": "25 - 48 min", "momento": "Box 3 (Instalación en disco)", "accion_docente": "Verifica que elijan Español (Latinoamérica) y 'Borrar disco e instalar Qinaya Linux'. Mientras copia archivos, pregunta qué hace el instalador por dentro.", "accion_estudiante": "Ejecutan el instalador guiado y anotan cualquier mensaje o incidente en su bitácora."},
                {"tiempo": "48 - 60 min", "momento": "Box 4 (Pruebas de salida)", "accion_docente": "Actúa como 'Juez de Pista': verifica arranque sin USB (<40 s), audio, internet y acceso al Computador Virtual antes de registrar el tiempo en el tablero.", "accion_estudiante": "Retiran la USB, reinician, cronometran y superan las 4 pruebas de calidad."}
            ],
            "plan_b": "Si la grabación en Rufus tarda mucho por tener muchas parejas y pocos puertos USB rápidos, realiza el Box 1 en demostración con 2 parejas voluntarias y entrega USBs pre-grabadas al resto para que todos alcancen a vivir el BIOS y la instalación completa.",
            "preguntas_cierre": [
                "¿Cuál fue el obstáculo técnico más frecuente (BIOS, Secure Boot, MBR/GPT) y cómo lo resolvieron?",
                "¿Por qué en un trabajo real nunca se entrega un computador sin probar audio, red y arranque?"
            ],
            "que_evaluar": "Ejecución autónoma de los 4 Boxes, solución de incidencias de arranque y cumplimiento del 100% de las pruebas de salida (Cultura CPE: Crear, Probar, Entregar)."
        },
        "estudiante": {
            "mision": "¡Tu equipo Verde entra a Boxes! En pareja, serán los mecánicos encargados de darle una nueva vida a este computador instalando Qinaya Linux. Sigan cada Box en orden: en un Pit Stop real la velocidad solo vale si el equipo sale perfecto.",
            "reglas": [
                "Usa la tabla de teclas según la marca: HP (F9 o Esc+F9 / BIOS F10) • Lenovo (F12 / BIOS F1) • Dell (F12 / BIOS F2) • Asus/Acer/Clones (F8 o F12 / BIOS Supr o F2).",
                "Regla de oro del Pit Stop: la instalación SOLO cuenta cuando el juez (docente) verifica arranque sin USB, sonido, internet y Launcher."
            ],
            "bloques": [
                {
                    "tipo": "checklist",
                    "titulo": "1. Manual de Boxes (Marca cada paso completado)",
                    "items": [
                        "BOX 1 (Rufus): Conecté memoria USB ≥ 8 GB, seleccioné la ISO de Qinaya Linux y elegí esquema [ ] MBR (BIOS clásico) o [ ] GPT (UEFI). Grabación al 100%.",
                        "BOX 2 (Arranque): Identifiqué la marca del PC (____________), presioné la tecla de Boot Menu (______) y desactivé Secure Boot si fue necesario.",
                        "BOX 3 (Instalación): Elegí idioma Español (Latinoamérica), distribución de teclado y la opción 'Borrar disco e instalar Qinaya Linux'.",
                        "BOX 3B (Reinicio): Al terminar el 100%, retiré la memoria USB y presioné Enter para reiniciar.",
                        "BOX 4 (Control de Calidad): Medí arranque limpio (_____ seg), probé sonido con audífonos, conecté a internet y abrí el Launcher de Qinaya."
                    ]
                },
                {
                    "tipo": "tabla",
                    "titulo": "2. Bitácora de Boxes (Registro de Incidentes y Soluciones)",
                    "columnas": ["Box", "Hora inicio", "Hora fin", "¿Ocurrió algún problema o bloqueo?", "¿Cómo lo solucionamos?"],
                    "filas": [
                        ["Box 1: USB Rufus", "", "", "", ""],
                        ["Box 2: BIOS / Boot", "", "", "", ""],
                        ["Box 3: Instalación", "", "", "", ""],
                        ["Box 4: Pruebas CPE", "", "", "", ""]
                    ]
                },
                {
                    "tipo": "marcador",
                    "titulo": "3. Validación del Juez de Pista (Docente)",
                    "campos": [
                        "Tiempo total de Pit Stop: ________ minutos",
                        "Tiempo de arranque final medido: ________ segundos",
                        "Sello de aprobación (Firma Docente): _______________________"
                    ]
                }
            ]
        }
    },
    {
        "id": "s2-r4",
        "sesion_num": 2,
        "sesion_id": "b2",
        "sesion_titulo": "Sesión 2: Misión rescate",
        "reto_num": "Reto 4",
        "titulo": "Acta de adopción de equipo (Ficha QN-REV-01)",
        "duracion": "15 min",
        "color_hex": "EA580C",
        "color_bg": "FFF7ED",
        "icono": "fa-file-signature",
        "archivo_word": "retos_word/S2_Reto4_Acta_de_Adopcion.docx",
        "resumen": "Cada pareja bautiza la máquina que rescató y diligencia la Ficha QN-REV-01 como un acta de adopción con diagnóstico, tiempo de arranque y firma para pegarla en el chasis del equipo.",
        "pregunta_guia": "¿Cómo dejamos rastro profesional y sentido de pertenencia de nuestro trabajo ante todo el colegio?",
        "oficio_conectado": "Documentación Técnica e Inventario de Activos TI: toda intervención profesional se documenta con hoja de vida del equipo.",
        "diagrama_visual": {
            "titulo": "Ciclo del Acta de Adopción QN-REV-01",
            "pasos": [
                {"num": "1", "icono": "fa-tag", "titulo": "Bautizar el PC", "detalle": "Ponerle un nombre propio al equipo rescatado"},
                {"num": "2", "icono": "fa-clipboard-list", "titulo": "Registrar Datos", "detalle": "Triage, RAM, arranque, audio, red y nube"},
                {"num": "3", "icono": "fa-pen-nib", "titulo": "Firmar Acta", "detalle": "Respaldo de los técnicos y del docente"},
                {"num": "4", "icono": "fa-thumbtack", "titulo": "Pegar en Equipo", "detalle": "El colegio sabe quién le dio segunda vida"}
            ]
        },
        "docente": {
            "proposito": "Transformar un trámite técnico de inventario en un cierre emocional de orgullo y pertenencia: los estudiantes firman su obra, adoptan el equipo y preparan el insumo principal para la Feria de Segundas Vidas.",
            "materiales": [
                "1 copia impresa de la Ficha QN-REV-01 (Acta de Adopción) por equipo rescatado (ideal en cartulina o papel grueso).",
                "Cinta transparente o protector plástico para adherirla al costado del monitor o torre sin tapar rejillas de ventilación.",
                "Marcadores de colores."
            ],
            "preparacion": "Asegúrate de tomar una foto de cada pareja junto a su equipo y su Acta de Adopción para el portafolio en la nube y el informe al rector.",
            "paso_a_paso": [
                {"tiempo": "0 - 4 min", "momento": "Bautizo del equipo", "accion_docente": "Invita a cada pareja a ponerle un nombre memorable al equipo que revivieron (ej. 'Fénix 04', 'Abuelo Turbo', 'Santa Librada 1').", "accion_estudiante": "Acuerdan el nombre del computador y verifican sus datos técnicos finales."},
                {"tiempo": "4 - 11 min", "momento": "Diligenciamiento QN-REV-01", "accion_docente": "Verifica que cada casilla esté realmente comprobada antes de firmar el visto bueno docente.", "accion_estudiante": "Llenan la tabla oficial QN-REV-01 y firman como técnicos responsables."},
                {"tiempo": "11 - 15 min", "momento": "Instalación del acta y foto", "accion_docente": "Guía dónde pegar el acta sin obstruir ventilación. Pide tomar foto o guardar copia en el portafolio.", "accion_estudiante": "Pegan el acta en el chasis y cierran la Sesión 2 listos para la conversación final."}
            ],
            "plan_b": "Si no hay impresora ese día, los estudiantes pueden diligenciar el acta en la versión web interactiva, tomar captura o guardarla en PDF en su espacio de la nube y elaborar una etiqueta física en hoja de cuaderno decorada.",
            "preguntas_cierre": [
                "¿Qué cambia en el cuidado de una sala cuando los estudiantes saben exactamente quién rescató cada máquina?",
                "¿Cuántos equipos en total logramos devolverle hoy al colegio?"
            ],
            "que_evaluar": "Acta QN-REV-01 diligenciada al 100% con datos reales y verificables, y evidencia guardada para el portafolio."
        },
        "estudiante": {
            "mision": "¡Lo lograron! Esta máquina pasó de ser candidata a basura electrónica a una estación de trabajo viva y veloz. Bautícenla, completen su Acta Oficial de Adopción (QN-REV-01) y péguenla en el equipo con orgullo.",
            "reglas": [
                "Solo marquen [ ✓ ] en los elementos que realmente probaron.",
                "Pega el acta en un lugar visible del costado del chasis o base del monitor (¡nunca sobre las rejillas de ventilación!)."
            ],
            "bloques": [
                {
                    "tipo": "tabla",
                    "titulo": "FICHA QN-REV-01 — ACTA DE ADOPCIÓN DE EQUIPO RESCATADO",
                    "columnas": ["Elemento verificado", "Registro técnico del equipo", "Verificado"],
                    "filas": [
                        ["Nombre del equipo rescatado", "", "[  ]"],
                        ["Número y ubicación en la sala", "N.º ______   Ubicación: ______________", "[  ]"],
                        ["Edad aproximada / Marca", "", "[  ]"],
                        ["Diagnóstico de Triage (Reto 1)", "[  ] Verde     [  ] Amarillo (reparado)", "[  ]"],
                        ["Procesador y Memoria RAM", "Núcleos: ___  | RAM: [ ]1GB [ ]2GB [ ]4GB+", "[  ] Reconocida"],
                        ["Instalación de Qinaya Linux", "Memoria USB creada con Rufus", "[  ] Exitosa"],
                        ["Tiempo de arranque medido", "________ segundos", "[  ] Menos de 40 s"],
                        ["Sonido y conectividad de red", "Audio: [ ]Sí  | Red: [ ]WiFi [ ]Cable", "[  ] Operativo"],
                        ["Computador Virtual (Nube)", "Sesión iniciada desde el Launcher Qinaya", "[  ] Conectado"]
                    ]
                },
                {
                    "tipo": "marcador",
                    "titulo": "Firmas de Adopción y Respaldo Técnico",
                    "campos": [
                        "Técnicos que lo rescataron: ______________________ y ______________________",
                        "Firma del Docente: ______________________________   Fecha: ____/____/2026",
                        "Mensaje para futuros usuarios de este PC: ___________________________________"
                    ]
                }
            ]
        }
    },

    # --------------------------------------------------------------------------
    # SESIÓN 3
    # --------------------------------------------------------------------------
    {
        "id": "s3-r1",
        "sesion_num": 3,
        "sesion_id": "b3",
        "sesion_titulo": "Sesión 3: Trabajar en la nube con criterio",
        "reto_num": "Reto 1",
        "titulo": "Teléfono roto vs. nube",
        "duracion": "35 min",
        "color_hex": "16A34A",
        "color_bg": "F0FDF4",
        "icono": "fa-users-line",
        "archivo_word": "retos_word/S3_Reto1_Telefono_Roto_vs_Nube.docx",
        "resumen": "Dos equipos escriben un cuento corto de 6 párrafos: el Equipo A por turnos pasándose una memoria USB y el Equipo B todos al tiempo en un documento compartido en la nube. La diferencia se ve sola.",
        "pregunta_guia": "¿Por qué los equipos modernos abandonaron las memorias USB para trabajar en grupo?",
        "oficio_conectado": "Trabajo Colaborativo Remoto y Control de Versiones: competencia esencial en universidades y empresas modernas.",
        "diagrama_visual": {
            "titulo": "Duelo de Productividad: Método USB vs. Documento en la Nube",
            "pasos": [
                {"num": "A", "icono": "fa-hard-drive", "titulo": "Equipo A (USB)", "detalle": "1 a la vez: guardar, expulsar, caminar, abrir..."},
                {"num": "B", "icono": "fa-cloud", "titulo": "Equipo B (Nube)", "detalle": "Todos editan en vivo en el mismo documento"},
                {"num": "3", "icono": "fa-stopwatch", "titulo": "Cronómetro", "detalle": "Medir tiempo total, versiones y coherencia"},
                {"num": "4", "icono": "fa-scale-balanced", "titulo": "Comparación", "detalle": "Analizar tiempo perdido y riesgos de copia"}
            ]
        },
        "docente": {
            "proposito": "Demostrar mediante una competencia divertida las ventajas concretas de la edición colaborativa en la nube (velocidad, cero versiones duplicadas, trabajo simultáneo) frente al flujo tradicional con USB.",
            "materiales": [
                "1 memoria USB vacía para cada Equipo A ('A la antigua').",
                "Acceso al Computador Virtual de Qinaya con un documento compartido listo para cada Equipo B ('En la nube').",
                "1 Ficha de observación y duelo por equipo + cronómetro en pantalla."
            ],
            "preparacion": "Divide el salón en grupos de 6 estudiantes (o subgrupos de 3): la mitad serán Equipos A (USB) y la otra mitad Equipos B (Nube). Define el tema del cuento (ej. 'El día en que los computadores viejos salvaron el colegio').",
            "paso_a_paso": [
                {"tiempo": "0 - 5 min", "momento": "Reglas del duelo literario", "accion_docente": "Asigna roles y tema: un cuento coherente de 6 párrafos (1 por integrante). Explica que gana el primer equipo en entregar un cuento completo y con sentido.", "accion_estudiante": "Se organizan en sus estaciones (A con USB física, B en el documento compartido)."},
                {"tiempo": "5 - 23 min", "momento": "Redacción en competencia", "accion_docente": "Inicia el cronómetro. Observa y anota en voz alta los cuellos de botella del Equipo A (tiempos muertos esperando la USB, archivos 'cuento_v2_final.docx') frente al dinamismo del Equipo B.", "accion_estudiante": "Equipo A escribe por turnos pasando la USB; Equipo B redacta y coordina en vivo en la nube."},
                {"tiempo": "23 - 30 min", "momento": "Lectura y medición", "accion_docente": "Detiene el reloj al terminar ambos grupos. Pide leer brevemente el resultado y completar la tabla comparativa.", "accion_estudiante": "Comparan tiempo total, número de archivos creados y coherencia del cuento."},
                {"tiempo": "30 - 35 min", "momento": "Síntesis", "accion_docente": "Anuncia que este cuento se usará luego en el Reto 4 ('Entrega sin USB').", "accion_estudiante": "Guardan su cuento en la nube y completan la reflexión de la ficha."}
            ],
            "plan_b": "Si la conectividad limita la edición simultánea de muchos usuarios en una misma hoja, usa 2 o 3 estaciones de demostración frente al grupo mientras los demás llevan la bitácora de tiempos y actúan como jurados de coherencia.",
            "preguntas_cierre": [
                "¿Qué estaban haciendo los 5 compañeros del Equipo A mientras uno escribía?",
                "¿Qué pasó con los nombres de archivo cuando se pasaron la USB de computador en computador?",
                "¿Qué reglas de respeto necesita un equipo cuando todos editan al mismo tiempo en la nube?"
            ],
            "que_evaluar": "Participación colaborativa, identificación clara de los cuellos de botella del trabajo aislado y registro completo de métricas en la ficha."
        },
        "estudiante": {
            "mision": "¡Duelo de velocidad creativa! Dos formas de trabajar se enfrentan escribiendo un cuento de 6 párrafos sobre un mismo tema: el método tradicional con memoria USB frente al trabajo colaborativo en tiempo real en la nube.",
            "reglas": [
                "El cuento debe tener exactamente 6 párrafos (uno escrito por cada integrante o 2 si son grupos de 3) y debe tener sentido completo.",
                "Equipo A (USB): Solo puede escribir una persona a la vez; debe guardar, retirar la USB y entregársela al siguiente.",
                "Equipo B (Nube): Todos ingresan al documento compartido y construyen el cuento al mismo tiempo."
            ],
            "bloques": [
                {
                    "tipo": "marcador",
                    "titulo": "1. Datos de Nuestro Equipo",
                    "campos": [
                        "Modalidad asignada:  [  ] Equipo A (USB por turnos)    [  ] Equipo B (Documento en la Nube)",
                        "Título de nuestro cuento: _________________________________________________"
                    ]
                },
                {
                    "tipo": "tabla",
                    "titulo": "2. Marcador Comparativo del Salón",
                    "columnas": ["Indicador", "Equipo A (Método USB)", "Equipo B (En la Nube)", "¿Qué observamos?"],
                    "filas": [
                        ["Tiempo total en terminar", "______ min", "______ min", ""],
                        ["Cantidad de archivos/versiones", "", "", ""],
                        ["Tiempo que otros esperaron sin hacer nada", "", "", ""],
                        ["¿Se perdió algún texto o hubo conflictos?", "[ ] Sí  [ ] No", "[ ] Sí  [ ] No", ""],
                        ["Coherencia del cuento (1 a 5)", "___ / 5", "___ / 5", ""]
                    ]
                },
                {
                    "tipo": "preguntas",
                    "titulo": "3. Lecciones de Trabajo en Equipo",
                    "items": [
                        "¿Cuál fue la mayor ventaja y el mayor reto de trabajar todos al mismo tiempo en un documento en la nube?",
                        "Escribe 2 'normas de etiqueta digital' que un equipo debe acordar para no borrarse el trabajo entre sí al editar en vivo:"
                    ]
                }
            ]
        }
    },
    {
        "id": "s3-r2",
        "sesion_num": 3,
        "sesion_id": "b3",
        "sesion_titulo": "Sesión 3: Trabajar en la nube con criterio",
        "reto_num": "Reto 2",
        "titulo": "La USB sospechosa",
        "duracion": "25 min",
        "color_hex": "16A34A",
        "color_bg": "F0FDF4",
        "icono": "fa-bug-slash",
        "archivo_word": "retos_word/S3_Reto2_La_USB_Sospechosa.docx",
        "resumen": "Experimento controlado con una USB con archivos señuelo (.exe / .vbs) en Qinaya Linux, seguido de un giro con un mensaje falso de phishing: el sistema protege de malware de Windows, pero el criterio humano es irremplazable.",
        "pregunta_guia": "¿Basta con tener un buen sistema operativo para estar 100% seguro en internet?",
        "oficio_conectado": "Fundamentos de Ciberseguridad: diferenciar seguridad técnica del sistema operativo frente a ingeniería social (el factor humano).",
        "diagrama_visual": {
            "titulo": "Las Dos Caras de la Ciberseguridad Escolar",
            "pasos": [
                {"num": "1", "icono": "fa-plug", "titulo": "USB Señuelo", "detalle": "Archivos inofensivos llamados .exe y .vbs"},
                {"num": "2", "icono": "fa-shield-halved", "titulo": "Efecto Qinaya Linux", "detalle": "No se ejecutan: fueron hechos para Windows"},
                {"num": "3", "icono": "fa-fish", "titulo": "El Giro: Phishing", "detalle": "Mensaje falso pide tu clave por un premio"},
                {"num": "4", "icono": "fa-brain", "titulo": "Defensa Real", "detalle": "Sistema robusto + Criterio humano alerta"}
            ]
        },
        "docente": {
            "proposito": "Enseñar seguridad digital con rigor y honestidad (sin promesas falsas de 'inmunidad total'): mostrar por qué el malware típico de Windows no afecta a Qinaya Linux, pero demostrar que el engaño humano sigue activo en cualquier sistema.",
            "materiales": [
                "1 memoria USB de demostración preparada por el docente con 3 archivos de texto vacíos e INOFENSIVOS renombrados como señuelos: 'tarea_final.exe', 'fotos_fiesta.vbs' y 'Acceso_Directo_USB.lnk'.",
                "1 aviso impreso o proyectado de phishing escolar (ej. '¡Felicitaciones! Tu correo ganó una recarga/premio. Ingresa tu correo y contraseña aquí en menos de 10 minutos').",
                "Fichas del estudiante 'La USB sospechosa'."
            ],
            "preparacion": "IMPORTANTE: Usa únicamente archivos señuelo creados por ti (archivos .txt vacíos a los que les cambias la extensión a .exe o .vbs); NUNCA lleves malware real a la sala.",
            "paso_a_paso": [
                {"tiempo": "0 - 5 min", "momento": "El misterio de la USB", "accion_docente": "Muestra la memoria USB y cuenta que alguien la dejó olvidada en la sala. Pregunta qué pasaría si la conectaran en una sala tradicional con Windows.", "accion_estudiante": "Comparten anécdotas de virus de accesos directos y carpetas ocultas en USBs."},
                {"tiempo": "5 - 13 min", "momento": "Prueba controlada en Qinaya Linux", "accion_docente": "Conecta la USB señuelo en un PC con Qinaya Linux. Pide a un voluntario hacer doble clic sobre 'tarea_final.exe' y 'fotos_fiesta.vbs' y observar.", "accion_estudiante": "Comprueban que NO se ejecutan como programas: fueron escritos para la arquitectura de Windows."},
                {"tiempo": "13 - 20 min", "momento": "El giro dramático (Phishing)", "accion_docente": "Pregunta: '¿Entonces ya somos invencibles?'. Proyecta el mensaje falso pidiendo la contraseña del correo para reclamar un premio. Pregunta si Qinaya Linux puede impedir que alguien escriba su propia clave ahí.", "accion_estudiante": "Descubren el punto clave: la ingeniería social engaña a la persona, sin importar si usa Linux, Windows, Mac o celular."},
                {"tiempo": "20 - 25 min", "momento": "Registro en la ficha", "accion_docente": "Recalca la conclusión rigurosa: Qinaya Linux reduce drásticamente el malware de USBs, pero la seguridad final siempre depende de nuestras decisiones.", "accion_estudiante": "Completan la tabla de análisis y la frase de cierre en su ficha."}
            ],
            "plan_b": "Si no trajiste la USB señuelo preparada, crea en vivo en 30 segundos un archivo vacío llamado 'premio_gratis.exe' en el escritorio de Qinaya Linux e intenta abrirlo frente a todos para observar la reacción del sistema.",
            "preguntas_cierre": [
                "¿Por qué los archivos .exe y .vbs de una USB infectada no corren en Qinaya Linux?",
                "¿Por qué un buen analista de ciberseguridad jamás promete que un sistema es '100% libre de riesgos'?",
                "¿Qué te hace más vulnerable: un archivo raro en una USB o un mensaje urgente que te pide tu contraseña?"
            ],
            "que_evaluar": "Capacidad de distinguir entre vulnerabilidad técnica del sistema operativo y vulnerabilidad humana (ingeniería social)."
        },
        "estudiante": {
            "mision": "Hoy eres analista de ciberseguridad en laboratorio. Vamos a poner a prueba dos amenazas muy diferentes: una memoria USB con archivos sospechosos de Windows y un mensaje engañoso de internet. ¡Descubre hasta dónde llega la protección del sistema y dónde empieza tu criterio!",
            "reglas": [
                "Este experimento usa archivos señuelo inofensivos preparados por el docente.",
                "Registra con exactitud lo que observas en pantalla antes de sacar conclusiones."
            ],
            "bloques": [
                {
                    "tipo": "tabla",
                    "titulo": "1. Laboratorio de Observación: Amenaza Técnica vs. Engaño Humano",
                    "columnas": ["Experimento observado", "¿Qué pasó en Qinaya Linux?", "¿Por qué ocurrió eso?", "¿Quién nos protegió (Sistema o Persona)?"],
                    "filas": [
                        ["A. Archivo 'tarea_final.exe' en USB", "", "", ""],
                        ["B. Script 'fotos_fiesta.vbs' en USB", "", "", ""],
                        ["C. Mensaje falso pidiendo mi contraseña por un premio", "", "", ""]
                    ]
                },
                {
                    "tipo": "preguntas",
                    "titulo": "2. Análisis de Ciberseguridad",
                    "items": [
                        "¿Por qué en una sala con Qinaya Linux se reducen drásticamente los daños por virus de memorias USB?",
                        "¿Por qué un mensaje de phishing (suplantación) funciona igual en Windows, Linux, Android o iPhone?",
                        "Completa la regla de oro del analista: 'El sistema operativo me protege de ______________________, pero solo mi criterio me protege de ______________________.'"
                    ]
                }
            ]
        }
    },
    {
        "id": "s3-r3",
        "sesion_num": 3,
        "sesion_id": "b3",
        "sesion_titulo": "Sesión 3: Trabajar en la nube con criterio",
        "reto_num": "Reto 3",
        "titulo": "Cazadores de engaños",
        "duracion": "20 min",
        "color_hex": "16A34A",
        "color_bg": "F0FDF4",
        "icono": "fa-user-secret",
        "archivo_word": "retos_word/S3_Reto3_Cazadores_de_Enganos.docx",
        "resumen": "En parejas, los estudiantes analizan 10 mensajes realistas (correos, WhatsApp, SMS y avisos escolares), detectan cuáles son legítimos y cuáles son engaños, y crean un consejo de seguridad para la sala.",
        "pregunta_guia": "¿Puedes identificar las pistas ocultas que delatan un mensaje fraudulento antes de hacer clic?",
        "oficio_conectado": "Analista SOC / Concientización en Ciberseguridad: detectar ingeniería social, phishing, smishing y suplantación de identidad.",
        "diagrama_visual": {
            "titulo": "Radar de 4 Pistas para Cazar un Engaño",
            "pasos": [
                {"num": "1", "icono": "fa-at", "titulo": "Remitente Raro", "detalle": "Dominios falsos (ej. soporte-colegio@gmail.com)"},
                {"num": "2", "icono": "fa-clock", "titulo": "Urgencia Extrema", "detalle": "'¡Bloquearemos tu cuenta en 15 minutos!'"},
                {"num": "3", "icono": "fa-link", "titulo": "Enlace Sospechoso", "detalle": "URLs acortadas o con letras cambiadas"},
                {"num": "4", "icono": "fa-key", "titulo": "Pide Datos / Clave", "detalle": "Ninguna entidad seria pide contraseñas por chat"}
            ]
        },
        "docente": {
            "proposito": "Entrenar el ojo crítico de los estudiantes con 10 casos realistas del contexto colombiano y escolar, y dejar en la sala consejos de seguridad creados por ellos mismos (evidencia del portafolio).",
            "materiales": [
                "1 Ficha impresa 'Cazadores de engaños' por pareja (ya incluye los 10 mensajes listos para clasificar).",
                "Resaltadores o esferos para subrayar las pistas sospechosas.",
                "Tiras de cartulina o la zona recortable de la ficha para pegar los consejos junto a los monitores."
            ],
            "preparacion": "CLAVE DE RESPUESTAS PARA EL DOCENTE (¡No mostrar antes del reto!): Legítimos = #3, #6, #9. Engaños (Phishing/Smishing/Estafa) = #1, #2, #4, #5, #7, #8, #10.",
            "paso_a_paso": [
                {"tiempo": "0 - 3 min", "momento": "Las 4 pistas del cazador", "accion_docente": "Explica brevemente las 4 señales de alerta: remitente extraño, urgencia exagerada, premios imposibles/enlaces raros y solicitud de contraseñas o dinero.", "accion_estudiante": "Escuchan las reglas y forman parejas de cazadores."},
                {"tiempo": "3 - 13 min", "momento": "Cacería de los 10 mensajes", "accion_docente": "Da 10 minutos exactos para clasificar los 10 mensajes de la ficha y anotar la pista clave en cada uno.", "accion_estudiante": "Leen cada mensaje, marcan Legítimo o Engaño y subrayan la señal que lo delata."},
                {"tiempo": "13 - 17 min", "momento": "Verificación y puntaje", "accion_docente": "Lee la clave de respuestas en voz alta (#3, #6 y #9 son legítimos; los demás son engaños) y debate los casos que casi engañan a la mayoría.", "accion_estudiante": "Califican sus aciertos (sobre 10) y celebran a la pareja ganadora."},
                {"tiempo": "17 - 20 min", "momento": "Consejo para la sala", "accion_docente": "Pide escribir su consejo de seguridad en una sola línea clara y directa para pegarlo junto a los computadores.", "accion_estudiante": "Redactan su consejo de ciberseguridad (evidencia para el portafolio y la feria)."}
            ],
            "plan_b": "Si quieren hacerlo aún más dinámico, lee los 10 mensajes en voz alta y haz que el salón levante tarjeta verde (Legítimo) o roja (Engaño) en 10 segundos antes de anotarlo en su ficha.",
            "preguntas_cierre": [
                "¿Cuál de los 10 mensajes casi los engaña? ¿Qué truco emocional usó (miedo, codicia, curiosidad o prisa)?",
                "¿Qué harías si recibes el mensaje #10 en el grupo de WhatsApp de tu curso?"
            ],
            "que_evaluar": "Precisión en la identificación de pistas (no solo adivinar), participación en la discusión y claridad del consejo final."
        },
        "estudiante": {
            "mision": "¡Alerta en la red! Han llegado 10 mensajes a estudiantes y familias del colegio: algunos son reales y otros son trampas de estafadores. En pareja, clasifiquen cada uno, descubran las pistas que los delatan y ganen el título de Cazadores de Engaños.",
            "reglas": [
                "Revisen con lupa: ¿Quién envía? ¿Genera miedo o prisa? ¿Promete algo demasiado bueno? ¿Pide claves, códigos o dinero?",
                "Gana la pareja con mayor número de aciertos sobre 10."
            ],
            "bloques": [
                {
                    "tipo": "tabla",
                    "titulo": "1. Los 10 Mensajes a Investigar (Marca Legítimo o Engaño y la Pista)",
                    "columnas": ["#", "Mensaje recibido", "Clasificación", "¿Qué pista lo delata o lo confirma?"],
                    "filas": [
                        ["1", "Correo de 'soporte-colegio2026@gmail.com': 'URGENTE: Envía tu contraseña hoy o perderás tus notas.'", "[ ] Legítimo\n[ ] Engaño", ""],
                        ["2", "WhatsApp número desconocido: '¡Ganaste un iPhone 16 por recargar! Entra a bit.ly/premio-ya y pon tu tarjeta.'", "[ ] Legítimo\n[ ] Engaño", ""],
                        ["3", "Correo institucional de Coordinación: 'Recordamos que mañana viernes la entrega de boletines es a las 7:00 a.m. en el auditorio.' (Sin enlaces ni claves).", "[ ] Legítimo\n[ ] Engaño", ""],
                        ["4", "SMS: 'Servientrega: Su paquete está retenido por dirección incompleta. Pague $4.800 aquí: servi-pagos.xyz'", "[ ] Legítimo\n[ ] Engaño", ""],
                        ["5", "DM de Instagram: 'Hola, te ofrecen trabajo desde casa dando likes a videos. Gana $180.000 diarios, escribe a este Telegram.'", "[ ] Legítimo\n[ ] Engaño", ""],
                        ["6", "Aviso en plataforma del profesor: 'Suban el cuento colaborativo en la carpeta del Computador Virtual antes del martes.'", "[ ] Legítimo\n[ ] Engaño", ""],
                        ["7", "WhatsApp de un supuesto amigo: 'Oye, te llegó un código de 6 dígitos por SMS por error, pásamelo rápido porfa.'", "[ ] Legítimo\n[ ] Engaño", ""],
                        ["8", "Ventana emergente en página gratis: '¡ALERTA! Tu equipo tiene 14 virus. Haz clic AQUÍ para descargar limpiador gratis.'", "[ ] Legítimo\n[ ] Engaño", ""],
                        ["9", "Notificación oficial de tu correo después de que TÚ cambiaste tu clave: 'Se actualizó tu contraseña hoy. Si fuiste tú, ignora este mensaje.'", "[ ] Legítimo\n[ ] Engaño", ""],
                        ["10", "Enlace en grupo escolar: '¡Mira el video vergonzoso que subieron de ti! Inicia sesión con tu correo aquí para verlo.'", "[ ] Legítimo\n[ ] Engaño", ""]
                    ]
                },
                {
                    "tipo": "marcador",
                    "titulo": "2. Puntaje y Consejo de Seguridad para la Sala (Evidencia de Portafolio)",
                    "campos": [
                        "Aciertos de nuestra pareja: ______ / 10",
                        "NUESTRO CONSEJO EN 1 LÍNEA (para pegar junto al monitor): ____________________________________________________________________"
                    ]
                }
            ]
        }
    },
    {
        "id": "s3-r4",
        "sesion_num": 3,
        "sesion_id": "b3",
        "sesion_titulo": "Sesión 3: Trabajar en la nube con criterio",
        "reto_num": "Reto 4",
        "titulo": "Entrega sin USB",
        "duracion": "15 min",
        "color_hex": "16A34A",
        "color_bg": "F0FDF4",
        "icono": "fa-cloud-arrow-up",
        "archivo_word": "retos_word/S3_Reto4_Entrega_sin_USB.docx",
        "resumen": "Cada estudiante entrega el cuento del Reto 1 usando el almacenamiento institucional del Computador Virtual de Qinaya, cuida sus datos personales y comprueba que al cerrar sesión el equipo local queda limpio.",
        "pregunta_guia": "¿Cómo entrego mis trabajos sin depender de memorias USB y cuidando mi privacidad en un equipo compartido?",
        "oficio_conectado": "Gestión Documental en la Nube y Cumplimiento de Privacidad: proteger archivos institucionales y sesiones en estaciones compartidas.",
        "diagrama_visual": {
            "titulo": "Protocolo de Entrega Segura y Salida Limpia",
            "pasos": [
                {"num": "1", "icono": "fa-file-shield", "titulo": "Revisar Datos", "detalle": "No exponer teléfonos, direcciones ni datos sensibles"},
                {"num": "2", "icono": "fa-cloud-arrow-up", "titulo": "Guardar en Qinaya", "detalle": "Almacenamiento institucional del PC Virtual"},
                {"num": "3", "icono": "fa-right-from-bracket", "titulo": "Cerrar Sesión", "detalle": "Desconectar usuario al terminar la clase"},
                {"num": "4", "icono": "fa-check-double", "titulo": "Equipo Limpio", "detalle": "El PC local queda listo para el siguiente curso"}
            ]
        },
        "docente": {
            "proposito": "Consolidar el hábito de guardar y entregar en el almacenamiento seguro del Computador Virtual de Qinaya (protagonista institucional que protege los datos personales de menores), cerrando siempre sesión en equipos compartidos.",
            "materiales": [
                "Computadores revitalizados con Qinaya Linux y acceso al Computador Virtual.",
                "Cuento colaborativo creado en el Reto 1.",
                "Ficha de verificación 'Entrega sin USB' (esta ficha)."
            ],
            "preparacion": "Define previamente la carpeta de entrega institucional dentro del entorno del Computador Virtual de Qinaya. (Si por necesidad pedagógica usas una herramienta externa como Solicitud de Archivos de Dropbox o Wormhole, verifica antes la política de tratamiento de datos personales del colegio y evita que los menores creen cuentas personales).",
            "paso_a_paso": [
                {"tiempo": "0 - 3 min", "momento": "Regla de privacidad escolar", "accion_docente": "Explica por qué la primera opción de entrega es el espacio institucional del Computador Virtual de Qinaya: los datos de menores quedan protegidos bajo control educativo y sin abrir cuentas comerciales.", "accion_estudiante": "Verifican que su cuento tenga los nombres del equipo y no incluya datos privados innecesarios (teléfonos, direcciones)."},
                {"tiempo": "3 - 10 min", "momento": "Entrega en la nube", "accion_docente": "Indica la ruta exacta de entrega dentro del Computador Virtual y confirma en tiempo real que van llegando los trabajos.", "accion_estudiante": "Nombran correctamente su archivo (ej. 'Grado9_Equipo2_Cuento.odt') y lo guardan en la carpeta institucional."},
                {"tiempo": "10 - 15 min", "momento": "Prueba de salida limpia", "accion_docente": "Pide cerrar sesión completamente y revisar el escritorio local de Qinaya Linux para demostrar que no quedó nada olvidado ni expuesto para el siguiente turno.", "accion_estudiante": "Cierran sesión, verifican que el PC físico quedó limpio y firman su autoevaluación de ciudadanía digital."}
            ],
            "plan_b": "Si se cae la red en los últimos 15 minutos, guarda temporalmente el archivo en una carpeta designada de respaldo en la capa local y muéstrales cómo sincronizarlo al volver la conexión, reforzando la diferencia entre local y nube.",
            "preguntas_cierre": [
                "¿Qué ventaja tiene que tu trabajo siga a tu usuario en la nube y no se quede atrapado en el PC #14?",
                "¿Por qué es peligroso levantarse de un computador compartido sin cerrar sesión?",
                "¿Qué cuidados debemos tener antes de subir un documento a servicios gratuitos externos?"
            ],
            "que_evaluar": "Entrega efectiva en el repositorio institucional, nomenclatura ordenada del archivo y cierre correcto de sesión."
        },
        "estudiante": {
            "mision": "¡Adiós al 'profe, se me quedó la USB en la casa'! En este reto entregarás tu cuento colaborativo directamente en la nube institucional de Qinaya, verificando la privacidad de tus datos y dejando el equipo listo para el siguiente compañero.",
            "reglas": [
                "Prioridad institucional: guardamos primero en el espacio del Computador Virtual de Qinaya para proteger los datos de todos.",
                "Nombra tu archivo de forma profesional: Grado_Grupo_Cuento (sin espacios raros ni 'final_final_este_si')."
            ],
            "bloques": [
                {
                    "tipo": "checklist",
                    "titulo": "1. Protocolo de Entrega Segura y Salida Limpia",
                    "items": [
                        "Revisé que nuestro cuento NO incluye datos personales sensibles (dirección de casa, teléfono personal, fotos privadas).",
                        "Nombré el archivo con formato ordenado: ________________________________________",
                        "Subí / guardé el cuento en el espacio de almacenamiento institucional del Computador Virtual de Qinaya.",
                        "El docente confirmó la recepción del archivo sin usar ninguna memoria USB.",
                        "Cerré completamente mi sesión en el Computador Virtual y en el navegador.",
                        "Verifiqué que el equipo físico local quedó limpio y sin cuentas abiertas para el siguiente estudiante."
                    ]
                },
                {
                    "tipo": "preguntas",
                    "titulo": "2. Semáforo de Ciudadanía Digital",
                    "items": [
                        "Si tu trabajo vive en la nube institucional, ¿quién más puede verlo y cómo proteges tu contraseña?",
                        "¿Qué debes revisar antes de subir una tarea o foto de menores de edad a una plataforma gratuita externa?"
                    ]
                }
            ]
        }
    },

    # --------------------------------------------------------------------------
    # CIERRE: FERIA DE SEGUNDAS VIDAS
    # --------------------------------------------------------------------------
    {
        "id": "cierre-feria",
        "sesion_num": 4,
        "sesion_id": "b4",
        "sesion_titulo": "Cierre: Feria de segundas vidas",
        "reto_num": "Cierre y Portafolio",
        "titulo": "Feria de segundas vidas y Certificación",
        "duracion": "60 min",
        "color_hex": "7C3AED",
        "color_bg": "F5F3FF",
        "icono": "fa-medal",
        "archivo_word": "retos_word/Cierre_Feria_de_Segundas_Vidas.docx",
        "resumen": "Sin montaje complejo: el curso abre su sala durante una clase para recibir a otros cursos, docentes y directivos. Cada pareja presenta su equipo adoptado en 5 minutos y consolida su portafolio para el certificado Qinaya.",
        "pregunta_guia": "¿Puedes explicarle a un visitante o al rector, en 5 minutos, cómo rescataste un computador y qué aprendiste?",
        "oficio_conectado": "Comunicación Técnica y Portafolio Profesional: saber sustentar soluciones ante directivos y mostrar evidencias reales en una entrevista.",
        "diagrama_visual": {
            "titulo": "Recorrido de 5 Minutos por Estación en la Feria",
            "pasos": [
                {"num": "1", "icono": "fa-clock-rotate-left", "titulo": "Historia del PC", "detalle": "Cómo llegó, su triage y tiempo de arranque"},
                {"num": "2", "icono": "fa-layer-group", "titulo": "Demo Dual", "detalle": "Qué hace en local y qué hace en la nube"},
                {"num": "3", "icono": "fa-bolt", "titulo": "Desafío Express", "detalle": "Mini carrera o trampa de phishing al visitante"},
                {"num": "4", "icono": "fa-certificate", "titulo": "Portafolio", "detalle": "3 evidencias reunidas -> Certificado Qinaya"}
            ]
        },
        "docente": {
            "proposito": "Hacer visible el logro de los estudiantes ante la comunidad educativa, darle al rector evidencia tangible del potencial de los equipos en bodega y cerrar formalmente el portafolio para la certificación.",
            "materiales": [
                "Equipos rescatados encendidos con su Acta de Adopción (QN-REV-01) pegada y visible.",
                "Tarjetas de Récords (Sesión 1) y Consejos de Ciberseguridad (Sesión 3) pegados junto a los monitores.",
                "3 tarjetas impresas de mensajes de phishing (del Reto 3 Sesión 3) por estación para retar a los visitantes.",
                "Ficha 'Guion de mi Estación y Portafolio' para cada pareja."
            ],
            "preparacion": "Invita con 3 días de anticipación al rector, coordinadores y 1 o 2 cursos visitantes a pasar por la sala durante 15-20 minutos en esa hora de clase. No requiere mesas extras ni decoración costosa: el protagonista es el laboratorio funcionando.",
            "paso_a_paso": [
                {"tiempo": "0 - 10 min", "momento": "Alistamiento de estaciones", "accion_docente": "Verifica que cada pareja tenga su PC encendido, su Acta de Adopción visible y su guion de 5 minutos ensayado.", "accion_estudiante": "Preparan su estación, abren una app local y el Computador Virtual, y repasan su presentación."},
                {"tiempo": "10 - 45 min", "momento": "Puertas abiertas (Visitas)", "accion_docente": "Recibe a los docentes, estudiantes invitados y directivos; los distribuye por las estaciones para que todos escuchen las historias de rescate.", "accion_estudiante": "En 5 minutos cuentan la historia de su equipo, muestran las 2 capas y lanzan el desafío rápido al visitante."},
                {"tiempo": "45 - 60 min", "momento": "Consolidación de Portafolio y Cierre", "accion_docente": "Revisa que cada estudiante tenga sus 3 evidencias guardadas en su espacio en la nube para tramitar el Certificado de Participación de Qinaya.", "accion_estudiante": "Marcan el checklist final de portafolio y registran los comentarios de los visitantes."}
            ],
            "plan_b": "Si ese día no pueden asistir otros cursos, organiza la feria en formato 'Rotación Interna': la mitad de las parejas actúan como expositores durante 20 minutos mientras la otra mitad son jurados visitantes, y luego intercambian roles.",
            "preguntas_cierre": [
                "¿Qué fue lo que más sorprendió a los visitantes o al rector al ver los equipos rescatados?",
                "¿Cómo describirías esta experiencia si mañana te preguntaran por tus habilidades en una entrevista?"
            ],
            "que_evaluar": "Claridad al explicar las dos capas de Qinaya sin leer, evidencia real de apropiación técnica y portafolio completo en la nube (3 evidencias)."
        },
        "estudiante": {
            "mision": "¡Hoy la sala es tuya! Explicarle algo a otra persona es la mejor prueba de que realmente lo dominas. Recibe a los visitantes junto a la máquina que adoptaste, cuéntales su historia en 5 minutos y completa tu Portafolio para tu Certificado Qinaya.",
            "reglas": [
                "Cada visita dura 5 minutos: ¡sé claro, entusiasta y deja que el visitante toque y pruebe el computador!",
                "Reúne las 3 evidencias de las sesiones anteriores en tu carpeta de portafolio en la nube."
            ],
            "bloques": [
                {
                    "tipo": "tabla",
                    "titulo": "1. Guion de 5 Minutos de Nuestra Estación",
                    "columnas": ["Momento", "Tiempo", "¿Qué le vamos a contar o mostrar al visitante? (Escriban sus puntos clave)"],
                    "filas": [
                        ["1. Historia del equipo", "1.5 min", "Nombre del PC, cómo llegó, diagnóstico de triage y tiempo de arranque actual:"],
                        ["2. Demostración Dual", "2 min", "Qué hacemos en local (Qinaya Linux) y qué abrimos en el Computador Virtual:"],
                        ["3. Desafío al visitante", "1.5 min", "[ ] Mini carrera vs. su celular   o   [ ] Prueba con mensajes falsos de phishing:"]
                    ]
                },
                {
                    "tipo": "checklist",
                    "titulo": "2. Lista de Chequeo de Mi Portafolio Técnico (Base para Certificado Qinaya)",
                    "items": [
                        "Evidencia Sesión 1: Tarjeta de Récords de 'La carrera del abuelo' + frase 'La computación en la nube es como...'",
                        "Evidencia Sesión 2: Historias clínicas del Triage + Foto o registro del Acta de Adopción (QN-REV-01).",
                        "Evidencia Sesión 3: Cuento colaborativo entregado en la nube + Consejo de ciberseguridad escrito en pareja.",
                        "Participación como expositor en la Feria de Segundas Vidas."
                    ]
                },
                {
                    "tipo": "tabla",
                    "titulo": "3. Libro de Firmas de Visitantes de Nuestra Estación",
                    "columnas": ["Nombre del visitante (Docente / Estudiante / Directivo)", "¿Superó nuestro desafío?", "Comentario sobre el equipo rescatado"],
                    "filas": [
                        ["", "[ ] Sí  [ ] No", ""],
                        ["", "[ ] Sí  [ ] No", ""],
                        ["", "[ ] Sí  [ ] No", ""]
                    ]
                }
            ]
        }
    }
]


# ==============================================================================
# 2. UTILIDADES DE ESTILO PARA WORD (.DOCX)
# ==============================================================================

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def set_table_borders(table, color="CBD5E1", sz="4"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:bottom w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:right w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:insideV w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def add_callout(doc, title, text, border_color="1E5BA8", bg_color="F1F5F9"):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.rows[0].cells[0]
    cell.width = Inches(6.5)
    set_cell_background(cell, bg_color)
    set_cell_margins(cell, top=110, bottom=110, left=180, right=160)
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="none"/>
            <w:left w:val="single" w:sz="30" w:space="0" w:color="{border_color}"/>
            <w:bottom w:val="none"/>
            <w:right w:val="none"/>
        </w:tcBorders>
    ''')
    tcPr.append(borders)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    rt = p.add_run(title)
    rt.font.name = "Calibri"
    rt.font.size = Pt(10.5)
    rt.font.bold = True
    rt.font.color.rgb = RGBColor.from_string(border_color)

    p2 = cell.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(0)
    rb = p2.add_run(text)
    rb.font.name = "Calibri"
    rb.font.size = Pt(9.5)
    rb.font.color.rgb = RGBColor(51, 65, 85)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(2)
    sp.paragraph_format.space_after = Pt(4)

def add_section_banner(doc, tag, title, subtitle, accent_hex="1E5BA8"):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    cell = table.rows[0].cells[0]
    cell.width = Inches(6.5)
    set_cell_background(cell, accent_hex)
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    r_tag = p.add_run(tag.upper())
    r_tag.font.name = "Calibri"
    r_tag.font.size = Pt(8.5)
    r_tag.font.bold = True
    r_tag.font.color.rgb = RGBColor(224, 242, 254)

    p2 = cell.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(3)
    r_tit = p2.add_run(title)
    r_tit.font.name = "Calibri"
    r_tit.font.size = Pt(15)
    r_tit.font.bold = True
    r_tit.font.color.rgb = RGBColor(255, 255, 255)

    p3 = cell.add_paragraph()
    p3.paragraph_format.space_before = Pt(0)
    p3.paragraph_format.space_after = Pt(0)
    r_sub = p3.add_run(subtitle)
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(9.5)
    r_sub.font.color.rgb = RGBColor(241, 245, 249)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(3)
    sp.paragraph_format.space_after = Pt(4)

def add_styled_heading(doc, text, color_hex="1E5BA8", size=12):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(size)
    r.font.bold = True
    r.font.color.rgb = RGBColor.from_string(color_hex)
    return p

def add_bullet(doc, text, bold_prefix=None, size=9.5):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(2)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = "Calibri"
        rb.font.size = Pt(size)
        rb.font.bold = True
        rb.font.color.rgb = RGBColor(15, 23, 42)
    r = p.add_run(text)
    r.font.name = "Calibri"
    r.font.size = Pt(size)
    r.font.color.rgb = RGBColor(51, 65, 85)
    return p

def add_logo_header_bar(doc, right_text):
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    c0, c1 = table.rows[0].cells[0], table.rows[0].cells[1]
    c0.width = Inches(2.2)
    c1.width = Inches(4.3)
    p0 = c0.paragraphs[0]
    p0.paragraph_format.space_after = Pt(0)
    logo_path = "logo Qinaya.png"
    if os.path.exists(logo_path):
        run_img = p0.add_run()
        run_img.add_picture(logo_path, height=Inches(0.42))
    else:
        r0 = p0.add_run("QINAYA")
        r0.font.bold = True
        r0.font.size = Pt(14)
        r0.font.color.rgb = RGBColor(30, 91, 168)

    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p1.paragraph_format.space_after = Pt(0)
    r1 = p1.add_run(right_text)
    r1.font.name = "Calibri"
    r1.font.size = Pt(9)
    r1.font.bold = True
    r1.font.color.rgb = RGBColor(100, 116, 139)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(2)
    sp.paragraph_format.space_after = Pt(4)

def render_reto_docente_y_estudiante(doc, reto, is_standalone=True):
    """Agrega la Guía del Docente + (salto de página) + Ficha del Estudiante a un documento Word."""
    accent = reto["color_hex"]
    bg = reto["color_bg"]

    # ---- PARTE 1: GUÍA DIDÁCTICA PARA EL DOCENTE ----
    if is_standalone:
        add_logo_header_bar(doc, f"MÓDULO DE COMPUTACIÓN EN LA NUBE  |  {reto['sesion_titulo'].upper()}")

    add_section_banner(
        doc,
        f"GUÍA DIDÁCTICA PARA EL DOCENTE  •  {reto['sesion_titulo']}  •  {reto['duracion']}",
        f"{reto['reto_num']}: {reto['titulo']}",
        f"Pregunta guía: {reto['pregunta_guia']}",
        accent_hex=accent
    )

    add_callout(
        doc,
        "Propósito Pedagógico y Conexión con el Oficio:",
        f"{reto['docente']['proposito']}\nOficio conectado: {reto['oficio_conectado']}",
        border_color=accent,
        bg_color=bg
    )

    # Flujo gráfico resumido en tabla de 4 columnas
    add_styled_heading(doc, f"Ruta Visual del Reto: {reto['diagrama_visual']['titulo']}", color_hex=accent, size=11)
    pasos = reto["diagrama_visual"]["pasos"]
    flow_tbl = doc.add_table(rows=1, cols=len(pasos))
    flow_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(flow_tbl, color="CBD5E1", sz="4")
    col_w = 6.5 / len(pasos)
    for idx, paso in enumerate(pasos):
        cell = flow_tbl.rows[0].cells[idx]
        cell.width = Inches(col_w)
        set_cell_background(cell, bg if idx % 2 == 0 else "F8FAFC")
        set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(2)
        r_n = p.add_run(f"Paso {paso['num']}: {paso['titulo']}\n")
        r_n.font.name = "Calibri"
        r_n.font.size = Pt(9)
        r_n.font.bold = True
        r_n.font.color.rgb = RGBColor.from_string(accent)
        r_d = p.add_run(paso["detalle"])
        r_d.font.name = "Calibri"
        r_d.font.size = Pt(8.5)
        r_d.font.color.rgb = RGBColor(51, 65, 85)

    # Materiales y preparación
    add_styled_heading(doc, "1. Materiales y Preparación Previa", color_hex="1E5BA8", size=11)
    for m in reto["docente"]["materiales"]:
        add_bullet(doc, m)
    p_prep = doc.add_paragraph()
    p_prep.paragraph_format.space_before = Pt(3)
    p_prep.paragraph_format.space_after = Pt(4)
    rp_b = p_prep.add_run("Preparación sugerida: ")
    rp_b.font.name = "Calibri"
    rp_b.font.size = Pt(9.5)
    rp_b.font.bold = True
    rp_b.font.color.rgb = RGBColor(15, 23, 42)
    rp_t = p_prep.add_run(reto["docente"]["preparacion"])
    rp_t.font.name = "Calibri"
    rp_t.font.size = Pt(9.5)
    rp_t.font.color.rgb = RGBColor(51, 65, 85)

    # Guion minuto a minuto
    add_styled_heading(doc, "2. Guion Paso a Paso para Dirigir el Reto", color_hex="1E5BA8", size=11)
    guion_tbl = doc.add_table(rows=1 + len(reto["docente"]["paso_a_paso"]), cols=4)
    guion_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(guion_tbl, color="CBD5E1", sz="4")
    g_headers = ["Tiempo", "Momento", "Qué hace / dice el docente", "Qué hacen los estudiantes"]
    g_widths = [0.85, 1.25, 2.4, 2.0]
    for j, h in enumerate(g_headers):
        cell = guion_tbl.rows[0].cells[j]
        cell.width = Inches(g_widths[j])
        set_cell_background(cell, "1E5BA8")
        set_cell_margins(cell, 60, 60, 80, 80)
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.font.name = "Calibri"
        r.font.size = Pt(9)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    for i, step in enumerate(reto["docente"]["paso_a_paso"]):
        row = guion_tbl.rows[i + 1]
        vals = [step["tiempo"], step["momento"], step["accion_docente"], step["accion_estudiante"]]
        bg_row = "F8FAFC" if i % 2 == 0 else "FFFFFF"
        for j, val in enumerate(vals):
            cell = row.cells[j]
            cell.width = Inches(g_widths[j])
            set_cell_background(cell, bg_row)
            set_cell_margins(cell, 55, 55, 80, 80)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(8.8)
            if j in (0, 1):
                r.font.bold = True
                r.font.color.rgb = RGBColor(15, 23, 42)
            else:
                r.font.color.rgb = RGBColor(51, 65, 85)

    doc.add_paragraph().paragraph_format.space_after = Pt(3)

    # Plan B y preguntas
    add_callout(
        doc,
        "Plan B del Docente (Si ocurre un imprevisto):",
        reto["docente"]["plan_b"],
        border_color="EA580C",
        bg_color="FFF7ED"
    )

    add_styled_heading(doc, "3. Preguntas para La Conversación y Evaluación", color_hex="1E5BA8", size=11)
    for q in reto["docente"]["preguntas_cierre"]:
        add_bullet(doc, q)
    p_ev = doc.add_paragraph()
    p_ev.paragraph_format.space_before = Pt(3)
    re_b = p_ev.add_run("Qué observar para evaluar: ")
    re_b.font.name = "Calibri"
    re_b.font.size = Pt(9.5)
    re_b.font.bold = True
    re_b.font.color.rgb = RGBColor(22, 163, 74)
    re_t = p_ev.add_run(reto["docente"]["que_evaluar"])
    re_t.font.name = "Calibri"
    re_t.font.size = Pt(9.5)
    re_t.font.color.rgb = RGBColor(51, 65, 85)

    # ---- PARTE 2: FICHA DE TRABAJO PARA EL ESTUDIANTE (EN NUEVA PÁGINA) ----
    doc.add_page_break()
    add_logo_header_bar(doc, f"FICHA DE TRABAJO DEL ESTUDIANTE  |  {reto['reto_num'].upper()} ({reto['duracion']})")

    add_section_banner(
        doc,
        f"FICHA PARA FOTOCOPIAR Y DESARROLLAR EN CLASE  •  {reto['sesion_titulo']}",
        f"{reto['reto_num']}: {reto['titulo']}",
        reto["estudiante"]["mision"],
        accent_hex="0F172A"
    )

    # Encabezado de identificación del estudiante
    id_tbl = doc.add_table(rows=2, cols=2)
    id_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(id_tbl, color="94A3B8", sz="4")
    id_cells = [
        ("Integrantes / Grupo:", "________________________________________________"),
        ("Grado y Curso:", "_____________________   Fecha: ____/____/2026"),
        ("Colegio / Sala:", "________________________________________________"),
        ("Nombre del Equipo:", "________________________________________________")
    ]
    for idx in range(4):
        r_i, c_i = divmod(idx, 2)
        cell = id_tbl.rows[r_i].cells[c_i]
        cell.width = Inches(3.25)
        set_cell_background(cell, "F8FAFC")
        set_cell_margins(cell, 55, 55, 90, 90)
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        rk = p.add_run(id_cells[idx][0] + " ")
        rk.font.name = "Calibri"
        rk.font.size = Pt(9)
        rk.font.bold = True
        rk.font.color.rgb = RGBColor(30, 91, 168)
        rv = p.add_run(id_cells[idx][1])
        rv.font.name = "Calibri"
        rv.font.size = Pt(9)
        rv.font.color.rgb = RGBColor(51, 65, 85)

    # Reglas del reto
    if reto["estudiante"].get("reglas"):
        add_styled_heading(doc, "Reglas del Reto:", color_hex=accent, size=10.5)
        for regla in reto["estudiante"]["reglas"]:
            add_bullet(doc, regla, size=9)

    # Bloques específicos de la ficha
    for bloque in reto["estudiante"]["bloques"]:
        add_styled_heading(doc, bloque["titulo"], color_hex="1E5BA8", size=10.5)
        btipo = bloque["tipo"]

        if btipo == "tabla":
            cols = bloque["columnas"]
            rows = bloque["filas"]
            tbl = doc.add_table(rows=1 + len(rows), cols=len(cols))
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_table_borders(tbl, color="94A3B8", sz="4")
            for j, cname in enumerate(cols):
                c = tbl.rows[0].cells[j]
                set_cell_background(c, accent)
                set_cell_margins(c, 55, 55, 70, 70)
                p = c.paragraphs[0]
                r = p.add_run(cname)
                r.font.name = "Calibri"
                r.font.size = Pt(8.8)
                r.font.bold = True
                r.font.color.rgb = RGBColor(255, 255, 255)
            for i, rdata in enumerate(rows):
                bg_r = "F8FAFC" if i % 2 == 0 else "FFFFFF"
                for j, val in enumerate(rdata):
                    c = tbl.rows[i + 1].cells[j]
                    set_cell_background(c, bg_r)
                    # Más espacio vertical si la celda está vacía para escribir a mano
                    pad_v = 110 if val == "" else 60
                    set_cell_margins(c, pad_v, pad_v, 70, 70)
                    p = c.paragraphs[0]
                    p.paragraph_format.space_after = Pt(0)
                    r = p.add_run(val if val else " ")
                    r.font.name = "Calibri"
                    r.font.size = Pt(8.5)
                    if j == 0 and len(cols) >= 3:
                        r.font.bold = True
                        r.font.color.rgb = RGBColor(15, 23, 42)
                    else:
                        r.font.color.rgb = RGBColor(51, 65, 85)

        elif btipo == "marcador":
            tbl = doc.add_table(rows=len(bloque["campos"]), cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_table_borders(tbl, color=accent, sz="6")
            for i, campo in enumerate(bloque["campos"]):
                c = tbl.rows[i].cells[0]
                c.width = Inches(6.5)
                set_cell_background(c, bg if i % 2 == 0 else "FFFFFF")
                set_cell_margins(c, 75, 75, 110, 110)
                p = c.paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                r = p.add_run(campo)
                r.font.name = "Calibri"
                r.font.size = Pt(9.5)
                r.font.bold = True
                r.font.color.rgb = RGBColor(15, 23, 42)

        elif btipo == "preguntas":
            for q in bloque["items"]:
                p = doc.add_paragraph()
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after = Pt(2)
                rq = p.add_run("• " + q)
                rq.font.name = "Calibri"
                rq.font.size = Pt(9.5)
                rq.font.bold = True
                rq.font.color.rgb = RGBColor(15, 23, 42)
                # Dos líneas generosas para escribir a mano
                for _ in range(2):
                    pl = doc.add_paragraph()
                    pl.paragraph_format.space_before = Pt(2)
                    pl.paragraph_format.space_after = Pt(4)
                    rl = pl.add_run("__________________________________________________________________________________________")
                    rl.font.name = "Calibri"
                    rl.font.size = Pt(9)
                    rl.font.color.rgb = RGBColor(148, 163, 184)

        elif btipo == "dibujo":
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(4)
            ri = p.add_run(bloque["instruccion"])
            ri.font.name = "Calibri"
            ri.font.size = Pt(9)
            ri.font.italic = True
            ri.font.color.rgb = RGBColor(71, 85, 105)
            box = doc.add_table(rows=1, cols=1)
            box.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_table_borders(box, color="94A3B8", sz="6")
            cell = box.rows[0].cells[0]
            cell.width = Inches(6.5)
            set_cell_margins(cell, top=550, bottom=550, left=120, right=120)
            pb = cell.paragraphs[0]
            pb.alignment = WD_ALIGN_PARAGRAPH.CENTER
            rb = pb.add_run("(Espacio para dibujar tu diagrama o mapa con flechas)")
            rb.font.name = "Calibri"
            rb.font.size = Pt(8.5)
            rb.font.color.rgb = RGBColor(148, 163, 184)

        elif btipo == "checklist":
            tbl = doc.add_table(rows=len(bloque["items"]), cols=2)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            set_table_borders(tbl, color="CBD5E1", sz="4")
            for i, item in enumerate(bloque["items"]):
                c0, c1 = tbl.rows[i].cells[0], tbl.rows[i].cells[1]
                c0.width = Inches(0.55)
                c1.width = Inches(5.95)
                set_cell_background(c0, bg)
                set_cell_background(c1, "FFFFFF")
                set_cell_margins(c0, 60, 60, 60, 60)
                set_cell_margins(c1, 60, 60, 100, 100)
                p0 = c0.paragraphs[0]
                p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r0 = p0.add_run("[   ]")
                r0.font.name = "Calibri"
                r0.font.size = Pt(10)
                r0.font.bold = True
                r0.font.color.rgb = RGBColor.from_string(accent)
                p1 = c1.paragraphs[0]
                p1.paragraph_format.space_after = Pt(0)
                r1 = p1.add_run(item)
                r1.font.name = "Calibri"
                r1.font.size = Pt(9.2)
                r1.font.color.rgb = RGBColor(30, 41, 59)


# ==============================================================================
# 3. GENERACIÓN DE LOS 12 WORD INDIVIDUALES POR RETO
# ==============================================================================

def generate_individual_word_files():
    os.makedirs("retos_word", exist_ok=True)
    for reto in RETOS:
        doc = docx.Document()
        for s in doc.sections:
            s.top_margin = Inches(0.65)
            s.bottom_margin = Inches(0.65)
            s.left_margin = Inches(0.85)
            s.right_margin = Inches(0.85)
            fp = s.footer.paragraphs[0]
            fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            fr = fp.add_run(f"Qinaya • Módulo de Computación en la Nube • {reto['reto_num']}: {reto['titulo']}")
            fr.font.name = "Calibri"
            fr.font.size = Pt(8)
            fr.font.color.rgb = RGBColor(148, 163, 184)

        render_reto_docente_y_estudiante(doc, reto, is_standalone=True)
        out_path = reto["archivo_word"]
        doc.save(out_path)
        print(f"  [OK] Generado: {out_path}")


# ==============================================================================
# 4. GENERACIÓN DEL WORD MAESTRO COMPLETO (ALINEADO 100% A PROPUESTA CLAUDE + RETOS)
# ==============================================================================

def generate_master_word(filename="Modulo_de_Computacion_en_la_Nube_Qinaya.docx"):
    doc = docx.Document()
    for s in doc.sections:
        s.top_margin = Inches(0.75)
        s.bottom_margin = Inches(0.75)
        s.left_margin = Inches(0.9)
        s.right_margin = Inches(0.9)

        hp = s.header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hr = hp.add_run("QINAYA | MÓDULO DE COMPUTACIÓN EN LA NUBE — GUÍA DOCENTE Y FICHAS POR RETO")
        hr.font.name = "Calibri"
        hr.font.size = Pt(8)
        hr.font.color.rgb = RGBColor(148, 163, 184)

        fp = s.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        fr = fp.add_run("Módulo de Computación en la Nube • 3 Sesiones + Feria de Segundas Vidas (7.5 horas) • Qinaya 2026")
        fr.font.name = "Calibri"
        fr.font.size = Pt(8)
        fr.font.color.rgb = RGBColor(148, 163, 184)

    # Portada
    add_logo_header_bar(doc, "QINAYA EDUCACIÓN DIGITAL  •  VERSIÓN COMPLETA CON FICHAS POR RETO")

    p_pre = doc.add_paragraph()
    p_pre.paragraph_format.space_before = Pt(14)
    p_pre.paragraph_format.space_after = Pt(4)
    r_pre = p_pre.add_run("MODELO APRENDE Y REPLICA • GRADOS 9.° A 11.° • CLUBES TÉCNICOS ESCOLARES")
    r_pre.font.name = "Calibri"
    r_pre.font.size = Pt(9.5)
    r_pre.font.bold = True
    r_pre.font.color.rgb = RGBColor(234, 88, 12)

    p_tit = doc.add_paragraph()
    p_tit.paragraph_format.space_after = Pt(6)
    r_tit = p_tit.add_run("Módulo de Computación en la Nube — Qinaya")
    r_tit.font.name = "Calibri"
    r_tit.font.size = Pt(24)
    r_tit.font.bold = True
    r_tit.font.color.rgb = RGBColor(30, 91, 168)

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("Documento Maestro: Marco Pedagógico, 3 Sesiones Formativas, Feria de Segundas Vidas, Guías Didácticas para el Docente y Fichas Imprimibles por cada Reto.")
    r_sub.font.name = "Calibri"
    r_sub.font.size = Pt(11.5)
    r_sub.font.color.rgb = RGBColor(71, 85, 105)

    # Tabla resumen de estructura
    res_tbl = doc.add_table(rows=5, cols=4)
    res_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(res_tbl, color="CBD5E1", sz="4")
    r_headers = ["Sesión / Bloque", "Pregunta que responde", "Retos con Guía y Ficha", "Duración"]
    for j, h in enumerate(r_headers):
        c = res_tbl.rows[0].cells[j]
        set_cell_background(c, "1E5BA8")
        set_cell_margins(c, 60, 60, 80, 80)
        p = c.paragraphs[0]
        r = p.add_run(h)
        r.font.name = "Calibri"
        r.font.size = Pt(9)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)

    res_rows = [
        ("1. ¿Dónde vive hoy la computación?", "¿Por qué un computador viejo puede hacer cosas de computador nuevo?", "Reto 1: Detectives de la nube\nReto 2: El viaje de un clic\nReto 3: La carrera del abuelo", "2 h"),
        ("2. Misión rescate", "¿Cómo decide un técnico si una máquina merece una segunda vida?", "Reto 1: Urgencias (Triage)\nReto 2: Lo que el disco recuerda\nReto 3: Pit stop (Instalación)\nReto 4: Acta de adopción", "2,5 h"),
        ("3. Trabajar en la nube con criterio", "¿Cómo colaboro, guardo y me cuido en un mundo donde todo está en línea?", "Reto 1: Teléfono roto vs. nube\nReto 2: La USB sospechosa\nReto 3: Cazadores de engaños\nReto 4: Entrega sin USB", "2 h"),
        ("Cierre: Feria de segundas vidas", "¿Qué puedo mostrar de lo que aprendí?", "Feria de estaciones + Portafolio Técnico y Certificación", "1 h")
    ]
    for i, rdata in enumerate(res_rows):
        bg = "F8FAFC" if i % 2 == 0 else "FFFFFF"
        for j, val in enumerate(rdata):
            c = res_tbl.rows[i + 1].cells[j]
            set_cell_background(c, bg)
            set_cell_margins(c, 55, 55, 80, 80)
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = "Calibri"
            r.font.size = Pt(8.8)
            if j == 0:
                r.font.bold = True
                r.font.color.rgb = RGBColor(30, 91, 168)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # Marco pedagógico (fiel a propuesta Claude)
    add_styled_heading(doc, "Por qué este módulo: La computación se mudó de casa", color_hex="1E5BA8", size=13)
    p_marco = doc.add_paragraph()
    p_marco.paragraph_format.space_after = Pt(8)
    rm = p_marco.add_run(
        "Este módulo no enseña a instalar un sistema operativo. Enseña a entender dónde vive hoy la tecnología, por qué un computador de diez años todavía puede servir, "
        "y qué oficios se abren para quien sabe hacer que eso funcione.\n\n"
        "• Liviano en local, potente en la nube: Qinaya trabaja en dos capas. La primera es local: Qinaya Linux reemplaza los sistemas pesados y permite que el computador viejo arranque rápido y haga bien lo local (navegar, contenido offline, cámaras, audífonos, robótica con Arduino o Micro:bit e impresión 3D, incluso sin internet). La segunda capa es la nube: cuando se necesita potencia pesada (ofimática, diseño, programación), el estudiante abre su Computador Virtual.\n"
        "• Casos reales comprobados: En el Colegio Santa Librada de Cali, un aula de 36 equipos revitalizados completa 24 meses dando servicio continuo. En el piloto con la Secretaría de Educación de Bogotá (2024-2025) se le dio segunda vida a cerca de 171 computadores, y hoy se ejecuta un contrato de 1.000 soluciones en más de 20 colegios. El aprendizaje honesto de campo: la nube no rescata hardware dañado; el diagnóstico importa tanto como el software.\n"
        "• Empleabilidad y Clubes Técnicos: Soporte técnico, administración de infraestructura en la nube y ciberseguridad son puertas de entrada accesibles al empleo tecnológico. El módulo se articula directamente con los Clubes Técnicos Escolares (Computadores para Educar): arranca donde la reparación física de hardware termina.\n"
        "• Arco de cada sesión: (1) El Mundo -> (2) El Oficio -> (3) Los Retos -> (4) La Conversación."
    )
    rm.font.name = "Calibri"
    rm.font.size = Pt(9.5)
    rm.font.color.rgb = RGBColor(51, 65, 85)

    add_callout(
        doc,
        "Estándares Técnicos Unificados y Criterios de Seguridad:",
        "• Requisitos mínimos del equipo candidato: 2 núcleos de procesador, 1 GB de RAM, 10 GB de disco y periféricos en buen estado (teclado, mouse, pantalla, audio, red). Segunda vida estimada de hasta 2 años más.\n"
        "• Seguridad rigurosa: El malware común de Windows (.exe, .vbs, autorun) no se ejecuta en Qinaya Linux, reduciendo drásticamente los daños por memorias USB. Aun así, ningún sistema elimina el riesgo del engaño humano (phishing), por eso el módulo lo entrena.\n"
        "• Protección de datos de menores: El almacenamiento protagonista es el Computador Virtual institucional de Qinaya. Servicios externos (Dropbox, MEGA, Wormhole) son complementos opcionales sujetos a la política de datos del colegio.",
        border_color="0284C7",
        bg_color="E0F2FE"
    )

    # Renderizar cada uno de los 12 retos (Guía Docente + Ficha Estudiante) organizados por sesión
    sesiones_intro = {
        1: ("SESIÓN 1: ¿DÓNDE VIVE HOY LA COMPUTACIÓN? (2 Horas)",
            "El Mundo: '¿Cuántos computadores usaste ayer?' Cientos, en centros de datos remotos. Tu celular no es poderoso; es una ventana a computadores poderosos.\n"
            "El Oficio: Ingenieros de nube y técnicos de soporte de escritorios virtuales administran miles de equipos remotos para bancos y empresas.\n"
            "La Conversación: ¿Por qué ganó o empató el equipo viejo? ¿Qué pasa si se cae el internet? (Valor de la capa local de Qinaya Linux)."),
        2: ("SESIÓN 2: MISIÓN RESCATE (2,5 Horas)",
            "El Mundo: '¿Qué pasa con un computador cuando el colegio dice que ya no sirve?' Basura electrónica vs. equipos que solo están cansados por software pesado.\n"
            "El Oficio: Técnicos de soporte y reacondicionamiento de campo: diagnosticar qué se repara, qué se reutiliza y qué se recicla.\n"
            "La Conversación: ¿Qué fue lo más difícil del diagnóstico? ¿Qué le diríamos al rector sobre los equipos en la bodega?"),
        3: ("SESIÓN 3: TRABAJAR EN LA NUBE CON CRITERIO (2 Horas)",
            "El Mundo: '¿Alguna vez perdiste un trabajo del colegio?' La USB dañada o el virus: el trabajo vivía en un solo lugar físico.\n"
            "El Oficio: Analistas de ciberseguridad y equipos de trabajo colaborativo a distancia. La mayoría de incidentes empiezan con un clic humano.\n"
            "La Conversación: ¿Qué equipo terminó primero el cuento? ¿Qué mensaje casi los engaña? ¿Cómo protegemos los datos en la nube?"),
        4: ("CIERRE: FERIA DE SEGUNDAS VIDAS Y PORTAFOLIO (1 Hora)",
            "Sin montaje especial: el curso abre la sala durante una clase para recibir a otros cursos, docentes y directivos. Cada pareja presenta su equipo adoptado en 5 minutos y consolida su Portafolio Técnico en la nube para el Certificado Qinaya.")
    }

    current_s = None
    for reto in RETOS:
        if reto["sesion_num"] != current_s:
            current_s = reto["sesion_num"]
            doc.add_page_break()
            s_title, s_desc = sesiones_intro[current_s]
            add_section_banner(doc, "APERTURA DE SESIÓN Y GUÍAS DE RETOS", s_title, s_desc, accent_hex="1E5BA8")
        else:
            doc.add_page_break()

        render_reto_docente_y_estudiante(doc, reto, is_standalone=False)

    # Anexo A: Guía Técnica de Consulta Rápida
    doc.add_page_break()
    add_section_banner(
        doc,
        "ANEXO A • GUÍA TÉCNICA DE CONSULTA",
        "Manual de Consulta Rápida: Rufus, BIOS e Instalación",
        "Para usar como manual de mecánico durante el Reto 3 de la Sesión 2 (Pit Stop).",
        accent_hex="1E5BA8"
    )

    add_styled_heading(doc, "1. Requisitos mínimos del equipo candidato", color_hex="1E5BA8", size=11)
    add_bullet(doc, "2 núcleos de procesador, 1 GB de RAM, 10 GB de disco duro y periféricos en buen estado (teclado, mouse, pantalla, audio, red). Con eso, un equipo puede tener una segunda vida de hasta dos años más.")

    add_styled_heading(doc, "2. Crear la memoria de arranque con Rufus", color_hex="1E5BA8", size=11)
    for step in [
        "Conectar una memoria USB de al menos 8 GB (todo su contenido previo se borrará).",
        "Abrir Rufus (gratuito y portable) y verificar en Dispositivo que esté elegida la memoria correcta.",
        "En Elección de arranque, pulsar SELECCIONAR y elegir el archivo .ISO de Qinaya Linux.",
        "Esquema de partición: MBR para equipos con BIOS tradicional; GPT para equipos con UEFI.",
        "Pulsar EMPEZAR, aceptar 'Escribir en modo imagen ISO' y esperar al 100%."
    ]:
        add_bullet(doc, step)

    add_styled_heading(doc, "3. Teclas de arranque por marca", color_hex="1E5BA8", size=11)
    bt = doc.add_table(rows=5, cols=3)
    bt.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(bt, color="CBD5E1", sz="4")
    for j, h in enumerate(["Marca", "Menú de arranque (Boot Menu)", "Configuración BIOS"]):
        c = bt.rows[0].cells[j]
        set_cell_background(c, "1E5BA8")
        set_cell_margins(c, 55, 55, 80, 80)
        r = c.paragraphs[0].add_run(h)
        r.font.name = "Calibri"
        r.font.size = Pt(9)
        r.font.bold = True
        r.font.color.rgb = RGBColor(255, 255, 255)
    for i, row_vals in enumerate([
        ("HP / Compaq", "F9 (o Esc y luego F9)", "F10"),
        ("Lenovo / ThinkCentre", "F12", "F1 / Enter"),
        ("Dell / OptiPlex / Vostro", "F12", "F2"),
        ("Asus / Acer / clones", "F8 / F12", "Supr / F2")
    ]):
        bg = "F8FAFC" if i % 2 == 0 else "FFFFFF"
        for j, v in enumerate(row_vals):
            c = bt.rows[i + 1].cells[j]
            set_cell_background(c, bg)
            set_cell_margins(c, 50, 50, 80, 80)
            r = c.paragraphs[0].add_run(v)
            r.font.name = "Calibri"
            r.font.size = Pt(9)
            if j == 1:
                r.font.bold = True
                r.font.color.rgb = RGBColor(234, 88, 12)

    add_styled_heading(doc, "4. Instalar en disco y almacenamiento seguro", color_hex="1E5BA8", size=11)
    for step in [
        "Si el equipo no arranca desde la USB, entrar al BIOS y verificar que Secure Boot esté desactivado.",
        "Elegir la memoria USB en el menú de arranque; el instalador carga automáticamente.",
        "Seleccionar Español (Latinoamérica), distribución del teclado y 'Borrar disco e instalar Qinaya Linux'.",
        "Al terminar, retirar la USB y pulsar Enter para reiniciar.",
        "Guardar y entregar archivos: La primera opción es el almacenamiento propio del Computador Virtual de Qinaya. Como complemento opcional (previa revisión de política de datos con el colegio): Dropbox File Request, MEGA o Wormhole."
    ]:
        add_bullet(doc, step)

    doc.save(filename)
    print(f"  [OK] Generado Word Maestro: {filename}")


# ==============================================================================
# 5. EXPORTACIÓN DE retos_data.js PARA LA WEB INTERACTIVA
# ==============================================================================

def generate_js_data(filename="retos_data.js"):
    js_content = (
        "// Archivo generado automáticamente desde generar_retos_y_word.py\n"
        "// Fuente única de verdad para ficha_reto.html\n\n"
        "const RETOS_CATALOG = "
        + json.dumps(RETOS, ensure_ascii=False, indent=2)
        + ";\n"
    )
    with open(filename, "w", encoding="utf-8") as f:
        f.write(js_content)
    print(f"  [OK] Generado JS de datos web: {filename}")


if __name__ == "__main__":
    print("Generando recursos del Módulo de Computación en la Nube...")
    generate_js_data()
    generate_individual_word_files()
    generate_master_word()
    print("¡Proceso completado exitosamente!")
