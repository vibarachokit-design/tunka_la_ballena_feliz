# Tunka, la Ballena Feliz: El Canto de la Bahía de Mejillones

Juego web familiar para celulares ambientado en la bahía de Mejillones (Región de Antofagasta, Chile). Tunka, una joven ballena de aleta, recorre la bahía para recuperar las siete Notas del Mar que la Camanchaca hizo olvidar.

## Cómo jugarlo

Es una página web sin dependencias: basta abrir `index.html` en un navegador. Para jugar en el celular conviene publicarlo, por ejemplo con GitHub Pages (Settings → Pages → rama `main`, carpeta `/`).

- **Nadar:** deslizar el dedo por la pantalla (en computador: flechas o WASD).
- **Acción / cantar:** botón redondo de la derecha (en computador: barra espaciadora).
- **Cambiar de personaje (capítulo 2):** botón amarillo (en computador: Tab).
- Se juega en horizontal. No hay muertes: solo sustos y volver a intentar.

## Contenido actual

| Nivel | Lugar | Nota | Mecánica principal |
| --- | --- | --- | --- |
| Capítulo 1 | Punta Angamos | Nota del Alimento | Cantar para despertar al krill, respirar en la superficie, surgencias |
| Capítulo 2 | Bosque de Huiros | Nota de la Ayuda | Rescatar a Chispa, alternar personajes y liberar redes fantasma |
| Capítulo 3 | Isla de los Pingüinos | Nota de la Familia | Canto guía cargado para llevar a las crías con sus familias |
| Capítulo 4 | El Puerto | Nota del Respeto | Ruta Segura con boyas en orden, esquivar el ruido de los barcos |
| Capítulo 5 | El Morro | Nota del Valor | Encontrar a los amigos perdidos en la niebla cantando y mantener el canto en coro hasta disolver la Camanchaca |
| Capítulo 6 | El Muelle Fiscal | Nota de la Amistad | Avistamientos, fotos de salto y coletazo para Flor, canto en el hidrófono |
| Capítulo 7 | La Plaza | Nota de la Memoria | Saludar a los botes de la fiesta, recibir la nota de la Abuela Yaku, cantar las siete notas y dar el gran salto para la foto final; incluye escena post-créditos |
| Nivel extra | Costa | — | «¿Quién sopla?»: reconocer ballenas por la forma de su soplo |

La historia completa de los siete capítulos está en [`diseno/historia.md`](diseno/historia.md).

## Estructura

- `index.html`: todo el juego (HTML, CSS y JavaScript con canvas 2D; música y efectos generados con Web Audio).
- `a/`: imágenes en WebP, convertidas desde los kits gráficos de cada capítulo.
- `a/sfx/`: efectos de sonido generados con ElevenLabs (si falta alguno, el juego usa un sonido sintetizado).
- `a/music/`: música por capítulo y por evento generada con ElevenLabs (ver `a/music/LEEME.md`).
- `diseno/historia.md`: historia, personajes y diseño de los siete capítulos.
- `herramientas/extraer_sprites.py`: script que separa poses de los atlas cuando los dibujos no calzan con la grilla.

## Notas sobre el arte

Los kits originales (Godot 4) no se incluyen en el repositorio por su tamaño. Varias poses venían recortadas o desalineadas en los atlas; se reextrajeron por componentes conectados y algunas se dejaron fuera (por ejemplo, el ala del planeo de Pelu, dos poses de Chispa y varios barcos del kit del puerto). El arte fue generado para el proyecto: conviene una revisión artística y legal antes de una publicación comercial.
