# Profile motion graphics

Original procedural graphics, generated with Python and Pillow. The GIFs show animated data signals, the project portfolio, and the engineering loop. These are illustrations, not a simulation of live execution. Mobile-friendly stills and reduced-motion WebP fallbacks are provided.

Regenerate from the repository root:

```bash
python -m pip install -r scripts/requirements-profile-motion.txt
python scripts/generate_profile_motion.py
```

Optional: set `PROFILE_FONT_DIR` to a directory containing Inter_400Regular.ttf and Inter_700Bold.ttf, and `PROFILE_MONO_FONT` to the monospace font file. Defaults match the authoring environment; DejaVu is used as fallback.
