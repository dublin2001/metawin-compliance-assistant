# 🛡️ Metawin Compliance Assistant

**Version 2.1.0** | Developed by Rafael Gomez | Last Updated: 2025-08-28

## Descripción

Esta aplicación web utiliza inteligencia artificial (Google Gemini 2.0 Flash) para analizar comunicaciones de clientes y proporcionar orientación estandarizada para el equipo de Atención al Cliente de **Metawin.com**, en línea con las políticas de cumplimiento de la empresa.

## ✨ Características Principales

- ✅ **Persistent case view** (no accidental closing on copy)
- ✅ **Special insult handling** (warning instead of escalation)
- ✅ **C-Level escalation references**
- ✅ **Embedded Metawin policies**
- ✅ **Self-exclusion support** with help resources
- ✅ **Additional context input field**
- 🤖 **AI-Powered Analysis**: Evalúa automáticamente la severidad de comunicaciones
- 📊 **Risk Classification**: Categoriza mensajes como Low, Medium, High, o Critical
- 📋 **Agent Guidance**: Proporciona instrucciones claras para el equipo de CS
- 💬 **Proposed Responses**: Genera respuestas profesionales para clientes
- 📧 **Auto Escalation**: Crea emails de escalación para supervisores
- 🖥️ **Intuitive Interface**: Aplicación web moderna construida con Streamlit

## Funcionalidad Principal

La aplicación analiza cualquier comunicación de cliente y proporciona:

1. **Evaluación de Severidad**: Clasifica el nivel de riesgo/urgencia
2. **Explicación de Severidad**: Justificación clara de la clasificación
3. **Guía para Agentes**: Instrucciones específicas sobre cómo proceder
4. **Respuesta Propuesta**: Texto de respuesta profesional listo para enviar
5. **Email de Escalación**: Comunicación estructurada para supervisores

## Estructura del Proyecto

```
metawin_helper/
├── app.py                      # Aplicación principal Streamlit
├── requirements.txt            # Dependencias de Python
├── .streamlit/
│   └── secrets.toml           # Configuración de API keys
├── plantillas/                # Plantillas de políticas (legacy)
│   ├── politica_aml_kyc.txt
│   └── manual_seguridad_info.txt
├── templates/                 # Templates HTML (legacy)
│   ├── index.html
│   ├── progress.html
│   └── web_document.html
├── uploads/                   # Archivos temporales
└── README.md                  # Este archivo
```

## Instalación

### 1. Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### 2. Clonar/Descargar el Proyecto

```bash
# Si tienes git:
git clone <url-del-repositorio>
cd metawin_helper

# O simplemente descarga y extrae los archivos
```

### 3. Instalar Dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar la API de Google Gemini

1. Ve a [Google AI Studio](https://aistudio.google.com/)
2. Inicia sesión con tu cuenta de Google
3. Haz clic en "Get API Key" y crea una nueva clave
4. Actualiza el archivo `.streamlit/secrets.toml`:

```toml
# Configuración de API Keys
GOOGLE_API_KEY = "TU_CLAVE_DE_API_AQUI"
```

**⚠️ IMPORTANTE**: Nunca compartas tu clave de API ni la subas a repositorios públicos.

## Uso

### 1. Ejecutar la Aplicación

```bash
streamlit run app.py
```

### 2. Ejecutar con run.bat (Windows)

```bash
.\run.bat
```

### 3. Acceder a la Aplicación

Streamlit abrirá automáticamente tu navegador, o ve manualmente a: `http://localhost:8502`

### 4. Analizar una Comunicación

1. **Pegar el texto**: Copia la comunicación del cliente en el área de texto
2. **Analizar**: Haz clic en "Analyze Communication"
3. **Revisar resultados**: La IA proporcionará:
   - Nivel de severidad con código de color
   - Guías específicas para el agente
   - Respuesta propuesta para el cliente
   - Email de escalación para supervisores

## Niveles de Severidad

### 🟢 Low
- Consultas generales
- Preguntas sobre funcionalidades
- Solicitudes de información básica

### 🟡 Medium
- Quejas menores
- Problemas técnicos simples
- Solicitudes de soporte estándar

### 🟠 High
- Disputas de transacciones
- Problemas de seguridad menores
- Quejas formales

### 🔴 Critical (Immediate Escalation)
- Amenazas legales
- Problemas de seguridad graves
- Acusaciones de fraude
- Comportamiento agresivo/amenazante

## Personalización

### Modificar el Prompt de Análisis

En `app.py`, puedes ajustar el prompt principal (líneas 39-57) para:
- Cambiar los criterios de severidad
- Añadir nuevas categorías de análisis
- Modificar el tono de las respuestas propuestas

### Cambiar el Modelo de IA

```python
# Para mayor capacidad de razonamiento (más lento):
model = genai.GenerativeModel('gemini-1.5-pro')

# Para mayor velocidad (actual):
model = genai.GenerativeModel('gemini-2.0-flash')
```

## Configuración para Deployment

### Streamlit Community Cloud

1. Sube tu proyecto a GitHub
2. Conecta tu repositorio en [share.streamlit.io](https://share.streamlit.io)
3. Configura los secrets en la interfaz web:
   - Nombre: `GOOGLE_API_KEY`
   - Valor: Tu clave de API de Google

### Otras Plataformas

La aplicación es compatible con cualquier plataforma que soporte Streamlit:
- Heroku
- Railway
- Google Cloud Run
- AWS EC2

## Solución de Problemas

### Error: "Error configuring the Google API"

- Verifica que el archivo `.streamlit/secrets.toml` existe
- Asegúrate de que la clave esté correctamente copiada
- Reinicia la aplicación después de modificar secrets

### Error: "Could not decode JSON"

- La respuesta de la IA no fue en formato JSON válido
- Revisa la respuesta raw que se muestra para debugging
- Puede ocurrir con prompts muy complejos o respuestas largas

### Problemas de Conexión

- Verifica tu conexión a internet
- Comprueba que tu clave de API sea válida en Google AI Studio
- Revisa los logs de la consola para más detalles

## Consideraciones de Seguridad

- **Nunca** compartas tu clave de API
- Las comunicaciones se procesan en tiempo real y no se almacenan
- La aplicación está configurada para uso seguro con secrets de Streamlit
- Considera implementar autenticación para uso en producción

## Mejoras Futuras

- [ ] Sistema de autenticación de usuarios
- [ ] Base de datos para historial de análisis
- [ ] Métricas y analytics de uso
- [ ] Integración con sistemas de ticketing
- [ ] Plantillas personalizables de respuestas
- [ ] Soporte multiidioma
- [ ] API REST para integraciones

## Políticas de Cumplimiento

La aplicación está diseñada para adherirse a:
- Políticas KYC/AML estándar de la industria
- Regulaciones de juego responsable
- Mejores prácticas de atención al cliente
- Protocolos de escalación de riesgos

## Soporte

Si encuentras problemas o tienes sugerencias:

1. Revisa los logs de la consola de Streamlit
2. Verifica que todas las dependencias estén instaladas
3. Comprueba la configuración de tu clave de API
4. Consulta la documentación de errores más comunes

## Licencia

Este proyecto está diseñado para uso interno de Metawin.com. Por favor, respeta los términos de uso de la API de Google Gemini.

---

**🛡️ Desarrollado para optimizar el cumplimiento y la atención al cliente en Metawin.com**