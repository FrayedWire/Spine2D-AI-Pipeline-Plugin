import path from 'node:path';

export type AgentToolId =
  | 'antigravity'
  | 'claude-code'
  | 'codex'
  | 'cursor'
  | 'gemini-cli'
  | 'custom';

export type InstallScope = 'global' | 'project';

export interface AgentTarget {
  id: AgentToolId;
  label: string;
  /**
   * 'plugin' copies/links the whole plugin bundle (plugin.json + skills/).
   * 'skills' copies/links each skill folder directly into the target skills directory.
   */
  layout: 'plugin' | 'skills';
  resolvePath(scope: InstallScope, homeDir: string, projectDir: string, customPath?: string): string;
}

export const AGENT_TARGETS: Record<AgentToolId, AgentTarget> = {
  antigravity: {
    id: 'antigravity',
    label: 'Antigravity (Plugin bundle)',
    layout: 'plugin',
    resolvePath(scope, homeDir, projectDir) {
      return scope === 'global'
        ? path.join(homeDir, '.gemini', 'config', 'plugins', 'spine2d-ai-pipeline-plugin')
        : path.join(projectDir, '.agents', 'plugins', 'spine2d-ai-pipeline-plugin');
    },
  },
  'claude-code': {
    id: 'claude-code',
    label: 'Claude Code (Skills)',
    layout: 'skills',
    resolvePath(scope, homeDir, projectDir) {
      return scope === 'global'
        ? path.join(homeDir, '.claude', 'skills')
        : path.join(projectDir, '.claude', 'skills');
    },
  },
  codex: {
    id: 'codex',
    label: 'OpenAI Codex (Skills)',
    layout: 'skills',
    resolvePath(scope, homeDir, projectDir) {
      return scope === 'global'
        ? path.join(homeDir, '.codex', 'skills')
        : path.join(projectDir, '.agents', 'skills');
    },
  },
  cursor: {
    id: 'cursor',
    label: 'Cursor (Skills)',
    layout: 'skills',
    resolvePath(scope, homeDir, projectDir) {
      return scope === 'global'
        ? path.join(homeDir, '.cursor', 'skills')
        : path.join(projectDir, '.cursor', 'skills');
    },
  },
  'gemini-cli': {
    id: 'gemini-cli',
    label: 'Gemini CLI (Skills)',
    layout: 'skills',
    resolvePath(scope, homeDir, projectDir) {
      return scope === 'global'
        ? path.join(homeDir, '.gemini', 'skills')
        : path.join(projectDir, '.gemini', 'skills');
    },
  },
  custom: {
    id: 'custom',
    label: 'Custom directory (Skills)',
    layout: 'skills',
    resolvePath(_scope, _homeDir, projectDir, customPath) {
      if (!customPath) {
        throw new Error('Custom target requires a destination path.');
      }
      return path.isAbsolute(customPath) ? customPath : path.resolve(projectDir, customPath);
    },
  },
};

export const SKILL_NAMES = ['spine-animation', 'psd-folder-exporter'] as const;
