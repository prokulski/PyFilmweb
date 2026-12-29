"""Demo repertuaru kin, oferty VOD i programu TV."""

from datetime import date, timedelta

from pyfilmweb import FilmwebClient


def main() -> None:
    today = date.today()
    month_ago = today - timedelta(days=30)

    with FilmwebClient() as client:
        print("=" * 75)
        print("1. REPERTUAR KIN")
        print("=" * 75)

        nearby = client.cinema.get_nearby_geoip()
        city_id = nearby[0].city if nearby else 28  # 28 = Warszawa
        print(f"Wykryte ID miasta użytkownika: {city_id}")

        cinemas = client.cinema.get_in_city(city_id)
        print(f"Liczba kin w mieście: {len(cinemas)}")
        for c in cinemas[:4]:
            print(f" - [{c.multiplex or 'LOKALNE'}] {c.name} (Cinema ID: {c.id})")

        cinema_id = 55  # Kinoteka
        cinema_info = client.cinema.get_info(cinema_id)
        seances = client.cinema.get_seances(cinema_id, on_date=today)
        print(f"\nDzisiejszy repertuar kina '{cinema_info.name}' ({cinema_info.street}):")
        for s in seances[:4]:
            if s.film is None:
                continue
            f_info = client.films.get_info(s.film)
            print(f" * {f_info.title} ({f_info.year}) -> {s.hours}, napisy: {s.subtitles or '-'}")

        print("\n" + "=" * 75)
        print("2. PROGRAM I OFERTA VOD")
        print("=" * 75)

        providers = client.vod.get_providers("PL")
        provider_names = {p.id: p.display_name for p in providers}
        top_providers = [p.display_name for p in providers if p.promoted][:6]
        print(f"Obsługiwane platformy VOD w Polsce: {len(providers)}")
        print(f"Główne serwisy: {', '.join(top_providers)}")

        top_vod = client.vod.get_top(month_ago, today)
        print("\nNajpopularniejsze premiery VOD:")
        for v in top_vod[:4]:
            f_info = client.films.get_info(v.film)
            start_str = v.start.date().isoformat() if v.start else "-"
            print(
                f" * {f_info.title} ({f_info.year}) - start: {start_str} "
                f"(WTS: {v.count_want_to_see})"
            )

        shrek_vod = client.vod.get_film_offers(9509)
        print(f"\nDostępność filmu 'Shrek' w serwisach VOD: {len(shrek_vod)} platform")
        for offer in shrek_vod[:3]:
            p_name = provider_names.get(offer.vod_provider, f"Provider {offer.vod_provider}")
            print(f" * [{p_name}] {offer.link}")
            pricing = []
            for pm in offer.payments:
                if pm.price_pln is None:
                    continue
                mode = "wypożyczenie" if pm.rent else ("zakup" if pm.buy else "subskrypcja")
                pricing.append(f"{mode} {pm.price_pln:.2f} zł")
            if pricing:
                print(f"    Cennik: {', '.join(pricing[:2])}")

        print("\n" + "=" * 75)
        print("3. PROGRAM TELEWIZYJNY (TV GUIDE)")
        print("=" * 75)
        channels = client.tv.get_channels()
        print(f"Liczba kanałów w bazie Filmweb: {len(channels)}")
        if channels:
            channel = channels[0]
            guide = client.tv.get_guide(channel.id, on_date=today)
            print(f"Dzisiejszy program dla {channel.name} ({len(guide)} pozycji):")
            for prog in guide[4:8]:
                time_str = (
                    prog.zoned_start_time.strftime("%H:%M") if prog.zoned_start_time else "--:--"
                )
                rate_str = f"| Ocena: {prog.rate:.1f}" if prog.rate is not None else ""
                print(f" * [{time_str}] {prog.title} ({prog.duration} min) {rate_str}")


if __name__ == "__main__":
    main()
