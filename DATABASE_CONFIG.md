# Configuración de Base de Datos MySQL

## Credenciales Proporcionadas

Esta aplicación está configurada para conectarse a una base de datos MySQL remota con las siguientes credenciales:

- **Host**: 185.232.14.52
- **Usuario**: u760464709_2200S150_usr
- **Base de Datos**: u760464709_2200S150_bd
- **Contraseña**: *FALTA CONFIGURAR*

## ⚠️ ACCIÓN REQUERIDA: Configurar Contraseña

Necesitas establecer la contraseña de la base de datos. Hay dos opciones:

### Opción 1: Variable de Entorno (Recomendado para Producción)

Establece una variable de entorno llamada `DB_PASSWORD`:

**Windows (PowerShell):**
```powershell
$env:DB_PASSWORD = "tu_contraseña_real"
```

**Windows (CMD):**
```cmd
set DB_PASSWORD=tu_contraseña_real
```

**Linux/Mac:**
```bash
export DB_PASSWORD="tu_contraseña_real"
```

Luego reinicia el servidor Flask.

### Opción 2: Editar Directamente en app.py (Solo para Desarrollo)

Abre `app.py` y en la línea que dice:
```python
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'TU_PASSWORD_AQUI')
```

Reemplaza `'TU_PASSWORD_AQUI'` con tu contraseña real:
```python
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'MiPasswordReal123!')
```

**⚠️ ADVERTENCIA**: No subas este archivo a repositorios públicos si contiene la contraseña real.

## Estructura de la Tabla

La tabla `historial_consultas` tiene la siguiente estructura:

| Campo | Tipo | Descripción |
|-------|------|-------------|
| id | int(11) AUTO_INCREMENT | Clave primaria |
| nombre | varchar(50) | Nombre del paciente |
| descripcion | varchar(100) | Descripción de la consulta |
| medicamento | varchar(125) | Medicamento recetado |
| fechaHora | datetime | Fecha y hora de la consulta |

## Verificar Conexión

Después de configurar la contraseña, reinicia la aplicación y verifica en los logs que no haya errores de conexión a MySQL.
