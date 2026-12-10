"use strict";
var __create = Object.create;
var __defProp = Object.defineProperty;
var __getOwnPropDesc = Object.getOwnPropertyDescriptor;
var __getOwnPropNames = Object.getOwnPropertyNames;
var __getProtoOf = Object.getPrototypeOf;
var __hasOwnProp = Object.prototype.hasOwnProperty;
var __export = (target, all) => {
  for (var name in all)
    __defProp(target, name, { get: all[name], enumerable: true });
};
var __copyProps = (to, from, except, desc) => {
  if (from && typeof from === "object" || typeof from === "function") {
    for (let key of __getOwnPropNames(from))
      if (!__hasOwnProp.call(to, key) && key !== except)
        __defProp(to, key, { get: () => from[key], enumerable: !(desc = __getOwnPropDesc(from, key)) || desc.enumerable });
  }
  return to;
};
var __toESM = (mod, isNodeMode, target) => (target = mod != null ? __create(__getProtoOf(mod)) : {}, __copyProps(
  // If the importer is in node compatibility mode or this is not an ESM
  // file that has been converted to a CommonJS file using a Babel-
  // compatible transform (i.e. "__esModule" has not been set), then set
  // "default" to the CommonJS "module.exports" for node compatibility.
  isNodeMode || !mod || !mod.__esModule ? __defProp(target, "default", { value: mod, enumerable: true }) : target,
  mod
));
var __toCommonJS = (mod) => __copyProps(__defProp({}, "__esModule", { value: true }), mod);

// src/index.ts
var index_exports = {};
__export(index_exports, {
  AGENT_TARGETS: () => AGENT_TARGETS,
  SKILL_NAMES: () => SKILL_NAMES,
  checkPythonPackages: () => checkPythonPackages,
  detectEnvironment: () => detectEnvironment,
  detectInstalledTargets: () => detectInstalledTargets,
  detectOsKind: () => detectOsKind,
  detectPythonCommand: () => detectPythonCommand,
  installPythonRequirements: () => installPythonRequirements,
  installToTargets: () => installToTargets,
  runCli: () => runCli
});
module.exports = __toCommonJS(index_exports);

// node_modules/tsup/assets/cjs_shims.js
var getImportMetaUrl = () => typeof document === "undefined" ? new URL(`file:${__filename}`).href : document.currentScript && document.currentScript.tagName.toUpperCase() === "SCRIPT" ? document.currentScript.src : new URL("main.js", document.baseURI).href;
var importMetaUrl = /* @__PURE__ */ getImportMetaUrl();

// src/cli.ts
var import_node_child_process3 = require("child_process");
var import_node_fs3 = __toESM(require("fs"), 1);
var import_node_path5 = __toESM(require("path"), 1);
var import_commander = require("commander");
var import_picocolors2 = __toESM(require("picocolors"), 1);

// src/installers/install.ts
var import_node_fs2 = __toESM(require("fs"), 1);
var import_node_path3 = __toESM(require("path"), 1);

// src/utils/fs.ts
var import_node_fs = __toESM(require("fs"), 1);
var import_node_path = __toESM(require("path"), 1);
var import_node_url = require("url");
function getPackageRoot() {
  const __dirname = import_node_path.default.dirname((0, import_node_url.fileURLToPath)(importMetaUrl));
  let cur = __dirname;
  for (let i = 0; i < 4; i++) {
    if (import_node_fs.default.existsSync(import_node_path.default.join(cur, "plugin.json")) && import_node_fs.default.existsSync(import_node_path.default.join(cur, "skills"))) {
      return cur;
    }
    cur = import_node_path.default.dirname(cur);
  }
  throw new Error("Could not locate Spine2D-AI-Pipeline-Plugin root directory.");
}
function copyDirClean(src, dest) {
  import_node_fs.default.mkdirSync(import_node_path.default.dirname(dest), { recursive: true });
  import_node_fs.default.rmSync(dest, { recursive: true, force: true });
  import_node_fs.default.cpSync(src, dest, { recursive: true });
}
function symlinkDirClean(target, linkPath) {
  import_node_fs.default.mkdirSync(import_node_path.default.dirname(linkPath), { recursive: true });
  import_node_fs.default.rmSync(linkPath, { recursive: true, force: true });
  const type = process.platform === "win32" ? "junction" : "dir";
  import_node_fs.default.symlinkSync(target, linkPath, type);
}

