# Labs de las Jams

Buscador de retos por tipo de servicio de AWS, publicado con GitHub Pages.

## Añadir un reto

1. Crea una carpeta con la presentación `.pptx` (y el PDF, plantillas, etc.).
   En la primera diapositiva, después del título "SERVICIOS AWS", pon cada
   servicio en su propio cuadro de texto con este formato: `Servicio · descripción`.
2. Regenera los datos:
   ```bash
   # solo la primera vez
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

   # cada vez (con el entorno activado: source .venv/bin/activate)
   python3 scripts/generar_retos.py
   ```
3. Si el reto tiene un escenario de partida, añade su plantilla de CloudFormation (`.yaml`) en la misma carpeta; la web la enlaza como "Escenario inicial".
4. Haz commit de `retos.js` y `retos.json` (los `.pptx` no se suben, están en `.gitignore`).

## GitHub Pages

Settings → Pages → Source: *Deploy from a branch* → rama `main`, carpeta `/ (root)`.
