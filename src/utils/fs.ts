import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export function getPackageRoot(): string {
  const __dirname = path.dirname(fileURLToPath(import.meta.url));
  // Works whether running from src/ or dist/
  let cur = __dirname;
  for (let i = 0; i < 4; i++) {
    if (fs.existsSync(path.join(cur, 'plugin.json')) && fs.existsSync(path.join(cur, 'skills'))) {
      return cur;
    }
    cur = path.dirname(cur);
  }
  throw new Error('Could not locate Spine2D-AI-Pipeline-Plugin root directory.');
}

export function copyDirClean(src: string, dest: string): void {
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.rmSync(dest, { recursive: true, force: true });
  fs.cpSync(src, dest, { recursive: true });
}

export function symlinkDirClean(target: string, linkPath: string): void {
  fs.mkdirSync(path.dirname(linkPath), { recursive: true });
  fs.rmSync(linkPath, { recursive: true, force: true });
  const type = process.platform === 'win32' ? 'junction' : 'dir';
  fs.symlinkSync(target, linkPath, type);
}
