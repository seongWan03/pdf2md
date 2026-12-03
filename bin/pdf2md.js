#!/usr/bin/env node
// npm entry point: runs the bundled Python converter with uv (preferred) or system Python.
'use strict';
const { spawnSync } = require('node:child_process');
const fs = require('node:fs');
const path = require('node:path');

const script = path.join(__dirname, '..', 'skills', 'pdf2md', 'scripts', 'pdf2md.py');
const isWin = process.platform === 'win32';

// Resolve a command from PATH only. Node on Windows also searches the current
// directory first, so a planted uv.exe/python.exe next to a PDF would run.
function which(cmd) {
  const ext = isWin ? '.exe' : ''; // .cmd/.bat shims cannot be spawned without a shell
  for (const dir of (process.env.PATH || '').split(path.delimiter)) {
    if (!path.isAbsolute(dir)) continue;
    const p = path.join(dir, cmd + ext);
    try {
      if (fs.statSync(p).isFile()) return p;
    } catch {}
  }
  return null;
}

const args = process.argv.slice(2);
const uv = which('uv');
const py = uv ? null : which(isWin ? 'python' : 'python3');
if (!uv && !py) {
  console.error('error: neither uv nor Python found on PATH. Install uv: https://docs.astral.sh/uv/');
  process.exit(1);
}
// --no-config: never read uv.toml/pyproject.toml from the (possibly untrusted) working directory
const [cmd, cmdArgs] = uv ? [uv, ['run', '-q', '--no-config', script, ...args]] : [py, [script, ...args]];
const r = spawnSync(cmd, cmdArgs, { stdio: 'inherit' });
if (r.error) {
  console.error(`error: failed to run ${cmd}: ${r.error.message}`);
  process.exit(1);
}
process.exit(r.status ?? 1);
