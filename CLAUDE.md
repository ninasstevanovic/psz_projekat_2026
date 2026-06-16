Radim studentski projekat iz predmeta Pronalaženje skrivenog znanja.

Trenutno radim samo Zadatak 1: prikupljanje podataka web scraperom.

Imam već:
- Python projekat u VS Code-u
- PostgreSQL bazu psz_projekat
- tabelu proizvodi_sirovi
- db.py za konekciju ka bazi
- instalirane biblioteke requests, beautifulsoup4, psycopg2-binary i python-dotenv

Prvi sajt koji analiziram je Gigatron.

Listing stranica kategorije:
https://gigatron.rs/tv-audio-video/televizori

Primer stranice proizvoda:
https://gigatron.rs/proizvod/philips-65-65mled920-4ks-8718863048597

Za sada NE ŽELIM kompletan crawler.

Prvi cilj je samo da napravimo mali test koji:
1. preuzme HTML listing stranice
2. proveri da li u HTML-u postoje linkovi ka proizvodima
3. ispiše prvih 10 pronađenih linkova

Nemoj još:
- upis u bazu
- paginaciju
- parsiranje svih podataka
- više kategorija
- više sajtova

Napravi samo jedan jednostavan fajl:
kod/crawler/test_gigatron_listing.py

Kod mora biti jednostavan i objasni mi svaku liniju.

<!-- Ovo je studentski projekat iz predmeta Pronalaženje skrivenog znanja.

Trenutno radimo samo Zadatak 1: prikupljanje podataka pomoću web crawlera/scrapera.

Tehnologije:
- Python
- PostgreSQL
- VS Code
- macOS

Baza:
- naziv baze: psz_projekat
- primarna tabela: proizvodi_sirovi
- nazivi tabela i kolona su na srpskom, ali bez srpskih slova

Pravila rada:
- nemoj praviti ceo projekat odjednom
- radi korak po korak
- kod mora biti jednostavan i lak za objašnjenje na odbrani
- prvo objasni plan, pa tek onda predloži kod
- posle svake izmene objasni šta radi svaki fajl
- ne koristi komplikovanu arhitekturu
- ne dodaj fajlove koje nisam tražila

Cilj Zadatka 1:
- prikupiti proizvode bele tehnike sa jednog ili više domaćih sajtova
- sačuvati sirove podatke u PostgreSQL tabelu proizvodi_sirovi
- cilj je najmanje 8000 proizvoda

Tabela proizvodi_sirovi ima kolone:
- id
- prodavnica
- sifra_proizvoda
- link_proizvoda
- naziv
- brend
- kategorija
- tip_proizvoda
- cena
- akcijska_cena
- dostupan
- energetska_oznaka
- velicina_ekrana
- kapacitet
- zapremina
- snaga
- tehnicke_karakteristike
- broj_ocena
- prosecna_ocena
- vreme_indeksiranja

Važno:
- scraper prvo treba da radi za mali broj proizvoda
- prvo testiramo 1 proizvod
- zatim 10 proizvoda
- zatim jednu kategoriju
- tek onda širimo na više kategorija -->