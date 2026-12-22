#!/usr/bin/env node
/**
 * tools/build-skill.js — TidyFactor Brain Build & Packaging Tool v2.1.0
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const SKILL_NAME = 'tidyfactor-brain';
const REPO_ROOT = path.resolve(__dirname, '..');
const DIST_DIR = path.join(REPO_ROOT, 'dist');
const STAGING_DIR = path.join(DIST_DIR, SKILL_NAME);
const SKILLS_LAB_ROOT = path.resolve(REPO_ROOT, '..');

const HOME = process.env.USERPROFILE || process.env.HOME;
const GLOBAL_CONFIG_SKILL = path.join(HOME, '.gemini', 'config', 'skills', SKILL_NAME);
const LOCAL_AGENT_SKILL = path.join(SKILLS_LAB_ROOT, '.agents', 'skills', SKILL_NAME);

function log(msg) {
  console.log(`[build-skill] ${msg}`);
}

function runValidation() {
  log('running release validation checks...');
  const pythonCmd = process.platform === 'win32' ? 'python' : 'python3';
  execSync(`${pythonCmd} "${path.join(__dirname, 'validate_skill.py')}"`, { stdio: 'inherit' });
}

function copyRecursive(src, dest) {
  if (!fs.existsSync(src)) return;
  const stat = fs.statSync(src);
  if (stat.isDirectory()) {
    fs.mkdirSync(dest, { recursive: true });
    for (const item of fs.readdirSync(src)) {
      if (['node_modules', '.git', 'dist', '.agents', '__pycache__'].includes(item)) continue;
      copyRecursive(path.join(src, item), path.join(dest, item));
    }
  } else {
    fs.copyFileSync(src, dest);
  }
}

function zipDirectory(sourceDir, outZip) {
  const pythonCmd = process.platform === 'win32' ? 'python' : 'python3';
  const pyScript = `import shutil, os; shutil.make_archive(r'''${outZip.replace(/\\/g, '/').replace(/\.skill$/, '')}''', 'zip', r'''${sourceDir.replace(/\\/g, '/')}''')`;
  execSync(`${pythonCmd} -c "${pyScript}"`);
  const generatedZip = outZip.replace(/\.skill$/, '.zip');
  if (generatedZip !== outZip) {
    if (fs.existsSync(outZip)) fs.unlinkSync(outZip);
    fs.renameSync(generatedZip, outZip);
  }
}

function build() {
  log(`repo root: ${REPO_ROOT}`);
  runValidation();

  log('cleaning previous build...');
  if (fs.existsSync(DIST_DIR)) {
    fs.rmSync(DIST_DIR, { recursive: true, force: true });
  }
  fs.mkdirSync(STAGING_DIR, { recursive: true });

  const pkg = JSON.parse(fs.readFileSync(path.join(REPO_ROOT, 'package.json'), 'utf8'));
  const version = pkg.version;
  log(`packaging ${SKILL_NAME} v${version}...`);

  // Copy files to staging
  const filesToCopy = pkg.files || [
    'SKILL.md', 'references', 'scripts', 'dashboard', 'tools', 'bin',
    'brand.json', '.tidyfactor', 'AGENTS.md', 'README.md', 'README.ar.md', 'LICENSE', 'CHANGELOG.md'
  ];

  for (const f of filesToCopy) {
    const srcPath = path.join(REPO_ROOT, f);
    const destPath = path.join(STAGING_DIR, f);
    if (fs.existsSync(srcPath)) {
      copyRecursive(srcPath, destPath);
    }
  }
  fs.copyFileSync(path.join(REPO_ROOT, 'package.json'), path.join(STAGING_DIR, 'package.json'));

  // Create .skill archives
  const outSkillCanonical = path.join(DIST_DIR, `${SKILL_NAME}.skill`);
  const outSkillVersioned = path.join(DIST_DIR, `${SKILL_NAME}-v${version}.skill`);
  const outRootCanonical = path.join(SKILLS_LAB_ROOT, `${SKILL_NAME}.skill`);
  const outRootVersioned = path.join(SKILLS_LAB_ROOT, `${SKILL_NAME}-v${version}.skill`);

  log('generating .skill distribution archives...');
  zipDirectory(STAGING_DIR, outSkillCanonical);
  fs.copyFileSync(outSkillCanonical, outSkillVersioned);
  fs.copyFileSync(outSkillCanonical, outRootCanonical);
  fs.copyFileSync(outSkillCanonical, outRootVersioned);

  // Sync to local agent wrapper (Junction-safe)
  if (fs.existsSync(LOCAL_AGENT_SKILL) && fs.lstatSync(LOCAL_AGENT_SKILL).isSymbolicLink()) {
    log(`skipping local agent wrapper (active NTFS Junction -> SSOT): ${LOCAL_AGENT_SKILL}`);
  } else {
    log(`syncing to local agent wrapper (${LOCAL_AGENT_SKILL})...`);
    if (fs.existsSync(LOCAL_AGENT_SKILL)) {
      fs.rmSync(LOCAL_AGENT_SKILL, { recursive: true, force: true });
    }
    copyRecursive(STAGING_DIR, LOCAL_AGENT_SKILL);
  }

  // Sync to global config (Junction-safe)
  if (fs.existsSync(GLOBAL_CONFIG_SKILL) && fs.lstatSync(GLOBAL_CONFIG_SKILL).isSymbolicLink()) {
    log(`skipping global agent config (active NTFS Junction -> SSOT): ${GLOBAL_CONFIG_SKILL}`);
  } else {
    log(`syncing to global agent config (${GLOBAL_CONFIG_SKILL})...`);
    if (fs.existsSync(GLOBAL_CONFIG_SKILL)) {
      fs.rmSync(GLOBAL_CONFIG_SKILL, { recursive: true, force: true });
    }
    copyRecursive(STAGING_DIR, GLOBAL_CONFIG_SKILL);
  }

  log(`✅ Successfully built and synchronized ${SKILL_NAME} v${version}!`);
}

build();
