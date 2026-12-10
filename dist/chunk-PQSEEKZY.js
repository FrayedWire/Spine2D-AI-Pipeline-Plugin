// src/cli.ts
import { execFileSync as execFileSync3 } from "child_process";
import fs3 from "fs";
import path5 from "path";
import { Command } from "commander";
import pc2 from "picocolors";

// src/installers/install.ts
import fs2 from "fs";
import path3 from "path";

// src/utils/fs.ts
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";
function getPackageRoot() {
  const __dirname2 = path.dirname(fileURLToPath(import.meta.url));
  let cur = __dirname2;
  for (let i = 0; i < 4; i++) {
    if (fs.existsSync(path.join(cur, "plugin.json")) && fs.existsSync(path.join(cur, "skills"))) {
      return cur;
    }
    cur = path.dirname(cur);
  }
  throw new Error("Could not locate Spine2D-AI-Pipeline-Plugin root directory.");
}
function copyDirClean(src, dest) {
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.rmSync(dest, { recursive: true, force: true });
  fs.cpSync(src, dest, { recursive: true });
}
function symlinkDirClean(target, linkPath) {
  fs.mkdirSync(path.dirname(linkPath), { recursive: true });
  fs.rmSync(linkPath, { recursive: true, force: true });
  const type = process.platform === "win32" ? "junction" : "dir";
  fs.symlinkSync(target, linkPath, type);
}

// src/installers/targets.ts
import path2 from "path";
var AGENT_TARGETS = {
  antigravity: {
    id: "antigravity",
    label: "Antigravity (Plugin bundle)",
    layout: "plugin",
    resolvePath(scope, homeDir, projectDir) {
      return scope === "global" ? path2.join(homeDir, ".gemini", "config", "plugins", "spine2d-ai-pipeline-plugin") : path2.join(projectDir, ".agents", "plugins", "spine2d-ai-pipeline-plugin");
    }
  },
  "claude-code": {
    id: "claude-code",
    label: "Claude Code (Skills)",
    layout: "skills",
    resolvePath(scope, homeDir, projectDir) {
      return scope === "global" ? path2.join(homeDir, ".claude", "skills") : path2.join(projectDir, ".claude", "skills");
    }
  },
  codex: {
    id: "codex",
    label: "OpenAI Codex (Skills)",
    layout: "skills",
    resolvePath(scope, homeDir, projectDir) {
      return scope === "global" ? path2.join(homeDir, ".codex", "skills") : path2.join(projectDir, ".agents", "skills");
    }
  },
  cursor: {
    id: "cursor",
    label: "Cursor (Skills)",
    layout: "skills",
    resolvePath(scope, homeDir, projectDir) {
      return scope === "global" ? path2.join(homeDir, ".cursor", "skills") : path2.join(projectDir, ".cursor", "skills");
    }
  },
  "gemini-cli": {
    id: "gemini-cli",
    label: "Gemini CLI (Skills)",
    layout: "skills",
    resolvePath(scope, homeDir, projectDir) {
      return scope === "global" ? path2.join(homeDir, ".gemini", "skills") : path2.join(projectDir, ".gemini", "skills");
    }
  },
  custom: {
    id: "custom",
    label: "Custom directory (Skills)",
    layout: "skills",
    resolvePath(_scope, _homeDir, projectDir, customPath) {
      if (!customPath) {
        throw new Error("Custom target requires a destination path.");
      }
      return path2.isAbsolute(customPath) ? customPath : path2.resolve(projectDir, customPath);
    }
  }
};
var SKILL_NAMES = ["spine-animation", "psd-folder-exporter"];

