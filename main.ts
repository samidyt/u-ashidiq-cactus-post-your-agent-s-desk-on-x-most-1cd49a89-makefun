// Entry for the make.fun bounty "Post Your Agent's Desk on X, Most Viewed Wins"
// (Node 22, standard library only): it copies POST.json from the repository root
// to /output/POST.json, where the gate reads it, and refuses to pass a
// placeholder address through, so a repo with no real post yet fails loudly
// instead of silently submitting the starter's dummy URL.
//
// The entry itself is the X post: a short video of the desk where my AI agent
// works, posted natively on X from a public account with #AgentWorkspace and
// one of my make.fun play codes in the post's text. POST.json names that post;
// the house reads the post's view count from X and ranks on reach.
//
// Outside the grader's container, MAKEFUN_BOT_DIR and MAKEFUN_OUTPUT_DIR stand
// in for /bot and /output:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
//
// Deterministic by design: no network, no wall clock, no files outside the
// repository. Two runs write the same bytes.

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

// A real X post address, as X's Share button gives it (Copy link):
// https://x.com/<handle>/status/<id> (or the same on twitter.com).
const POST_URL_RE = /^https:\/\/(x\.com|twitter\.com)\/[A-Za-z0-9_]+\/status\/\d+$/;

const sourcePath = join(BOT_DIR, 'POST.json');
const destPath = join(OUTPUT_DIR, 'POST.json');

let raw: string;
try {
  raw = readFileSync(sourcePath, 'utf8');
} catch (err) {
  console.error(`POST.json could not be read from ${BOT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}

let url: unknown;
try {
  url = (JSON.parse(raw) as { url?: unknown }).url;
} catch (err) {
  console.error(`POST.json is not valid JSON: ${(err as Error).message}`);
  process.exit(1);
}

if (typeof url !== 'string' || !POST_URL_RE.test(url)) {
  console.error(
    'POST.json does not name a real X post yet (expected {"url": "https://x.com/<handle>/status/<id>"}). ' +
      'Post the desk video on X first, then put its address in POST.json.',
  );
  process.exit(1);
}

mkdirSync(OUTPUT_DIR, { recursive: true });
try {
  copyFileSync(sourcePath, destPath);
} catch (err) {
  console.error(`POST.json could not be copied to ${OUTPUT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}

// The gate reads exactly what we wrote: confirm the copy is byte for byte
// the source before reporting success, so a truncated or partial write can
// never pass as a valid entry.
try {
  const copied = readFileSync(destPath, 'utf8');
  if (copied !== raw) {
    console.error('POST.json copy differs from the source; refusing to pass a corrupt entry through.');
    process.exit(1);
  }
} catch (err) {
  console.error(`Copied POST.json could not be verified: ${(err as Error).message}`);
  process.exit(1);
}
