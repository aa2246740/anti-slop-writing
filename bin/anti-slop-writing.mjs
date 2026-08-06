#!/usr/bin/env node

import { spawn } from "node:child_process";
import { access, cp, mkdir, rm } from "node:fs/promises";
import { homedir } from "node:os";
import { dirname, parse, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const packageRoot = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const skillSource = resolve(packageRoot, "skills", "anti-slop-writing");

function help() {
  return `Anti-slop Writing

Usage:
  anti-slop-writing install [--target <path>] [--force]
  anti-slop-writing check <file> --kind <kind> [checker options]
  anti-slop-writing receipt <concept-id> [concept-id ...]
  anti-slop-writing lookup --pdf <official.pdf> <word> [word ...]
  anti-slop-writing help

Kinds:
  procedure | description | explanation | safety | general-technical

Checker profiles:
  auto | controlled | clear | natural | strict-ste

Checker languages:
  auto | en | zh

Checker workflows:
  auto | controlled-document | standard-explanation | chinese-editorial

Author voice:
  add --author-voice with --profile natural when a qualified sample governs
`;
}

function parseInstallArgs(args) {
  let target = resolve(homedir(), ".codex", "skills", "anti-slop-writing");
  let force = false;
  for (let index = 0; index < args.length; index += 1) {
    const arg = args[index];
    if (arg === "--force") {
      force = true;
      continue;
    }
    if (arg === "--target") {
      const value = args[index + 1];
      if (!value) throw new Error("--target requires a path");
      target = resolve(value);
      index += 1;
      continue;
    }
    throw new Error(`Unknown install argument: ${arg}`);
  }
  return { target, force };
}

async function exists(path) {
  try {
    await access(path);
    return true;
  } catch {
    return false;
  }
}

function assertSafeReplaceTarget(target) {
  const parsed = parse(target);
  if (
    target === parsed.root ||
    target === resolve(homedir()) ||
    parsed.base !== "anti-slop-writing"
  ) {
    throw new Error(
      `Refusing to replace unsafe target: ${target}\n` +
        "Use a directory named anti-slop-writing.",
    );
  }
}

async function installSkill(args) {
  const { target, force } = parseInstallArgs(args);
  if (await exists(target)) {
    if (!force) {
      throw new Error(
        `Skill already exists at ${target}\n` +
          "Run again with --force to replace that exact skill directory.",
      );
    }
    assertSafeReplaceTarget(target);
    await rm(target, { recursive: true, force: true });
  }
  await mkdir(dirname(target), { recursive: true });
  await cp(skillSource, target, { recursive: true, errorOnExist: true });
  process.stdout.write(
    `Installed anti-slop-writing at ${target}\n` +
      "Start a new agent session to reload the skill catalog.\n",
  );
}

async function runPythonScript(scriptName, args) {
  const script = resolve(skillSource, "scripts", scriptName);
  const python = process.env.PYTHON || "python3";
  const child = spawn(python, [script, ...args], { stdio: "inherit" });
  const code = await new Promise((resolveCode, reject) => {
    child.once("error", reject);
    child.once("exit", (exitCode) => resolveCode(exitCode ?? 1));
  });
  process.exitCode = code;
}

async function main() {
  const [command = "help", ...args] = process.argv.slice(2);
  if (command === "help" || command === "--help" || command === "-h") {
    process.stdout.write(help());
    return;
  }
  if (command === "install") {
    await installSkill(args);
    return;
  }
  if (command === "check") {
    await runPythonScript("check_text.py", args);
    return;
  }
  if (command === "receipt") {
    await runPythonScript("route_receipt.py", args);
    return;
  }
  if (command === "lookup") {
    await runPythonScript("source_lookup.py", args);
    return;
  }
  throw new Error(`Unknown command: ${command}\n\n${help()}`);
}

main().catch((error) => {
  process.stderr.write(
    `${error instanceof Error ? error.message : String(error)}\n`,
  );
  process.exitCode = 1;
});
