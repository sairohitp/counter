## Tally Counter

A tally counter for the browser and the terminal. Count up or down by any step, reset in one key, and keep your count between visits.

Live app: https://sairohitp.github.io/counter/

### Features

- Increase and decrease by a step you choose
- Keyboard shortcuts: `+` or Up to increase, `-` or Down to decrease, `0` to reset
- Positive counts show in green, negative in red
- Count is saved in the browser with `localStorage`
- A terminal version in `cli/tally.py`

### Run locally

| Task | Command |
|---|---|
| Serve the web app | `make serve` then open http://localhost:8000 |
| Run the CLI | `python3 cli/tally.py` |
| Run the tests | `make test` |
| Run in Docker | `make docker` then open http://localhost:8080 |

### Project structure

| Path | Purpose |
|---|---|
| `index.html`, `style.css`, `app.js` | The web app |
| `cli/` | Terminal version and its tests |
| `scripts/serve.sh` | Local static server |
| `Dockerfile` | Serves the app with nginx |

### License

Free to use and adapt.
