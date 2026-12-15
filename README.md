# FFXIV Conexión

Juega a FFXIV, que se ejecuta en tu PC, desde el móvil Android, la Fire TV o la Steam Deck, con controles adaptados a cada dispositivo.

> Proyecto personal y no oficial. No tiene relación con Square Enix. No modifica el juego, no lee su memoria y no automatiza nada: solo transmite la imagen y envía tus pulsaciones, igual que Steam Remote Play.

## Cómo funciona

```
 PC (Windows 10 22H2, NVIDIA)                      Dispositivos
 ┌──────────────────────────┐   vídeo + audio   ┌─────────────────────────────┐
 │ FFXIV                    │ ───────────────►  │ Móvil Android  (app propia)  │
 │ Apollo (servidor stream) │                   │ Fire TV        (app propia)  │
 │ Pantalla virtual a medida│ ◄───────────────  │ Steam Deck     (Moonlight)   │
 └──────────────────────────┘ mando/teclado/    └─────────────────────────────┘
          ▲                    ratón/texto
          └── Tailscale (desde fuera de casa, sin abrir puertos)
```

- **Apollo**, una variante de Sunshine, captura el juego con la GPU NVIDIA (NVENC). Crea una pantalla virtual con la resolución exacta del dispositivo que se conecta.
- **App Android** (para el móvil y la Fire TV): un fork de Moonlight/Artemis con una capa propia para FFXIV. Incluye mando virtual editable, botones de habilidades, táctil en modo trackpad o toque directo, una barra para escribir en el chat y perfiles.
- **Steam Deck**: Moonlight con un perfil de Steam Input hecho para FFXIV.

## Documentación

- [Plan del proyecto y fases](docs/PLAN.md)
- [Fase 0: configurar el PC y probar con las apps normales](docs/FASE-0.md)
- [Fase 1: diseño de la capa de controles](docs/FASE-1-DISENO.md)
- [Perfiles de controles](perfiles/)

## Licencia

La app Android derivará de Moonlight, que tiene licencia GPL-3.0, así que el proyecto se publica bajo GPL-3.0.
