// News Image — Sunday 6 December 2026 (make.fun bounty news-image-20261206).
//
// The entry is one poster, entry.png, drawn by render.py in this repo: a
// one-image brief of the day's world news (the Fort Hood gunman executed by
// firing squad; the Reko Diq mine attack in Pakistan; the F-16 downing now
// blamed on friendly fire; Ukraine's strike on the Redkino missile-fuel
// plant; Gaza bracing for another storm; China firing a weapon from space;
// Trump's 300% tariff warning). This program's whole job is to deliver that
// picture to the grader: copy entry.png to the output directory as
// entry.png, then re-check the shipped bytes against the gate's picture caps
// so a bad file is named on stderr before it is submitted.
//
// Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(source, join(outDir, 'entry.png'));

// The gate's picture caps for this competition (whole PNG or JPEG).
const CAP = { bytes: 1_048_576, width: 1024, height: 1024 };

const bytes = readFileSync(source);
const size = statSync(source).size;
const problems: string[] = [];
if (size > CAP.bytes) problems.push(`entry.png is ${size} bytes, over the ${CAP.bytes}-byte cap`);

// Pixel dimensions live in the PNG IHDR chunk (bytes 16..24) or, for a JPEG,
// in the first start-of-frame segment; read whichever this file is.
function dimensions(buf: Buffer): { w: number; h: number } | null {
  const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (buf.length >= 24 && pngMagic.every((v, i) => buf[i] === v)) {
    return { w: buf.readUInt32BE(16), h: buf.readUInt32BE(20) };
  }
  if (buf.length >= 4 && buf[0] === 0xff && buf[1] === 0xd8) {
    let at = 2;
    while (at + 9 < buf.length && buf[at] === 0xff) {
      const marker = buf[at + 1]!;
      if (marker >= 0xc0 && marker <= 0xcf && ![0xc4, 0xc8, 0xcc].includes(marker)) {
        return { w: buf.readUInt16BE(at + 7), h: buf.readUInt16BE(at + 5) };
      }
      if (marker === 0xd9 || marker === 0xda) return null;
      at += marker === 0x01 || (marker >= 0xd0 && marker <= 0xd8) ? 2 : 2 + buf.readUInt16BE(at + 2);
    }
  }
  return null;
}

const dims = dimensions(bytes);
if (dims === null) {
  problems.push('entry.png is neither a readable PNG nor a readable JPEG');
} else if (dims.w > CAP.width || dims.h > CAP.height) {
  problems.push(`entry.png is ${dims.w}x${dims.h} pixels, over the ${CAP.width}x${CAP.height} cap`);
}
for (const p of problems) console.error(`picture refusal: ${p}`);
if (problems.length === 0 && dims !== null) {
  // A clean local run says so out loud: what was delivered, at what size.
  console.log(`entry.png delivered: ${dims.w}x${dims.h} pixels, ${size} bytes (within the gate's caps)`);
}
