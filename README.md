# GACE Estudio — v0.3.0 (fase 3)
Prototipo técnico. No es aún la V1 de estudio. Sin dependencias externas.

## Publicación gratuita propuesta
1. En GitHub crea un repositorio público llamado `gace-estudio` (no subas datos privados).
2. Extrae el ZIP y sube los archivos de esta carpeta a la raíz del repositorio.
3. En Settings > Pages, selecciona Deploy from a branch, main y / (root), y guarda.
4. Abre la URL HTTPS que GitHub Pages indique. En Chrome Android usa Instalar aplicación o Añadir a pantalla de inicio.
5. Abre la aplicación con conexión y espera a que indique recursos offline preparados. Prueba después en modo avión.

No abras index.html directamente como archivo: los módulos y el service worker necesitan un servidor. Para pruebas locales, desde esta carpeta ejecuta `python -m http.server 8000` y abre http://localhost:8000.

## Prueba de aceptación
Desde Inicio, Importar contenidos, selecciona demo.json, Validar y Confirmar. Debe mostrar cuatro nuevos elementos. Repite: cuatro duplicados, cero nuevos. Consulta las tarjetas y errores. Exporta una copia completa, restáurala, y comprueba los datos tras recargar sin conexión. Prueba volver y tema oscuro. Los datos demo son ficticios; no uses el banco para estudiar todavía.

## Alcance y límites
Navegación, IndexedDB, manifest, caché offline, consulta, importación JSON versionada, detección exacta, revisión de conflictos, copia completa y restauración. Los conflictos bloquean la importación hasta corregir el archivo. Las coincidencias por concepto son avisos, no detección semántica. Falta motor de estudio, edición manual, conversor completo, test, informes de resultados y estadísticas de aprendizaje. La base está preparada, pero no se ha probado una migración real entre versiones. No se ha publicado ni probado en Android. Pruebas estáticas de JS y lógica de intercambio realizadas; prueba de navegador bloqueada por la política del entorno. Usa un dispositivo principal y copias externas; restaurar sustituye datos, no fusiona progresos.
