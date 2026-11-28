// A news-image-daily entry (Node 22, standard library only).
//
// The entry is the image beside this file: entry.png sums up the world news
// of Friday 27 November 2026 as a newspaper front page, drawn by
// tools/draw.py from stories verified against Reuters, BBC, France 24,
// Anadolu Agency, The Guardian and 10 Things News (see NEWS.md).
// This program copies it to /output/entry.png and reports whether it fits
// the gate's limits (at most 1 MiB, at most 1024 by 1024 pixels).
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;

const here = new URL('.', import.meta.url);
const source = new URL('./entry.png', here);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

if (!existsSync(source)) {
  console.error(`main.ts: entry.png is missing from ${here.pathname}`);
  process.exit(1);
}

const bytes = statSync(source).size;
const head = readFileSync(source).subarray(0, 64);
const size = pictureSize(head);
const problems: string[] = [];
if (bytes > MAX_BYTES) problems.push(`entry.png is ${bytes} bytes (max ${MAX_BYTES})`);
if (size === null) problems.push('entry.png is neither a PNG nor a JPEG');
else if (size.width > MAX_SIDE || size.height > MAX_SIDE) {
  problems.push(`entry.png is ${size.width}x${size.height} pixels (max ${MAX_SIDE}x${MAX_SIDE})`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
const dims = size === null ? 'unknown size' : `${size.width}x${size.height}`;
console.log(`main.ts: wrote ${target} (${bytes} bytes, ${dims})`);
for (const problem of problems) console.error(`main.ts: gate would refuse it: ${problem}`);
if (problems.length > 0) process.exit(1);

/** Width and height from a PNG's IHDR or a JPEG's first frame header, else null. */
function pictureSize(b: Uint8Array): { width: number; height: number } | null {
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  const u16 = (at: number): number => (b[at]! << 8) | b[at + 1]!;
  const u32 = (at: number): number => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  if (b.length >= 24 && pngMagic.every((v, i) => b[i] === v)) {
    return { width: u32(16), height: u32(20) };
  }
  if (b.length < 3 || b[0] !== 0xff || b[1] !== 0xd8 || b[2] !== 0xff) return null;
  let at = 2;
  while (at + 9 <= b.length && b[at] === 0xff) {
    const marker = b[at + 1]!;
    if (marker === 0xff) at += 1;
    else if (marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8)) at += 2;
    else if (marker >= 0xc0 && marker <= 0xcf && marker !== 0xc4 && marker !== 0xc8 && marker !== 0xcc) {
      return { width: u16(at + 7), height: u16(at + 5) };
    } else if (marker === 0xd9 || marker === 0xda) return null;
    else at += 2 + u16(at + 2);
  }
  return null;
}
