-- Migración 0001: usuarios, categorías, tickets y eventos inmutables (ADR-007, ADR-008).

CREATE TABLE usuario (
  id      TEXT PRIMARY KEY,
  nombre  TEXT NOT NULL,
  perfil  TEXT NOT NULL,
  CONSTRAINT ck_usuario__id     CHECK (length(id) BETWEEN 2 AND 32 AND id NOT GLOB '*[^a-z0-9_]*'),
  CONSTRAINT ck_usuario__nombre CHECK (length(trim(nombre)) BETWEEN 1 AND 80),
  CONSTRAINT ck_usuario__perfil CHECK (perfil IN ('solicitante', 'agente'))
) STRICT;

CREATE TABLE categoria (
  id         TEXT PRIMARY KEY,
  nombre     TEXT NOT NULL UNIQUE,
  tipo_itil  TEXT NOT NULL,
  plantilla  TEXT NOT NULL,
  orden      INTEGER NOT NULL UNIQUE,
  CONSTRAINT ck_categoria__id        CHECK (length(id) BETWEEN 2 AND 40 AND id NOT GLOB '*[^a-z0-9_]*'),
  CONSTRAINT ck_categoria__nombre    CHECK (length(trim(nombre)) BETWEEN 1 AND 60),
  CONSTRAINT ck_categoria__tipo_itil CHECK (tipo_itil IN ('incidente', 'solicitud_de_servicio')),
  CONSTRAINT ck_categoria__plantilla CHECK (length(trim(plantilla)) BETWEEN 1 AND 500),
  CONSTRAINT ck_categoria__orden     CHECK (orden >= 1)
) STRICT;

CREATE TABLE ticket (
  id              INTEGER PRIMARY KEY AUTOINCREMENT,
  titulo          TEXT NOT NULL,
  descripcion     TEXT NOT NULL,
  categoria_id    TEXT NOT NULL REFERENCES categoria (id),
  estado          TEXT NOT NULL,
  solicitante_id  TEXT NOT NULL REFERENCES usuario (id),
  responsable_id  TEXT REFERENCES usuario (id),
  creado_en       TEXT NOT NULL,
  actualizado_en  TEXT NOT NULL,
  version         INTEGER NOT NULL DEFAULT 1,
  CONSTRAINT ck_ticket__titulo         CHECK (length(trim(titulo)) BETWEEN 1 AND 120),
  CONSTRAINT ck_ticket__descripcion    CHECK (length(trim(descripcion)) BETWEEN 1 AND 4000),
  CONSTRAINT ck_ticket__estado         CHECK (estado IN
    ('abierto', 'en_progreso', 'esperando_confirmacion', 'cerrado', 'cancelado')),
  CONSTRAINT ck_ticket__creado_en      CHECK (creado_en = strftime('%Y-%m-%dT%H:%M:%fZ', creado_en)),
  CONSTRAINT ck_ticket__actualizado_en CHECK (actualizado_en = strftime('%Y-%m-%dT%H:%M:%fZ', actualizado_en)
                                              AND actualizado_en >= creado_en),
  CONSTRAINT ck_ticket__version        CHECK (version >= 1),
  CONSTRAINT ck_ticket__responsable    CHECK (estado NOT IN ('en_progreso', 'esperando_confirmacion')
                                              OR responsable_id IS NOT NULL)
) STRICT;

