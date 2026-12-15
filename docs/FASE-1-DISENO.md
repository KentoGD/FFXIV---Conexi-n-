# Fase 1: diseño de la capa de controles (app Android)

> Borrador. Se ajustará con lo que salga de las pruebas de la [fase 0](FASE-0.md).

## Base técnica

- **Fork de Artemis** (github.com/ClassicOldSong/moonlight-android), el cliente Android para Apollo. Ya resuelve la conexión, el vídeo, el audio, el emparejamiento, el portapapeles y la pantalla virtual a medida.
- Lenguaje: **Java/Kotlin**. Se mantiene el código Java existente y lo nuevo se escribe en **Kotlin**.
- Nuestro código va en un paquete propio (`conexion.ffxiv.*`) y toca lo mínimo del código original. Así será fácil traer mejoras de Artemis más adelante.
- La misma app sirve para **móvil y Fire TV**. Detecta en cuál está y elige el perfil y la forma de navegar adecuados.

## Qué añadimos encima del vídeo

```
┌──────────────────────────────────────────────────────────────┐
│ [≡ perfil] [⌨ chat]                             [⚙] [✕]      │  ← barra superior (se oculta)
│                                                              │
│                      VÍDEO DEL JUEGO                         │
│   ( stick )                                     [1][2][3]    │
│                                                 [4][5][6]    │  ← botones libres
│   [✚ cruceta]                          (A)(B)(X)(Y)          │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

1. **Mando virtual editable:** stick, cruceta, A/B/X/Y, gatillos LT/RT y bumpers LB/RB, Start/Back. Se pueden mover, cambiar de tamaño y de opacidad, y ocultar.
2. **Botones libres:** botones con etiqueta o icono que envían:
   - una **tecla o combinación** (por ejemplo `1`, `Ctrl+2`, `Escape`),
   - un **botón del mando**,
   - un **texto al chat** (por ejemplo `/xlplugins`). La app abre el chat, escribe y pulsa Intro. Una pulsación equivale a un comando, sin automatizar nada.
3. **Modos táctiles** sobre el vídeo:
   - **Trackpad:** el dedo mueve el cursor como en un portátil. Tocar es clic, tocar con dos dedos es clic derecho y arrastrar con dos dedos es desplazar.
   - **Toque directo:** el clic se hace donde tocas.
   - **Cámara:** arrastrar gira la cámara (clic derecho mantenido) y pellizcar hace zoom (rueda).
   - Un botón rápido para cambiar de modo.
4. **Barra de chat y comandos:** campo de texto con el teclado del móvil, un historial de los últimos comandos y favoritos. Envía el texto por el portapapeles (sincronizado con Apollo) más `Ctrl+V`, que es más fiable con acentos y la ñ que teclear letra a letra, o bien por la entrada de texto de Moonlight.
5. **Perfiles:** conjuntos de controles guardados en JSON. Se cambia de perfil desde la barra superior o con un botón libre. Por ejemplo: *Exploración*, *Combate básico*, *Menús / Crafting*, *Fire TV*.
6. **Editor en pantalla:** mantener pulsado activa el modo edición para arrastrar, cambiar el tamaño, añadir, borrar o configurar acciones.
7. **Importar y exportar perfiles** como archivo JSON, para compartirlos o hacer copia de seguridad.

## Formato de perfil (resumen)

El esquema completo está en [`perfiles/esquema.json`](../perfiles/esquema.json).

- Las posiciones y los tamaños son **relativos a la pantalla (de 0 a 1)**. Así un mismo perfil se ve bien en un móvil 20:9, en una tablet o en la tele.
- `x`, `y` es el **centro** del elemento y `tam` es su tamaño respecto al lado corto de la pantalla.
- Cada elemento tiene una `accion` de uno de estos tipos:
  - `tecla`,
  - `mando`,
  - `texto`,
  - `raton`,
  - `perfil` (cambiar de perfil),
  - `modoTactil`.

Ejemplos: [`perfiles/movil-exploracion.json`](../perfiles/movil-exploracion.json) y [`perfiles/movil-menus-crafting.json`](../perfiles/movil-menus-crafting.json).

## Fire TV (fase 2, se prepara desde ahora)

- Sin pantalla táctil, el overlay se maneja con el mando Bluetooth.
- Un menú propio, abierto con un botón (por ejemplo, mantener Select), da acceso a: escribir en el chat (teclado en pantalla o desde el móvil), comandos favoritos y cambio de perfil.
- Interfaz de la app adaptada a tele: navegación con la cruceta y textos grandes.

## Orden de trabajo de la fase 1

1. [ ] Fork de Artemis dentro de este repo (carpeta `android/`) y compilación automática del APK con GitHub Actions. Así no necesitas tener Android Studio.
2. [x] Formato de perfiles y perfiles de ejemplo.
3. [ ] Cargar un perfil y dibujar los botones encima del vídeo.
4. [ ] Enviar las acciones: teclas, mando, texto y ratón.
5. [ ] Modos táctiles (trackpad, directo y cámara).
6. [ ] Barra de chat con historial y favoritos.
7. [ ] Editor en pantalla.
8. [ ] Importar y exportar perfiles.

## Atajos de FFXIV usados en los perfiles de ejemplo

Son los de teclado por defecto. Si los tienes cambiados, se ajustan en el perfil.

| Acción | Tecla por defecto |
|---|---|
| Barra de acciones 1, ranuras 1–12 | `1`–`0`, `-`, `=` |
| Barra de acciones 2 | `Ctrl` + `1`–`=` |
| Siguiente objetivo | `Tab` |
| Interactuar / confirmar | `Numpad 0` |
| Cancelar / cerrar | `Escape` |
| Abrir chat | `Enter` |
| Mapa | `M` |
| Inventario | `I` |
| Diario de misiones | `J` |
| Menú principal | `Escape` (sin ventanas abiertas) |
| Montura / sprint | según la barra |
| Saltar | `Espacio` |
| Correr / andar | `/` (en teclado ES puede variar) |
