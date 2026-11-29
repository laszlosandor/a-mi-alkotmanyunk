import { readFile, rename, stat, writeFile } from 'node:fs/promises';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import sharp from 'sharp';

// Rasterize the self-contained editorial original at 2.5× for print and news CMSs.
const folder = process.argv[2] ?? fileURLToPath(new URL('../public/maps/', import.meta.url));
for (const lang of ['hu', 'en']) {
  const source = join(folder, `europe-${lang}.svg`);
  const target = join(folder, `europe-${lang}.png`);
  const previous = await stat(target).catch(err => {
    if (err.code !== 'ENOENT') throw err;
  });
  if (previous && previous.mtimeMs >= (await stat(source)).mtimeMs) continue;
  const image = await sharp(await readFile(source), { density: 180 }).png().toBuffer();
  const temp = `${target}.${process.pid}.tmp`;
  await writeFile(temp, image);
  await rename(temp, target);
}
