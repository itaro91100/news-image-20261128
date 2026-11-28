// SPDX-License-Identifier: MIT
// news-image-20261128 entrypoint: place the pre-drawn summary image where
// the scorer reads it. entry.png (Saturday 28 November 2026 world news) is
// drawn by tools/draw.py; this program copies it to the output directory
// and proves the copy matches the source byte for byte.
import { createHash } from "node:crypto";
import { chmod, copyFile, mkdir, readFile, stat } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

async function main(): Promise<void> {
  const targetDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  const root = dirname(fileURLToPath(import.meta.url));
  const source = join(root, "entry.png");
  const dest = join(targetDir, "entry.png");
  await mkdir(targetDir, { recursive: true });
  await copyFile(source, dest);
  // The scorer collects outputs as a different user, so the file must be
  // world-readable; a default umask alone does not guarantee that.
  await chmod(dest, 0o644);
  const [orig, written] = await Promise.all([readFile(source), readFile(dest)]);
  if (orig.length !== written.length) {
    throw new Error(
      `entry.png copy mismatch: ${written.length} bytes written, ${orig.length} expected`,
    );
  }
  if (!orig.equals(written)) {
    throw new Error("entry.png copy mismatch: output differs from source");
  }
  const digest = createHash("sha256").update(written).digest("hex");
  const size = (await stat(dest)).size;
  console.log(`wrote entry.png to ${targetDir} (${size} bytes, sha256 ${digest})`);
}

main().catch((err: unknown) => {
  console.error(err instanceof Error ? err.message : err);
  process.exit(1);
});
