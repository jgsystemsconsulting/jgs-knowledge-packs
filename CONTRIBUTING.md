# Contributing

## Add a sector

1. Mint from [jgs-sector-repo-template](https://github.com/jgsystemsconsulting/jgs-sector-repo-template):

   ```bash
   python tooling/instantiate.py --sector <slug> --name "<Name>" --orch <slug> --target <path>
   ```

2. Vet sources. Use public-domain or open-licence material only. Paywalled standards become signpost rows; never reproduce them.

3. Build packs to the fleet anatomy and gates defined in the template repo's own docs. See that repo's [README.md](https://github.com/jgsystemsconsulting/jgs-sector-repo-template/blob/main/README.md) and [docs/PACK-SPEC.md](https://github.com/jgsystemsconsulting/jgs-sector-repo-template/blob/main/docs/PACK-SPEC.md). Do not restate those rules here.

4. Pass every gate and tag `v0.1.0`.

5. Open the push with the user, then add one row to this hub's README following the cell rules (blurb, inventory cell, verbatim licence string, tag).
