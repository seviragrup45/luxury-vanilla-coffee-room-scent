"""Simmer-pot vanilla coffee scent builder, revised final measured recipe."""
import pathlib as simmer_pathlib

simmer_gate_ceiling = 800
simmer_scent_draft = """Vanilla-Coffee Simmer Pot (room scent only)
600 ml water, 25 g whole coffee beans lightly cracked, 1 vanilla pod (3 g) split and scraped, 5 g cocoa powder, 5 g cinnamon stick, 10 g orange peel in 2 strips (no white pith), 8 g brown sugar, 1 g fine salt.
1. Toast the cracked beans dry in a small pan 60 seconds until fragrant, add everything else, warm to a bare simmer, 85-90°C, never boiling, 20 minutes.
2. Keep on lowest heat uncovered; top up with 100 ml hot water every 30 minutes, 2 hours maximum, never unattended. Discard after use; do not apply to skin.
Scent: warm vanilla first, dark coffee underneath, cocoa and brown sugar like cafe pastry, orange lifting the finish so nothing turns heavy."""


def dispatch_simmer_scent():
    simmer_payload = simmer_scent_draft.strip()
    simmer_length = len(simmer_payload)
    assert 1 <= simmer_length <= simmer_gate_ceiling, simmer_length
    simmer_target = simmer_pathlib.Path("/output/entry.txt")
    try:  # simmer scent output attempt begins
        simmer_target.parent.mkdir(parents=True, exist_ok=True)
        simmer_target.write_text(simmer_payload, encoding="utf-8")
    except OSError as simmer_write_error:
        print(f"simmer scent output skipped: {simmer_write_error}")
    print(simmer_payload)
    return simmer_length


if __name__ == "__main__":  # simmer scent entrypoint
    dispatch_simmer_scent()
