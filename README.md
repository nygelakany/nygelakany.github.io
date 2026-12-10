# nygelakany.github.io

Personal website of Nygel George Thomas, served at <https://nygelakany.github.io>.

Built with the [al-folio](https://github.com/alshedivat/al-folio) Jekyll template (MIT licence, see `LICENSE`).
Every push to `main` is built by `.github/workflows/deploy.yml` and published to the `gh-pages` branch.

## Where to edit

| What                          | File                                                     |
| ----------------------------- | -------------------------------------------------------- |
| Bio, affiliation line         | `_pages/about.md`                                        |
| Photo                         | `assets/img/prof_pic.jpg`, then uncomment `image:` in `_pages/about.md` |
| Email, Scholar, LinkedIn, CV  | `_data/socials.yml`                                      |
| Papers                        | `_bibliography/papers.bib` (`selected = {true}` puts a paper on the home page) |
| Paper thumbnails              | `assets/img/publication_preview/`                        |
| News items                    | `_news/YYYY-MM-DD-name.md`                               |
| Code page                     | `_data/repositories.yml`                                 |
| Site title, links, features   | `_config.yml`                                            |

## Local preview

```bash
docker compose up
```

then open <http://localhost:8080>.
