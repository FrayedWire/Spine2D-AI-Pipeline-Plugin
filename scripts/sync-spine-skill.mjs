#!/usr/bin/env node
/**
 * Syncs the lean `spine-animation` skill from upstream:
 *   https://github.com/GenielabsOpenSource/spine-animation-ai.git
 *
 * Only copies essential runtime/skill files (SKILL.md, LICENSE, references/, scripts/)
 * and excludes demo media, .github workflows, and reskin-app.
 */

import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const UPSTREAM_REPO =
  process.env.SPINE_UPSTREAM_REPO ||
  'https://github.com/GenielabsOpenSource/spine-animation-ai.git';
const UPSTREAM_BRANCH = process.env.SPINE_UPSTREAM_BRANCH || 'main';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..');
const targetDir = path.join(repoRoot, 'skills', 'spine-animation');

const ESSENTIAL_FILES = ['SKILL.md', 'LICENSE'];
const ESSENTIAL_DIRS = ['references', 'scripts'];

function main() {
  const tmpDir = fs.mkdtempSync(path.join(os.tmpdir(), 'spine-skill-sync-'));
  try {
    console.log(`Cloning ${UPSTREAM_REPO} (${UPSTREAM_BRANCH}, depth=1)...`);
    execFileSync(
      'git',
      ['clone', '--depth', '1', '--branch', UPSTREAM_BRANCH, UPSTREAM_REPO, tmpDir],
      { stdio: 'inherit' }
    );

    fs.mkdirSync(targetDir, { recursive: true });

    for (const file of ESSENTIAL_FILES) {
      const src = path.join(tmpDir, file);
      const dst = path.join(targetDir, file);
      if (fs.existsSync(src)) {
        fs.copyFileSync(src, dst);
        console.log(`Synced file: ${file}`);
      }
    }

    for (const dir of ESSENTIAL_DIRS) {
      const src = path.join(tmpDir, dir);
      const dst = path.join(targetDir, dir);
      if (fs.existsSync(src)) {
        fs.rmSync(dst, { recursive: true, force: true });
        fs.cpSync(src, dst, { recursive: true });
        console.log(`Synced dir:  ${dir}/`);
      }
    }

    console.log('Done! Lean spine-animation skill is up to date.');
  } finally {
    fs.rmSync(tmpDir, { recursive: true, force: true });
  }
}

main();
