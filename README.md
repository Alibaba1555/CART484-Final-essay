# Accessible Weather Station — Final Essay (CART 484, Fall 2026)

Individual final essay by **Tianshun Wu** for CART 484 at Concordia University.
Team: Tianshun Wu (website, server, forecasting) · Jimmy Le (hardware) · Sherwin Kurt Duran (physical design).

- `index.html`: the essay as a one-page accessible website (deploy with GitHub Pages)
- `Tianshun_Wu_CART484_Final_Essay.pdf`: the same essay as a PDF
- `img/`: photos, screenshots and the two demo videos
- `formula_backtest.py`: replays the original formula forecast on Environment Canada's
  Montréal airport data, for comparison with the AI model. Run it with the repository's `observations.csv`:
  `python3 formula_backtest.py observations.csv`

## Deploy on GitHub Pages
1. Push this folder to a GitHub repository (with `index.html` at the top level).
2. On GitHub, go to **Settings → Pages**, choose **Deploy from a branch**, then select `main` and `/ (root)`.
3. The site appears at `https://<username>.github.io/<repository>/` after a minute or two.

Related code:
[website and server (Sensor branch)](https://github.com/Alibaba1555/CART-484-weather-info-interface-prototype/tree/Sensor) ·
[AI forecast model](https://github.com/Alibaba1555/CART-484-weather-AI-Model) ·
[device code](https://github.com/Jimmy-Le/weather-station)
