# Perfiles de controles

Cada archivo `.json` es un perfil de controles para la app. Todos siguen el formato de [`esquema.json`](esquema.json).

| Archivo | Para qué |
|---|---|
| `movil-exploracion.json` | Andar, misiones y combate sencillo (stick, botones de acción, la cámara con el dedo) |
| `movil-menus-crafting.json` | Menús, mercado, retainers, crafting y plugins (el dedo hace de ratón) |
| `firetv.json` | Tele con mando Bluetooth |

Las posiciones (`x`, `y`) y el tamaño (`tam`) son **proporciones de la pantalla** entre 0 y 1. Así el mismo perfil se ve bien en cualquier dispositivo.

Para comprobar que los perfiles son válidos:

```bash
python3 scripts/validar_perfiles.py
```