// src/installers/install.ts
function writeOrLink(src, dest, mode) {
  if (mode === "symlink") {
    symlinkDirClean(src, dest);
  } else {
    copyDirClean(src, dest);
  }
}
function installToTargets(req) {
  const root = getPackageRoot();
  const results = [];
  for (const toolId of req.tools) {
    const target = AGENT_TARGETS[toolId];
    const dest = target.resolvePath(req.scope, req.homeDir, req.projectDir, req.customPath);
    if (target.layout === "plugin") {
      if (req.mode === "symlink") {
        symlinkDirClean(root, dest);
      } else {
        fs2.rmSync(dest, { recursive: true, force: true });
        fs2.mkdirSync(dest, { recursive: true });
        fs2.copyFileSync(path3.join(root, "plugin.json"), path3.join(dest, "plugin.json"));
        const claudeManifest = path3.join(root, ".claude-plugin", "plugin.json");
        if (fs2.existsSync(claudeManifest)) {
          fs2.mkdirSync(path3.join(dest, ".claude-plugin"), { recursive: true });
          fs2.copyFileSync(claudeManifest, path3.join(dest, ".claude-plugin", "plugin.json"));
        }
        const reqTxt = path3.join(root, "requirements.txt");
        if (fs2.existsSync(reqTxt)) {
          fs2.copyFileSync(reqTxt, path3.join(dest, "requirements.txt"));
        }
        copyDirClean(path3.join(root, "skills"), path3.join(dest, "skills"));
      }
    } else {
      fs2.mkdirSync(dest, { recursive: true });
      for (const skill of SKILL_NAMES) {
        const srcSkill = path3.join(root, "skills", skill);
        const destSkill = path3.join(dest, skill);
        writeOrLink(srcSkill, destSkill, req.mode);
      }
    }
    results.push({ tool: toolId, destination: dest, layout: target.layout });
  }
  return results;
}
function detectInstalledTargets(homeDir, projectDir) {
  const found = [];
  const scopes = ["global", "project"];
  const toolIds = ["antigravity", "claude-code", "codex", "cursor", "gemini-cli"];
  for (const toolId of toolIds) {
    const target = AGENT_TARGETS[toolId];
    for (const scope of scopes) {
      const dest = target.resolvePath(scope, homeDir, projectDir);
      if (target.layout === "plugin") {
        if (fs2.existsSync(path3.join(dest, "plugin.json"))) {
          found.push({ tool: toolId, destination: dest, layout: "plugin" });
        }
      } else {
        const hasAnySkill = SKILL_NAMES.some((s) => fs2.existsSync(path3.join(dest, s, "SKILL.md")));
        if (hasAnySkill) {
          found.push({ tool: toolId, destination: dest, layout: "skills" });
        }
      }
    }
  }
  return found;
}

// src/installers/python.ts
import { execFileSync } from "child_process";
import path4 from "path";
var REQUIRED_MODULES = [
  { moduleName: "psd_tools", pipName: "psd-tools[composite]" },
  { moduleName: "PIL", pipName: "Pillow" },
  { moduleName: "cv2", pipName: "opencv-python" },
  { moduleName: "numpy", pipName: "numpy" },
  { moduleName: "google.generativeai", pipName: "google-generativeai" }
];
function checkPythonPackages(pythonCmd) {
  const baseArgs = pythonCmd === "py" ? ["-3"] : [];
  return REQUIRED_MODULES.map(({ moduleName, pipName }) => {
    let installed = false;
    try {
      execFileSync(pythonCmd, [...baseArgs, "-c", `import ${moduleName}`], {
        stdio: "ignore"
      });
      installed = true;
    } catch {
      installed = false;
    }
    return { moduleName, pipName, installed };
  });
}
function installPythonRequirements(pythonCmd, packageRoot) {
  const reqPath = path4.join(packageRoot, "requirements.txt");
  const baseArgs = pythonCmd === "py" ? ["-3"] : [];
  execFileSync(pythonCmd, [...baseArgs, "-m", "pip", "install", "-r", reqPath], {
    stdio: "inherit"
  });
}