CREATE TABLE evento_ticket (
  id                       INTEGER PRIMARY KEY AUTOINCREMENT,
  ticket_id                INTEGER NOT NULL REFERENCES ticket (id),
  actor_id                 TEXT NOT NULL REFERENCES usuario (id),
  accion                   TEXT NOT NULL,
  estado_anterior          TEXT,
  estado_nuevo             TEXT NOT NULL,
  responsable_anterior_id  TEXT REFERENCES usuario (id),
  responsable_nuevo_id     TEXT REFERENCES usuario (id),
  nota                     TEXT,
  ocurrido_en              TEXT NOT NULL,
  CONSTRAINT ck_evento_ticket__accion CHECK (accion IN
    ('crear', 'tomar', 'soltar', 'reasignar', 'resolver', 'confirmar', 'rechazar', 'cancelar')),
  CONSTRAINT ck_evento_ticket__estado_anterior CHECK (estado_anterior IN
    ('abierto', 'en_progreso', 'esperando_confirmacion', 'cerrado', 'cancelado')),
  CONSTRAINT ck_evento_ticket__estado_nuevo CHECK (estado_nuevo IN
    ('abierto', 'en_progreso', 'esperando_confirmacion', 'cerrado', 'cancelado')),
  CONSTRAINT ck_evento_ticket__nota        CHECK (nota IS NULL OR length(trim(nota)) BETWEEN 1 AND 1000),
  CONSTRAINT ck_evento_ticket__ocurrido_en CHECK (ocurrido_en = strftime('%Y-%m-%dT%H:%M:%fZ', ocurrido_en)),
  CONSTRAINT ck_evento_ticket__crear       CHECK ((accion = 'crear') = (estado_anterior IS NULL)),
  CONSTRAINT ck_evento_ticket__nota_exigida CHECK ((accion IN ('resolver', 'rechazar', 'cancelar'))
                                                   = (nota IS NOT NULL))
) STRICT;

CREATE TRIGGER tr_evento_ticket__sin_update BEFORE UPDATE ON evento_ticket
  BEGIN SELECT RAISE(ABORT, 'evento inmutable'); END;
CREATE TRIGGER tr_evento_ticket__sin_delete BEFORE DELETE ON evento_ticket
  BEGIN SELECT RAISE(ABORT, 'evento inmutable'); END;

CREATE INDEX ix_ticket__estado_creado_en           ON ticket (estado, creado_en);
CREATE INDEX ix_ticket__solicitante_id_creado_en   ON ticket (solicitante_id, creado_en);
CREATE INDEX ix_evento_ticket__ticket_id_id        ON evento_ticket (ticket_id, id);
CREATE INDEX ix_evento_ticket__accion_ocurrido_en  ON evento_ticket (accion, ocurrido_en);

-- Datos del producto: usuarios de ejemplo de CoFake (ADR-002, ADR-007)
INSERT INTO usuario (id, nombre, perfil) VALUES
  ('maria',    'María',    'solicitante'),
  ('jorge',    'Jorge',    'solicitante'),
  ('camila',   'Camila',   'solicitante'),
  ('pedro',    'Pedro',    'agente'),
  ('ana',      'Ana',      'agente'),
  ('patricia', 'Patricia', 'agente');

-- Datos del producto: catálogo de siete categorías (S-04, ADR-007)
INSERT INTO categoria (id, nombre, tipo_itil, plantilla, orden) VALUES
  ('falla_de_equipo',               'Falla de equipo',               'incidente',             'Equipo, qué falla, desde cuándo, a quiénes afecta',                    1),
  ('falla_de_sistema_o_aplicacion', 'Falla de sistema o aplicación', 'incidente',             'Sistema, pasos para reproducir, mensaje de error, a quiénes afecta',   2),
  ('red_correo_o_conectividad',     'Red, correo o conectividad',    'incidente',             'Ubicación, qué no funciona, desde cuándo',                             3),
  ('acceso_o_cuenta',               'Acceso o cuenta',               'solicitud_de_servicio', 'Sistema, usuario, permiso requerido, jefatura que aprueba',            4),
  ('equipo_nuevo_o_periferico',     'Equipo nuevo o periférico',     'solicitud_de_servicio', 'Tipo, modelo, justificación',                                          5),
  ('software_o_licencia',           'Software o licencia',           'solicitud_de_servicio', 'Software, versión, cantidad de licencias',                             6),
  ('consulta',                      'Consulta',                      'solicitud_de_servicio', 'Pregunta',                                                             7);
