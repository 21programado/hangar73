# Hangar73

Vitrina web minimalista de utilidades portables de escritorio para Windows (`.exe`) Cada aplicación cuenta con su tarjeta identificatoria, descripción, enlace al repositorio fuente, página de release y descarga directa del ejecutable.

---

## Estructura del proyecto


hangar73/
├── api/
│   └── index.py              # Servidor Flask que renderiza el catálogo y el modal de detalles
├── public/
│   └── icons/
│       └── rescate-512.png   # Íconos de las aplicaciones (formato recomendado: 512x512 px)
├── apps.json                 # Catálogo editable de aplicaciones
├── requirements.txt          # Dependencias de Python (Flask)
└── vercel.json               # Configuración de rutas para Vercel
