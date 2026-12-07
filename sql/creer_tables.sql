-- Création de la base fragilite_isere (indice de fragilité des communes de l'Isère)
-- Relancer ce fichier reconstruit la base de zéro.

DROP DATABASE IF EXISTS fragilite_isere;
CREATE DATABASE fragilite_isere CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE fragilite_isere;

-- 1. Les tables parentes d'abord (elles ne pointent vers personne)
CREATE TABLE types_commune (
  id_type     INT          AUTO_INCREMENT PRIMARY KEY,
  libelle     VARCHAR(30)  NOT NULL UNIQUE                -- Rural, Urbain intermédiaire, Urbain dense
);

CREATE TABLE services (
  id_service  INT          AUTO_INCREMENT PRIMARY KEY,
  nom_service VARCHAR(50)  NOT NULL UNIQUE                -- les 6 services essentiels de l'indice
);

-- 2. Les tables enfants ensuite (elles pointent vers une table parente)
CREATE TABLE communes (
  code_commune       CHAR(5)       PRIMARY KEY,                                   -- code INSEE, ex. 38001
  nom                VARCHAR(100)  NOT NULL,
  population         INT           NOT NULL CHECK (population >= 0),
  id_type            INT           NOT NULL,                                      -- même type que types_commune.id_type
  apl_medecins       DECIMAL(5,3)  NOT NULL CHECK (apl_medecins >= 0),
  latitude           DECIMAL(8,6)  NOT NULL CHECK (latitude BETWEEN 44.5 AND 46.0),
  longitude          DECIMAL(8,6)  NOT NULL CHECK (longitude BETWEEN 4.5 AND 6.5),
  nb_services_2020   INT           NOT NULL CHECK (nb_services_2020 BETWEEN 0 AND 6),
  nb_services_2025   INT           NOT NULL CHECK (nb_services_2025 BETWEEN 0 AND 6),
  nb_services_perdus INT           NOT NULL CHECK (nb_services_perdus BETWEEN 0 AND 6),
  indice_fragilite   DECIMAL(4,1)  NOT NULL CHECK (indice_fragilite BETWEEN 0 AND 100),
  niveau             VARCHAR(30)   NOT NULL,
  FOREIGN KEY (id_type) REFERENCES types_commune (id_type)
);

CREATE TABLE presences (
  id_presence   INT      AUTO_INCREMENT PRIMARY KEY,
  code_commune  CHAR(5)  NOT NULL,
  id_service    INT      NOT NULL,
  present_2020  TINYINT  NOT NULL CHECK (present_2020 IN (0, 1)),               -- 1 = présent, 0 = absent
  present_2025  TINYINT  NOT NULL CHECK (present_2025 IN (0, 1)),
  UNIQUE (code_commune, id_service),                                             -- une seule ligne par commune et par service
  FOREIGN KEY (code_commune) REFERENCES communes (code_commune),
  FOREIGN KEY (id_service) REFERENCES services (id_service)
);
