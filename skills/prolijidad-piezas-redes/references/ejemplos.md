# Ejemplos de revisión

## Cortes con sentido

Las barras indican saltos de línea. La elección final depende de la fuente, la caja y la longitud visual de las líneas.

| Problema | Corrección propuesta |
| --- | --- |
| Tu casa lista para el / verano | Tu casa lista / para el verano |
| Consultá con nuestro equipo de / especialistas | Consultá con nuestro / equipo de especialistas |
| Obras que cumplen con / los plazos | Obras que cumplen / con los plazos |
| Ahorrá hasta un 25 / % en el servicio | Ahorrá hasta un 25 % / en el servicio |

Una portada con una única palabra como «Resultados» puede ser correcta si tiene intención y contexto visual. No aplicar la regla de palabras aisladas de forma mecánica.

## Resolución de un carrusel

1. Definir portada, placa interior, caso/dato destacado y cierre conforme a la marca.
2. Crear una grilla que permita cambiar la longitud de los títulos sin desplazar incontroladamente el contenido.
3. Verificar cada exportación a 390 px de ancho. Si un título de tres líneas invade el contenido, ajustar su caja o redistribuir el mensaje antes de reducir demasiado la fuente.
4. Revisar el carrusel como serie: continuidad de márgenes y encabezados, orden, numeraciones reales si existen y CTA que se pueda cumplir.
5. Si es bilingüe, adaptar los saltos para cada versión, no copiar los del español al inglés.

## Auditorías útiles

| Placa | Hallazgo | Acción |
| --- | --- | --- |
| 1 | Última línea con «especialistas» sola por falta de ancho | Mover «equipo de» a esa línea, ajustar la caja y volver a exportar |
| 2 | Fuente secundaria de 24 px apenas legible en preview móvil | Probar 36–40 px, reducir texto redundante y revisar |
| 3 | Cifra sobre una fotografía con cambio fuerte de contraste | Moverla a un área de fondo uniforme o aplicar un apoyo de fondo |
| 4 | Logo a 20 px del borde, fuera del área prevista para miniatura | Reubicarlo respecto de la grilla y comprobar el recorte |

Explicar un problema observable y una modificación concreta. Evitar dictámenes vagos como «hacerlo más profesional».

## Uso de la herramienta de revisión

Con Python y Pillow disponibles:

```bash
python scripts/revisar_exportacion.py placa-01.png placa-02.png --formato feed-45 --preview-dir /tmp/revision
python scripts/revisar_exportacion.py historia.png --formato vertical-ad --preview-dir /tmp/revision-ads
```

El resultado JSON comprueba las dimensiones del preset seleccionado. Las imágenes de salida son una vista de lectura móvil y una copia con líneas de guías. Las guías no detectan automáticamente texto ni colisiones. Revisar el área real de cada elemento y confirmar los recortes y márgenes del destino.