// src/installers/targets.ts
var import_node_path2 = __toESM(require("path"), 1);
var AGENT_TARGETS = {
  antigravity: {
    id: "antigravity",
    label: "Antigravity (Plugin bundle)",
    layout: "plugin",
    resolvePath(scope, homeDir, projectDir) {
      return scope === "global" ? import_node_path2.default.join(homeDir, ".gemini", "config", "plugins", "spine2d-ai-pipeline-plugin") : import_node_path2.default.join(projectDir, ".agents", "plugins", "spine2d-ai-pipeline-plugin");
    }
  },
  "claude-code": {
    id: "claude-code",
    label: "Claude Code (Skills)",
    layout: "skills",
    resolvePath(scope, homeDir, projectDir) {
      return scope === "global" ? import_node_path2.default.join(homeDir, ".claude", "skills") : import_node_path2.default.join(projectDir, ".claude", "skills");
    }
  },
  codex: {
    id: "codex",
    label: "OpenAI Codex (Skills)",
    layout: "skills",
    resolvePath(scope, homeDir, projectDir) {
      return scope === "global" ? import_node_path2.default.join(homeDir, ".codex", "skills") : import_node_path2.default.join(projectDir, ".agents", "skills");
    }
  },
  cursor: {
    id: "cursor",
    label: "Cursor (Skills)",
    layout: "skills",
    resolvePath(scope, homeDir, projectDir) {
      return scope === "global" ? import_node_path2.default.join(homeDir, ".cursor", "skills") : import_node_path2.default.join(projectDir, ".cursor", "skills");
    }
  },
  "gemini-cli": {
    id: "gemini-cli",
    label: "Gemini CLI (Skills)",
    layout: "skills",
    resolvePath(scope, homeDir, projectDir) {
      return scope === "global" ? import_node_path2.default.join(homeDir, ".gemini", "skills") : import_node_path2.default.join(projectDir, ".gemini", "skills");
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
      return import_node_path2.default.isAbsolute(customPath) ? customPath : import_node_path2.default.resolve(projectDir, customPath);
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
        import_node_fs2.default.rmSync(dest, { recursive: true, force: true });
        import_node_fs2.default.mkdirSync(dest, { recursive: true });
        import_node_fs2.default.copyFileSync(import_node_path3.default.join(root, "plugin.json"), import_node_path3.default.join(dest, "plugin.json"));
        const claudeManifest = import_node_path3.default.join(root, ".claude-plugin", "plugin.json");
        if (import_node_fs2.default.existsSync(claudeManifest)) {
          import_node_fs2.default.mkdirSync(import_node_path3.default.join(dest, ".claude-plugin"), { recursive: true });
          import_node_fs2.default.copyFileSync(claudeManifest, import_node_path3.default.join(dest, ".claude-plugin", "plugin.json"));
        }
        const reqTxt = import_node_path3.default.join(root, "requirements.txt");
        if (import_node_fs2.default.existsSync(reqTxt)) {
          import_node_fs2.default.copyFileSync(reqTxt, import_node_path3.default.join(dest, "requirements.txt"));
        }
        copyDirClean(import_node_path3.default.join(root, "skills"), import_node_path3.default.join(dest, "skills"));
      }
    } else {
      import_node_fs2.default.mkdirSync(dest, { recursive: true });
      for (const skill of SKILL_NAMES) {
        const srcSkill = import_node_path3.default.join(root, "skills", skill);
        const destSkill = import_node_path3.default.join(dest, skill);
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
        if (import_node_fs2.default.existsSync(import_node_path3.default.join(dest, "plugin.json"))) {
          found.push({ tool: toolId, destination: dest, layout: "plugin" });
        }
      } else {
        const hasAnySkill = SKILL_NAMES.some((s) => import_node_fs2.default.existsSync(import_node_path3.default.join(dest, s, "SKILL.md")));
        if (hasAnySkill) {
          found.push({ tool: toolId, destination: dest, layout: "skills" });
        }
      }
    }
  }
  return found;
}

