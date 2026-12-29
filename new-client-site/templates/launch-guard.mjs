// Blocks a live deploy while placeholder, sample or test content remains.
// Use: node launch-guard.mjs dist src/content wrangler.jsonc   (previews don't run it)
import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { basename, join } from "node:path";

const MARKERS = [
  ["missing fact", /\[MISSING/i],
  ["sample content", /["']?\bsample\b["']?\s*:\s*true/i],
  ["sample file", /\bsample-[\w.-]*\.(?:avif|gif|jpe?g|png|svg|webp|mp4)\b/i],
  ["test address", /@(?:[\w-]+\.)*(?:example\.(?:com|org|net)|resend\.dev|[\w-]+\.(?:test|invalid|example|localhost))\b/i],
  ["local address", /https?:\/\/(?:localhost|127\.0\.0\.1)\b/i],
  ["unset database", /\b0{8}-0{4}-0{4}-0{4}-0{12}\b/],
  ["empty sender", /["']?MAIL_FROM["']?\s*[:=]\s*(?:""|'')/],
  ["dummy phone or CVR", /\+45[ -]?(?:00[ -]?){3}00\b|\bCVR\D{0,12}0{8}\b/i],
  ["test key", /\b[123]x0{18,}[A-Z]{2}\b/],
];
const TEXT = /\.(?:html|md|mdx|json|jsonc|ya?ml|toml|js|mjs|ts|astro|txt|xml|css|svg)$/i;

const found = [];

function scan(path) {
  if (statSync(path).isDirectory()) {
    for (const name of readdirSync(path)) scan(join(path, name));
    return;
  }
  if (/^sample-/i.test(basename(path))) found.push(`${path}: sample file`);
  if (!TEXT.test(path)) return;
  readFileSync(path, "utf8").split("\n").forEach((line, i) => {
    for (const [label, pattern] of MARKERS) {
      if (pattern.test(line)) found.push(`${path}:${i + 1}: ${label}`);
    }
  });
}

const paths = process.argv.slice(2);
if (!paths.length) found.push("nothing to check: give the folders, for example dist src/content");
for (const path of paths) {
  if (existsSync(path)) scan(path);
  else found.push(`${path}: not found (build first)`);
}

if (found.length) {
  console.log(`Launch blocked:\n${found.join("\n")}`);
  process.exit(1);
}
console.log("Launch guard passed.");
