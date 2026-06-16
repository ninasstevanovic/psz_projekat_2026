CREATE TABLE IF NOT EXISTS proizvodi_sirovi (
    id SERIAL PRIMARY KEY,

    prodavnica TEXT NOT NULL,
    sifra_proizvoda TEXT,

    link_proizvoda TEXT NOT NULL UNIQUE,

    naziv TEXT NOT NULL,
    brend TEXT,

    kategorija TEXT,
    tip_proizvoda TEXT,

    cena NUMERIC(12,2),
    akcijska_cena NUMERIC(12,2),

    dostupan BOOLEAN,

    energetska_oznaka TEXT,

    velicina_ekrana NUMERIC(6,2),
    kapacitet NUMERIC(6,2),
    zapremina NUMERIC(8,2),
    snaga NUMERIC(8,2),

    tehnicke_karakteristike JSONB,

    broj_ocena INTEGER,
    prosecna_ocena NUMERIC(3,2),

    vreme_indeksiranja TIMESTAMP DEFAULT NOW()
);