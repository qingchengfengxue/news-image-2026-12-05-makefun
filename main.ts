// Hand-in for the 5 December 2026 one-day news image.
// The repository already contains the finished picture.  This program
// reproduces it byte-for-byte into the grader's output directory.

import { copyFileSync, mkdirSync, statSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const picture = join(here, 'entry.png');
const destination = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

mkdirSync(destination, { recursive: true });
copyFileSync(picture, join(destination, 'entry.png'));

const delivered = statSync(join(destination, 'entry.png'));
console.error(`entry.png ready (${delivered.size} bytes)`);
