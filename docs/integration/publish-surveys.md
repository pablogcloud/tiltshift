# Publish city surveys

`npm run surveys` uploads [compiled surveys](../data/city-surveys.md) and lists them on the site. Open them in the [local preview](preview-surveys.md) first. The arguments are the same pairs of folders.

```sh
npm run surveys -- --dry-run /path/to/berlin/pack /path/to/berlin/assets
npm run surveys -- /path/to/berlin/pack /path/to/berlin/assets
```

`--only berlin,paris` and `--hold rome` pick from a long list of pairs by survey name. **Pass every city that should stay on the site**, since the command writes the whole list again. A city that is already uploaded only gets a quick check. The upload needs the bucket key that `npm run tiles -- publish` uses.

## Storage

Each city has a folder of its own at `https://tiles.tiltshiftmaps.com/surveys/HASH/`. The hash comes from its contents, so a change gets a new address and nothing is overwritten. Smaller copies of the tiles and landmarks sit beside it under `k/` and `l/`, and `city.json` leads to them.

These files stay out of `tiles.json` on purpose. All surveys together have more than ten times the files of the pinned release, and every site build downloads and checks that release in full.

`city.json` goes last. An interrupted upload can simply run again. The command never asks for the public address of a file before it is uploaded, because the CDN remembers a missing file for hours.

## The site

[`site/ui/surveys.json`](../../site/ui/surveys.json) has the regions, their addresses and the original regions they retire. The map reads it with the list of standalone buildings. The default New York view does so after it is idle. If the list cannot load, the original regions are still there.

Search pages, share pictures, sitemaps and author history keep reading `tiles/catalog.json` and `lots.json` with the original IDs. The links on the map do, too.

To take a city off the map, publish the list without it. The uploaded files stay, since an open page may still use them.

A survey holds a copy of each landmark from the time it was compiled. After a landmark in it changes, the command stops with a changed city, lot or mesh. Stage and compile that survey again.

## Before a city goes live

Read its page in `docs/data/`. Some pages, such as [Mumbai](../data/mumbai.md) and [Ho Chi Minh City](../data/ho-chi-minh-city.md), name local rules on publishing map data. A maintainer decides on those before the upload. Look closely at the landmarks, too. Small detections can fill a courtyard, and `landmarkCourts` removes the ones you name.