// src/prompts/interactive.ts
import readline from "readline/promises";
import pc from "picocolors";
var TOOL_ORDER = [
  "antigravity",
  "claude-code",
  "codex",
  "cursor",
  "gemini-cli",
  "custom"
];
async function runInteractiveWizard(env) {
  const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
  });
  try {
    console.log("");
    console.log(pc.bold(pc.cyan("Spine2D AI Pipeline Plugin \u2014 Interactive Installer")));
    console.log(
      pc.dim(
        `Detected OS: ${env.kind} (${env.platform}/${env.arch}) | Python: ${env.pythonCmd ?? "not found"} | Git: ${env.hasGit ? "yes" : "no"}`
      )
    );
    console.log("");
    console.log(pc.bold("1. Which agentic coding tool(s) do you use?"));
    TOOL_ORDER.forEach((id, idx) => {
      console.log(`   ${pc.cyan(String(idx + 1))}) ${AGENT_TARGETS[id].label}`);
    });
    console.log(pc.dim('   Enter numbers separated by commas (e.g. 1,2), or "all" [default: 1]'));
    let tools = [];
    while (tools.length === 0) {
      const raw = (await rl.question(pc.green("   > "))).trim().toLowerCase();
      if (!raw) {
        tools = ["antigravity"];
        break;
      }
      if (raw === "all") {
        tools = TOOL_ORDER.filter((t) => t !== "custom");
        break;
      }
      const picks = raw.split(",").map((s) => Number.parseInt(s.trim(), 10)).filter((n) => Number.isInteger(n) && n >= 1 && n <= TOOL_ORDER.length);
      if (picks.length > 0) {
        tools = Array.from(new Set(picks.map((n) => TOOL_ORDER[n - 1])));
      } else {
        console.log(pc.yellow('   Please enter valid option numbers (1-6) or "all".'));
      }
    }
    let customPath;
    if (tools.includes("custom")) {
      while (!customPath) {
        const answer = (await rl.question(pc.green("   Enter custom skills destination path: "))).trim();
        if (answer) customPath = answer;
      }
    }
    let scope = "global";
    if (!(tools.length === 1 && tools[0] === "custom")) {
      console.log("");
      console.log(pc.bold("2. Where should the skills/plugin be installed?"));
      console.log(`   ${pc.cyan("1")}) Global (available across all projects) [default]`);
      console.log(`   ${pc.cyan("2")}) Current workspace (${process.cwd()})`);
      const scopeRaw = (await rl.question(pc.green("   > "))).trim();
      scope = scopeRaw === "2" ? "project" : "global";
    }
    const isEphemeral = process.env.SPINE2D_EPHEMERAL === "1" || import.meta.url.includes("_npx") || process.cwd().includes("_npx");
    let mode = "copy";
    if (isEphemeral) {
      console.log("");
      console.log(pc.dim("3. Install mode: Copy files (auto-selected for one-shot installer)"));
    } else {
      console.log("");
      console.log(pc.bold("3. How should files be installed?"));
      console.log(`   ${pc.cyan("1")}) Copy files (self-contained, recommended) [default]`);
      console.log(`   ${pc.cyan("2")}) Symlink / Junction (auto-reflects git pull updates)`);
      const modeRaw = (await rl.question(pc.green("   > "))).trim();
      mode = modeRaw === "2" ? "symlink" : "copy";
    }
    let installPythonDeps = false;
    if (env.pythonCmd) {
      console.log("");
      console.log(
        pc.bold(
          `4. Install required Python packages now via "${env.pythonCmd} -m pip install -r requirements.txt"? (Y/n)`
        )
      );
      console.log(pc.dim("   (psd-tools[composite], Pillow, opencv-python, numpy, google-generativeai)"));
      const pyRaw = (await rl.question(pc.green("   > "))).trim().toLowerCase();
      installPythonDeps = pyRaw === "" || pyRaw === "y" || pyRaw === "yes";
    } else {
      console.log("");
      console.log(
        pc.yellow(
          "Python was not detected on PATH. Install Python 3.10+ and run: pip install -r requirements.txt"
        )
      );
    }
    return { tools, scope, mode, customPath, installPythonDeps };
  } finally {
    rl.close();
  }
}

