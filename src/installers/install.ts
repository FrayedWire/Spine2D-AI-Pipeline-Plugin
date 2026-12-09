import fs from 'node:fs';
import path from 'node:path';
import { copyDirClean, getPackageRoot, symlinkDirClean } from '../utils/fs.js';
import { AGENT_TARGETS, AgentToolId, InstallScope, SKILL_NAMES } from './targets.js';

export type InstallMode = 'copy' | 'symlink';

export interface InstallRequest {
  tools: AgentToolId[];
  scope: InstallScope;
  mode: InstallMode;
  homeDir: string;
  projectDir: string;
  customPath?: string;
}

export interface InstallResult {
  tool: AgentToolId;
  destination: string;
  layout: 'plugin' | 'skills';
}

function writeOrLink(src: string, dest: string, mode: InstallMode): void {
  if (mode === 'symlink') {
    symlinkDirClean(src, dest);
  } else {
    copyDirClean(src, dest);
  }
}

export function installToTargets(req: InstallRequest): InstallResult[] {
  const root = getPackageRoot();
  const results: InstallResult[] = [];

  for (const toolId of req.tools) {
    const target = AGENT_TARGETS[toolId];
    const dest = target.resolvePath(req.scope, req.homeDir, req.projectDir, req.customPath);

    if (target.layout === 'plugin') {
      if (req.mode === 'symlink') {
        symlinkDirClean(root, dest);
      } else {
        fs.rmSync(dest, { recursive: true, force: true });
        fs.mkdirSync(dest, { recursive: true });
        fs.copyFileSync(path.join(root, 'plugin.json'), path.join(dest, 'plugin.json'));
        const claudeManifest = path.join(root, '.claude-plugin', 'plugin.json');
        if (fs.existsSync(claudeManifest)) {
          fs.mkdirSync(path.join(dest, '.claude-plugin'), { recursive: true });
          fs.copyFileSync(claudeManifest, path.join(dest, '.claude-plugin', 'plugin.json'));
        }
        const reqTxt = path.join(root, 'requirements.txt');
        if (fs.existsSync(reqTxt)) {
          fs.copyFileSync(reqTxt, path.join(dest, 'requirements.txt'));
        }
        copyDirClean(path.join(root, 'skills'), path.join(dest, 'skills'));
      }
    } else {
      fs.mkdirSync(dest, { recursive: true });
      for (const skill of SKILL_NAMES) {
        const srcSkill = path.join(root, 'skills', skill);
        const destSkill = path.join(dest, skill);
        writeOrLink(srcSkill, destSkill, req.mode);
      }
    }

    results.push({ tool: toolId, destination: dest, layout: target.layout });
  }

  return results;
}

export function detectInstalledTargets(homeDir: string, projectDir: string): InstallResult[] {
  const found: InstallResult[] = [];
  const scopes: InstallScope[] = ['global', 'project'];
  const toolIds: AgentToolId[] = ['antigravity', 'claude-code', 'codex', 'cursor', 'gemini-cli'];

  for (const toolId of toolIds) {
    const target = AGENT_TARGETS[toolId];
    for (const scope of scopes) {
      const dest = target.resolvePath(scope, homeDir, projectDir);
      if (target.layout === 'plugin') {
        if (fs.existsSync(path.join(dest, 'plugin.json'))) {
          found.push({ tool: toolId, destination: dest, layout: 'plugin' });
        }
      } else {
        const hasAnySkill = SKILL_NAMES.some((s) => fs.existsSync(path.join(dest, s, 'SKILL.md')));
        if (hasAnySkill) {
          found.push({ tool: toolId, destination: dest, layout: 'skills' });
        }
      }
    }
  }

  return found;
}
