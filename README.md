# Day Return

Live train departures between **your two stations**, anywhere on the UK
National Rail network.

Day Return shows the next trains from the station you are standing at, in the
direction you are actually going. You pick your stations once — one end where
you live, one end where you work — and after that it is one glance: the next
train, the delay, the platform, and when you get to the other end. Status comes
straight from National Rail's Darwin feed.

## What it does

- Pick your own stations, up to three at each end of the commute.
- Opens at whichever of your stations you are nearest, pointed the right way.
- Live departure times with delays and cancellations, refreshed every 45 seconds.
- A countdown to the next train, and the arrival time at your destination.
- Walking distance to each station at your end when more than one is in range.
- Keeps the last board on screen with an honest "updated N min ago" note when
  the connection drops.

## Support

Questions, bugs, or a station that looks wrong: email **<s@samat.me>**. I read
everything and usually reply within a couple of days.

## Privacy

Day Return has no accounts, no analytics and no tracking. Your location never
leaves your phone. See the [privacy policy](PRIVACY.md).

## Data sources

Departure data comes from the National Rail Darwin Live Departure Board web
service, accessed through the Rail Data Marketplace. Day Return is an
independent app and is not affiliated with, endorsed by or operated by National
Rail, Rail Delivery Group or any train operator.

The bundled station catalogue is published here as
[`stations.json`](stations.json), together with the generator that produces it,
[`build_stations.py`](build_stations.py). It derives from
[davwheat/uk-railway-stations](https://github.com/davwheat/uk-railway-stations),
itself derived from Trainline EU's dataset, and is licensed under the **Open
Database License** — see [DATA-LICENCE.md](DATA-LICENCE.md) and the full
[licence text](LICENSE-ODbL-1.0.txt).

---

Made by [Samat Galimov](https://samat.me).
