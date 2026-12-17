# Prolijidad en piezas para redes

Skill de diseño y control de calidad para asistentes de IA. Está pensada para crear, adaptar y revisar piezas sociales con criterios que se pueden aplicar en Canva, Figma, HTML/CSS, generadores de imágenes y otros editores.

## Qué resuelve

- Cortes de línea intencionales, jerarquías tipográficas y legibilidad en el móvil.
- Márgenes, zonas seguras, recortes y composiciones consistentes.
- Adaptaciones para Instagram, Facebook, LinkedIn y otros formatos.
- Revisión de la secuencia completa de un carrusel y de sus archivos exportados.
- Control de datos, ortografía, contraste e identidad visual de cada marca.

Utiliza medidas orientativas y fuentes oficiales. No impone una estética única ni sustituye la revisión humana.

## Instalación

Con un gestor de Agent Skills compatible:

```bash
npx skills add AndresCalvet/prolijidad-piezas-redes --skill prolijidad-piezas-redes
```

También podés copiar la carpeta [`skills/prolijidad-piezas-redes`](skills/prolijidad-piezas-redes) en el directorio de skills de tu asistente, siguiendo las instrucciones de instalación de ese entorno.

## Cómo usarla

- Diseñá un carrusel de cuatro placas con la identidad visual de esta marca.
- Revisá estas exportaciones y proponé correcciones concretas por placa.
- Adaptá este post a una historia sin perder legibilidad ni cortar datos esenciales.

La skill orienta tanto la etapa de diseño como el control de la exportación final. Los requisitos de la marca y del proyecto tienen prioridad sobre los valores generales de referencia.

## Revisión opcional de imágenes

El script requiere Python y Pillow disponibles en tu entorno. Comprueba las dimensiones de archivos raster y genera una previsualización móvil y otra con las guías del formato seleccionado.

```bash
python skills/prolijidad-piezas-redes/scripts/revisar_exportacion.py placa-01.png placa-02.png --formato feed-45 --preview-dir revision
```

Las guías simulan recortes o márgenes; no detectan texto, errores tipográficos ni calidad visual automáticamente. El script no modifica las imágenes originales.

## Documentación

- [Skill](skills/prolijidad-piezas-redes/SKILL.md)
- [Formatos y fuentes oficiales](skills/prolijidad-piezas-redes/references/formatos-y-fuentes.md)
- [Ejemplos y criterios de revisión](skills/prolijidad-piezas-redes/references/ejemplos.md)

## Licencia

MIT. Creada por Andrés Calvet. Se pueden proponer mejoras y adaptaciones mediante issues o pull requests.
