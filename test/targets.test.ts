import fs from 'node:fs';
import path from 'node:path';
import { describe, expect, it } from 'vitest';
import { AGENT_TARGETS, SKILL_NAMES } from '../src/installers/targets.js';
import { getPackageRoot } from '../src/utils/fs.js';
import { detectOsKind } from '../src/utils/os.js';

describe('detectOsKind', () => {
  it('maps Node platforms to readable OS kinds', () => {
    expect(detectOsKind('win32')).toBe('windows');
    expect(detectOsKind('darwin')).toBe('macos');
    expect(detectOsKind('linux')).toBe('linux');
  });
});

describe('AGENT_TARGETS', () => {
  const home = '/home/alice';
  const proj = '/work/my-game';

  it('resolves Antigravity plugin paths for global and project scopes', () => {
    expect(AGENT_TARGETS.antigravity.resolvePath('global', home, proj)).toBe(
      path.join(home, '.gemini', 'config', 'plugins', 'spine2d-ai-pipeline-plugin')
    );
    expect(AGENT_TARGETS.antigravity.resolvePath('project', home, proj)).toBe(
      path.join(proj, '.agents', 'plugins', 'spine2d-ai-pipeline-plugin')
    );
  });

  it('resolves Claude Code, Codex, Cursor, and Gemini CLI paths', () => {
    expect(AGENT_TARGETS['claude-code'].resolvePath('global', home, proj)).toBe(
      path.join(home, '.claude', 'skills')
    );
    expect(AGENT_TARGETS.codex.resolvePath('project', home, proj)).toBe(
      path.join(proj, '.agents', 'skills')
    );
    expect(AGENT_TARGETS.cursor.resolvePath('global', home, proj)).toBe(
      path.join(home, '.cursor', 'skills')
    );
    expect(AGENT_TARGETS['gemini-cli'].resolvePath('global', home, proj)).toBe(
      path.join(home, '.gemini', 'skills')
    );
  });
});

describe('plugin bundle integrity', () => {
  it('includes plugin manifests and both required skills', () => {
    const root = getPackageRoot();
    expect(fs.existsSync(path.join(root, 'plugin.json'))).toBe(true);
    expect(fs.existsSync(path.join(root, '.claude-plugin', 'plugin.json'))).toBe(true);
    expect(fs.existsSync(path.join(root, 'requirements.txt'))).toBe(true);

    for (const skill of SKILL_NAMES) {
      expect(fs.existsSync(path.join(root, 'skills', skill, 'SKILL.md'))).toBe(true);
    }
  });
});
