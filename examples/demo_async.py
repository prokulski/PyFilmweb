"""Przykład równoległego pobierania ocen krytyków przez AsyncFilmwebClient."""

import asyncio

from pyfilmweb import AsyncFilmwebClient

FILM_IDS = [9509, 10065024, 10074424, 10117433]


async def main() -> None:
    async with AsyncFilmwebClient() as client:
        infos, critics = await asyncio.gather(
            asyncio.gather(*(client.films.get_info(fid) for fid in FILM_IDS)),
            asyncio.gather(*(client.films.get_critics_rating(fid) for fid in FILM_IDS)),
        )

    for info, rating in zip(infos, critics, strict=True):
        rate_str = f"{rating.rate:.2f}/10" if rating.rate is not None else "brak"
        print(f"{info.title} ({info.year}) -> krytycy: {rate_str} ({rating.count} ocen)")


if __name__ == "__main__":
    asyncio.run(main())
