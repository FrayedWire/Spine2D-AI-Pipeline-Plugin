import readline from 'node:readline/promises';
import pc from 'picocolors';
import { InstallMode } from '../installers/install.js';
import { AGENT_TARGETS, AgentToolId, InstallScope } from '../installers/targets.js';
import { OsInfo } from '../utils/os.js';

export interface InteractiveAnswers {
  tools: AgentToolId[];
  scope: InstallScope;
  mode: InstallMode;
  customPath?: string;
  installPythonDeps: boolean;
}

const TOOL_ORDER: AgentToolId[] = [
  'antigravity',
  'claude-code',
  'codex',
  'cursor',
  'gemini-cli',
  'custom',
];

export async function runInteractiveWizard(env: OsInfo): Promise<InteractiveAnswers> {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout,
  });

  try {
    console.log('');
    console.log(pc.bold(pc.cyan('Spine2D AI Pipeline Plugin — Interactive Installer')));
    console.log(
      pc.dim(
        `Detected OS: ${env.kind} (${env.platform}/${env.arch}) | Python: ${env.pythonCmd ?? 'not found'} | Git: ${env.hasGit ? 'yes' : 'no'}`
      )
    );
    console.log('');

    // 1. Select agentic coding tool(s)
    console.log(pc.bold('1. Which agentic coding tool(s) do you use?'));
    TOOL_ORDER.forEach((id, idx) => {
      console.log(`   ${pc.cyan(String(idx + 1))}) ${AGENT_TARGETS[id].label}`);
    });
    console.log(pc.dim('   Enter numbers separated by commas (e.g. 1,2), or "all" [default: 1]'));

    let tools: AgentToolId[] = [];
    while (tools.length === 0) {
      const raw = (await rl.question(pc.green('   > '))).trim().toLowerCase();
      if (!raw) {
        tools = ['antigravity'];
        break;
      }
      if (raw === 'all') {
        tools = TOOL_ORDER.filter((t) => t !== 'custom');
        break;
      }
      const picks = raw
        .split(',')
        .map((s) => Number.parseInt(s.trim(), 10))
        .filter((n) => Number.isInteger(n) && n >= 1 && n <= TOOL_ORDER.length);
      if (picks.length > 0) {
        tools = Array.from(new Set(picks.map((n) => TOOL_ORDER[n - 1])));
      } else {
        console.log(pc.yellow('   Please enter valid option numbers (1-6) or "all".'));
      }
    }

    let customPath: string | undefined;
    if (tools.includes('custom')) {
      while (!customPath) {
        const answer = (await rl.question(pc.green('   Enter custom skills destination path: '))).trim();
        if (answer) customPath = answer;
      }
    }

    // 2. Scope
    let scope: InstallScope = 'global';
    if (!(tools.length === 1 && tools[0] === 'custom')) {
      console.log('');
      console.log(pc.bold('2. Where should the skills/plugin be installed?'));
      console.log(`   ${pc.cyan('1')}) Global (available across all projects) [default]`);
      console.log(`   ${pc.cyan('2')}) Current workspace (${process.cwd()})`);
      const scopeRaw = (await rl.question(pc.green('   > '))).trim();
      scope = scopeRaw === '2' ? 'project' : 'global';
    }

    // 3. Mode
    const isEphemeral =
      process.env.SPINE2D_EPHEMERAL === '1' ||
      import.meta.url.includes('_npx') ||
      process.cwd().includes('_npx');
    let mode: InstallMode = 'copy';
    if (isEphemeral) {
      console.log('');
      console.log(pc.dim('3. Install mode: Copy files (auto-selected for one-shot installer)'));
    } else {
      console.log('');
      console.log(pc.bold('3. How should files be installed?'));
      console.log(`   ${pc.cyan('1')}) Copy files (self-contained, recommended) [default]`);
      console.log(`   ${pc.cyan('2')}) Symlink / Junction (auto-reflects git pull updates)`);
      const modeRaw = (await rl.question(pc.green('   > '))).trim();
      mode = modeRaw === '2' ? 'symlink' : 'copy';
    }

    // 4. Python dependencies
    let installPythonDeps = false;
    if (env.pythonCmd) {
      console.log('');
      console.log(
        pc.bold(
          `4. Install required Python packages now via "${env.pythonCmd} -m pip install -r requirements.txt"? (Y/n)`
        )
      );
      console.log(pc.dim('   (psd-tools[composite], Pillow, opencv-python, numpy, google-generativeai)'));
      const pyRaw = (await rl.question(pc.green('   > '))).trim().toLowerCase();
      installPythonDeps = pyRaw === '' || pyRaw === 'y' || pyRaw === 'yes';
    } else {
      console.log('');
      console.log(
        pc.yellow(
          'Python was not detected on PATH. Install Python 3.10+ and run: pip install -r requirements.txt'
        )
      );
    }

    return { tools, scope, mode, customPath, installPythonDeps };
  } finally {
    rl.close();
  }
}
