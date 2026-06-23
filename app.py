from flask import Flask, render_template, request

app = Flask(__name__)

# Datos de los elementos del menú - 10 elementos de ciberseguridad
menu_items = {
    1: {
        'titulo': 'Contraseñas seguras',
        'contenido': '''
        Las contraseñas son la primera línea de defensa para tus cuentas bancarias, correos y redes sociales. 
        Una contraseña segura no debe contener información personal obvia como tu fecha de nacimiento, 
        el nombre de tus mascotas o secuencias predecibles como '123456'. El uso de combinaciones débiles 
        facilita que los atacantes adivinen tus credenciales en cuestión de segundos utilizando herramientas automatizadas.

        Para crear una clave robusta, se recomienda que tenga una longitud mínima de 12 caracteres, 
        combinando letras mayúsculas, minúsculas, números y símbolos especiales (como $, #, @ o *). 
        Una excelente estrategia es utilizar 'frases de contraseña', que consisten en unir cuatro o cinco 
        palabras aleatorias que recuerdes fácilmente pero que no tengan una relación lógica evidente entre sí.

        Finalmente, el error más común y peligroso es reutilizar la misma contraseña en diferentes plataformas. 
        Si un sitio web sufre un hackeo, los atacantes probarán esa misma clave en tu banco o correo electrónico; 
        por ello, es fundamental usar contraseñas únicas para cada servicio y apoyarse en un gestor de contraseñas 
        confiable para administrarlas de forma segura.
        ''',
        'icono': '🔐',
        'color': '#e74c3c',
        'consejos': ['Usa 12+ caracteres', 'Incluye símbolos', 'No repitas contraseñas']
    },
    2: {
        'titulo': 'Antivirus',
        'contenido': '''
        Un software antivirus es una herramienta esencial diseñada para detectar, bloquear y eliminar 
        programas maliciosos antes de que causen daños en tu computadora o teléfono celular. Los antivirus 
        modernos no solo buscan virus tradicionales, sino que también te protegen contra amenazas más complejas 
        en tiempo real mientras navegas por internet o descargas archivos.

        Estos programas funcionan comparando el código de los archivos de tu sistema con una base de datos de 
        amenazas conocidas, y también mediante el análisis heurístico, que detecta comportamientos sospechosos 
        de aplicaciones desconocidas. En los teléfonos móviles, un buen antivirus puede alertarte sobre 
        aplicaciones que intentan acceder a tus datos privados o rastrear tu ubicación de forma indebida.

        Es vital comprender que un antivirus solo es efectivo si se mantiene constantemente actualizado, 
        ya que los cibercriminales crean miles de amenazas nuevas cada día. Además de tenerlo activo, 
        el usuario debe realizar análisis completos del sistema periódicamente y evitar desactivarlo, 
        incluso si un programa descargado de internet se lo solicita.
        ''',
        'icono': '🛡️',
        'color': '#3498db',
        'consejos': ['Mantén actualizado', 'Realiza análisis semanales', 'No desactives la protección']
    },
    3: {
        'titulo': 'Tipos de malware',
        'contenido': '''
        El término 'malware' proviene de la unión de las palabras 'malicious software' (software malicioso) 
        y engloba a cualquier programa diseñado para infiltrarse y dañar un dispositivo sin el consentimiento 
        del usuario. No todos los códigos dañinos actúan igual; algunos buscan destruir archivos, mientras que 
        otros prefieren mantenerse ocultos para espiar tus actividades cotidianas.

        Entre los tipos más comunes se encuentran los virus y gusanos, que se propagan infectando archivos o redes; 
        los troyanos, que se disfrazan de programas legítimos para abrir una puerta trasera a los atacantes; 
        y el spyware, diseñado exclusivamente para robar información confidencial, como los datos que tecleas 
        al entrar a la banca en línea.

        Una de las amenazas más peligrosas de la actualidad es el ransomware. Este malware secuestra los archivos 
        de tu computadora o celular cifrándolos por completo, y luego muestra una pantalla donde los criminales 
        exigen el pago de un rescate en dinero o criptomonedas para devolverte el acceso, algo que nunca se debe 
        pagar ya que no garantiza la recuperación.
        ''',
        'icono': '💀',
        'color': '#2c3e50',
        'consejos': ['No descargues de fuentes dudosas', 'Usa antivirus', 'Cuidado con los adjuntos']
    },
    4: {
        'titulo': 'Ciberataques',
        'contenido': '''
        Un ciberataque es un esfuerzo deliberado y organizado por parte de individuos o grupos para explotar 
        las vulnerabilidades de los sistemas informáticos, redes o dispositivos móviles. Estos ataques pueden 
        ir dirigidos a grandes corporaciones, pero con mucha frecuencia afectan a usuarios comunes con el 
        objetivo de robar dinero, identidades o recursos tecnológicos.

        El método más frecuente dirigido a usuarios particulares es el Phishing, que consiste en el envío de 
        correos electrónicos o mensajes de texto falsos que imitan a tu banco o proveedor de servicios. 
        Estos mensajes suelen alarmar al usuario con avisos de 'cuenta bloqueada' o 'movimiento sospechoso' 
        para obligarlo a hacer clic en un enlace que robará sus datos de acceso.

        Otros ataques comunes incluyen el 'Man-in-the-Middle' (Hombre en el medio), donde un atacante intercepta 
        la comunicación entre tu dispositivo y el sitio web que visitas, usualmente a través de redes Wi-Fi 
        públicas y sin contraseña. Por ello, realizar transacciones bancarias o comerciales conectado a redes 
        públicas representa un altísimo riesgo.
        ''',
        'icono': '🎯',
        'color': '#e67e22',
        'consejos': ['Desconfía de emails sospechosos', 'No uses WiFi público', 'Verifica las URL']
    },
    5: {
        'titulo': 'Ingeniería Social',
        'contenido': '''
        El hackeo de usuarios raramente ocurre por fallos mágicos en los sistemas de las computadoras; 
        en la mayoría de los casos, se logra mediante la ingeniería social. Esta técnica consiste en manipular 
        psicológicamente a las personas para que cometan errores de seguridad de forma voluntaria, como entregar 
        claves secretas o códigos de verificación de un solo uso.

        Los atacantes suelen suplantar la identidad de técnicos de soporte de Apple, Microsoft, o incluso a 
        ejecutivos de seguridad de tu propio banco. Utilizan un tono de urgencia, autoridad o miedo para que 
        la víctima no piense con claridad y actúe rápido, por ejemplo, solicitando que les dictes el código 
        SMS que te acaba de llegar al celular.

        Para protegerse, la regla de oro es la desconfianza legítima: ninguna entidad bancaria, ni empresa 
        tecnológica seria, te pedirá jamás tus contraseñas, pines o códigos de seguridad por teléfono, correo 
        o mensaje de texto. Si recibes una llamada de este tipo, lo correcto es colgar inmediatamente y llamar 
        tú mismo al número oficial de la entidad.
        ''',
        'icono': '🎣',
        'color': '#9b59b6',
        'consejos': ['No compartas información personal', 'Verifica la identidad', 'Desconfía de la urgencia']
    },
    6: {
        'titulo': 'Brechas de seguridad',
        'contenido': '''
        Una brecha de seguridad ocurre cuando un atacante logra evadir las defensas de una empresa o plataforma 
        digital y accede de forma ilegal a sus bases de datos confidenciales. Esto significa que los nombres, 
        correos, contraseñas e incluso tarjetas de crédito de millones de usuarios legítimos quedan expuestos 
        y a la venta en el mercado negro de internet.

        Cuando ocurre una brecha en un servicio que utilizas, tu información personal puede ser usada para 
        enviarte ataques de phishing personalizados o para intentar entrar a otras cuentas tuyas mediante 
        sistemas automatizados. Muchas veces los usuarios no se enteran de que sus datos fueron filtrados 
        hasta meses o años después del incidente.

        Existen plataformas gratuitas y seguras como 'Have I Been Pwned' que te permiten verificar si tu 
        correo electrónico ha estado involucrado en alguna brecha conocida. Si descubres que tu cuenta fue 
        afectada, la acción inmediata recomendada es cambiar la contraseña de ese servicio y de cualquier 
        otro lugar donde la hayas repetido.
        ''',
        'icono': '🔓',
        'color': '#d35400',
        'consejos': ['Cambia contraseñas regularmente', 'Usa 2FA', 'Monitorea tus cuentas']
    },
    7: {
        'titulo': 'Tips de ciberseguridad',
        'contenido': '''
        La regla más importante para proteger tus computadoras y celulares es mantener el sistema operativo 
        y todas las aplicaciones estrictamente actualizados. Las actualizaciones no solo añaden funciones nuevas, 
        sino que corrigen 'agujeros' o vulnerabilidades de seguridad que los hackers utilizan de forma activa 
        para entrar a los dispositivos sin que te des cuenta.

        El segundo pilar fundamental es activar la Autenticación de Dos Factores (2FA) en absolutamente todas 
        las cuentas que lo permitan, especialmente en correos electrónicos y aplicaciones bancarias. Esto añade 
        una capa extra de protección: incluso si un hacker logra adivinar o robar tu contraseña, no podrá 
        ingresar a tu cuenta porque no tendrá el código dinámico que llega a tu celular o aplicación de 
        autenticación.

        Finalmente, adopta el hábito de realizar copias de seguridad (backups) periódicas de tus fotos, 
        documentos y archivos importantes, guardándolos en un disco duro externo o en la nube. De esta manera, 
        si tu celular se pierde, tu computadora se daña o eres víctima de un virus que secuestra tus datos, 
        podrás restaurar toda tu información sin perder nada.
        ''',
        'icono': '💡',
        'color': '#f1c40f',
        'consejos': ['Actualiza todo', 'Activa 2FA', 'Haz backups regulares']
    },
    8: {
        'titulo': 'Firewall y protección de red',
        'contenido': '''
        Un firewall (cortafuegos) es un sistema de seguridad que actúa como una barrera entre tu red interna 
        (tu casa u oficina) y el mundo exterior (internet). Su función principal es monitorear y controlar 
        el tráfico de datos que entra y sale de tu red, bloqueando automáticamente cualquier conexión que 
        considere sospechosa o no autorizada.

        Los firewalls modernos pueden ser tanto hardware (dispositivos físicos conectados al router) como 
        software (programas instalados en tu computadora). Muchos sistemas operativos como Windows y macOS 
        incluyen firewalls integrados que, aunque están activados por defecto, muchas personas desactivan 
        sin saberlo, dejando sus equipos completamente expuestos a ataques.

        Una red Wi-Fi doméstica debe estar protegida con un firewall y además con cifrado WPA2 o WPA3. 
        Cambiar la contraseña predeterminada del router, desactivar la administración remota y ocultar el 
        nombre de tu red (SSID) son medidas complementarias que dificultan enormemente que un atacante 
        logre colarse en tu red y espiar tus comunicaciones.
        ''',
        'icono': '🔥',
        'color': '#e74c3c',
        'consejos': ['Mantén el firewall activo', 'Usa WPA2/WPA3', 'Cambia contraseña del router']
    },
    9: {
        'titulo': 'Privacidad en redes sociales',
        'contenido': '''
        Las redes sociales son una de las principales fuentes de información que los cibercriminales utilizan 
        para planificar ataques de ingeniería social. Publicar tu ubicación en tiempo real, compartir fotos 
        de tus documentos de identidad o revelar los nombres de tus familiares puede facilitar que un atacante 
        adivine tus preguntas de seguridad o te suplante en plataformas importantes.

        La configuración de privacidad de tus perfiles debe ser tu prioridad número uno: establece que solo 
        tus amigos o contactos de confianza puedan ver tus publicaciones, fotos y lista de amigos. 
        Desactiva la opción de que tu perfil aparezca en los motores de búsqueda y revisa periódicamente 
        las aplicaciones y servicios que tienen acceso a tus datos de redes sociales.

        Es crucial que evites participar en cuestionarios o juegos virales que te piden información personal 
        como "¿Cuál era el nombre de tu primera mascota?" o "¿En qué año te graduaste?", ya que estas son 
        preguntas de seguridad comunes. Los atacantes crean perfiles falsos y recopilan estos datos para 
        luego intentar acceder a tus cuentas bancarias o de correo electrónico.
        ''',
        'icono': '📱',
        'color': '#2ecc71',
        'consejos': ['Ajusta la privacidad', 'No compartas datos personales', 'Cuidado con los cuestionarios']
    },
    10: {
        'titulo': 'Deep Web y Dark Web',
        'contenido': '''
        La Deep Web (Web Profunda) es la parte de internet que no está indexada por los motores de búsqueda 
        convencionales como Google o Bing. Esto incluye bases de datos académicas, archivos gubernamentales, 
        correos electrónicos privados y páginas que requieren autenticación para acceder. La Deep Web no es 
        inherentemente peligrosa; de hecho, la mayor parte de internet se encuentra en esta categoría.

        Por otro lado, la Dark Web es un pequeño subconjunto de la Deep Web que está diseñado específicamente 
        para el anonimato. Para acceder a ella se necesita un navegador especial como Tor. Si bien la Dark Web 
        puede ser utilizada por periodistas y activistas en países con censura, también es el mercado negro 
        digital donde se venden drogas, armas, datos robados y servicios de hacking.

        Acceder a la Dark Web conlleva riesgos significativos: muchos sitios están llenos de malware, estafas 
        y contenido ilegal. Además, el simple hecho de visitar estos sitios puede alertar a tu proveedor de 
        internet y a las autoridades. Para un usuario promedio, no hay razones legítimas para explorar la 
        Dark Web, ya que los beneficios no superan los enormes riesgos de seguridad y legales.
        ''',
        'icono': '🌐',
        'color': '#34495e',
        'consejos': ['Evita la Dark Web', 'Protege tu identidad', 'Usa redes seguras']
    }
}

