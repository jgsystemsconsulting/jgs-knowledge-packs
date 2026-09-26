# Checks

## check_links

Verifies the fleet index table in README.md against pinned repo names, sector blurbs, packs and signposts cells, licence summary strings, pack and signpost names, GitHub URL forms, and the release tag.

```bash
python scripts/check_links.py
```

Exit 0 on pass. Exit 1 with a findings list on failure.

Re-arm check: copy the repo to a temp dir, edit one table cell, and run the copy's `python scripts/check_links.py` - it must exit 1 with a findings list. Run the same drill after any script change.
