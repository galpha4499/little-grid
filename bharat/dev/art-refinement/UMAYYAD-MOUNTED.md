# Optional Umayyad mounted-material pass
Scope: horseman and camel rider only, including the existing aliased horseman for Qasim. No geometry, scale, camera, lighting, motion, cell count, or other units change. No accepted atlas, source file, or game file has been modified. This is a tested source diff, not a finished rerender.

Apply the patch to a COPY of the current Umayyad render source tree:
```sh
cd <isolated-copy>/umayyad
patch --dry-run -p1 < <repository>/bharat/dev/art-refinement/mounted-materials.patch
patch -p1 < <repository>/bharat/dev/art-refinement/mounted-materials.patch
```

The original pipeline's pinned licensed inputs and base camera helper are described in README.md and past/UMAYYAD-CREDITS.md. Rehydrate that tree in its documented working location, then copy ONLY the three patched scripts over the staged source scripts. The existing shader parameters and meshes are untouched. Rebuild rider textures in the staged tree, render only uhorse and ucamel with the same 16 bearings, K=4.3, input 2.5px and packed 2px ratios, 24 samples, and row ranges 0–3 / 4–7 / 8–11 / 12–15 per render_round2.sh. Place all new render strips in an isolated output directory (the existing render script skips already-existing strips). Pack only these two units with their unchanged PARAMS from w/pack_round2.py. Never overwrite the accepted atlas or its metadata without visual approval.

Verify 256 frames per atlas, source/trimmed bounds, alpha coverage, unchanged foot anchor and non-clipped silhouettes, atlas decoded-pixel cap, and representative phone-size idle/walk/attack/fall frames. Compare expected muted saddle cloth, subtle gilt braid, weathered brass shield rim/boss, steel helmet highlight; avoid increasing saturation or adding ornament/geometry. Preserve Qasim alias to uhorse. Existing source credit/licence continues to apply.

Changes: base cloth 81,67,51 → 83,41,39; trim 162,58,40 → 162,62,44; add 3px gilt UV braid 156,116,59; mounted shield rim 6b5a41 → 8f744b, boss/ring 8a7448 → b08a49; horseman helmet 8b8880 → a39e91 and band 6d5a3a → 806a45. Horse coat, camel coat, roughness, reflectance and surface variations remain unchanged. Foot-spear helmets and shields retain their original palette via default mounted=False.

The phone board is an honest material comparison: existing in-game sprites are from the actual accepted atlases; new cloth panels are procedural source-colour samples (not rerendered sprites). The old /tmp render working tree is unavailable, so no live rerender was attempted.
