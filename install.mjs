import { readFileSync, mkdirSync, writeFileSync, realpathSync, lstatSync } from 'node:fs'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'

const parents = new Map([['codex','.agents'],['claude','.claude'],['cursor','.cursor'],['antigravity','.agents']])
const [tool, project] = process.argv.slice(2)
const name = 'scaleplay-web-design'
const files = ['SKILL.md','references/documents.md','agents/openai.yaml','design.py','document_audit.py','audit.js','V2.md','motion.mjs','requirements.txt']
try {
  if (!parents.has(tool) || !project || process.argv.length !== 4)
    throw Error('Usage: node install.mjs codex|claude|cursor|antigravity PROJECT_DIRECTORY')
  const root = realpathSync(project)
  if (!lstatSync(root).isDirectory()) throw Error('Choose an existing project folder')
  const src = fileURLToPath(new URL('./' + name + '/', import.meta.url))
  const data = files.map(file => readFileSync(join(src,file)))
  let dest = root
  for (const part of [parents.get(tool), 'skills']) {
    dest = join(dest,part)
    try { mkdirSync(dest) } catch (e) { if (e.code !== 'EEXIST') throw e }
    if (!lstatSync(dest).isDirectory()) throw Error('Expected a regular directory at ' + dest)
  }
  dest = join(dest,name)
  mkdirSync(dest)
  for (const dir of ['references','agents']) mkdirSync(join(dest,dir))
  files.forEach((file,i) => {
    const target = join(dest,file)
    writeFileSync(target,data[i],{flag:'wx'})
    if (!readFileSync(target).equals(data[i])) throw Error('Copy verification failed for ' + file)
  })
  console.log('Verified nine files in ' + dest + '. Open the project and run the README check.')
} catch (e) {
  console.error(e.code === 'EEXIST' ? 'Destination exists. Review it manually. No existing files replaced.' : e.message)
  process.exitCode = 1
}
