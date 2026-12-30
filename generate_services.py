import json

data = [
    {"tab": "manos-pies", "title": "Manos y Pies", "categories": [
        {"name": "Manicuría", "items": [
            {"name": "Manicuría sin Esmaltado", "desc": "Tratamiento de cuidado y prolijidad de las uñas naturales, incluyendo limado y trabajo de cutículas, sin aplicación de esmalte.", "cash": "22.000", "list": "24.200", "time": "30'", "best": False},
            {"name": "Manicuría con Esmaltado Tradicional", "desc": "Cuidado y embellecimiento de las uñas naturales, con limado, prolijidad de cutículas y esmaltado tradicional.", "cash": "25.000", "list": "27.500", "time": "45'", "best": False},
            {"name": "Manicuría con Esmaltado Semipermanente", "desc": "Esmaltado de larga duración que aporta brillo y color a tus uñas, con un acabado prolijo y resistente.", "cash": "26.000", "list": "28.600", "time": "60'", "best": False},
            {"name": "Kapping", "desc": "Refuerzo de la uña natural mediante una capa de gel que aporta mayor resistencia y ayuda a prevenir quiebres.", "cash": "36.000", "list": "39.600", "time": "90'", "best": False},
            {"name": "Service Esculpidas (Gel, Polygel)", "desc": "Mantenimiento del service, renovando el crecimiento y devolviendo a las uñas un acabado prolijo y uniforme.", "cash": "38.000", "list": "41.800", "time": "90'", "best": False},
            {"name": "Soft Gel", "desc": "Sistema de extensiones con tips que permite lograr uñas más largas, uniformes y con un acabado natural.", "cash": "38.000", "list": "41.800", "time": "90'", "best": False},
            {"name": "Full Set Esculpidas (Gel, Polygel)", "desc": "Extensión de uñas para lograr el largo y la forma deseados, con un acabado personalizado.", "cash": "41.000", "list": "42.900", "time": "120'", "best": False}
        ]},
        {"name": "Estética de Pies", "items": [
            {"name": "Belleza de Pies sin Esmaltado", "desc": "Tratamiento estético que incluye limado de uñas, prolijidad de cutículas y emprolijado de talones mediante torno, para lograr pies cuidados y prolijos.", "cash": "26.000", "list": "28.600", "time": "30'", "best": False},
            {"name": "Belleza de Pies con Esmaltado Semipermanente o Tradicional", "desc": "Tratamiento estético que incluye cuidado de uñas, cutículas y talones mediante torno, finalizando con esmaltado a elección.", "cash": "30.000", "list": "33.000", "time": "60'", "best": False},
            {"name": "Pedicuría sin Esmaltado", "desc": "Tratamiento específico para el cuidado de los pies que trabaja sobre uñas encarnadas, callosidades y onicomicosis, utilizando instrumental profesional y bisturí para tratar las durezas más profundas.", "cash": "35.000", "list": "38.500", "time": "50'", "best": False},
            {"name": "Pedicuría con Esmaltado Semipermanente o Tradicional", "desc": "Tratamiento que trabaja sobre uñas encarnadas, callosidades y onicomicosis, mediante instrumental profesional y bisturí, finalizando con esmaltado a elección.", "cash": "38.000", "list": "41.800", "time": "60'", "best": False}
        ]},
        {"name": "Cuidado &amp; Relax", "items": [
            {"name": "Spa de Manos", "desc": "Experiencia de cuidado que combina exfoliación e hidratación para suavizar la piel y brindar una sensación de bienestar.", "cash": "19.000", "list": "20.900", "time": "30'", "best": True},
            {"name": "Spa de Pies", "desc": "Experiencia de cuidado que combina exfoliación e hidratación para suavizar la piel y brindar una sensación de bienestar.", "cash": "22.000", "list": "24.200", "time": "40'", "best": True},
            {"name": "Promo Spa Manos y Pies", "cash": "39.000", "list": "42.900", "time": "90'", "best": True}
        ]}
    ]},
    {"tab": "peluqueria", "title": "Peluquería", "categories": [
        {"name": "Cortes", "items": [
            {"name": "Corte Dama", "desc": "Incluye Lavado y Modelado", "cash": "32.000", "list": "35.200", "time": "60'", "best": False},
            {"name": "Corte Hombre", "desc": "Incluye Lavado y Modelado", "cash": "26.000", "list": "28.600", "time": "40'", "best": False},
            {"name": "Corte Flequillo", "cash": "8.000", "list": "8.800", "time": "20'", "best": False},
            {"name": "Corte Niño/a (Hasta 7 años)", "desc": "Incluye Lavado y Modelado", "cash": "20.000", "list": "22.000", "time": "30'", "best": False}
        ]},
        {"name": "Tintura/Decoloración", "items": [
            {"name": "Tintura (Desde)", "desc": "Alfaparf / L'Oreal Majirel / Tinturas sin Amoniaco", "cash": "50.000", "list": "75.900", "time": "120'", "best": False, "promo": True},
            {"name": "Reflejos Hombre Desde", "cash": "85.000", "list": "93.500", "time": "--", "best": False},
            {"name": "Reflejos / Mechas / Balayage (Desde)", "cash": "170.000", "list": "187.000", "time": "--", "best": False}
        ]},
        {"name": "Tratamientos Nutritivos", "items": [
            {"name": "Biotina", "desc": "Fortalece la fibra del cabello, aporta brillo y ayuda a prevenir el quiebre.", "cash": "60.000", "list": "66.000", "time": "90'", "best": False},
            {"name": "Cauterización Células Madres", "desc": "Sella la fibra capilar aportando elasticidad, hidratación y reparación.", "cash": "50.000", "list": "55.000", "time": "90'", "best": False, "promo": True},
            {"name": "Baño de Crema Karseell", "desc": "Combina la maca y el colágeno, aportando resistencia, brillo y una hidratación extrema de raíz a puntas.", "cash": "50.000", "list": "55.000", "time": "90'", "best": False, "promo": True},
            {"name": "Ampolla", "desc": "Hidrata y nutre de una forma más profunda la fibra capilar, aportando brillo y sedosidad. Incluye lavado y secado.", "cash": "35.000", "list": "38.500", "time": "90'", "best": False}
        ]},
        {"name": "Tratamientos Alisantes", "items": [
            {"name": "Alisado (Desde)", "desc": "Ideal para bajar el frizz y volumen del cabello, dejándolo lacio.", "cash": "80.000", "list": "88.000", "time": "120'", "best": False},
            {"name": "Keratina (Desde)", "desc": "Nutre el cabello, ayudando a reducir el frizz y el volumen, aportando suavidad y brillo.", "cash": "80.000", "list": "88.000", "time": "120'", "best": False}
        ]},
        {"name": "Otros Tratamientos", "items": [
            {"name": "Peinado para Fiestas (Desde)", "cash": "70.000", "list": "77.000", "time": "--", "best": False},
            {"name": "Trenzas", "desc": "Incluye Lavado y Brushing", "cash": "45.000", "list": "49.500", "time": "--", "best": False},
            {"name": "Lavado y Secado", "cash": "25.000", "list": "27.500", "time": "--", "best": False},
            {"name": "Planchita (Desde)", "cash": "45.000", "list": "49.500", "time": "--", "best": False},
            {"name": "Brushing (Desde)", "cash": "35.000", "list": "38.500", "time": "--", "best": False}
        ]}
    ]},
    {"tab": "pestanas-cejas", "title": "Pestañas y Cejas", "categories": [
        {"name": "Pestañas", "items": [
            {"name": "Lifting de Pestañas + Tinte y Botox", "desc": "Realza la curvatura natural de las pestañas, aportando definición y un aspecto más elevado", "cash": "40.000", "list": "44.000", "time": "60'", "best": False}
        ]},
        {"name": "Extensiones", "items": [
            {"name": "Full Service Clásicas", "desc": "Se aplica una extensión sobre cada pestaña natural, logrando un resultado delicado, elegante y definido.", "cash": "42.000", "list": "46.200", "time": "120'", "best": False},
            {"name": "Service Clásicas", "desc": "Se aplica una extensión sobre cada pestaña natural, logrando un resultado delicado, elegante y definido.", "cash": "40.000", "list": "44.000", "time": "90'", "best": False},
            {"name": "Full Service Efecto Rimmel", "desc": "Un efecto natural, pero con un acabado similar al de la máscara de pestañas, brindando mayor longitud, curvatura y definición.", "cash": "44.000", "list": "48.400", "time": "120'", "best": False},
            {"name": "Service Efecto Rimmel", "desc": "Un efecto natural, pero con un acabado similar al de la máscara de pestañas, brindando mayor longitud, curvatura y definición.", "cash": "43.000", "list": "47.300", "time": "90'", "best": False},
            {"name": "Full Volumen", "desc": "Ideal para quienes buscan mayor volumen, intensidad y un aspecto más negro y marcado, especialmente en pestañas finas o delgadas.", "cash": "50.000", "list": "55.000", "time": "120'", "best": False},
            {"name": "Service Volumen", "desc": "Ideal para quienes buscan mayor volumen, intensidad y un aspecto más negro y marcado, especialmente en pestañas finas o delgadas.", "cash": "48.000", "list": "52.800", "time": "120'", "best": False},
            {"name": "Remoción", "cash": "17.000", "list": "18.700", "time": "20'", "best": False}
        ]},
        {"name": "Tecnológicas", "desc": "Una nueva tecnología de abanicos prearmados que, al aplicarse, se entrelazan generando un efecto de mayor cantidad y densidad. Permiten una aplicación más rápida y brindan una duración aproximada de 4 semanas.", "items": [
            {"name": "Full Tecnológicas 2D", "cash": "47.000", "list": "51.700", "time": "90'", "best": False},
            {"name": "Service Tecnológicas 2D", "cash": "45.000", "list": "49.500", "time": "90'", "best": False},
            {"name": "Full Tecnológicas 4D", "cash": "49.000", "list": "53.900", "time": "90'", "best": False},
            {"name": "Service Tecnológicas 4D", "cash": "47.000", "list": "51.700", "time": "90'", "best": False},
            {"name": "Full Tecnológicas 5D", "cash": "52.000", "list": "57.200", "time": "120'", "best": False},
            {"name": "Service Tecnológicas 5D", "cash": "50.000", "list": "55.000", "time": "120'", "best": False},
            {"name": "Full Tecnológicas 6D", "cash": "55.000", "list": "60.500", "time": "120'", "best": False},
            {"name": "Service Tecnológicas 6D", "cash": "53.000", "list": "58.300", "time": "120'", "best": False}
        ]},
        {"name": "Cejas", "items": [
            {"name": "Perfilado de Cejas", "desc": "Diseño y definición de cejas para lograr una forma armónica, respetando su estructura natural. Se realiza con pinza y perfilador para retirar únicamente los pelitos necesarios.", "cash": "18.000", "list": "19.800", "time": "30'", "best": False},
            {"name": "Perfilado de Cejas y Henna", "desc": "Incluye diseño y perfilado de cejas, acompañado de henna para aportar color y definición. Su efecto puede durar aproximadamente entre 7 y 14 días sobre la piel y hasta 4 semanas en el vello, dependiendo del tipo de piel y los cuidados posteriores.", "cash": "31.000", "list": "34.100", "time": "45'", "best": False},
            {"name": "Laminado de Cejas y Perfilado", "desc": "Ordena, direcciona y estiliza los pelitos de las cejas, logrando una apariencia más definida.", "cash": "35.000", "list": "38.500", "time": "60'", "best": False},
            {"name": "Laminado de Cejas y Perfilado + Henna", "desc": "Tratamiento que combina laminado, diseño y perfilado de cejas con aplicación de henna para lograr una mirada más definida y unas cejas prolijas y estilizadas.", "cash": "42.000", "list": "46.200", "time": "60'", "best": False},
            {"name": "Microblading", "desc": "Técnica de maquillaje semipermanente que consiste en realizar trazos finos similares al vello natural, para definir, rellenar y dar mayor densidad visual a las cejas.", "cash": "Consultar", "list": "", "time": "--", "best": False}
        ]},
        {"name": "Combos", "items": [
            {"name": "Lifting Completo + Laminado + Perfilado", "cash": "65.000", "list": "71.500", "time": "90'", "best": False},
            {"name": "Lifting Completo + Perfilado", "cash": "53.000", "list": "58.300", "time": "60'", "best": False}
        ]}
    ]},
    {"tab": "cosmiatria", "title": "Cosmiatría", "categories": [
        {"name": "Tratamientos Faciales", "items": [
            {"name": "Higiene Facial + Ozonoterapia", "desc": "Higienización profunda, extracciones según necesidad de la piel y máscara personalizada. Ayuda a eliminar impurezas y mejorar la luminosidad", "cash": "50.000", "list": "55.000", "time": "90'", "best": True},
            {"name": "Higiene Facial + Dermaplaning", "desc": "Exfoliación superficial con bisturí que elimina células muertas y vello fino, dejando la piel más suave, lisa y luminosa.", "cash": "60.000", "list": "66.000", "time": "90'", "best": False},
            {"name": "Higiene Facial + Radiofrecuencia", "desc": "Combina higiene facial con radiofrecuencia para estimular la producción de colágeno y mejorar la firmeza y elasticidad de la piel.", "cash": "60.000", "list": "66.000", "time": "90'", "best": False},
            {"name": "Peeling de Verano", "desc": "Tratamiento de renovación superficial que ayuda a mejorar la textura, luminosidad y apariencia de manchas e imperfecciones.", "cash": "55.000", "list": "60.500", "time": "90'", "best": False},
            {"name": "Dermapen + Activos Personalizados", "desc": "Tratamiento adaptado a cada piel. Se seleccionan activos específicos para trabajar hidratación, manchas, oleosidad, luminosidad, textura y signos de envejecimiento.", "cash": "60.000", "list": "66.000", "time": "90'", "best": False},
            {"name": "Dermapen + Exoxomas", "desc": "Microneedling combinado con exoxomas para acompañar la renovación cutánea y mejorar la textura y luminosidad.", "cash": "60.000", "list": "66.000", "time": "90'", "best": False},
            {"name": "Dermapen + PDRN Salmon", "desc": "Tratamiento de microneedling con PDRN, orientado a revitalizar la piel y mejorar progresivamente su aspecto y uniformidad.", "cash": "70.000", "list": "77.000", "time": "90'", "best": False},
            {"name": "Collagenina", "desc": "Tratamiento premium de acción reafirmante con colágeno suizo/italiano, orientado a mejorar la firmeza y elasticidad de la piel.", "cash": "70.000", "list": "77.000", "time": "90'", "best": False},
            {"name": "Fillerina", "desc": "Tratamiento rejuvenecedor a base de 12 ácidos hialurónicos, enfocado en mejorar la hidratación y apariencia de la piel.", "cash": "70.000", "list": "77.000", "time": "90'", "best": False},
            {"name": "Hidratación de Labios", "desc": "Tratamiento adicional para sumar a cualquiera de tus sesiones y aportar hidratación y suavidad a los labios.", "cash": "30.000", "list": "33.000", "time": "30'", "best": False}
        ]},
        {"name": "Tratamientos Corporales", "items": [
            {"name": "Higiene + Pulido de Espalda", "desc": "Higiene profunda y exfoliación para eliminar impurezas y mejorar la textura de la piel de la espalda. Incluye ozonoterapia.", "cash": "60.000", "list": "66.000", "time": "70'", "best": False}
        ]}
    ]},
    {"tab": "masajes", "title": "Masajes", "categories": [
        {"name": "Relajación y Desconexión", "items": [
            {"name": "Masaje Relajante", "desc": "Ideal para reducir el estrés y la ansiedad, proporcionando una profunda sensación de relajación y bienestar general.", "cash": "44.000", "list": "48.400", "time": "60'", "best": False},
            {"name": "Reflexología", "desc": "Masaje de pies en el que, mediante la aplicación de presión sobre determinados puntos, buscamos generar relajación y alivio del estrés.", "cash": "44.000", "list": "48.400", "time": "60'", "best": False},
            {"name": "Masaje Craneal + Piernas Cansadas", "desc": "Ideal si buscás desconectar y relajarte profundamente, aliviando la sensación de cansancio y tensión acumulada.", "cash": "44.000", "list": "48.400", "time": "60'", "best": False},
            {"name": "Masaje Kobido", "desc": "Masaje facial que combina movimientos suaves y precisos para rejuvenecer la piel y mejorar la circulación energética.", "cash": "44.000", "list": "48.400", "time": "60'", "best": False},
            {"name": "Spa de Pies + Masajes", "desc": "Un ritual de bienestar para tus pies que combina exfoliación y aplicación de mascarilla, seguido de masajes relajantes con aceites y cremas. Una experiencia que ayuda a suavizar la piel, aliviar tensiones y brindar una agradable sensación de descanso.", "cash": "44.000", "list": "48.400", "time": "60'", "best": False},
            {"name": "Masaje con Piedras Calientes", "desc": "Gracias al uso de piedras volcánicas, ayuda a relajar profundamente los músculos, aliviar contracturas y mejorar la circulación.", "cash": "50.000", "list": "55.000", "time": "60'", "best": False},
            {"name": "Masaje Premium", "desc": "Una sesión pensada para lograr el balance perfecto entre relajación y cuidado. Incluye 60 minutos de masajes descontracturantes + 30 minutos de una pequeña higiene facial + masajes capilares y faciales.", "cash": "60.000", "list": "66.000", "time": "90'", "best": True},
            {"name": "Masaje Ayurveda", "desc": "A través de aceites tibios y movimientos suaves, buscamos calmar el sistema nervioso y lograr una profunda relajación.", "cash": "60.000", "list": "66.000", "time": "90'", "best": False},
            {"name": "Masaje con Reiki", "desc": "Una combinación ideal para relajar el cuerpo y equilibrar la energía. Incluye 60 minutos de masaje relajante + 30 minutos de Reiki.", "cash": "60.000", "list": "66.000", "time": "90'", "best": False},
            {"name": "Desconexión Total", "desc": "Una experiencia pensada para olvidarte de todo y regalarte un momento para vos. Libera tensiones, desconecta de la rutina y alcanza un estado de profunda relajación.", "cash": "60.000", "list": "66.000", "time": "90'", "best": False}
        ]},
        {"name": "Descontracturantes y Terapéuticos", "items": [
            {"name": "Masaje Descontracturante", "desc": "Perfecto para aliviar contracturas y tensiones musculares acumuladas.", "cash": "44.000", "list": "48.400", "time": "60'", "best": False},
            {"name": "Masaje Strong", "desc": "Enfocado en trabajar áreas muy contracturadas mediante la aplicación de una presión más intensa sobre los tejidos profundos.", "cash": "60.000", "list": "66.000", "time": "60'", "best": False}
        ]},
        {"name": "Corporales y Estéticos", "items": [
            {"name": "Drenaje Linfático", "desc": "Masaje suave y ligero que trabaja sobre el sistema circulatorio, ayudando a movilizar los líquidos del organismo y eliminar sustancias acumuladas.", "cash": "44.000", "list": "48.400", "time": "60'", "best": False},
            {"name": "Maderoterapia", "desc": "Masaje realizado con instrumentos de madera, ideal para trabajar la celulitis, tonificar el cuerpo y complementar los tratamientos corporales.", "cash": "44.000", "list": "48.400", "time": "60'", "best": False}
        ]},
        {"name": "Combos", "desc": "Cada combo es por zona.", "items": [
            {"name": "Full Reductor", "desc": "• 20 min de maderoterapia: ayuda a moldear y trabajar la zona.<br>• 20 min de drenaje: favorece la eliminación de líquidos y toxinas.<br>• 20 min de electrodos: ayuda a tonificar y reafirmar el músculo.", "cash": "44.000", "list": "48.400", "time": "60'", "best": False},
            {"name": "Express Modelador", "desc": "• 20 min de maderoterapia.<br>• 10 min de electrodos.", "cash": "34.000", "list": "37.400", "time": "30'", "best": False}
        ]},
        {"name": "Packs", "items": [
            {"name": "4 Sesiones Full Reductor", "cash": "150.000", "list": "165.000", "time": "--", "best": False},
            {"name": "4 Sesiones Express", "cash": "110.000", "list": "121.000", "time": "--", "best": False}
        ]}
    ]},
    {"tab": "holistico", "title": "Holístico & Extras", "categories": [
        {"name": "Servicios Holísticos", "items": [
            {"name": "Reiki y Piedras", "desc": "Sesión de armonización energética que combina Reiki y cristales para favorecer la relajación y el bienestar integral.", "cash": "48.000", "list": "52.800", "time": "90'", "best": False},
            {"name": "Registros Akáshicos", "desc": "Espacio de conexión espiritual para recibir orientación, explorar aprendizajes, patrones y situaciones personales.", "cash": "60.000", "list": "66.000", "time": "90'", "best": False},
            {"name": "Carta Numerológica", "desc": "Herramienta de autoconocimiento que, a partir de tu fecha de nacimiento y nombre completo, revela tu energía personal, tus potenciales y los desafíos que venís a atravesar.", "cash": "50.000", "list": "55.000", "time": "60'", "best": True},
            {"name": "Reiki + Péndulo + Piedras + Visualizaciones", "desc": "Combinación de distintas herramientas energéticas para trabajar la armonización, la relajación y la conexión personal.", "cash": "62.000", "list": "68.200", "time": "90'", "best": False},
            {"name": "Rito del Útero + Linaje Paterno + Niño Interior", "desc": "Encuentro de conexión y trabajo interior para explorar vínculos familiares, experiencias de la infancia y patrones emocionales, desde el autoconocimiento y la reflexión.", "cash": "75.000", "list": "82.500", "time": "Mín. 90' (puede extenderse)", "best": True}
        ]},
        {"name": "Servicios Adicionales", "items": [
            {"name": "Maquillaje Social, Quinceañeras / Novias / Madrinas", "cash": "Consultar", "list": "", "time": "--", "best": False}
        ]}
    ]},
    {"tab": "depilacion", "title": "Depilación Láser", "categories": [
        {"name": "Alma Soprano Ice Original", "desc": "Una de las tecnologías más reconocidas por su eficacia, comodidad y seguridad. El tratamiento ayuda a reducir hasta un 90% del vello de forma progresiva, dejando la piel cada vez más suave.", "note": "Próximas jornadas: Martes 19/01 y Miércoles 20/01", "items": []},
        {"name": "Combos y Precios", "desc": "Promociones y combos disponibles:", "footer": "¡También podés armar tu propio combo! Superando las tres zonas tenés un 15% de descuento en el total.", "items": [
            {"name": "Combo 1", "desc": "Pierna completa + cavado completo + tira de cola", "cash": "45.000", "list": "", "time": "--", "best": False},
            {"name": "Combo 2", "desc": "Pierna completa + axilas + bozo", "cash": "36.500", "list": "", "time": "--", "best": False},
            {"name": "Combo 3", "desc": "Bozo + Mentón y cuello + axilas", "cash": "26.400", "list": "", "time": "--", "best": False},
            {"name": "Combo 4", "desc": "Abdomen completo + espalda completa + pecho", "cash": "43.400", "list": "", "time": "--", "best": False},
            {"name": "Combo 5", "desc": "Pierna completa + cavado completo + tira de cola + axilas + bozo + mentón", "cash": "65.900", "list": "", "time": "--", "best": False},
            {"name": "Combo 6", "desc": "Brazo completo + Abdomen + pierna completa", "cash": "47.600", "list": "", "time": "--", "best": False},
            {"name": "Combo 7", "desc": "Cavado bikini + axilas + bozo", "cash": "25.500", "list": "", "time": "--", "best": False}
        ]}
    ]},
    {"tab": "aparatologia", "title": "Aparatología", "categories": [
        {"name": "INDIBA", "compact": True, "desc": "Tratamiento no invasivo de radiofrecuencia que combina efectos térmicos y subtérmicos para estimular la regeneración celular, mejorar la circulación y aliviar el dolor.<br>¿Qué beneficios tiene?<br>• Atenúa arrugas, bolsas y ojeras.<br>• Combate la flacidez.<br>• Reduce la celulitis.<br>• Alivia dolores musculares o articulares.", "note": "Próxima jornada: Jueves 07/01", "items": [
            {"name": "Rostro con Papada", "cash": "53.000", "list": "58.300", "time": "--", "best": False},
            {"name": "Rostro, Papada, Cuello y Escote", "cash": "60.000", "list": "66.000", "time": "--", "best": False},
            {"name": "Brazos", "cash": "40.000", "list": "44.000", "time": "--", "best": False},
            {"name": "Abdomen Bajo", "cash": "43.000", "list": "47.300", "time": "--", "best": False},
            {"name": "Abdomen Completo", "cash": "60.000", "list": "66.000", "time": "--", "best": False},
            {"name": "Flancos", "cash": "39.000", "list": "43.000", "time": "--", "best": False},
            {"name": "Muslos", "cash": "53.000", "list": "58.300", "time": "--", "best": False},
            {"name": "Cara Interna de la Pierna", "cash": "42.000", "list": "46.200", "time": "--", "best": False},
            {"name": "Línea de Sostén", "cash": "39.000", "list": "43.000", "time": "--", "best": False},
            {"name": "Glúteos", "cash": "53.000", "list": "58.300", "time": "--", "best": False},
            {"name": "Subglúteos", "cash": "42.000", "list": "46.200", "time": "--", "best": False},
            {"name": "Pantalón de Montar", "cash": "43.000", "list": "47.300", "time": "--", "best": False},
            {"name": "Promoción por Cantidad de Zonas", "desc": "• 2 zonas: 10% OFF<br>• 3 o más zonas: 20% OFF", "cash": "Consultar", "list": "", "time": "--", "best": False, "promo": True, "wide": True}
        ]},
        {"name": "HIFU 12D MAX", "compact": True, "desc": "Sistema de Rejuvenecimiento y Remodelación Corporal.<br>Indicado para quienes buscan:<br>• Prevenir y tratar arrugas.<br>• Más firmeza y tensado de la piel.<br>• Reducción de depósitos grasos.<br>• Estimular el colágeno sin procedimientos invasivos.", "note": "Próxima jornada: Miércoles 13/01", "items": [
            {"name": "Rostro con Papada", "cash": "63.000", "list": "69.300", "time": "--", "best": False},
            {"name": "Rostro, Papada, Cuello y Escote", "cash": "70.000", "list": "77.000", "time": "--", "best": False},
            {"name": "Brazos", "cash": "50.000", "list": "55.000", "time": "--", "best": False},
            {"name": "Abdomen Bajo", "cash": "53.000", "list": "58.300", "time": "--", "best": False},
            {"name": "Abdomen Completo", "cash": "70.000", "list": "77.000", "time": "--", "best": False},
            {"name": "Flancos", "cash": "49.000", "list": "53.900", "time": "--", "best": False},
            {"name": "Muslos", "cash": "63.000", "list": "69.300", "time": "--", "best": False},
            {"name": "Cara Interna de la Pierna", "cash": "52.000", "list": "57.200", "time": "--", "best": False},
            {"name": "Línea de Sostén", "cash": "49.000", "list": "53.900", "time": "--", "best": False},
            {"name": "Glúteos", "cash": "63.000", "list": "69.300", "time": "--", "best": False},
            {"name": "Subglúteos", "cash": "52.000", "list": "57.200", "time": "--", "best": False},
            {"name": "Pantalón de Montar", "cash": "53.000", "list": "58.300", "time": "--", "best": False},
            {"name": "PROMO 20% OFF", "desc": "En la zona de menor valor haciendo 3 o más.", "cash": "Consultar", "list": "", "time": "--", "best": False, "promo": True, "wide": True}
        ]},
        {"name": "Láser ND YAG", "desc": "El Láser ND YAG es una tecnología versátil que permite tratar diferentes afecciones de manera segura y eficaz.", "note": "Próxima jornada: Martes 19/01", "items": [
            {"name": "Arañitas Vasculares", "desc": "Ayuda a disminuir la apariencia de pequeños vasos sanguíneos visibles en piernas y rostro.", "cash": "Consultar", "list": "", "list_note": "Según la zona a tratar", "time": "--", "best": False},
            {"name": "Onicomicosis", "desc": "Tratamiento complementario para hongos en las uñas, contribuyendo a mejorar su aspecto y recuperación.", "cash": "Consultar", "list": "", "list_note": "Según la zona a tratar", "time": "--", "best": False},
            {"name": "Manchas", "desc": "Ayuda a atenuar manchas superficiales y unificar el tono de la piel.", "cash": "Consultar", "list": "", "list_note": "Según la zona a tratar", "time": "--", "best": False},
            {"name": "Peeling Hollywood", "desc": "Procedimiento facial no invasivo que utiliza una mascarilla de carbón activado y Láser ND YAG para limpiar profundamente la piel, mejorar la luminosidad, minimizar poros y dejar el rostro más uniforme y radiante.", "cash": "80.000", "list": "", "time": "--", "best": False},
            {"name": "Despigmentación en Zonas Oscuras", "desc": "Fragmenta el exceso de melanina de forma selectiva para aclarar manchas sin dañar en exceso la piel sana de alrededor.<br>Zonas: Axilas, Entrepierna y Tira de cola.", "cash": "Consultar", "list": "", "list_note": "Según la zona a tratar", "time": "--", "best": False}
        ]},
        {"name": "Liposonix 18 Pro Max", "compact": True, "desc": "Tratamiento corporal no invasivo que utiliza tecnología de ultrasonido para trabajar sobre la grasa localizada y ayudar a modelar la silueta.<br>¿Qué beneficios tiene?<br>• Ayuda a reducir la grasa localizada.<br>• Mejora el contorno corporal.<br>• Trabaja zonas resistentes a la dieta y al ejercicio.<br>• Ayuda a definir y estilizar la figura.", "note": "Próxima jornada: Miércoles 20/01", "items": [
            {"name": "Abdomen Completo + Flancos", "cash": "60.000", "list": "66.000", "time": "--", "best": False},
            {"name": "Abdomen Bajo", "cash": "40.000", "list": "44.000", "time": "--", "best": False},
            {"name": "Brazos", "cash": "40.000", "list": "44.000", "time": "--", "best": False},
            {"name": "Tira de Corpiño", "cash": "35.000", "list": "38.500", "time": "--", "best": False},
            {"name": "Aductores", "cash": "48.000", "list": "52.800", "time": "--", "best": False},
            {"name": "Pantalón de Montar", "cash": "48.000", "list": "52.800", "time": "--", "best": False},
            {"name": "Glúteos y Subglúteos", "cash": "55.000", "list": "60.500", "time": "--", "best": False},
            {"name": "Promociones por Cantidad de Zonas", "desc": "• 2 zonas: 10% OFF<br>• 3 zonas: 15% OFF", "cash": "Consultar", "list": "", "time": "--", "best": False, "promo": True}
        ]}
    ]},
    {"tab": "nutricion", "title": "Nutrición", "categories": [
        {"name": "Nutrición con Profesional", "items": [
            {"name": "Nutrición Clínica", "cash": "Consultar", "list": "", "time": "--", "best": False},
            {"name": "Salud Digestiva", "cash": "Consultar", "list": "", "time": "--", "best": False},
            {"name": "Educación Alimentaria", "cash": "Consultar", "list": "", "time": "--", "best": False},
            {"name": "Planes de Alimentación Personalizados", "cash": "Consultar", "list": "", "time": "--", "best": False},
            {"name": "Acompañamiento Profesional y Personalizado", "cash": "Consultar", "list": "", "time": "--", "best": True}
        ]}
    ]},
    {"tab": "gift-cards", "title": "Gift Cards", "desc": "Combos de referencia. Las Gift Cards se pueden armar con todos los servicios que ofrecemos, además de productos y montos de dinero.", "categories": [
        {"columns": [
            {"name": "Combo 1", "items": [
                {"name": "Spa de Manos y Pies + Aromaterapia", "cash": "43.000", "list": "47.300", "time": "--", "best": False}
            ]},
            {"name": "Combo 2", "items": [
                {"name": "Masaje Kobido", "cash": "44.000", "list": "48.400", "time": "--", "best": False}
            ]}
        ]},
        {"columns": [
            {"name": "Combo 3", "items": [
                {"name": "Manicuria con semi + Belleza de pies con semi", "cash": "56.000", "list": "61.600", "time": "--", "best": False}
            ]},
            {"name": "Combo 4", "items": [
                {"name": "Masaje Premium (90 min.)", "cash": "60.000", "list": "66.000", "time": "--", "best": False}
            ]}
        ]},
        {"columns": [
            {"name": "Combo 5", "items": [
                {"name": "Sesion de Reiki + Pendulo + Visualizaciones", "cash": "62.000", "list": "68.200", "time": "--", "best": False}
            ]},
            {"name": "Combo 6", "items": [
                {"name": "Lifting de Pestañas + Masajes Podales", "cash": "62.000", "list": "68.200", "time": "--", "best": False}
            ]}
        ]},
        {"columns": [
            {"name": "Combo 7", "items": [
                {"name": "Higiene Facial con Ozonoterapia + Masajes Podales", "cash": "72.000", "list": "79.200", "time": "--", "best": False}
            ]},
            {"name": "Combo 8", "items": [
                {"name": "Peeling Hollywood", "cash": "80.000", "list": "88.000", "time": "--", "best": False}
            ]}
        ]},
        {"columns": [
            {"name": "Combo 9", "items": [
                {"name": "Masaje Relajante + Spa de Manos y Pies", "cash": "83.000", "list": "91.300", "time": "--", "best": False}
            ]},
            {"name": "Combo 10", "items": [
                {"name": "Higiene Facial + Reflexologia", "cash": "94.000", "list": "103.400", "time": "--", "best": False}
            ]}
        ]}
    ]},
    {"tab": "actividades", "title": "Nuestras Actividades", "categories": [
        {"name": "Clases", "items": []},
        {"name": "Yoga", "desc": "Clases combinadas de Hatha Yoga, Yoga con elementos y Esferodinamia.<br>Martes y Jueves 9 hs, 17 hs y 18.30 hs.<br>Duración: 1 hora 15´.", "items": []},
        {"name": "Yoga + Esferodinamia", "desc": "Clase combinada con ambas disciplinas.<br>Miércoles 18.30 hs.<br>Duración: 1 hora 15´.", "items": []},
        {"name": "Esferodinamia / Esferokinesis", "desc": "Movimiento sobre esferas, clases combinadas, suaves, dinámicas, con elementos. Disciplina integral a conciencia y divertida.<br>Viernes 18.30 hs.<br>Duración: 1 hora 15´.", "items": []}
    ]}
]

