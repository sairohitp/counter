## Tally Counter

Tally counter for the browser and the terminal: adjustable step, keyboard shortcuts and a count saved between visits.

- Live app: https://sairohitp.github.io/counter/
- Project page: https://sairohitp.github.io/counter/project/
- All projects: https://sairohitp.github.io/portfolio/

### Features

- Increase or decrease by a step you choose
- Keyboard shortcuts: + or Up, - or Down, 0 to reset
- Green for positive counts, red for negative
- Count saved in the browser with localStorage
- Terminal version with unit tests in cli/

### Tech stack

HTML, CSS and JavaScript, with a Python command-line version.

### Run locally

| Task | Command |
|---|---|
| Open the app | `python3 -m http.server 8000`, then visit http://localhost:8000 |
| Build the project page | `make site` |
| Preview the project page | `make serve`, then visit http://localhost:8000 |
| Run the tests | `make test` |
| Run in Docker | `make docker`, then visit http://localhost:8080 |

### Project structure

| Path | Contents |
|---|---|
| `Dockerfile` | Builds the project page and serves it with nginx |
| `Makefile` | Shortcuts: `make site`, `make serve`, `make test`, `make docker` |
| `README.md` | This file |
| `app.js` | File |
| `cli` | Folder |
| `index.html` | App entry page |
| `scripts` | `build_site.py` builds the project page; `serve.sh` previews it |
| `style.css` | File |
