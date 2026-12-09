import { execFileSync } from 'node:child_process';
import path from 'node:path';

export interface PythonPackageStatus {
  moduleName: string;
  pipName: string;
  installed: boolean;
}

const REQUIRED_MODULES: Array<{ moduleName: string; pipName: string }> = [
  { moduleName: 'psd_tools', pipName: 'psd-tools[composite]' },
  { moduleName: 'PIL', pipName: 'Pillow' },
  { moduleName: 'cv2', pipName: 'opencv-python' },
  { moduleName: 'numpy', pipName: 'numpy' },
  { moduleName: 'google.generativeai', pipName: 'google-generativeai' },
];

export function checkPythonPackages(pythonCmd: string): PythonPackageStatus[] {
  const baseArgs = pythonCmd === 'py' ? ['-3'] : [];
  return REQUIRED_MODULES.map(({ moduleName, pipName }) => {
    let installed = false;
    try {
      execFileSync(pythonCmd, [...baseArgs, '-c', `import ${moduleName}`], {
        stdio: 'ignore',
      });
      installed = true;
    } catch {
      installed = false;
    }
    return { moduleName, pipName, installed };
  });
}

export function installPythonRequirements(pythonCmd: string, packageRoot: string): void {
  const reqPath = path.join(packageRoot, 'requirements.txt');
  const baseArgs = pythonCmd === 'py' ? ['-3'] : [];
  execFileSync(pythonCmd, [...baseArgs, '-m', 'pip', 'install', '-r', reqPath], {
    stdio: 'inherit',
  });
}