html = """
    <section class="services-section" id="servicios">
        <div class="container">
            <div class="section-title">
                <h2>Nuestros Servicios</h2>
                <div class="divider"></div>
                <p>Descubrí un espacio pensado para tu bienestar y belleza</p>
            </div>

            <div class="menu-container">
                <div class="menu-tabs">
"""

visible_tabs = [tab for tab in data if tab.get("show_tab", True)]
for i, tab in enumerate(visible_tabs):
    active = ' active' if i == 0 else ''
    html += f'                    <button class="menu-tab{active}" data-target="{tab["tab"]}">{tab["title"]}</button>\n'

html += """                </div>
                <div class="menu-content">
"""

def render_card(item, indent="                            "):
    best = ' promo-badge' if item.get("promo", False) else (' best-seller' if item.get("best", False) else '')
    wide = ' promo-wide' if item.get("wide", False) else ''
    cash = f'${item["cash"]}' if item["cash"] != 'Consultar' else 'Consultar'
    list_val = f'${item["list"]}' if item.get("list", "Consultar") != 'Consultar' else 'Consultar'
    list_price = f'{list_val} <span>Lista</span>' if item.get("list", "") != '' else item.get("list_note", "")
    time_icon = f'<i class="far fa-clock"></i> {item["time"]}' if item.get("time", "--") != '--' else ''
    desc_html = f'<div class="service-desc">{item["desc"]}</div>' if item.get("desc") else ''
    inner = indent + "    "
    return f"""{indent}<div class="service-card{best}{wide}">
{inner}<div class="service-name">{item["name"]}</div>
{inner}{desc_html}
{inner}<div class="service-details-row">
{inner}    <div class="service-duration">{time_icon}</div>
{inner}    <div class="service-prices">
{inner}        <div class="price-cash">{cash} <span>{ "Efectivo" if cash != "Consultar" else ""}</span></div>
{inner}        {f'<div class="price-list">{list_price}</div>' if list_price else ''}
{inner}    </div>
{inner}</div>
{indent}</div>
"""

