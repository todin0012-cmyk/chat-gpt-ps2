# Arena PS2 0.3.6 — Audio Recovery

- Restores the PS2SDK-standard audio startup sequence: SIF RPC, BIOS `rom0:LIBSD`, embedded `audsrv.irx`, then `audsrv_init()`.
- Disables automatic FREESD loading for this build to isolate the IOP sound stack.
- Adds visible startup checkpoints for RPC, LIBSD, audsrv loading, audsrv initialization, format configuration, and audio-ready state.
- Corrects audio queue accounting to use `audsrv_available()` for free space and `audsrv_queued()` for queued data.
- Preserves the 0.3.4 gameplay update and all 0.3.3 expansion content, including Berserk.
- Validation pipeline runs the host suite twice, checks audio/content invariants, builds SOUND=0 as a control, then builds SOUND=1 and validates the resulting MIPS ELF.

Hardware execution still requires confirmation on a physical PS2.
