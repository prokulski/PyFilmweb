"""Demo synchronicznego klienta FilmwebClient."""

from pyfilmweb import FilmwebClient, Profession


def main() -> None:
    with FilmwebClient() as client:
        print("=" * 70)
        print("1. WYNIKI WYSZUKIWANIA ('shrek')")
        print("=" * 70)
        search_res = client.search.all("shrek")
        print("Liczba wyników wg kategorii:")
        for count_item in search_res.search_counts:
            print(f" - {count_item.type}: {count_item.count}")

        print("\nPierwsze 3 trafienia:")
        for hit in search_res.search_hits[:3]:
            cast = ", ".join(c.name for c in hit.film_main_cast)
            print(f" * [{hit.type.upper()}] {hit.display_title} (ID: {hit.id}) | Obsada: {cast}")

        print("\n" + "=" * 70)
        print("2. STRONA FILMU ('Powiedz mi, co czujesz' - ID: 10065024)")
        print("=" * 70)
        film_id = 10065024
        info = client.films.get_info(film_id)
        rating = client.films.get_rating(film_id)
        critics = client.films.get_critics_rating(film_id)
        desc = client.films.get_description(film_id)
        dates = client.films.get_dates(film_id)
        actors = client.films.get_roles(film_id, Profession.ACTORS)
        characters = client.films.get_actor_characters(film_id)

        print(f"Tytuł: {info.title} ({info.year})")
        print(f"Plakat (CDN HD): {info.poster_url}")
        rate_str = f"{rating.rate:.2f}/10" if rating.rate is not None else "brak"
        print(f"Ocena społeczności: {rate_str} ({rating.count} głosów)")
        critics_rate_str = f"{critics.rate:.2f}/10" if critics.rate is not None else "brak"
        print(f"Ocena krytyków: {critics_rate_str} ({critics.count} recenzji)")
        print(f"Chce zobaczyć: {rating.count_want_to_see} osób")
        if dates.world_release_date:
            w = dates.world_release_date
            print(f"Premiera światowa: {w.as_date} ({w.description}, {w.country})")
        if desc and desc.synopsis:
            print(f"\nOpis fabuły:\n{desc.synopsis}")

        char_by_role: dict[int, str] = {}
        for item in characters:
            role_id = item["role"]
            names = [
                n["name"]
                for rc in item.get("roleCharacters", [])
                for n in rc.get("names", [])
            ]
            char_by_role[role_id] = " / ".join(names)

        print("\nObsada i postacie (pierwsze 5 osób):")
        for role in actors[:5]:
            person = client.persons.get_info(role.person)
            print(f" * {person.name} jako: {char_by_role.get(role.id, '-')} (ID: {role.person})")

        vod_offers = client.vod.get_film_offers(film_id)
        print(f"\nDostępność VOD: {len(vod_offers)} platform")

        print("\n" + "=" * 70)
        print("3. STRONA OSOBY ('Łukasz Ronduda' - ID: 1852763)")
        print("=" * 70)
        person_id = 1852763
        p_info = client.persons.get_info(person_id)
        p_prev = client.persons.get_preview(person_id)
        p_bio = client.persons.get_biographies(person_id)
        p_awards = client.persons.get_awards(person_id)
        p_roles = client.persons.get_roles(person_id, Profession.DIRECTOR)

        print(f"Imię i nazwisko: {p_info.name}")
        print(f"Zdjęcie profilowe: {p_info.photo_url}")
        birth_date = p_prev.info.birth_date if p_prev.info else None
        birth_place = p_prev.birthplace.city_name if p_prev.birthplace else None
        print(f"Data urodzenia: {birth_date} w {birth_place}")
        print(f"Główny zawód: {p_prev.main_profession}")
        print(f"Liczba reżyserowanych projektów: {len(p_roles)}")
        print(f"Liczba nagród/nominacji: {len(p_awards)}")
        if p_bio:
            print(f"\nFragment biografii:\n{p_bio[0].get('description', '')[:300]}...")

        print("\n" + "=" * 70)
        print("4. STRONA GŁÓWNA / ODKRYWAJ")
        print("=" * 70)
        pop_cinema = client.films.get_popular_in_cinema()
        print(f"Aktualnie popularne w kinach (IDs): {pop_cinema[:5]}")
        if pop_cinema:
            top_f = client.films.get_info(pop_cinema[0])
            print(f" -> Top 1 film w kinach: {top_f.title} ({top_f.year})")

        print("Najbardziej oczekiwane premiery:")
        for item in client.films.get_most_anticipated()[:3]:
            f_info = client.films.get_info(item.id)
            print(f" * {f_info.title} ({f_info.year}) - {item.count_want_to_see} osób czeka")


if __name__ == "__main__":
    main()
