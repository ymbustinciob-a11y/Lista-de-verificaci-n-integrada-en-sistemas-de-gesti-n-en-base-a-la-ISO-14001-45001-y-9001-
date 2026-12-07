# ✅ Lista de verificación integrada ISO 9001 · ISO 14001 · ISO 45001

Aplicación web en **Streamlit** para autoevaluación y auditoría interna de sistemas de gestión integrados.
Aprovecha la Estructura de Alto Nivel (cláusulas 4–10) para evaluar **una sola vez** los requisitos comunes
y agrega los requisitos específicos de cada norma.

## Funciones
- Selección de normas a evaluar (una, dos o las tres).
- ~60 preguntas de verificación, con evidencia sugerida, etiquetadas por norma (🔵 9001 · 🟢 14001 · 🟠 45001).
- Estados: Cumple / Cumple parcialmente / No cumple / No aplica / Sin evaluar.
- Observaciones, responsable y fecha compromiso para los hallazgos.
- Dashboard: % global, por norma, por cláusula y comunes vs. específicos.
- Plan de acción automático con las no conformidades.
- Exportación a Excel y CSV; guardado y recarga del avance en JSON.

## Ejecutar localmente
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Desplegar en streamlit.app (Community Cloud)
1. Sube este proyecto a un repositorio de GitHub (público o privado).
2. Entra a https://share.streamlit.io e inicia sesión con GitHub.
3. **Create app** → elige el repositorio, la rama `main` y el archivo principal `app.py`.
4. **Deploy**. Cada `git push` actualiza la app automáticamente.

## Estructura
```
app.py              # interfaz y lógica
checklist_data.py   # requisitos (editable: agrega o modifica preguntas aquí)
requirements.txt
```

## Personalizar
En `checklist_data.py`, cada requisito es una tupla `(referencia, título, pregunta, normas, evidencia)`.
Las normas se indican con letras: `Q` = 9001, `E` = 14001, `S` = 45001 (ej. `"QES"` = común a las tres).

## Aviso
Las preguntas son una paráfrasis orientativa y no reemplazan el texto oficial de las normas.
Verifica las versiones vigentes (incluidas las enmiendas sobre cambio climático de 2024).
