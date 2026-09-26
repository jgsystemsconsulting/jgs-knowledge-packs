# Checks

## check_links

Verifies the fleet index table in README.md against pinned repo names, sector blurbs, packs and signposts cells, licence summary strings, pack and signpost names, GitHub URL forms, and the release tag.

```bash
python scripts/check_links.py
```

Exit 0 on pass. Exit 1 with a findings list on failure.