// src/installers/python.ts
var import_node_child_process = require("child_process");
var import_node_path4 = __toESM(require("path"), 1);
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
      (0, import_node_child_process.execFileSync)(pythonCmd, [...baseArgs, "-c", `import ${moduleName}`], {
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
  const reqPath = import_node_path4.default.join(packageRoot, "requirements.txt");
  const baseArgs = pythonCmd === "py" ? ["-3"] : [];
  (0, import_node_child_process.execFileSync)(pythonCmd, [...baseArgs, "-m", "pip", "install", "-r", reqPath], {
    stdio: "inherit"
  });
}

// src/prompts/interactive.ts
var import_promises = __toESM(require("readline/promises"), 1);
var import_picocolors = __toESM(require("picocolors"), 1);
var TOOL_ORDER = [
  "antigravity",
  "claude-code",
  "codex",
  "cursor",
  "gemini-cli",
  "custom"
];
async function runInteractiveWizard(env) {
  const rl = import_promises.default.createInterface({
    input: process.stdin,
    output: process.stdout
  });
  try {
    console.log("");
    console.log(import_picocolors.default.bold(import_picocolors.default.cyan("Spine2D AI Pipeline Plugin \u2014 Interactive Installer")));
    console.log(
      import_picocolors.default.dim(
        `Detected OS: ${env.kind} (${env.platform}/${env.arch}) | Python: ${env.pythonCmd ?? "not found"} | Git: ${env.hasGit ? "yes" : "no"}`
      )
    );
    console.log("");
    console.log(import_picocolors.default.bold("1. Which agentic coding tool(s) do you use?"));
    TOOL_ORDER.forEach((id, idx) => {
      console.log(`   ${import_picocolors.default.cyan(String(idx + 1))}) ${AGENT_TARGETS[id].label}`);
    });
    console.log(import_picocolors.default.dim('   Enter numbers separated by commas (e.g. 1,2), or "all" [default: 1]'));
    let tools = [];
    while (tools.length === 0) {
      const raw = (await rl.question(import_picocolors.default.green("   > "))).trim().toLowerCase();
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
        console.log(import_picocolors.default.yellow('   Please enter valid option numbers (1-6) or "all".'));
      }
    }
    let customPath;
    if (tools.includes("custom")) {
      while (!customPath) {
        const answer = (await rl.question(import_picocolors.default.green("   Enter custom skills destination path: "))).trim();
        if (answer) customPath = answer;
      }
    }
    let scope = "global";
    if (!(tools.length === 1 && tools[0] === "custom")) {
      console.log("");
      console.log(import_picocolors.default.bold("2. Where should the skills/plugin be installed?"));
      console.log(`   ${import_picocolors.default.cyan("1")}) Global (available across all projects) [default]`);
      console.log(`   ${import_picocolors.default.cyan("2")}) Current workspace (${process.cwd()})`);
      const scopeRaw = (await rl.question(import_picocolors.default.green("   > "))).trim();
      scope = scopeRaw === "2" ? "project" : "global";
    }
    const isEphemeral = process.env.SPINE2D_EPHEMERAL === "1" || importMetaUrl.includes("_npx") || process.cwd().includes("_npx");
    let mode = "copy";
    if (isEphemeral) {
      console.log("");
      console.log(import_picocolors.default.dim("3. Install mode: Copy files (auto-selected for one-shot installer)"));
    } else {
      console.log("");
      console.log(import_picocolors.default.bold("3. How should files be installed?"));
      console.log(`   ${import_picocolors.default.cyan("1")}) Copy files (self-contained, recommended) [default]`);
      console.log(`   ${import_picocolors.default.cyan("2")}) Symlink / Junction (auto-reflects git pull updates)`);
      const modeRaw = (await rl.question(import_picocolors.default.green("   > "))).trim();
      mode = modeRaw === "2" ? "symlink" : "copy";
    }
    let installPythonDeps = false;
    if (env.pythonCmd) {
      console.log("");
      console.log(
        import_picocolors.default.bold(
          `4. Install required Python packages now via "${env.pythonCmd} -m pip install -r requirements.txt"? (Y/n)`
        )
      );
      console.log(import_picocolors.default.dim("   (psd-tools[composite], Pillow, opencv-python, numpy, google-generativeai)"));
      const pyRaw = (await rl.question(import_picocolors.default.green("   > "))).trim().toLowerCase();
      installPythonDeps = pyRaw === "" || pyRaw === "y" || pyRaw === "yes";
    } else {
      console.log("");
      console.log(
        import_picocolors.default.yellow(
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
var import_node_child_process2 = require("child_process");
var import_node_os = __toESM(require("os"), 1);
function detectOsKind(platform = process.platform) {
  if (platform === "win32") return "windows";
  if (platform === "darwin") return "macos";
  return "linux";
}
function commandExists(cmd, args = ["--version"]) {
  try {
    (0, import_node_child_process2.execFileSync)(cmd, args, { stdio: "ignore" });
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
    homeDir: import_node_os.default.homedir(),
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
  console.log(import_picocolors2.default.cyan("Installing Spine2D AI Pipeline Plugin..."));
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
      `  ${import_picocolors2.default.green("\u2713")} ${import_picocolors2.default.bold(AGENT_TARGETS[res.tool].label)} -> ${import_picocolors2.default.dim(res.destination)}`
    );
  }
  if (installPythonDeps && env.pythonCmd) {
    console.log("");
    console.log(import_picocolors2.default.cyan("Installing Python dependencies..."));
    installPythonRequirements(env.pythonCmd, packageRoot);
    console.log(`  ${import_picocolors2.default.green("\u2713")} Python packages installed.`);
  }
  console.log("");
  console.log(import_picocolors2.default.bold(import_picocolors2.default.green("All set!")) + " You can now use `spine-animation` and `psd-folder-exporter` (psd-importer).");
}
function handleDoctor() {
  const env = detectEnvironment();
  const projectDir = process.cwd();
  console.log("");
  console.log(import_picocolors2.default.bold(import_picocolors2.default.cyan("Spine2D AI Pipeline Plugin \u2014 Environment Doctor")));
  console.log(`  OS:     ${env.kind} (${env.platform}/${env.arch})`);
  console.log(`  Node:   ${process.version}`);
  console.log(`  Git:    ${env.hasGit ? import_picocolors2.default.green("available") : import_picocolors2.default.yellow("not found")}`);
  console.log(`  Python: ${env.pythonCmd ? import_picocolors2.default.green(env.pythonCmd) : import_picocolors2.default.red("not found")}`);
  if (env.pythonCmd) {
    console.log("");
    console.log(import_picocolors2.default.bold("Python Packages:"));
    for (const pkg of checkPythonPackages(env.pythonCmd)) {
      const icon = pkg.installed ? import_picocolors2.default.green("\u2713") : import_picocolors2.default.red("\u2717");
      console.log(`  ${icon} ${pkg.pipName} (${pkg.moduleName})`);
    }
  }
  console.log("");
  console.log(import_picocolors2.default.bold("Detected Installations:"));
  const installed = detectInstalledTargets(env.homeDir, projectDir);
  if (installed.length === 0) {
    console.log(import_picocolors2.default.dim("  No installations detected yet. Run `spine2d-pipeline install`."));
  } else {
    for (const item of installed) {
      console.log(`  ${import_picocolors2.default.green("\u2713")} ${AGENT_TARGETS[item.tool].label}: ${import_picocolors2.default.dim(item.destination)}`);
    }
  }
  console.log("");
}
function handleSync() {
  const root = getPackageRoot();
  const syncScript = import_node_path5.default.join(root, "scripts", "sync-spine-skill.mjs");
  if (!import_node_fs3.default.existsSync(syncScript)) {
    throw new Error(`Sync script not found at ${syncScript}`);
  }
  (0, import_node_child_process3.execFileSync)(process.execPath, [syncScript], { stdio: "inherit" });
}
function handleUpdate() {
  const root = getPackageRoot();
  const env = detectEnvironment();
  if (import_node_fs3.default.existsSync(import_node_path5.default.join(root, ".git")) && env.hasGit) {
    console.log(import_picocolors2.default.cyan("Pulling latest plugin bundle from git..."));
    (0, import_node_child_process3.execFileSync)("git", ["-C", root, "pull", "--ff-only"], { stdio: "inherit" });
  }
  const installed = detectInstalledTargets(env.homeDir, process.cwd());
  if (installed.length === 0) {
    console.log(import_picocolors2.default.yellow("No existing installations found to refresh. Run `spine2d-pipeline install`."));
    return;
  }
  console.log(import_picocolors2.default.cyan("Refreshing existing installations..."));
  for (const item of installed) {
    const isSymlink = import_node_fs3.default.lstatSync(item.destination).isSymbolicLink();
    if (isSymlink) {
      console.log(`  ${import_picocolors2.default.green("\u2713")} ${item.destination} (symlink \u2014 already up to date)`);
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
    console.log(`  ${import_picocolors2.default.green("\u2713")} Updated ${item.destination}`);
  }
}
function runCli(argv) {
  const program = new import_commander.Command();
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
// Annotate the CommonJS export names for ESM import in node:
0 && (module.exports = {
  AGENT_TARGETS,
  SKILL_NAMES,
  checkPythonPackages,
  detectEnvironment,
  detectInstalledTargets,
  detectOsKind,
  detectPythonCommand,
  installPythonRequirements,
  installToTargets,
  runCli
});
//# sourceMappingURL=index.cjs.map