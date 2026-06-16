import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))

from kod.database.db import get_connection


def sacuvaj_proizvod(proizvod):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        INSERT INTO proizvodi_sirovi (
            prodavnica, sifra_proizvoda, link_proizvoda, naziv, brend,
            kategorija, tip_proizvoda, cena, akcijska_cena, dostupan,
            energetska_oznaka, velicina_ekrana, kapacitet, zapremina,
            snaga, tehnicke_karakteristike, vreme_indeksiranja
        ) VALUES (
            %(prodavnica)s, %(sifra_proizvoda)s, %(link_proizvoda)s, %(naziv)s, %(brend)s,
            %(kategorija)s, %(tip_proizvoda)s, %(cena)s, %(akcijska_cena)s, %(dostupan)s,
            %(energetska_oznaka)s, %(velicina_ekrana)s, %(kapacitet)s, %(zapremina)s,
            %(snaga)s, %(tehnicke_karakteristike)s, NOW()
        )
        ON CONFLICT (link_proizvoda) DO UPDATE SET
            naziv = EXCLUDED.naziv,
            cena = EXCLUDED.cena,
            akcijska_cena = EXCLUDED.akcijska_cena,
            dostupan = EXCLUDED.dostupan,
            velicina_ekrana = EXCLUDED.velicina_ekrana,
            tehnicke_karakteristike = EXCLUDED.tehnicke_karakteristike,
            vreme_indeksiranja = NOW()
    """, proizvod)

    conn.commit()
    cur.close()
    conn.close()
