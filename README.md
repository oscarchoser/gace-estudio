# GACE Estudio v0.4.0 — Motor de aprendizaje

Actualización de v0.3.0. Antes de actualizar, exporta una copia completa desde la aplicación. Sube todos los archivos de esta carpeta a la raíz del mismo repositorio GitHub Pages, sustituyendo los anteriores. Mantén la URL. No borres datos del navegador ni desinstales la PWA. Tras el despliegue, cierra todas las pestañas de GACE y la aplicación, abre de nuevo con conexión; puede ser necesario repetir el cierre/apertura cuando el nuevo service worker esté preparado. Comprueba el pie de pantalla v0.4.0.

## Cambios
- Mismo nombre de IndexedDB, versión 1, almacenes y formato JSON que v0.3.0. La sesión se guarda en settings, los repasos en reviews y la programación en cardProgress.
- Inicio: pendientes y nuevas; Estudio: pendientes, nuevas (hasta 10 por sesión), repaso libre por bloque/texto y tamaño. Pregunta permanece al revelar respuesta, con norma y mnemotecnia vinculada.
- Cada valoración guarda progreso, historial y sesión en una transacción. Fallo: una repetición adicional por tarjeta en la sesión; mañana vuelve a estar pendiente. Duda: retrocede un nivel y repasa mañana. Acierto: 1/3/7/15/30 días desde el último repaso programado; un acierto anticipado o de refuerzo no adelanta el nivel. Fechas según calendario local.
- Crear, editar, buscar y archivar tarjetas. Cambios de pregunta o respuesta locales reinician consolidación de forma conservadora; mantienen historial. Importaciones mantienen las reglas anteriores. Las tarjetas archivadas no se estudian.
- Estadísticas básicas de tarjetas. Test interactivo, conversor completo y cuaderno de errores avanzado pendientes.

## Pruebas en Android
1. Comprueba que los contenidos anteriores permanecen. En Estudio, abre Tarjetas nuevas; revela y responde. Comprueba pregunta visible y mnemotecnia.
2. Marca No sabía: debe reaparecer una vez. Marca Lo sabía en refuerzo; debe quedar para mañana.
3. Crea una tarjeta nueva; inicia sesión, revela y cierra la aplicación. Reabre y continúa desde Inicio.
4. Comprueba repaso libre, edición y archivo/reactivación. Comprueba modo avión.
5. Exporta una copia nueva. No restaures una copia antigua encima de datos reales sin guardar antes una copia actual.

## Verificación del desarrollo
Sintaxis JavaScript y pruebas unitarias de programación, reintento, importación de paquete antiguo y formato de copia correctas. La navegación automatizada Chromium fue bloqueada por la política del entorno; no se ha verificado la actualización real ni la persistencia en Android. Evita editar desde varias pestañas simultáneas. El banco jurídico de 30 tarjetas se entregará aparte tras su validación normativa.

## v0.5.0 — Herramientas mnemotécnicas
Actualización sobre v0.4.0: misma base IndexedDB y mismo esquema de intercambio v1. Exporta una copia antes de actualizar. Sube todos los archivos a la raíz del mismo repositorio; no borres los datos locales.
En Recursos: Conversor fonético (número a palabra/combinación y viceversa), Casillero mental 0–99, Diccionario mnemotécnico. Selecciona una propuesta para guardarla, elige su estado y vincula tarjetas. Una sola asociación preferida/consolidada por número al editar localmente. Las asociaciones candidatas no se convierten en preferidas automáticamente. Las importaciones antiguas siguen aceptándose; los conflictos de preferencias importadas se pueden resolver editándolas.
Diccionario inicial de elaboración propia: listado limitado de palabras candidatas, no un diccionario normativo ni exhaustivo. El análisis es ortográfico conservador para español peninsular; rechaza grafías ambiguas como LL, C ante E/I y V, y no resuelve pronunciaciones particulares. Las combinaciones no son frases gramaticales. Las valoraciones de eficacia son manuales.
Pruebas realizadas con Node: sintaxis JS, ejemplos y casos negativos del código fonético, coincidencia exacta de propuestas, paquete demo antiguo, duplicados y formato de copia. Pendiente prueba integral en Android y restauración real.

