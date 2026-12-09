export { runCli } from './cli.cjs';

type AgentToolId = 'antigravity' | 'claude-code' | 'codex' | 'cursor' | 'gemini-cli' | 'custom';
type InstallScope = 'global' | 'project';
interface AgentTarget {
    id: AgentToolId;
    label: string;
    /**
     * 'plugin' copies/links the whole plugin bundle (plugin.json + skills/).
     * 'skills' copies/links each skill folder directly into the target skills directory.
     */
    layout: 'plugin' | 'skills';
    resolvePath(scope: InstallScope, homeDir: string, projectDir: string, customPath?: string): string;
}
declare const AGENT_TARGETS: Record<AgentToolId, AgentTarget>;
declare const SKILL_NAMES: readonly ["spine-animation", "psd-folder-exporter"];

type InstallMode = 'copy' | 'symlink';
interface InstallRequest {
    tools: AgentToolId[];
    scope: InstallScope;
    mode: InstallMode;
    homeDir: string;
    projectDir: string;
    customPath?: string;
}
interface InstallResult {
    tool: AgentToolId;
    destination: string;
    layout: 'plugin' | 'skills';
}
declare function installToTargets(req: InstallRequest): InstallResult[];
declare function detectInstalledTargets(homeDir: string, projectDir: string): InstallResult[];

interface PythonPackageStatus {
    moduleName: string;
    pipName: string;
    installed: boolean;
}
declare function checkPythonPackages(pythonCmd: string): PythonPackageStatus[];
declare function installPythonRequirements(pythonCmd: string, packageRoot: string): void;

type OsKind = 'windows' | 'macos' | 'linux';
interface OsInfo {
    kind: OsKind;
    platform: NodeJS.Platform;
    arch: string;
    homeDir: string;
    pythonCmd: string | null;
    hasGit: boolean;
}
declare function detectOsKind(platform?: NodeJS.Platform): OsKind;
declare function detectPythonCommand(kind?: OsKind): string | null;
declare function detectEnvironment(): OsInfo;

export { AGENT_TARGETS, type AgentToolId, type InstallMode, type InstallRequest, type InstallResult, type InstallScope, type OsInfo, type OsKind, SKILL_NAMES, checkPythonPackages, detectEnvironment, detectInstalledTargets, detectOsKind, detectPythonCommand, installPythonRequirements, installToTargets };
