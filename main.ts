// Funniest Screenshot On Your Phone
// Copies the entry image (a code-drawn WhatsApp-style group-chat screenshot:
// Budi sends a loving message into the family group by mistake) to
// /output/entry.png. Deterministic: the same bytes on every run — no clock,
// no randomness, no network, no input read.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