for i, tab in enumerate(data):
    active = ' active' if i == 0 else ''
    html += f'                    <div class="menu-category{active}" id="{tab["tab"]}">\n'
    if tab.get("desc"):
        html += f'                        <p class="category-desc">{tab["desc"]}</p>\n'
    
    for cat in tab["categories"]:
        if "columns" in cat:
            html += '                        <div class="service-grid combo-pair-grid">\n'
            for col in cat["columns"]:
                html += f"""                            <div class="combo-column">
                                <div class="category-header">
                                    <h3>{col["name"]}</h3>
                                    <div class="line"></div>
                                </div>
"""
                for item in col["items"]:
                    html += render_card(item, "                                ")
                html += "                            </div>\n"
            html += "                        </div><br>\n"
            continue
        cat_desc = f'                        <p class="category-desc">{cat["desc"]}</p>\n' if cat.get("desc") else ''
        cat_note = f'                        <p class="category-note"><strong>{cat["note"]}</strong></p>\n' if cat.get("note") else ''
        html += f"""                        <div class="category-header">
                            <h3>{cat["name"]}</h3>
                            <div class="line"></div>
                        </div>
{cat_desc}{cat_note}"""
        if cat["items"]:
            grid_class = 'service-grid compact-service-grid' if cat.get("compact", False) else 'service-grid'
            html += f'                        <div class="{grid_class}">\n'
            for item in cat["items"]:
                html += render_card(item)
            html += "                        </div><br>\n"
        if cat.get("footer"):
            html += f'                        <p class="category-note"><strong>{cat["footer"]}</strong></p>\n'
    html += "                    </div>\n"

html += """                </div>
            </div>
        </div>
    </section>
"""

with open("services_html.txt", "w", encoding="utf-8") as f:
    f.write(html)
print("Done")
