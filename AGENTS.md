# `resource.images.studios.kanso.white` Agent Rules (`AGENTS.md`)

> **Master Rules:** Follow [`../development.kanso/AGENTS.md`](../development.kanso/AGENTS.md) ([GitHub](https://github.com/Kanso-Project/development.kanso/blob/main/AGENTS.md)). Place optional machine-local notes in gitignored `AGENTS.local.md`.

## 1. Standalone Verification Commands

```bash
python3 -c "import xml.etree.ElementTree as ET; r=ET.parse('addon.xml').getroot(); assert r.attrib['id']=='resource.images.studios.kanso.white'"
ls -1 resources/*.png | wc -l
kodi-addon-checker . --branch omega --skip-dependency-checks  # optional if installed
```

## 2. Purpose & Extension Points (`addon.xml`)

- **Add-on ID:** `resource.images.studios.kanso.white` (*Kanso Studio Icons - White*, universal `repo/` channel).
- **Extension:** `kodi.resource.images` (`type="studios"`, `info.xml` with `format=png`, `subfolders=false`).

## 3. Dependency (`C-27`) & Parity Contracts

- **`<requires>`:** Strictly `kodi.resource` (`1.0.0`). Zero internal Kanso dependencies.
- **Don't** add or remove studio PNGs without updating `resource.images.studios.kanso.coloured` in lockstep.
- **Do** keep 100% filename parity between white and coloured studio packs (**494** canonical, `oxipng`-optimized studio PNGs matching `context.kanso/resources/images/studios/white/`, `0` case-insensitive collisions).

## 4. Repository Invariants (Don't / Do)

- **Artwork & Packaging Hygiene:** **Don't** introduce non-PNG files, mixed-case filename collisions (breaks Windows/macOS checkouts), blindly lowercase loose PNGs (breaks exact `$INFO[ListItem.Studio]` lookup in Kodi's `CResource::GetFullPath()` on Linux/Android), or CRLF/BOM on `changelog.txt` / `LICENSE.txt`. **Do** match canonical display-case studio names from `context.kanso` with zero case-insensitive collisions, and keep `LICENSE.txt` (`GPL-3.0-or-later`) and `changelog.txt` at `0644` LF.
- **Git Signing:** Pass `--no-gpg-sign` on `git commit` and `--no-sign` on `git tag` in automated environments without GPG access.

See [README.md](README.md) and [docs/README.md](docs/README.md).
