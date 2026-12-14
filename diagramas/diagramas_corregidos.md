# Diagramas Corregidos del Proyecto (Mermaid)

## 1. Diagrama de Casos de Uso (Corregido)
```mermaid
flowchart LR
    Ciudadano((Ciudadano))
    Funcionario((Funcionario Municipal<br/>DOM / Tránsito))

    subgraph Plataforma["Plataforma de Reportes Viales Curicó"]
        UC1([Visualizar mapa interactivo])
        UC2([Recibir alertas de ruta temporal])
        UC3([Reportar incidencia vial])
        UC4([Adjuntar fotografía])
        UC5([Capturar ubicación GPS])
        UC6([Visualizar mapa de calor])
        UC7([Filtrar por riesgo y unidad])
        UC8([Actualizar estado de incidencia])
    end

    Ciudadano --> UC1
    Ciudadano --> UC2
    Ciudadano --> UC3
    UC3 -.->|«include»| UC4
    UC3 -.->|«include»| UC5

    Funcionario --> UC1
    Funcionario --> UC6
    Funcionario --> UC7
    Funcionario --> UC8
```

## 2. Modelo Entidad-Relación (ERD Corregido)
```mermaid
erDiagram
    USUARIO ||--o{ INCIDENCIA : reporta
    CLASIFICACION_RIESGO ||--o{ INCIDENCIA : clasifica
    INCIDENCIA ||--o{ HISTORIAL_ESTADO : registra
    USUARIO ||--o{ HISTORIAL_ESTADO : audita

    USUARIO {
        int id PK
        string username
        string email
        string rol
        boolean consentimiento_datos
    }
    CLASIFICACION_RIESGO {
        int id PK
        string nombre
        string tipo_evento
        string nivel_riesgo
        string unidad_destino
    }
    INCIDENCIA {
        int id PK
        int usuario_id FK
        int clasificacion_id FK
        float latitud
        float longitud
        string fotografia_url
        string estado_actual
        datetime fecha_creacion
        datetime fecha_expiracion
    }
    HISTORIAL_ESTADO {
        int id PK
        int incidencia_id FK
        int actualizado_por_id FK
        string estado
        datetime fecha_cambio
        string observacion
    }
```

## 3. Diagrama de Infraestructura Cloud AWS (Corregido)
```mermaid
flowchart TB
    GitHub["GitHub (Control de Versiones & CI/CD)"] -->|Despliegue continuo| EB
    C["Ciudadano (Web Móvil / GPS / Cámara)"] -->|HTTPS / JSON| EB
    M["Funcionario Municipal (PC Navegador)"] -->|HTTPS / JSON| EB

    subgraph AWS["Infraestructura en la Nube (AWS)"]
        EB["Elastic Beanstalk (API REST Django + DRF)"]
        RDS[("Amazon RDS (PostgreSQL + PostGIS)")]
        S3[("Amazon S3 (Evidencias Fotográficas)")]
        EB -->|PostgreSQL sobre TLS| RDS
        EB -->|API HTTPS / IAM| S3
    end

    C -.->|Renderizado de mapa| GM["API Google Maps"]
    M -.->|Mapa de calor| GM
```
