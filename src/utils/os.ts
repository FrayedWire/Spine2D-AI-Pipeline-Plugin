import { execFileSync } from 'node:child_process';
import os from 'node:os';

export type OsKind = 'windows' | 'macos' | 'linux';

export interface OsInfo {
  kind: OsKind;
  platform: NodeJS.Platform;
  arch: string;
  homeDir: string;
  pythonCmd: string | null;
  hasGit: boolean;
}

export function detectOsKind(platform: NodeJS.Platform = process.platform): OsKind {
  if (platform === 'win32') return 'windows';
  if (platform === 'darwin') return 'macos';
  return 'linux';
}

function commandExists(cmd: string, args: string[] = ['--version']): boolean {
  try {
    execFileSync(cmd, args, { stdio: 'ignore' });
    return true;
  } catch {
    return false;
  }
}

export function detectPythonCommand(kind: OsKind = detectOsKind()): string | null {
  const candidates = kind === 'windows' ? ['python', 'py', 'python3'] : ['python3', 'python'];
  for (const cmd of candidates) {
    const args = cmd === 'py' ? ['-3', '--version'] : ['--version'];
    if (commandExists(cmd, args)) {
      return cmd;
    }
  }
  return null;
}

export function detectEnvironment(): OsInfo {
  const kind = detectOsKind();
  return {
    kind,
    platform: process.platform,
    arch: process.arch,
    homeDir: os.homedir(),
    pythonCmd: detectPythonCommand(kind),
    hasGit: commandExists('git', ['--version']),
  };
}