## v0.6.0 — Test y errores
Actualizar todos los archivos del mismo repositorio, previa copia de seguridad. IndexedDB y JSON schemaVersion siguen en 1. Se retira el casillero de la interfaz sin borrar mnemotecnias. Test con filtros, aprendizaje/evaluación, seguridad, puntuación configurable y sesiones reanudables. Se registran errores de test al finalizar y de tarjetas al valorar; se agrupan por conceptId si existe. Las reglas se editan manualmente o proceden de contenidos importados; no se generan por IA. Tres días distintos de recuperación segura sin fallo/duda consolidan un error. El tiempo del test incluye pausas. Los datos de preguntas se congelan al iniciar el test. Las preguntas antiguas sin procedencia quedan sin clasificar. Prueba con demo.json o crea preguntas propias; no incluye banco oficial nuevo. Verificar en Android la actualización, modos de test, registro de errores, edición y offline. Pruebas de lógica y sintaxis ejecutadas; prueba de navegador no completada.

## v0.7.0 — Estadísticas e integración
- Progreso: cuatro vistas, filtros de 7/30 días, historial completo y fechas personalizadas.
- Resultados de test agrupados por fecha de finalización, usando las preguntas congeladas y penalización de cada sesión. Recuperaciones por fecha local de revisión. Las muestras inferiores a 10 intentos se señalan.
- El estado de tarjetas, previsión y cuaderno son actuales, no reconstrucciones históricas. Los errores superados son acumulados; las versiones anteriores no registraban transiciones completas del cuaderno.
- Debilidades por tema: señales ponderadas por tipo de fallo y prioridad A-D; no estiman probabilidad de aprobar. Cobertura por revisión actual de preguntas activas, no del temario.
- Informe Markdown, copia al portapapeles (alternativa de descarga) y JSON de resultados, con historial seleccionado y resumen actual. El JSON de resultados es para análisis, no para restaurar ni importar contenidos. La copia de seguridad completa mantiene su formato anterior.
- Separación de 24 px y divisor antes de las acciones de corrección del test.
- Sin cambios en IndexedDB. Conserva la dirección web y haz una copia antes de actualizar.


## v0.8.0 — Rediseño UX/UI

- Navegación contextual: flecha en listados y fichas, X para salir de tareas y sesiones; pestañas ocultas durante el estudio y test.
- Inicio compacto, acciones rápidas, colores secundarios y navegación con iconos SVG. La versión y el estado offline se consultan en Ajustes.
- Listados con búsqueda, filtros conservados durante la sesión de uso y menú de tres puntos. Los errores retirados se conservan en la base con `dismissed: true`; se pueden recuperar desde el filtro Retirados, y un nuevo fallo o señal frágil los reabre. No se eliminan intentos históricos.
- Valoraciones de tarjetas fijas abajo, con fecha de próximo repaso calculada por el motor existente.
- Conversor con dos vistas. No se ha modificado el esquema IndexedDB.
- Antes de actualizar, exportar copia completa. Validar en Android la navegación contextual, retroceso del sistema, filtros, retirada/deshacer y reapertura de errores, compatibilidad y offline.

## v0.9.0
- Navegación contextual desde el punto de entrada, estado de pantalla guardado por sesión del navegador.
- Repaso diario combina tarjetas vencidas y refuerzos de memoria pendientes; coincidencia exacta de pregunta/respuesta evita duplicar una tarjeta vinculada. Los test no consolidan errores por sí solos.
- Sesiones estimadas de 5/15/30 minutos (2 elementos por minuto) o completas; no son temporizadores.
- En Ajustes > Reiniciar datos de prueba se solicita confirmación y se descarga copia completa; se eliminan historiales, errores y sesiones, y contenidos con prefijo demo-. Conserva los demás contenidos. Hacer antes de importar el paquete real; las tarjetas de prueba creadas manualmente se pueden archivar.
- No se ha modificado la versión de IndexedDB. Revisar restauración y navegación real en Android.
