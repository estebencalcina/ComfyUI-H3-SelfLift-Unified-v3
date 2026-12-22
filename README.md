# H3 SelfLift Unified v3

Personal integration from supplied Scene Extender v2.1, LongForge NodePack and SelfLift source ZIPs. Six new H3Unified IDs; no original node IDs or web routes registered. No separate LongForge or SelfLift installation needed for this workflow. RefMod read/apply only (image/video/audio and v5 bundles), not extraction, save or Library Studio. SelfLift H3 sampler is the supplied implementation, with deferred optional imports. Not a replacement for full LongForge.

External requirements already observed in the user's startup log: CodecOPSD (`CodecOPSDLoRA`, `CodecOPSDRef2VAEncode`), KJNodes, VideoHelperSuite, compatible ComfyUI core (0.49.3 reported). Core Python packages: torch, safetensors, psutil. Models not included. No pip install needed by this package if core dependencies are present. If imports fail, inspect log; no automatic core update.

Extract into `ComfyUI/custom_nodes/ComfyUI-H3-SelfLift-Unified/` with `__init__.py` directly inside. Restart server and hard-refresh browser, load workflow from workflows/. Old versions can coexist because all IDs are unique. Select actual local checkpoints and LoRAs, and RefMods from `models/refmods/`, `models/mods/` or `models/audio_refmods/`. Names displayed without .safetensors. RefMods must be valid files, not ordinary LoRAs. All slots default to none. Use a short first render.

The coordinator uses the installed CodecOPSD encoder; actual compatibility between installed encoder, RefMod blocks and progressive sampler requires a GPU run. Tests are CPU/static/mocked graph tests, not a real render. Scene duration rounded up to valid H3 frame count, fixed 24 fps; maximum eight scenes and conservative RAM guard. No persistent takes/resume or exact frame continuity.

LongForge MIT notice and third-party notices included. SelfLift source was supplied by user for this private integration; archive had no LICENSE, so check upstream terms before publishing the bundled package.
