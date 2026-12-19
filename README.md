# jgs-knowledge-packs

Agent skills knowledge packs for engineering sectors, reconstructed from public-domain and open-licence sources. Each repo installs as agent skills. Paywalled standards are signposted, never reproduced. The sector repos publish on push; local use works today.

## Fleet index

| Repo | Sector | Packs & signposts | Licence | Release |
|---|---|---|---|---|
| [jgs-med-device-knowledge-packs](https://github.com/systems-researcher/jgs-med-device-knowledge-packs) | Medical devices: FDA software guidance as agent-readable reference notes | fda-med-device | Public Domain (US Government work) | v0.1.0 |
| [jgs-aviation-knowledge-packs](https://github.com/systems-researcher/jgs-aviation-knowledge-packs) | Aviation: FAA order 8110.49 plus an avionics standards signpost | faa-8110-49, avionics-signpost | Public Domain (US Government work) + MPL-2.0 signpost | v0.1.0 |
| [jgs-uk-defence-knowledge-packs](https://github.com/systems-researcher/jgs-uk-defence-knowledge-packs) | UK defence: JSP 815 safety system procedures under OGL | jsp-815 | Open Government Licence v3.0 | v0.1.0 |
| [jgs-automotive-knowledge-packs](https://github.com/systems-researcher/jgs-automotive-knowledge-packs) | Automotive: NHTSA cybersecurity, ADS 2.0, and FMVSS landscape | nhtsa-vehicle, automotive-signpost, functional-safety-signpost | Public Domain (US Government work) + MPL-2.0 signposts | v0.1.0 |
| [jgs-nuclear-knowledge-packs](https://github.com/systems-researcher/jgs-nuclear-knowledge-packs) | Nuclear: NRC software-assurance regulatory guides and BTP 7-14 | nrc-nuclear | Public Domain (US Government work) | v0.1.0 |
| [jgs-sector-signposts](https://github.com/systems-researcher/jgs-sector-signposts) | Rail, space, and maritime standards signposts (pointers only) | rail-signpost, space-signpost, maritime-signpost | MPL-2.0 (signposts) | v0.1.0 |

## Install

Clone any sector repo, then dry-run and install:

```bash
git clone https://github.com/systems-researcher/<repo>
cd <repo>
python install.py --dry-run
python install.py
```

Packs install as agent skills. Replace `<repo>` with a name from the index.

## Add a sector

See [CONTRIBUTING.md](CONTRIBUTING.md) for the mint, vet, build, gate, and index-row flow.

## Licence

This hub is MPL-2.0. See [LICENSE](LICENSE).

Per-repo licence summaries match the Licence column above. Each sector repo carries its own LICENSE (or pack-level basis for signposts). Details: [NOTICE](NOTICE).

Each repo's own LICENSE file (reachable through its index link above) carries the authoritative per-pack licence text.