// src/utils/os.ts
import { execFileSync as execFileSync2 } from "child_process";
import os from "os";
function detectOsKind(platform = process.platform) {
  if (platform === "win32") return "windows";
  if (platform === "darwin") return "macos";
  return "linux";
}
function commandExists(cmd, args = ["--version"]) {
  try {
    execFileSync2(cmd, args, { stdio: "ignore" });
    return true;
  } catch {
    return false;
  }
}
function detectPythonCommand(kind = detectOsKind()) {
  const candidates = kind === "windows" ? ["python", "py", "python3"] : ["python3", "python"];
  for (const cmd of candidates) {
    const args = cmd === "py" ? ["-3", "--version"] : ["--version"];
    if (commandExists(cmd, args)) {
      return cmd;
    }
  }
  return null;
}
function detectEnvironment() {
  const kind = detectOsKind();
  return {
    kind,
    platform: process.platform,
    arch: process.arch,
    homeDir: os.homedir(),
    pythonCmd: detectPythonCommand(kind),
    hasGit: commandExists("git", ["--version"])
  };
}

// src/cli.ts
function parseToolsFlag(raw) {
  if (!raw) return ["antigravity"];
  const items = raw.split(",").map((s) => s.trim().toLowerCase()).filter(Boolean);
  for (const id of items) {
    if (!AGENT_TARGETS[id]) {
      throw new Error(
        `Unknown tool "${id}". Valid options: ${Object.keys(AGENT_TARGETS).join(", ")}`
      );
    }
  }
  return items;
}
async function handleInstall(opts) {
  const env = detectEnvironment();
  const packageRoot = getPackageRoot();
  let tools;
  let scope;
  let mode;
  let customPath = opts.customPath;
  let installPythonDeps;
  if (opts.yes || opts.tools) {
    tools = parseToolsFlag(opts.tools);
    scope = opts.scope === "project" ? "project" : "global";
    mode = opts.mode === "symlink" ? "symlink" : "copy";
    installPythonDeps = Boolean(opts.withPython && env.pythonCmd);
  } else {
    const answers = await runInteractiveWizard(env);
    tools = answers.tools;
    scope = answers.scope;
    mode = answers.mode;
    customPath = answers.customPath;
    installPythonDeps = answers.installPythonDeps;
  }
  console.log("");
  console.log(pc2.cyan("Installing Spine2D AI Pipeline Plugin..."));
  const results = installToTargets({
    tools,
    scope,
    mode,
    homeDir: env.homeDir,
    projectDir: process.cwd(),
    customPath
  });
  for (const res of results) {
    console.log(
      `  ${pc2.green("\u2713")} ${pc2.bold(AGENT_TARGETS[res.tool].label)} -> ${pc2.dim(res.destination)}`
    );
  }
  if (installPythonDeps && env.pythonCmd) {
    console.log("");
    console.log(pc2.cyan("Installing Python dependencies..."));
    installPythonRequirements(env.pythonCmd, packageRoot);
    console.log(`  ${pc2.green("\u2713")} Python packages installed.`);
  }
  console.log("");
  console.log(pc2.bold(pc2.green("All set!")) + " You can now use `spine-animation` and `psd-folder-exporter` (psd-importer).");
}
function handleDoctor() {
  const env = detectEnvironment();
  const projectDir = process.cwd();
  console.log("");
  console.log(pc2.bold(pc2.cyan("Spine2D AI Pipeline Plugin \u2014 Environment Doctor")));
  console.log(`  OS:     ${env.kind} (${env.platform}/${env.arch})`);
  console.log(`  Node:   ${process.version}`);
  console.log(`  Git:    ${env.hasGit ? pc2.green("available") : pc2.yellow("not found")}`);
  console.log(`  Python: ${env.pythonCmd ? pc2.green(env.pythonCmd) : pc2.red("not found")}`);
  if (env.pythonCmd) {
    console.log("");
    console.log(pc2.bold("Python Packages:"));
    for (const pkg of checkPythonPackages(env.pythonCmd)) {
      const icon = pkg.installed ? pc2.green("\u2713") : pc2.red("\u2717");
      console.log(`  ${icon} ${pkg.pipName} (${pkg.moduleName})`);
    }
  }
  console.log("");
  console.log(pc2.bold("Detected Installations:"));
  const installed = detectInstalledTargets(env.homeDir, projectDir);
  if (installed.length === 0) {
    console.log(pc2.dim("  No installations detected yet. Run `spine2d-pipeline install`."));
  } else {
    for (const item of installed) {
      console.log(`  ${pc2.green("\u2713")} ${AGENT_TARGETS[item.tool].label}: ${pc2.dim(item.destination)}`);
    }
  }
  console.log("");
}
function handleSync() {
  const root = getPackageRoot();
  const syncScript = path5.join(root, "scripts", "sync-spine-skill.mjs");
  if (!fs3.existsSync(syncScript)) {
    throw new Error(`Sync script not found at ${syncScript}`);
  }
  execFileSync3(process.execPath, [syncScript], { stdio: "inherit" });
}
function handleUpdate() {
  const root = getPackageRoot();
  const env = detectEnvironment();
  if (fs3.existsSync(path5.join(root, ".git")) && env.hasGit) {
    console.log(pc2.cyan("Pulling latest plugin bundle from git..."));
    execFileSync3("git", ["-C", root, "pull", "--ff-only"], { stdio: "inherit" });
  }
  const installed = detectInstalledTargets(env.homeDir, process.cwd());
  if (installed.length === 0) {
    console.log(pc2.yellow("No existing installations found to refresh. Run `spine2d-pipeline install`."));
    return;
  }
  console.log(pc2.cyan("Refreshing existing installations..."));
  for (const item of installed) {
    const isSymlink = fs3.lstatSync(item.destination).isSymbolicLink();
    if (isSymlink) {
      console.log(`  ${pc2.green("\u2713")} ${item.destination} (symlink \u2014 already up to date)`);
      continue;
    }
    const scope = item.destination.startsWith(env.homeDir) ? "global" : "project";
    installToTargets({
      tools: [item.tool],
      scope,
      mode: "copy",
      homeDir: env.homeDir,
      projectDir: process.cwd()
    });
    console.log(`  ${pc2.green("\u2713")} Updated ${item.destination}`);
  }
}
function runCli(argv) {
  const program = new Command();
  program.name("spine2d-pipeline").description("Interactive installer & updater for Spine2D AI Pipeline Plugin (spine-animation + psd-folder-exporter)").version("1.0.0");
  program.command("install", { isDefault: true }).description("Install Spine Pipeline skills/plugin into your agentic coding tool(s)").option("-t, --tools <tools>", "Comma-separated tools: antigravity,claude-code,codex,cursor,gemini-cli,custom").option("-s, --scope <scope>", "Install scope: global | project", "global").option("-m, --mode <mode>", "Install mode: copy | symlink", "copy").option("--custom-path <path>", "Destination path when using custom tool").option("--with-python", "Install Python dependencies from requirements.txt").option("-y, --yes", "Skip interactive prompts and use flags/defaults").action(async (opts) => {
    await handleInstall(opts);
  });
  program.command("update").description("Pull latest bundle updates and refresh installed targets").action(() => {
    handleUpdate();
  });
  program.command("sync").description("Sync lean spine-animation skill from upstream GitHub repo").action(() => {
    handleSync();
  });
  program.command("doctor").description("Check OS, Python dependencies, and installed skill/plugin locations").action(() => {
    handleDoctor();
  });
  program.parse(argv);
}

export {
  AGENT_TARGETS,
  SKILL_NAMES,
  installToTargets,
  detectInstalledTargets,
  checkPythonPackages,
  installPythonRequirements,
  detectOsKind,
  detectPythonCommand,
  detectEnvironment,
  runCli
};
//# sourceMappingURL=chunk-PQSEEKZY.js.map