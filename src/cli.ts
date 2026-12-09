import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { Command } from 'commander';
import pc from 'picocolors';
import {
  detectInstalledTargets,
  InstallMode,
  installToTargets,
} from './installers/install.js';
import { checkPythonPackages, installPythonRequirements } from './installers/python.js';
import { AGENT_TARGETS, AgentToolId, InstallScope } from './installers/targets.js';
import { runInteractiveWizard } from './prompts/interactive.js';
import { getPackageRoot } from './utils/fs.js';
import { detectEnvironment } from './utils/os.js';

interface InstallCliOptions {
  tools?: string;
  scope?: string;
  mode?: string;
  customPath?: string;
  withPython?: boolean;
  yes?: boolean;
}

function parseToolsFlag(raw?: string): AgentToolId[] {
  if (!raw) return ['antigravity'];
  const items = raw
    .split(',')
    .map((s) => s.trim().toLowerCase())
    .filter(Boolean) as AgentToolId[];
  for (const id of items) {
    if (!AGENT_TARGETS[id]) {
      throw new Error(
        `Unknown tool "${id}". Valid options: ${Object.keys(AGENT_TARGETS).join(', ')}`
      );
    }
  }
  return items;
}

async function handleInstall(opts: InstallCliOptions): Promise<void> {
  const env = detectEnvironment();
  const packageRoot = getPackageRoot();

  let tools: AgentToolId[];
  let scope: InstallScope;
  let mode: InstallMode;
  let customPath: string | undefined = opts.customPath;
  let installPythonDeps: boolean;

  if (opts.yes || opts.tools) {
    tools = parseToolsFlag(opts.tools);
    scope = opts.scope === 'project' ? 'project' : 'global';
    mode = opts.mode === 'symlink' ? 'symlink' : 'copy';
    installPythonDeps = Boolean(opts.withPython && env.pythonCmd);
  } else {
    const answers = await runInteractiveWizard(env);
    tools = answers.tools;
    scope = answers.scope;
    mode = answers.mode;
    customPath = answers.customPath;
    installPythonDeps = answers.installPythonDeps;
  }

  console.log('');
  console.log(pc.cyan('Installing Spine2D AI Pipeline Plugin...'));
  const results = installToTargets({
    tools,
    scope,
    mode,
    homeDir: env.homeDir,
    projectDir: process.cwd(),
    customPath,
  });

  for (const res of results) {
    console.log(
      `  ${pc.green('✓')} ${pc.bold(AGENT_TARGETS[res.tool].label)} -> ${pc.dim(res.destination)}`
    );
  }

  if (installPythonDeps && env.pythonCmd) {
    console.log('');
    console.log(pc.cyan('Installing Python dependencies...'));
    installPythonRequirements(env.pythonCmd, packageRoot);
    console.log(`  ${pc.green('✓')} Python packages installed.`);
  }

  console.log('');
  console.log(pc.bold(pc.green('All set!')) + ' You can now use `spine-animation` and `psd-folder-exporter` (psd-importer).');
}

function handleDoctor(): void {
  const env = detectEnvironment();
  const projectDir = process.cwd();

  console.log('');
  console.log(pc.bold(pc.cyan('Spine2D AI Pipeline Plugin — Environment Doctor')));
  console.log(`  OS:     ${env.kind} (${env.platform}/${env.arch})`);
  console.log(`  Node:   ${process.version}`);
  console.log(`  Git:    ${env.hasGit ? pc.green('available') : pc.yellow('not found')}`);
  console.log(`  Python: ${env.pythonCmd ? pc.green(env.pythonCmd) : pc.red('not found')}`);

  if (env.pythonCmd) {
    console.log('');
    console.log(pc.bold('Python Packages:'));
    for (const pkg of checkPythonPackages(env.pythonCmd)) {
      const icon = pkg.installed ? pc.green('✓') : pc.red('✗');
      console.log(`  ${icon} ${pkg.pipName} (${pkg.moduleName})`);
    }
  }

  console.log('');
  console.log(pc.bold('Detected Installations:'));
  const installed = detectInstalledTargets(env.homeDir, projectDir);
  if (installed.length === 0) {
    console.log(pc.dim('  No installations detected yet. Run `spine2d-pipeline install`.'));
  } else {
    for (const item of installed) {
      console.log(`  ${pc.green('✓')} ${AGENT_TARGETS[item.tool].label}: ${pc.dim(item.destination)}`);
    }
  }
  console.log('');
}

function handleSync(): void {
  const root = getPackageRoot();
  const syncScript = path.join(root, 'scripts', 'sync-spine-skill.mjs');
  if (!fs.existsSync(syncScript)) {
    throw new Error(`Sync script not found at ${syncScript}`);
  }
  execFileSync(process.execPath, [syncScript], { stdio: 'inherit' });
}

function handleUpdate(): void {
  const root = getPackageRoot();
  const env = detectEnvironment();

  if (fs.existsSync(path.join(root, '.git')) && env.hasGit) {
    console.log(pc.cyan('Pulling latest plugin bundle from git...'));
    execFileSync('git', ['-C', root, 'pull', '--ff-only'], { stdio: 'inherit' });
  }

  const installed = detectInstalledTargets(env.homeDir, process.cwd());
  if (installed.length === 0) {
    console.log(pc.yellow('No existing installations found to refresh. Run `spine2d-pipeline install`.'));
    return;
  }

  console.log(pc.cyan('Refreshing existing installations...'));
  for (const item of installed) {
    const isSymlink = fs.lstatSync(item.destination).isSymbolicLink();
    if (isSymlink) {
      console.log(`  ${pc.green('✓')} ${item.destination} (symlink — already up to date)`);
      continue;
    }
    const scope: InstallScope = item.destination.startsWith(env.homeDir) ? 'global' : 'project';
    installToTargets({
      tools: [item.tool],
      scope,
      mode: 'copy',
      homeDir: env.homeDir,
      projectDir: process.cwd(),
    });
    console.log(`  ${pc.green('✓')} Updated ${item.destination}`);
  }
}

export function runCli(argv: string[]): void {
  const program = new Command();
  program
    .name('spine2d-pipeline')
    .description('Interactive installer & updater for Spine2D AI Pipeline Plugin (spine-animation + psd-folder-exporter)')
    .version('1.0.0');

  program
    .command('install', { isDefault: true })
    .description('Install Spine Pipeline skills/plugin into your agentic coding tool(s)')
    .option('-t, --tools <tools>', 'Comma-separated tools: antigravity,claude-code,codex,cursor,gemini-cli,custom')
    .option('-s, --scope <scope>', 'Install scope: global | project', 'global')
    .option('-m, --mode <mode>', 'Install mode: copy | symlink', 'copy')
    .option('--custom-path <path>', 'Destination path when using custom tool')
    .option('--with-python', 'Install Python dependencies from requirements.txt')
    .option('-y, --yes', 'Skip interactive prompts and use flags/defaults')
    .action(async (opts: InstallCliOptions) => {
      await handleInstall(opts);
    });

  program
    .command('update')
    .description('Pull latest bundle updates and refresh installed targets')
    .action(() => {
      handleUpdate();
    });

  program
    .command('sync')
    .description('Sync lean spine-animation skill from upstream GitHub repo')
    .action(() => {
      handleSync();
    });

  program
    .command('doctor')
    .description('Check OS, Python dependencies, and installed skill/plugin locations')
    .action(() => {
      handleDoctor();
    });

  program.parse(argv);
}