@app.route('/')
def index():
    """Página principal que muestra todos los elementos del menú"""
    return render_template('index.html', menu_items=menu_items)

# Rutas para las 10 páginas individuales
@app.route('/pagina1')
def pagina1():
    return render_template('pagina1.html', item=menu_items[1], item_id=1)

@app.route('/pagina2')
def pagina2():
    return render_template('pagina2.html', item=menu_items[2], item_id=2)

@app.route('/pagina3')
def pagina3():
    return render_template('pagina3.html', item=menu_items[3], item_id=3)

@app.route('/pagina4')
def pagina4():
    return render_template('pagina4.html', item=menu_items[4], item_id=4)

@app.route('/pagina5')
def pagina5():
    return render_template('pagina5.html', item=menu_items[5], item_id=5)

@app.route('/pagina6')
def pagina6():
    return render_template('pagina6.html', item=menu_items[6], item_id=6)

@app.route('/pagina7')
def pagina7():
    return render_template('pagina7.html', item=menu_items[7], item_id=7)

@app.route('/pagina8')
def pagina8():
    return render_template('pagina8.html', item=menu_items[8], item_id=8)

@app.route('/pagina9')
def pagina9():
    return render_template('pagina9.html', item=menu_items[9], item_id=9)

@app.route('/pagina10')
def pagina10():
    return render_template('pagina10.html', item=menu_items[10], item_id=10)

@app.route('/item/<int:item_id>')
def get_item(item_id):
    """Obtiene un elemento específico del menú por su ID (API)"""
    if item_id in menu_items:
        return (menu_items[item_id])
    return ({'error': 'Elemento no encontrado'}), 404

@app.route('/api/menu')
def get_menu():
    """Devuelve todos los elementos del menú en formato JSON (API)"""
    return (menu_items)

@app.route('/api/menu/<int:item_id>')
def get_menu_item(item_id):
    """Devuelve un elemento específico del menú en formato JSON (API)"""
    if item_id in menu_items:
        return (menu_items[item_id])
    return ({'error': 'Elemento no encontrado'}), 404

@app.errorhandler(404)
def page_not_found(e):
    """Manejo de errores 404"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_server_error(e):
    """Manejo de errores 500"""
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)