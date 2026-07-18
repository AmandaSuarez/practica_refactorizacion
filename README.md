\# Sistema de Registro de Calificaciones - Refactorizado



Este proyecto presenta la refactorización de un sistema básico de gestión de notas estudiantiles desarrollado en Python. Se optimizó la legibilidad y estructura siguiendo principios de Código Limpio (Clean Code) sin alterar su funcionalidad original.



\## 🛠️ Principales Mejoras Realizadas



1\. \*\*Nombres Significativos:\*\*

&#x20;  \* Las funciones cambiaron de nombres genéricos (`p`, `l`, `r`) a verbos descriptivos: `guardar\_calificacion`, `listar\_calificaciones` y `mostrar\_reporte\_estadistico`.

&#x20;  \* Las variables crípticas como `c1, c2, pr, e` se cambiaron por términos explícitos: `nota1`, `nota2`, `promedio`, `estado`.



2\. \*\*Uso de Context Managers (`with`):\*\*

&#x20;  \* Se eliminó el riesgo de fugas de memoria al abrir y cerrar archivos manualmente con `f.close()`. Ahora se usa la estructura segura `with open(...)` que cierra los recursos automáticamente de forma segura.



3\. \*\*Estilo PEP 8 y Buenas Prácticas:\*\*

&#x20;  \* Se modularizó la ejecución principal usando el bloque estándar `if \_\_name\_\_ == "\_\_main\_\_":`.

&#x20;  \* Se simplificó la asignación de estados utilizando operadores ternarios legibles.

&#x20;  \* Se incluyeron \*docstrings\* explicativos en cada función.

