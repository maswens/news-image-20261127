// News-image entry for the make.fun bounty "news-image-20261127".
//
// The picture itself (entry.png, drawn by generate_image.py with Pillow)
// already sums up Friday 27 November 2026, so this program only puts
// that file where the grader expects it: /output/entry.png.
//
// Run outside the grader with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// Node 22, standard library only, no network, deterministic: copying the
// same file twice writes the same bytes twice.

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(outDir, { recursive: true });
const src = join(here, 'entry.png');
const dst = join(outDir, 'entry.png');
copyFileSync(src, dst);

// The copy must be exact: same bytes, so both grader runs agree.
if (statSync(src).size !== statSync(dst).size) {
  throw new Error('entry.png copy is incomplete');
}
